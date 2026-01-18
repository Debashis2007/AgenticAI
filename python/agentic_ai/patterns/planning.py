"""Pattern 4: Planning Agent"""

import re
from dataclasses import dataclass, field
from typing import List
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class PlanStep:
    """Single step in a plan"""
    id: int
    description: str
    tool: str = ""
    expected_output: str = ""
    completed: bool = False
    result: any = None


@dataclass
class Plan:
    """Execution plan"""
    goal: str
    steps: List[PlanStep] = field(default_factory=list)
    created_at: int = 0


class PlanningAgent(BaseAgent):
    """Planning Agent - Plan then execute"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Planning Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.plan: Plan = None
        self.current_step_index: int = 0

    async def create_plan(self, goal: str) -> Plan:
        """Create a detailed plan"""
        import time
        
        planning_prompt = f"""You are a planning agent. Create a detailed step-by-step plan to achieve the goal.

Goal: {goal}

Available tools: {', '.join(self.get_available_tools())}

Create a plan with numbered steps. Format:
Step 1: [description]
Step 2: [description]
...

Each step should be specific and actionable."""

        self.add_message("user", planning_prompt)

        messages = [
            LLMMessage("system", "You are an expert planning agent."),
            LLMMessage("user", planning_prompt),
        ]

        response = await self.llm.call(messages)
        steps = self._parse_plan_steps(response.content)

        self.plan = Plan(
            goal=goal,
            steps=steps,
            created_at=int(time.time() * 1000)
        )

        return self.plan

    def _parse_plan_steps(self, plan_text: str) -> List[PlanStep]:
        """Parse plan steps from text"""
        pattern = r"Step (\d+):\s*(.+?)(?=Step \d+:|$)"
        matches = re.findall(pattern, plan_text, re.DOTALL)
        
        steps = []
        for idx, (num, description) in enumerate(matches):
            steps.append(PlanStep(
                id=idx + 1,
                description=description.strip()
            ))
        return steps

    async def execute_plan(self) -> str:
        """Execute the plan"""
        if not self.plan:
            raise ValueError("No plan created. Call create_plan first.")

        result = ""

        for step in self.plan.steps:
            self.current_step_index += 1

            # Think about how to execute this step
            step_thought = await self.think(step.description)
            self.add_message("assistant", step_thought)

            # Try to execute a tool if mentioned
            tool_match = re.search(r"(\w+)\(", step_thought)
            if tool_match and tool_match.group(1) in self.get_available_tools():
                try:
                    tool_result = await self.execute_tool(tool_match.group(1), {})
                    step.result = tool_result
                    await self.observe(str(tool_result))
                except Exception as e:
                    await self.observe(f"Step failed: {str(e)}")

            step.completed = True
            result = step_thought

        return result

    async def think(self, input_text: str) -> str:
        """Generate thinking"""
        messages = [LLMMessage("user", input_text)]
        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute planning workflow"""
        await self.create_plan(input_text)
        return await self.execute_plan()

    async def observe(self, result: str) -> None:
        """Observe execution result"""
        self.add_message("system", f"Execution Result: {result}")

    def get_plan(self) -> Plan:
        """Get current plan"""
        return self.plan

    def get_plan_progress(self) -> dict:
        """Get plan execution progress"""
        if not self.plan:
            return {"total": 0, "completed": 0, "percentage": 0}

        completed = sum(1 for step in self.plan.steps if step.completed)
        total = len(self.plan.steps)

        return {
            "total": total,
            "completed": completed,
            "percentage": (completed / total * 100) if total > 0 else 0
        }
