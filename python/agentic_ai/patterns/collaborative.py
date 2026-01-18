"""Pattern 6: Multi-Agent Collaboration"""

from dataclasses import dataclass, field
from typing import Dict, List, Any
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class Message:
    """Inter-agent message"""
    frm: str
    to: str
    content: str
    timestamp: int
    msg_type: str = "response"  # query, response, feedback, broadcast


@dataclass
class CollaborationContext:
    """Context for agent collaboration"""
    topic: str
    agents: List[str] = field(default_factory=list)
    messages: List[Message] = field(default_factory=list)
    shared_knowledge: Dict[str, Any] = field(default_factory=dict)
    consensus: Dict[str, Any] = field(default_factory=dict)


class CollaborativeAgent(BaseAgent):
    """Collaborative Agent - Peer-to-peer coordination"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig, role: str):
        """Initialize Collaborative Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.role = role
        self.inbox: List[Message] = []
        self.outbox: List[Message] = []

    def receive_message(self, message: Message) -> None:
        """Receive a message from another agent"""
        self.inbox.append(message)

    def send_message(self, to: str, content: str, msg_type: str = "response") -> Message:
        """Send a message to another agent"""
        import time
        
        message = Message(
            frm=self.config.name,
            to=to,
            content=content,
            timestamp=int(time.time() * 1000),
            msg_type=msg_type
        )
        
        self.outbox.append(message)
        return message

    async def process_inbox(self) -> List[str]:
        """Process messages from inbox"""
        responses = []

        while self.inbox:
            message = self.inbox.pop(0)
            response = await self._respond(message)
            responses.append(response)

        return responses

    async def _respond(self, message: Message) -> str:
        """Respond to a message"""
        prompt = f"""You are a {self.role} agent in a collaboration.
Message from {message.frm}: {message.content}

Respond appropriately based on your role."""

        self.add_message("system", prompt)
        self.add_message("user", message.content)

        messages = [
            LLMMessage(m["role"], m["content"]) 
            for m in self.state.messages
        ]

        response = await self.llm.call(messages)
        
        self.add_message("assistant", response.content)
        self.send_message(message.frm, response.content, "response")

        return response.content

    async def think(self, input_text: str) -> str:
        """Generate thought"""
        role_context = f"You are a {self.role} agent. Your expertise is in this domain."
        self.add_message("system", role_context)
        self.add_message("user", input_text)

        messages = [
            LLMMessage(m["role"], m["content"]) 
            for m in self.state.messages
        ]

        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute collaborative agent"""
        thought = await self.think(input_text)
        self.add_message("assistant", thought)

        responses = await self.process_inbox()

        return thought

    async def observe(self, result: str) -> None:
        """Observe result"""
        self.add_message("system", f"Observation: {result}")

    def get_role(self) -> str:
        """Get agent role"""
        return self.role

    def get_inbox(self) -> List[Message]:
        """Get inbox"""
        return self.inbox

    def get_outbox(self) -> List[Message]:
        """Get outbox"""
        return self.outbox

    def get_all_messages(self) -> List[Message]:
        """Get all messages"""
        return self.inbox + self.outbox


class MultiAgentSystem:
    """Multi-Agent System Coordinator"""

    def __init__(self, topic: str):
        """Initialize multi-agent system"""
        self.agents: Dict[str, CollaborativeAgent] = {}
        self.context = CollaborationContext(topic=topic)

    def register_agent(self, agent: CollaborativeAgent) -> None:
        """Register an agent"""
        agent_name = agent.config.name
        self.agents[agent_name] = agent
        self.context.agents.append(agent_name)

    def route_message(self, message: Message) -> None:
        """Route message between agents"""
        if message.to == "*":
            # Broadcast to all agents
            for name, agent in self.agents.items():
                if agent.config.name != message.frm:
                    agent.receive_message(message)
        else:
            # Direct message
            if message.to in self.agents:
                self.agents[message.to].receive_message(message)

        self.context.messages.append(message)

    async def execute_collaboration(self, task: str) -> str:
        """Execute collaboration"""
        thoughts: Dict[str, str] = {}

        for name, agent in self.agents.items():
            thought = await agent.act(task)
            thoughts[name] = thought

        # Route messages
        for agent in self.agents.values():
            for message in agent.get_outbox():
                self.route_message(message)

        import json
        return json.dumps(thoughts, indent=2)

    def get_context(self) -> CollaborationContext:
        """Get collaboration context"""
        return self.context

    def add_shared_knowledge(self, key: str, value: Any) -> None:
        """Add shared knowledge"""
        self.context.shared_knowledge[key] = value

    def get_shared_knowledge(self, key: str) -> Any:
        """Get shared knowledge"""
        return self.context.shared_knowledge.get(key)
