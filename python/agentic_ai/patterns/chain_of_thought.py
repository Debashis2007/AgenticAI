"""Pattern 2: Chain of Thought"""

import re
from typing import List
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


class ChainOfThoughtAgent(BaseAgent):
    """Chain of Thought Agent - Step-by-step reasoning"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig, step_count: int = 5):
        """Initialize Chain of Thought Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.step_count = step_count
        self.system_prompt = config.system_prompt or self._get_default_system_prompt()

    def _get_default_system_prompt(self) -> str:
        """Get default system prompt"""
        return """You are a step-by-step reasoning agent.
Break down complex problems into logical sequential steps.
Show your reasoning at each step clearly.

Format:
Step 1: [description and analysis]
Step 2: [description and analysis]
...
Final Answer: [synthesized solution]"""

    async def think(self, input_text: str) -> str:
        """Generate step-by-step reasoning"""
        self.add_message("user", input_text)
        
        messages = [
            LLMMessage("system", self.system_prompt),
            *[LLMMessage(m["role"], m["content"]) for m in self.state.messages]
        ]
        
        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute Chain of Thought"""
        response = await self.think(input_text)
        self.add_message("assistant", response)
        return response

    async def observe(self, result: str) -> None:
        """Observe result"""
        self.add_message("system", f"Noted: {result}")

    def extract_steps(self, response: str) -> List[str]:
        """Extract steps from response"""
        pattern = r"Step \d+:([^\n]*(?:\n(?!Step \d+:)[^\n]*)*)"
        matches = re.findall(pattern, response)
        return [match.strip() for match in matches]

    def extract_final_answer(self, response: str) -> str:
        """Extract final answer from response"""
        final_match = re.search(r"Final Answer:\s*([\s\S]*?)(?:\n\n|$)", response)
        return final_match.group(1).strip() if final_match else response
