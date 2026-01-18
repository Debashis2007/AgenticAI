"""Pattern 5: Hierarchical Agent"""

from typing import Dict, List, Any
from dataclasses import dataclass
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class DelegationTask:
    """Task delegated to sub-agent"""
    id: str
    description: str
    assigned_agent: str
    status: str = "pending"  # pending, running, completed, failed
    result: Any = None


class HierarchicalAgent(BaseAgent):
    """Hierarchical Agent - Master-delegation architecture"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Hierarchical Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.sub_agents: Dict[str, BaseAgent] = {}
        self.delegated_tasks: Dict[str, DelegationTask] = {}

    def register_sub_agent(self, name: str, agent: BaseAgent) -> None:
        """Register a sub-agent"""
        self.sub_agents[name] = agent

    def get_sub_agents(self) -> List[str]:
        """Get list of sub-agent names"""
        return list(self.sub_agents.keys())

    async def delegate_task(self, task_description: str, agent_name: str) -> Any:
        """Delegate task to sub-agent"""
        agent = self.sub_agents.get(agent_name)
        if not agent:
            raise ValueError(f"Sub-agent {agent_name} not found")

        import time
        task_id = f"task_{int(time.time()*1000)}"
        
        task = DelegationTask(
            id=task_id,
            description=task_description,
            assigned_agent=agent_name,
            status="running"
        )

        self.delegated_tasks[task_id] = task

        try:
            result = await agent.act(task_description)
            task.status = "completed"
            task.result = result
            return result
        except Exception as e:
            task.status = "failed"
            task.result = str(e)
            raise

    async def think(self, input_text: str) -> str:
        """Generate coordination thinking"""
        self.add_message("user", input_text)

        sub_agent_list = ", ".join(self.get_sub_agents())
        think_prompt = f"""You are a hierarchical coordinator agent.
Available sub-agents: {sub_agent_list}

Analyze the task and decide which sub-agents to involve and how to coordinate them.

Task: {input_text}"""

        self.add_message("system", think_prompt)
        return think_prompt

    async def act(self, input_text: str) -> str:
        """Execute hierarchical coordination"""
        await self.think(input_text)

        sub_agent_list = self.get_sub_agents()
        if not sub_agent_list:
            return "No sub-agents available for delegation"

        results: Dict[str, Any] = {}

        for agent_name in sub_agent_list:
            try:
                results[agent_name] = await self.delegate_task(input_text, agent_name)
            except Exception as e:
                results[agent_name] = f"Error: {str(e)}"

        await self.observe(str(results))
        return str(results)

    async def observe(self, result: str) -> None:
        """Observe delegation results"""
        self.add_message("system", f"Delegation Results: {result}")

    def get_delegation_history(self) -> List[DelegationTask]:
        """Get delegation history"""
        return list(self.delegated_tasks.values())

    def get_delegation_status(self, task_id: str) -> DelegationTask:
        """Get delegation status"""
        return self.delegated_tasks.get(task_id)
