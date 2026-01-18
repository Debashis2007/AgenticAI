"""Pattern 1: ReAct (Reasoning + Acting)"""

import re
from typing import Optional
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


class ReActAgent(BaseAgent):
    """ReAct Agent - Reasoning + Acting Loop"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize ReAct Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.system_prompt = config.system_prompt or self._get_default_system_prompt()

    def _get_default_system_prompt(self) -> str:
        """Get default system prompt"""
        return """You are a reasoning and acting agent.
For each problem:
1. Think step by step about the problem
2. Decide on an action to take
3. Observe the result
4. Repeat until the problem is solved

Format your response as:
Thought: [your reasoning]
Action: [tool_name(input)]
Observation: [result from tool]
...repeat...
Final Answer: [final solution]"""

    async def think(self, input_text: str) -> str:
        """Think about the problem"""
        self.add_message("user", input_text)
        
        messages = [
            LLMMessage("system", self.system_prompt),
            *[LLMMessage(m["role"], m["content"]) for m in self.state.messages]
        ]
        
        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute ReAct loop"""
        result = ""
        self.iteration_count = 0

        while self.iteration_count < self.max_iterations:
            self.iteration_count += 1

            thought = await self.think(input_text)
            self.add_message("assistant", thought)

            # Parse action from thought
            action_match = re.search(r"Action: (\w+)\((.*?)\)", thought)
            if not action_match:
                # No more actions, return final answer
                final_match = re.search(r"Final Answer: ([\s\S]*?)(?:\n|$)", thought)
                result = final_match.group(1) if final_match else thought
                break

            tool_name, tool_input = action_match.groups()
            try:
                tool_result = await self.execute_tool(tool_name, tool_input)
                await self.observe(str(tool_result))
            except Exception as e:
                await self.observe(f"Error: {str(e)}")

        return result

    async def observe(self, result: str) -> None:
        """Observe and process result"""
        self.add_message("system", f"Observation: {result}")
