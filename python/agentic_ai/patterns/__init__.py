"""Package initialization for patterns module"""

from .react import ReActAgent
from .chain_of_thought import ChainOfThoughtAgent
from .tool_use import ToolUseAgent
from .planning import PlanningAgent, Plan, PlanStep
from .hierarchical import HierarchicalAgent, DelegationTask
from .collaborative import (
    CollaborativeAgent,
    MultiAgentSystem,
    Message,
    CollaborationContext,
)
from .memory_augmented import MemoryAugmentedAgent, Memory
from .specialized_agents import SpecialistAgent, SpecialistPool, SpecialistProfile
from .reflection import ReflectionAgent, ReflectionEntry, LearningRecord
from .loops import (
    LoopBasedAgent,
    DataStreamProcessor,
    ConditionalLoopAgent,
    LoopIteration,
    LoopState,
)

__all__ = [
    # Pattern agents
    "ReActAgent",
    "ChainOfThoughtAgent",
    "ToolUseAgent",
    "PlanningAgent",
    "HierarchicalAgent",
    "CollaborativeAgent",
    "MemoryAugmentedAgent",
    "SpecialistAgent",
    "ReflectionAgent",
    "LoopBasedAgent",
    # Supporting classes
    "Plan",
    "PlanStep",
    "DelegationTask",
    "Message",
    "CollaborationContext",
    "Memory",
    "SpecialistPool",
    "SpecialistProfile",
    "ReflectionEntry",
    "LearningRecord",
    "DataStreamProcessor",
    "ConditionalLoopAgent",
    "LoopIteration",
    "LoopState",
    "MultiAgentSystem",
]
