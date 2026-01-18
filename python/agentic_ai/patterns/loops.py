"""Pattern 10: Loop-Based Agent"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
from enum import Enum
from ..core.agent import BaseAgent, AgentConfig
from ..core.llm import LLMFactory, LLMConfig, LLMMessage


class LoopState(Enum):
    """Loop execution state"""
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class LoopIteration:
    """Single loop iteration"""
    iteration_num: int
    input_data: Any
    output_data: Any = None
    state: LoopState = LoopState.IDLE
    error: str = None


class LoopBasedAgent(BaseAgent):
    """Loop-Based Agent - Structured iteration"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig, max_iterations: int = 10):
        """Initialize Loop-Based Agent"""
        super().__init__(config)
        self.llm = LLMFactory.create(llm_config)
        self.max_iterations = max_iterations
        self.current_iteration = 0
        self.iterations: List[LoopIteration] = []
        self.loop_state = LoopState.IDLE
        self.loop_condition: Callable[[int, Any], bool] = lambda i, d: i < max_iterations
        self.termination_condition: Callable[[Any], bool] = lambda d: False

    def set_loop_condition(self, condition: Callable[[int, Any], bool]) -> None:
        """Set condition for continuing loop"""
        self.loop_condition = condition

    def set_termination_condition(self, condition: Callable[[Any], bool]) -> None:
        """Set condition for early termination"""
        self.termination_condition = condition

    async def _loop_body(self, data: Any) -> Any:
        """Execute single loop iteration"""
        self.add_message("user", f"Iteration {self.current_iteration}: {str(data)[:100]}")

        messages = [LLMMessage("user", f"Process data: {str(data)}")]

        response = await self.llm.call(messages)
        return response.content

    async def think(self, input_text: str) -> str:
        """Generate loop setup thinking"""
        return input_text

    async def act(self, input_text: str) -> str:
        """Execute loop-based processing"""
        import time
        
        self.loop_state = LoopState.RUNNING
        self.current_iteration = 0
        loop_result = input_text

        try:
            while self.loop_condition(self.current_iteration, loop_result):
                self.current_iteration += 1

                iteration = LoopIteration(
                    iteration_num=self.current_iteration,
                    input_data=loop_result,
                    state=LoopState.RUNNING
                )

                try:
                    loop_result = await self._loop_body(loop_result)

                    iteration.output_data = loop_result
                    iteration.state = LoopState.COMPLETED

                except Exception as e:
                    iteration.state = LoopState.FAILED
                    iteration.error = str(e)
                    await self.observe(f"Error in iteration {self.current_iteration}: {str(e)}")
                    loop_result = None

                self.iterations.append(iteration)

                # Check termination condition
                if self.termination_condition(loop_result):
                    break

            self.loop_state = LoopState.COMPLETED
            return loop_result

        except Exception as e:
            self.loop_state = LoopState.FAILED
            raise

    async def observe(self, result: str) -> None:
        """Observe iteration result"""
        self.add_message("system", f"Iteration result: {result}")

    def get_iterations(self) -> List[LoopIteration]:
        """Get all iterations"""
        return self.iterations

    def get_current_iteration(self) -> int:
        """Get current iteration number"""
        return self.current_iteration

    def get_loop_state(self) -> LoopState:
        """Get loop state"""
        return self.loop_state

    def get_iteration(self, num: int) -> LoopIteration:
        """Get specific iteration"""
        if 0 <= num < len(self.iterations):
            return self.iterations[num]
        return None

    def reset_loop(self) -> None:
        """Reset loop state"""
        self.current_iteration = 0
        self.iterations = []
        self.loop_state = LoopState.IDLE


class DataStreamProcessor(LoopBasedAgent):
    """Data Stream Processor - Process streams of data"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Data Stream Processor"""
        super().__init__(config, llm_config)
        self.data_stream: List[Any] = []
        self.processed_items: List[Any] = []

    def add_to_stream(self, item: Any) -> None:
        """Add item to data stream"""
        self.data_stream.append(item)

    async def process_stream(self) -> List[Any]:
        """Process entire data stream"""
        results = []

        for item in self.data_stream:
            result = await self.act(str(item))
            self.processed_items.append(result)
            results.append(result)

        return results

    def get_stream(self) -> List[Any]:
        """Get data stream"""
        return self.data_stream

    def get_processed_items(self) -> List[Any]:
        """Get processed items"""
        return self.processed_items


class ConditionalLoopAgent(LoopBasedAgent):
    """Conditional Loop Agent - Loops with complex conditions"""

    def __init__(self, config: AgentConfig, llm_config: LLMConfig):
        """Initialize Conditional Loop Agent"""
        super().__init__(config, llm_config)
        self.break_on_pattern = None
        self.continue_on_pattern = None

    def set_break_on_pattern(self, pattern: str) -> None:
        """Set pattern to break loop"""
        self.break_on_pattern = pattern

    def set_continue_on_pattern(self, pattern: str) -> None:
        """Set pattern to continue loop"""
        self.continue_on_pattern = pattern

    async def act(self, input_text: str) -> str:
        """Execute conditional loop"""
        import time
        
        self.loop_state = LoopState.RUNNING
        self.current_iteration = 0
        loop_result = input_text

        try:
            while self.current_iteration < self.max_iterations:
                self.current_iteration += 1

                iteration = LoopIteration(
                    iteration_num=self.current_iteration,
                    input_data=loop_result,
                    state=LoopState.RUNNING
                )

                try:
                    loop_result = await self._loop_body(loop_result)

                    # Check break pattern
                    if self.break_on_pattern and self.break_on_pattern in loop_result:
                        break

                    iteration.output_data = loop_result
                    iteration.state = LoopState.COMPLETED

                except Exception as e:
                    iteration.state = LoopState.FAILED
                    iteration.error = str(e)

                self.iterations.append(iteration)

            self.loop_state = LoopState.COMPLETED
            return loop_result

        except Exception as e:
            self.loop_state = LoopState.FAILED
            raise
