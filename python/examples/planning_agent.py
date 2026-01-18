"""Example 5: Planning Agent"""

import asyncio
from ..core.agent import AgentConfig
from ..core.llm import LLMConfig
from ..patterns.planning import PlanningAgent
from ..tools.standard_tools import get_all_tools


async def planning_agent_example():
    """Planning agent example"""
    config = AgentConfig(
        name="Project Planner",
        system_prompt="You are an expert project planner",
        max_iterations=10
    )

    llm_config = LLMConfig(provider="mock", model="gpt-4", temperature=0.7)

    agent = PlanningAgent(config, llm_config)

    # Register tools
    for tool in get_all_tools():
        agent.register_tool(tool["name"], tool["function"])

    # Planning goal
    goal = "Develop and deploy a new web application"

    print("Planning Agent")
    print("=" * 40)
    print(f"Goal: {goal}\n")

    # Create plan
    plan = await agent.create_plan(goal)

    print("Generated Plan:")
    for step in plan.steps:
        print(f"  Step {step.id}: {step.description}")

    print("\nExecuting Plan...\n")

    # Execute plan
    result = await agent.execute_plan()

    print(f"Result: {result}\n")

    # Show progress
    progress = agent.get_plan_progress()
    print(f"Plan Progress: {progress['completed']}/{progress['total']} steps completed")

    return result


if __name__ == "__main__":
    asyncio.run(planning_agent_example())
