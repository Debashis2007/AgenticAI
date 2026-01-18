"""Tests for tools"""

import pytest
from agentic_ai.tools import (
    ToolSet,
    get_all_tools,
    create_math_tool,
    create_custom_tool,
)


class TestToolSet:
    """Test standard tools"""
    
    @pytest.mark.asyncio
    async def test_calculator(self):
        result = await ToolSet.calculator("add", 2, 3)
        assert result == 5
        
        result = await ToolSet.calculator("multiply", 3, 4)
        assert result == 12
    
    @pytest.mark.asyncio
    async def test_get_current_time(self):
        result = await ToolSet.get_current_time()
        assert isinstance(result, str)
        assert len(result) > 0
    
    @pytest.mark.asyncio
    async def test_parse_json(self):
        result = await ToolSet.parse_json('{"key": "value"}')
        assert result["key"] == "value"
    
    @pytest.mark.asyncio
    async def test_generate_summary(self):
        text = "This is a long text " * 10
        result = await ToolSet.generate_summary(text, max_words=5)
        assert "..." in result
    
    @pytest.mark.asyncio
    async def test_store_and_retrieve_data(self):
        storage = {}
        
        result = await ToolSet.store_data("key1", "value1", storage)
        assert result is True
        
        retrieved = await ToolSet.retrieve_data("key1", storage)
        assert retrieved == "value1"


class TestToolFactory:
    """Test tool factory functions"""
    
    def test_create_math_tool(self):
        tool = create_math_tool()
        assert tool["name"] == "calculator"
        assert "function" in tool
    
    def test_get_all_tools(self):
        tools = get_all_tools()
        assert len(tools) == 8
        assert all("name" in tool for tool in tools)
        assert all("function" in tool for tool in tools)
    
    def test_create_custom_tool(self):
        async def dummy_func(x):
            return x * 2
        
        tool = create_custom_tool(
            name="doubler",
            description="Doubles a number",
            func=dummy_func
        )
        
        assert tool["name"] == "doubler"
        assert tool["description"] == "Doubles a number"
        assert tool["function"] == dummy_func
