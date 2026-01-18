"""Example 1: Customer Service Agent"""

import asyncio
from ..core.agent import AgentConfig
from ..core.llm import LLMConfig
from ..patterns.react import ReActAgent
from ..tools.standard_tools import get_all_tools


async def customer_service_example():
    """Customer service agent example"""
    config = AgentConfig(
        name="Customer Support",
        system_prompt="You are a helpful customer service agent",
        max_iterations=5
    )

    llm_config = LLMConfig(
        provider="mock",
        model="gpt-4",
        temperature=0.7
    )

    agent = ReActAgent(config, llm_config)

    # Register tools
    for tool in get_all_tools():
        agent.register_tool(tool["name"], tool["function"])

    # Example customer inquiry
    customer_query = "I need help with my account balance and want to transfer funds"

    print("Customer Service Agent")
    print(f"Customer: {customer_query}\n")

    result = await agent.act(customer_query)
    print(f"Agent: {result}\n")

    # Show agent state
    print(f"Iterations: {len(agent.state.steps)}")
    print(f"Messages: {len(agent.state.messages)}")

    return result


if __name__ == "__main__":
    asyncio.run(customer_service_example())
