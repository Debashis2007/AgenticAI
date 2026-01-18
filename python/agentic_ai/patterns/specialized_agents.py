"""Pattern 8: Specialized Agents"""

from typing import Dict, List, Any
from dataclasses import dataclass
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class SpecialistProfile:
    """Profile of a specialist agent"""
    name: str
    domain: str
    expertise: str
    tools: List[str]


class SpecialistAgent(BaseAgent):
    """Specialized Agent - Domain expertise"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig, domain: str):
        """Initialize Specialist Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.domain = domain
        self.profile = SpecialistProfile(
            name=config.name,
            domain=domain,
            expertise=config.system_prompt or f"Expert in {domain}",
            tools=[]
        )
        self.confidence_scores: Dict[str, float] = {}

    def set_expertise(self, expertise: str) -> None:
        """Set expertise description"""
        self.profile.expertise = expertise

    async def think(self, input_text: str) -> str:
        """Generate specialized thinking"""
        self.add_message("user", input_text)

        system_prompt = f"""You are a specialist agent in the domain of {self.domain}.
Your expertise: {self.profile.expertise}

Analyze the task from your domain perspective and provide expert insights."""

        messages = [
            LLMMessage("system", system_prompt),
            LLMMessage("user", input_text),
        ]

        response = await self.llm.call(messages)
        self.confidence_scores[input_text] = 0.8  # Placeholder confidence
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute specialist reasoning"""
        response = await self.think(input_text)
        self.add_message("assistant", response)
        return response

    async def observe(self, result: str) -> None:
        """Observe result"""
        self.add_message("system", f"Observation: {result}")

    def get_domain(self) -> str:
        """Get domain"""
        return self.domain

    def get_profile(self) -> SpecialistProfile:
        """Get specialist profile"""
        return self.profile

    def get_confidence(self, task: str) -> float:
        """Get confidence in handling task"""
        return self.confidence_scores.get(task, 0.5)


class SpecialistPool:
    """Pool of specialist agents"""

    def __init__(self):
        """Initialize specialist pool"""
        self.specialists: Dict[str, SpecialistAgent] = {}
        self.task_routing: Dict[str, str] = {}

    def add_specialist(self, agent: SpecialistAgent) -> None:
        """Add specialist to pool"""
        self.specialists[agent.domain] = agent

    def route_to_specialist(self, task: str, domain: str) -> SpecialistAgent:
        """Route task to specialist"""
        if domain not in self.specialists:
            raise ValueError(f"No specialist in domain {domain}")

        self.task_routing[task] = domain
        return self.specialists[domain]

    def find_best_specialist(self, task: str) -> SpecialistAgent:
        """Find best specialist for task"""
        best_specialist = None
        best_confidence = -1

        for specialist in self.specialists.values():
            confidence = specialist.get_confidence(task)
            if confidence > best_confidence:
                best_confidence = confidence
                best_specialist = specialist

        return best_specialist

    async def handle_task(self, task: str, domain: str = None) -> str:
        """Handle task using specialist"""
        if domain:
            specialist = self.route_to_specialist(task, domain)
        else:
            specialist = self.find_best_specialist(task)

        if not specialist:
            raise ValueError("No suitable specialist found")

        return await specialist.act(task)

    def get_specialists(self) -> List[SpecialistProfile]:
        """Get all specialists"""
        return [s.get_profile() for s in self.specialists.values()]

    def get_routing_history(self) -> Dict[str, str]:
        """Get routing history"""
        return self.task_routing

    def list_domains(self) -> List[str]:
        """List available domains"""
        return list(self.specialists.keys())
