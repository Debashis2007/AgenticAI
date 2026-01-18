"""Tests for pattern implementations"""

import pytest
from agentic_ai.core.agent import AgentConfig
from agentic_ai.core.llm import LLMConfig
from agentic_ai.patterns import (
    ReActAgent,
    ChainOfThoughtAgent,
    ToolUseAgent,
    PlanningAgent,
    HierarchicalAgent,
    CollaborativeAgent,
    MultiAgentSystem,
    MemoryAugmentedAgent,
    SpecialistAgent,
    ReflectionAgent,
    LoopBasedAgent,
)


class TestReActPattern:
    """Test ReAct pattern"""
    
    @pytest.mark.asyncio
    async def test_react_agent_creation(self):
        config = AgentConfig(name="ReAct")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ReActAgent(config, llm_config)
        assert agent is not None


class TestChainOfThoughtPattern:
    """Test Chain of Thought pattern"""
    
    @pytest.mark.asyncio
    async def test_cot_agent_creation(self):
        config = AgentConfig(name="CoT")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ChainOfThoughtAgent(config, llm_config)
        assert agent is not None
    
    @pytest.mark.asyncio
    async def test_extract_steps(self):
        config = AgentConfig(name="CoT")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ChainOfThoughtAgent(config, llm_config)
        
        response = "Step 1: First step\nStep 2: Second step\nStep 3: Third step"
        steps = agent.extract_steps(response)
        assert len(steps) == 3


class TestToolUsePattern:
    """Test Tool Use pattern"""
    
    @pytest.mark.asyncio
    async def test_tool_use_agent_creation(self):
        config = AgentConfig(name="ToolUse")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ToolUseAgent(config, llm_config)
        assert agent is not None


class TestPlanningPattern:
    """Test Planning pattern"""
    
    @pytest.mark.asyncio
    async def test_planning_agent_creation(self):
        config = AgentConfig(name="Planning")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = PlanningAgent(config, llm_config)
        assert agent is not None
    
    @pytest.mark.asyncio
    async def test_parse_plan_steps(self):
        config = AgentConfig(name="Planning")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = PlanningAgent(config, llm_config)
        
        plan_text = "Step 1: Do this\nStep 2: Do that\nStep 3: Finish"
        steps = agent._parse_plan_steps(plan_text)
        assert len(steps) == 3


class TestHierarchicalPattern:
    """Test Hierarchical pattern"""
    
    @pytest.mark.asyncio
    async def test_hierarchical_agent_creation(self):
        config = AgentConfig(name="Master")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = HierarchicalAgent(config, llm_config)
        assert agent is not None


class TestCollaborativePattern:
    """Test Collaborative pattern"""
    
    @pytest.mark.asyncio
    async def test_collaborative_agent_creation(self):
        config = AgentConfig(name="Analyst")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = CollaborativeAgent(config, llm_config, role="Analyst")
        assert agent is not None
    
    @pytest.mark.asyncio
    async def test_multi_agent_system(self):
        system = MultiAgentSystem("Test Project")
        assert system.context.topic == "Test Project"


class TestMemoryAugmentedPattern:
    """Test Memory-Augmented pattern"""
    
    @pytest.mark.asyncio
    async def test_memory_agent_creation(self):
        config = AgentConfig(name="Memory")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = MemoryAugmentedAgent(config, llm_config)
        assert agent is not None
    
    @pytest.mark.asyncio
    async def test_memory_operations(self):
        config = AgentConfig(name="Memory")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = MemoryAugmentedAgent(config, llm_config)
        
        agent.remember("fact1", "value1")
        recalled = agent.recall("fact1")
        assert recalled == "value1"


class TestSpecializedPattern:
    """Test Specialized Agents pattern"""
    
    @pytest.mark.asyncio
    async def test_specialist_agent_creation(self):
        config = AgentConfig(name="DataScientist")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = SpecialistAgent(config, llm_config, domain="Data Science")
        assert agent is not None
        assert agent.domain == "Data Science"


class TestReflectionPattern:
    """Test Reflection pattern"""
    
    @pytest.mark.asyncio
    async def test_reflection_agent_creation(self):
        config = AgentConfig(name="Reflective")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ReflectionAgent(config, llm_config)
        assert agent is not None
    
    @pytest.mark.asyncio
    async def test_record_success(self):
        config = AgentConfig(name="Reflective")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = ReflectionAgent(config, llm_config)
        
        agent.record_success("pattern1")
        records = agent.get_learning_records()
        assert "pattern1" in records
        assert records["pattern1"].success_count == 1


class TestLoopPattern:
    """Test Loop-Based pattern"""
    
    @pytest.mark.asyncio
    async def test_loop_agent_creation(self):
        config = AgentConfig(name="Loop")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = LoopBasedAgent(config, llm_config, max_iterations=5)
        assert agent is not None
    
    def test_get_loop_state(self):
        config = AgentConfig(name="Loop")
        llm_config = LLMConfig(provider="mock", model="gpt-4")
        agent = LoopBasedAgent(config, llm_config, max_iterations=5)
        
        from agentic_ai.patterns.loops import LoopState
        assert agent.get_loop_state() == LoopState.IDLE
