"""Pattern 3: Tool Use / Function Calling"""

import json
import re
from typing import List, Dict, Any
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


class ToolUseAgent(BaseAgent):
    """Tool Use Agent - Structured function calling"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Tool Use Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.system_prompt = config.system_prompt or self._get_default_system_prompt()
        self.tool_call_stack: List[Dict[str, Any]] = []

    def _get_default_system_prompt(self) -> str:
        """Get default system prompt"""
        return """You are a tool-using agent. You have access to various tools to accomplish tasks.
Always respond in valid JSON format with tool calls.

When you need to use a tool, respond with:
{
  "type": "tool_use",
  "tool_name": "tool_name",
  "arguments": { ... }
}

When you have the final answer:
{
  "type": "final_answer",
  "answer": "..."
}"""

    async def think(self, input_text: str) -> str:
        """Generate tool use response"""
        self.add_message("user", input_text)
        
        messages = [
            LLMMessage("system", self.system_prompt),
            *[LLMMessage(m["role"], m["content"]) for m in self.state.messages]
        ]
        
        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute tool use loop"""
        iteration = 0

        while iteration < self.max_iterations:
            iteration += 1

            response = await self.think(input_text)
            self.add_message("assistant", response)

            try:
                parsed = json.loads(response)

                if parsed.get("type") == "final_answer":
                    return parsed.get("answer", "")

                if parsed.get("type") == "tool_use":
                    tool_call = {
                        "tool_name": parsed.get("tool_name"),
                        "arguments": parsed.get("arguments", {}),
                        "id": f"call_{id(self)}_{iteration}"
                    }
                    self.tool_call_stack.append(tool_call)

                    try:
                        result = await self.execute_tool(
                            parsed.get("tool_name"),
                            parsed.get("arguments", {})
                        )
                        await self.observe(json.dumps(result))
                    except Exception as e:
                        await self.observe(json.dumps({"error": str(e)}))
            except json.JSONDecodeError:
                await self.observe("Error parsing response")

        return "Max iterations reached"

    async def observe(self, result: str) -> None:
        """Observe tool result"""
        self.add_message("system", f"Tool Result: {result}")

    def get_tool_calls(self) -> List[Dict[str, Any]]:
        """Get tool call history"""
        return self.tool_call_stack
