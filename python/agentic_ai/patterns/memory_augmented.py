"""Pattern 7: Memory-Augmented Agent"""

from dataclasses import dataclass, field
from typing import Dict, List, Any
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class Memory:
    """Memory storage"""
    short_term: List[str] = field(default_factory=list)  # Recent interactions
    long_term: Dict[str, Any] = field(default_factory=dict)  # Facts and patterns
    episodic: List[Dict[str, Any]] = field(default_factory=list)  # Past episodes
    semantic: Dict[str, str] = field(default_factory=dict)  # Knowledge base


class MemoryAugmentedAgent(BaseAgent):
    """Memory-Augmented Agent - 4-layer memory system"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Memory-Augmented Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.memory = Memory()
        self.max_short_term = 10

    def _update_short_term_memory(self, item: str) -> None:
        """Update short-term memory with sliding window"""
        self.memory.short_term.append(item)
        if len(self.memory.short_term) > self.max_short_term:
            self.memory.short_term.pop(0)

    def _consolidate_to_long_term(self, key: str, value: Any) -> None:
        """Consolidate short-term to long-term memory"""
        self.memory.long_term[key] = value

    def _store_episode(self, episode: Dict[str, Any]) -> None:
        """Store an episode in episodic memory"""
        import time
        episode["timestamp"] = int(time.time() * 1000)
        self.memory.episodic.append(episode)

    def _add_to_knowledge_base(self, topic: str, fact: str) -> None:
        """Add to semantic knowledge base"""
        self.memory.semantic[topic] = fact

    async def think(self, input_text: str) -> str:
        """Generate thought with memory context"""
        self.add_message("user", input_text)
        self._update_short_term_memory(input_text)

        # Build context from memories
        context = self._build_memory_context()

        system_prompt = f"""You are a memory-augmented agent.
Use your memory to inform decisions.

Recent interactions: {', '.join(self.memory.short_term[-3:])}

Key facts: {self.memory.long_term}

Knowledge: {self.memory.semantic}"""

        messages = [
            LLMMessage("system", system_prompt),
            LLMMessage("user", input_text),
        ]

        response = await self.llm.call(messages)
        return response.content

    def _build_memory_context(self) -> str:
        """Build context from all memory layers"""
        context_parts = []

        if self.memory.short_term:
            context_parts.append(f"Recent: {self.memory.short_term[-2:]}")

        if self.memory.long_term:
            context_parts.append(f"Facts: {self.memory.long_term}")

        if self.memory.semantic:
            context_parts.append(f"Knowledge: {list(self.memory.semantic.keys())}")

        return "\n".join(context_parts)

    async def act(self, input_text: str) -> str:
        """Execute memory-augmented loop"""
        response = await self.think(input_text)
        self.add_message("assistant", response)

        # Store episode
        self._store_episode({
            "input": input_text,
            "response": response,
            "memory_used": len(self.memory.short_term) > 0
        })

        return response

    async def observe(self, result: str) -> None:
        """Observe and remember result"""
        self.add_message("system", f"Result: {result}")
        self._update_short_term_memory(result)

    def remember(self, key: str, value: Any) -> None:
        """Explicitly remember something"""
        self._consolidate_to_long_term(key, value)

    def recall(self, key: str) -> Any:
        """Recall memory"""
        return self.memory.long_term.get(key)

    def learn(self, topic: str, fact: str) -> None:
        """Learn new fact"""
        self._add_to_knowledge_base(topic, fact)

    def forget(self, key: str) -> None:
        """Forget specific memory"""
        if key in self.memory.long_term:
            del self.memory.long_term[key]

    def get_memory_state(self) -> Memory:
        """Get current memory state"""
        return self.memory

    def get_memory_stats(self) -> dict:
        """Get memory statistics"""
        return {
            "short_term_items": len(self.memory.short_term),
            "long_term_facts": len(self.memory.long_term),
            "episodes": len(self.memory.episodic),
            "knowledge_topics": len(self.memory.semantic)
        }
