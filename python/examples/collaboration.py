"""Example 3: Collaborative Multi-Agent System"""

import asyncio
from ..core.agent import AgentConfig
from ..core.llm import LLMConfig
from ..patterns.collaborative import CollaborativeAgent, MultiAgentSystem


async def collaboration_example():
    """Multi-agent collaboration example"""
    
    # Create agents with different roles
    config1 = AgentConfig(name="Analyst", system_prompt="You are data analyst")
    config2 = AgentConfig(name="Manager", system_prompt="You are project manager")
    config3 = AgentConfig(name="Developer", system_prompt="You are software developer")

    llm_config = LLMConfig(provider="mock", model="gpt-4", temperature=0.7)

    # Create collaborative agents
    analyst = CollaborativeAgent(config1, llm_config, role="Data Analyst")
    manager = CollaborativeAgent(config2, llm_config, role="Project Manager")
    developer = CollaborativeAgent(config3, llm_config, role="Developer")

    # Create multi-agent system
    system = MultiAgentSystem("Project Planning")
    system.register_agent(analyst)
    system.register_agent(manager)
    system.register_agent(developer)

    # Add shared knowledge
    system.add_shared_knowledge("project_deadline", "2024-12-31")
    system.add_shared_knowledge("team_size", 5)

    print("Collaborative Multi-Agent System")
    print(f"Topic: {system.context.topic}\n")

    # Execute collaboration
    task = "Design and implement a new feature for our platform"
    result = await system.execute_collaboration(task)

    print(f"Collaboration Result:\n{result}\n")

    # Show messages
    print(f"Total messages exchanged: {len(system.context.messages)}")

    return result


if __name__ == "__main__":
    asyncio.run(collaboration_example())
