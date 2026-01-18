"""Core Agent Base Class"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Map, Optional
from datetime import datetime
import json


@dataclass
class AgentConfig:
    """Agent configuration"""
    name: str
    model: str
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None
    system_prompt: Optional[str] = None


@dataclass
class ToolDefinition:
    """Tool definition for agent use"""
    name: str
    description: str
    parameters: Dict[str, Any]
    execute: Callable


@dataclass
class AgentStep:
    """Single step in agent execution"""
    action: str
    input: Any
    timestamp: int
    result: Optional[Any] = None


@dataclass
class AgentState:
    """Complete agent state"""
    messages: List[Dict[str, str]] = field(default_factory=list)
    tools: List[ToolDefinition] = field(default_factory=list)
    memory: Dict[str, Any] = field(default_factory=dict)
    steps: List[AgentStep] = field(default_factory=list)
    is_running: bool = False


class BaseAgent(ABC):
    """Base Agent class providing core functionality"""

    def __init__(self, config: AgentConfig):
        """Initialize agent with configuration"""
        self.config = config
        self.state = AgentState()
        self.max_iterations = 10
        self.iteration_count = 0

    def register_tool(self, tool: ToolDefinition) -> None:
        """Register a single tool"""
        self.state.tools.append(tool)

    def register_tools(self, tools: List[ToolDefinition]) -> None:
        """Register multiple tools"""
        self.state.tools.extend(tools)

    def get_state(self) -> AgentState:
        """Get current agent state"""
        return self.state

    def add_message(self, role: str, content: str) -> None:
        """Add a message to conversation"""
        self.state.messages.append({"role": role, "content": content})

    def remember(self, key: str, value: Any) -> None:
        """Store information in agent memory"""
        self.state.memory[key] = value

    def recall(self, key: str) -> Any:
        """Retrieve information from agent memory"""
        return self.state.memory.get(key)

    def forget(self, key: str) -> None:
        """Remove information from agent memory"""
        if key in self.state.memory:
            del self.state.memory[key]

    async def execute_tool(self, tool_name: str, input_data: Any) -> Any:
        """Execute a tool by name"""
        tool = next((t for t in self.state.tools if t.name == tool_name), None)
        if not tool:
            raise ValueError(f"Tool {tool_name} not found")

        step = AgentStep(
            action=tool_name,
            input=input_data,
            timestamp=int(datetime.now().timestamp() * 1000)
        )

        try:
            if callable(tool.execute):
                step.result = await tool.execute(input_data) if hasattr(tool.execute, '__await__') else tool.execute(input_data)
            else:
                step.result = tool.execute(input_data)
            self.state.steps.append(step)
            return step.result
        except Exception as e:
            raise Exception(f"Tool execution failed: {str(e)}")

    def get_available_tools(self) -> List[str]:
        """Get list of available tools"""
        return [tool.name for tool in self.state.tools]

    def reset(self) -> None:
        """Reset agent state"""
        self.state.messages = []
        self.state.steps = []
        self.iteration_count = 0
        self.state.is_running = False

    def get_history(self) -> List[AgentStep]:
        """Get execution history"""
        return self.state.steps

    def get_messages(self) -> List[Dict[str, str]]:
        """Get conversation messages"""
        return self.state.messages

    @abstractmethod
    async def think(self, input_text: str) -> str:
        """Agent reasoning process"""
        pass

    @abstractmethod
    async def act(self, input_text: str) -> str:
        """Agent action process"""
        pass

    @abstractmethod
    async def observe(self, result: str) -> None:
        """Process observation"""
        pass
