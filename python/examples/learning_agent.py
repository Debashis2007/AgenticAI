"""Example 4: Learning Agent with Reflection"""

import asyncio
from ..core.agent import AgentConfig
from ..core.llm import LLMConfig
from ..patterns.reflection import ReflectionAgent


async def learning_agent_example():
    """Learning agent with reflection example"""
    config = AgentConfig(
        name="Learning Agent",
        system_prompt="You are an agent that learns from experience",
        max_iterations=10
    )

    llm_config = LLMConfig(provider="mock", model="gpt-4", temperature=0.7)

    agent = ReflectionAgent(config, llm_config)

    # Simulate multiple tasks and reflections
    tasks = [
        "Solve this math problem: 2 + 2",
        "Solve this math problem: 15 * 3",
        "Solve this math problem: 100 / 5",
    ]

    print("Learning Agent with Reflection")
    print("=" * 40 + "\n")

    for i, task in enumerate(tasks, 1):
        print(f"Task {i}: {task}")
        
        result = await agent.act(task)
        print(f"Result: {result}\n")

        # Record success for learning
        agent.record_success("math_solving")

    # Show learning
    print("\nLearning Records:")
    records = agent.get_learning_records()
    for pattern, record in records.items():
        print(f"  {pattern}: {record.success_count} successes, {record.failure_count} failures")

    print(f"\nReflections made: {len(agent.get_reflections())}")

    return result


if __name__ == "__main__":
    asyncio.run(learning_agent_example())
