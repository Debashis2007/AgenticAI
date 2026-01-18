"""Language Model Interface"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, AsyncGenerator
from enum import Enum


class LLMProvider(str, Enum):
    """Supported LLM providers"""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    LOCAL = "local"


@dataclass
class LLMConfig:
    """LLM configuration"""
    provider: str  # "openai" | "anthropic" | "local"
    model: str
    api_key: Optional[str] = None
    base_url: Optional[str] = None
    temperature: Optional[float] = None
    max_tokens: Optional[int] = None


@dataclass
class LLMResponse:
    """LLM response"""
    content: str
    stop_reason: str
    usage: Optional[Dict[str, int]] = None


@dataclass
class LLMMessage:
    """Message for LLM"""
    role: str  # "system" | "user" | "assistant"
    content: str


class BaseLLMProvider(ABC):
    """Abstract LLM provider"""

    def __init__(self, config: LLMConfig):
        """Initialize LLM provider"""
        self.config = config

    @abstractmethod
    async def call(self, messages: List[LLMMessage]) -> LLMResponse:
        """Call LLM with messages"""
        pass

    @abstractmethod
    async def call_with_tools(self, messages: List[LLMMessage], tools: List[Any]) -> LLMResponse:
        """Call LLM with tool definitions"""
        pass

    @abstractmethod
    async def stream(self, messages: List[LLMMessage]) -> AsyncGenerator[str, None]:
        """Stream LLM response"""
        pass


class MockLLM(BaseLLMProvider):
    """Mock LLM for development and testing"""

    async def call(self, messages: List[LLMMessage]) -> LLMResponse:
        """Return mock response"""
        last_message = messages[-1] if messages else LLMMessage("user", "")
        return LLMResponse(
            content=f"Mock response to: {last_message.content}",
            stop_reason="end_turn",
            usage={"input_tokens": 100, "output_tokens": 50}
        )

    async def call_with_tools(self, messages: List[LLMMessage], tools: List[Any]) -> LLMResponse:
        """Return mock response with tools"""
        return await self.call(messages)

    async def stream(self, messages: List[LLMMessage]) -> AsyncGenerator[str, None]:
        """Stream mock response"""
        response = await self.call(messages)
        for char in response.content:
            yield char


class LLMFactory:
    """Factory for creating LLM instances"""

    @staticmethod
    def create(config: LLMConfig) -> BaseLLMProvider:
        """Create LLM provider instance"""
        if config.provider == "openai":
            return MockLLM(config)
        elif config.provider == "anthropic":
            return MockLLM(config)
        elif config.provider == "local":
            return MockLLM(config)
        else:
            return MockLLM(config)
