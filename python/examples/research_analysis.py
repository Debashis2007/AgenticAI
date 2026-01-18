"""Example 2: Research Analysis Agent"""

import asyncio
from ..core.agent import AgentConfig
from ..core.llm import LLMConfig
from ..patterns.chain_of_thought import ChainOfThoughtAgent
from ..tools.standard_tools import get_all_tools


async def research_analysis_example():
    """Research analysis agent example"""
    config = AgentConfig(
        name="Research Analyst",
        system_prompt="You are a thorough research analyst who breaks down complex topics",
        max_iterations=10
    )

    llm_config = LLMConfig(
        provider="mock",
        model="gpt-4",
        temperature=0.7
    )

    agent = ChainOfThoughtAgent(config, llm_config, step_count=5)

    # Register tools
    for tool in get_all_tools():
        agent.register_tool(tool["name"], tool["function"])

    # Research topic
    topic = "What are the main benefits of artificial intelligence in healthcare?"

    print("Research Analysis Agent")
    print(f"Topic: {topic}\n")

    result = await agent.act(topic)
    print(f"Analysis:\n{result}\n")

    # Extract and show steps
    steps = agent.extract_steps(result)
    if steps:
        print("Steps identified:")
        for i, step in enumerate(steps[:5], 1):
            print(f"  {i}. {step[:80]}...")

    return result


if __name__ == "__main__":
    asyncio.run(research_analysis_example())
