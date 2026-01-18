"""Tests for core framework"""

import pytest
import asyncio
from agentic_ai.core.agent import BaseAgent, AgentConfig, ToolDefinition, AgentState
from agentic_ai.core.llm import LLMConfig, LLMFactory


class SimpleTestAgent(BaseAgent):
    """Simple test agent"""
    
    async def think(self, input_text: str) -> str:
        return f"Thinking about: {input_text}"
    
    async def act(self, input_text: str) -> str:
        return f"Acting on: {input_text}"
    
    async def observe(self, result: str) -> None:
        self.add_message("system", f"Observed: {result}")


class TestAgentConfig:
    """Test AgentConfig"""
    
    def test_create_config(self):
        config = AgentConfig(
            name="Test Agent",
            system_prompt="You are helpful"
        )
        assert config.name == "Test Agent"
        assert config.system_prompt == "You are helpful"


class TestBaseAgent:
    """Test BaseAgent"""
    
    @pytest.mark.asyncio
    async def test_agent_creation(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        assert agent.config.name == "Test"
        assert agent.state is not None
    
    @pytest.mark.asyncio
    async def test_agent_think(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        result = await agent.think("Hello")
        assert "Hello" in result
    
    @pytest.mark.asyncio
    async def test_agent_act(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        result = await agent.act("Hello")
        assert "Hello" in result
    
    @pytest.mark.asyncio
    async def test_add_message(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        agent.add_message("user", "Hello")
        assert len(agent.state.messages) == 1
        assert agent.state.messages[0]["content"] == "Hello"
    
    @pytest.mark.asyncio
    async def test_memory_operations(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        
        agent.remember("key1", "value1")
        recalled = agent.recall("key1")
        assert recalled == "value1"
        
        agent.forget("key1")
        recalled = agent.recall("key1")
        assert recalled is None
    
    def test_register_tool(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        
        async def dummy_tool(x):
            return x * 2
        
        agent.register_tool("multiplier", dummy_tool)
        assert "multiplier" in agent.get_available_tools()
    
    @pytest.mark.asyncio
    async def test_execute_tool(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        
        async def add(a, b):
            return a + b
        
        agent.register_tool("add", add)
        result = await agent.execute_tool("add", {"a": 2, "b": 3})
        assert result == 5
    
    def test_get_state(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        state = agent.get_state()
        assert isinstance(state, AgentState)
    
    def test_reset_agent(self):
        config = AgentConfig(name="Test")
        agent = SimpleTestAgent(config)
        agent.add_message("user", "Hello")
        agent.remember("key", "value")
        
        agent.reset()
        
        assert len(agent.state.messages) == 0
        assert agent.recall("key") is None


class TestLLMFactory:
    """Test LLM Factory"""
    
    def test_create_mock_llm(self):
        config = LLMConfig(provider="mock", model="gpt-4")
        llm = LLMFactory.create(config)
        assert llm is not None
    
    @pytest.mark.asyncio
    async def test_mock_llm_call(self):
        from agentic_ai.core.llm import LLMMessage
        
        config = LLMConfig(provider="mock", model="gpt-4")
        llm = LLMFactory.create(config)
        
        messages = [
            LLMMessage("user", "Hello")
        ]
        
        response = await llm.call(messages)
        assert response is not None
        assert hasattr(response, 'content')
