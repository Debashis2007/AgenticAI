"""Pattern 9: Reflection Agent"""

from dataclasses import dataclass, field
from typing import List, Dict, Any
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


@dataclass
class ReflectionEntry:
    """Single reflection entry"""
    action: str
    outcome: str
    reflection: str
    timestamp: int
    improvement_needed: bool = False
    suggested_fix: str = ""


@dataclass
class LearningRecord:
    """Learning from reflections"""
    pattern: str
    success_count: int = 0
    failure_count: int = 0
    last_updated: int = 0


class ReflectionAgent(BaseAgent):
    """Reflection Agent - Self-improvement through reflection"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Reflection Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.reflections: List[ReflectionEntry] = []
        self.learning_records: Dict[str, LearningRecord] = {}

    async def reflect(self, action: str, outcome: str) -> ReflectionEntry:
        """Reflect on action and outcome"""
        import time

        reflection_prompt = f"""Analyze this action and outcome:
Action: {action}
Outcome: {outcome}

Provide:
1. What went well?
2. What could be improved?
3. Specific suggestion for next time"""

        messages = [LLMMessage("user", reflection_prompt)]

        response = await self.llm.call(messages)

        improvement_needed = "could" in response.content.lower() or "improve" in response.content.lower()

        entry = ReflectionEntry(
            action=action,
            outcome=outcome,
            reflection=response.content,
            timestamp=int(time.time() * 1000),
            improvement_needed=improvement_needed,
            suggested_fix=response.content if improvement_needed else ""
        )

        self.reflections.append(entry)
        self.add_message("system", f"Reflection: {response.content}")

        return entry

    async def think(self, input_text: str) -> str:
        """Generate thought with learning context"""
        self.add_message("user", input_text)

        recent_reflections = self._get_recent_reflections(5)
        learning_summary = self._summarize_learning()

        system_prompt = f"""You are a reflective agent that learns from experience.

Recent reflections: {recent_reflections}
Learning summary: {learning_summary}

Current task: {input_text}"""

        messages = [
            LLMMessage("system", system_prompt),
            LLMMessage("user", input_text),
        ]

        response = await self.llm.call(messages)
        return response.content

    async def act(self, input_text: str) -> str:
        """Execute with reflection"""
        response = await self.think(input_text)
        self.add_message("assistant", response)
        return response

    async def observe(self, result: str) -> None:
        """Observe result and reflect"""
        self.add_message("system", result)
        
        # Automatically reflect on result
        await self.reflect(f"Generated response for input", result)

    def _get_recent_reflections(self, count: int) -> List[str]:
        """Get recent reflections"""
        return [r.reflection for r in self.reflections[-count:]]

    def _summarize_learning(self) -> str:
        """Summarize learning records"""
        if not self.learning_records:
            return "No learning records yet"

        summaries = []
        for pattern, record in self.learning_records.items():
            success_rate = (
                record.success_count / (record.success_count + record.failure_count)
                if (record.success_count + record.failure_count) > 0
                else 0
            )
            summaries.append(f"{pattern}: {success_rate*100:.0f}% success")

        return "; ".join(summaries)

    def record_success(self, pattern: str) -> None:
        """Record successful pattern"""
        import time
        
        if pattern not in self.learning_records:
            self.learning_records[pattern] = LearningRecord(pattern=pattern)

        record = self.learning_records[pattern]
        record.success_count += 1
        record.last_updated = int(time.time() * 1000)

    def record_failure(self, pattern: str) -> None:
        """Record failed pattern"""
        import time
        
        if pattern not in self.learning_records:
            self.learning_records[pattern] = LearningRecord(pattern=pattern)

        record = self.learning_records[pattern]
        record.failure_count += 1
        record.last_updated = int(time.time() * 1000)

    def get_reflections(self) -> List[ReflectionEntry]:
        """Get all reflections"""
        return self.reflections

    def get_learning_records(self) -> Dict[str, LearningRecord]:
        """Get learning records"""
        return self.learning_records

    def get_improvement_suggestions(self) -> List[str]:
        """Get improvement suggestions from reflections"""
        return [
            r.suggested_fix for r in self.reflections
            if r.improvement_needed and r.suggested_fix
        ]
