"""Test package initialization"""

import pytest


class TestPackageImports:
    """Test package imports"""
    
    def test_import_core(self):
        from agentic_ai.core import BaseAgent, AgentConfig
        assert BaseAgent is not None
        assert AgentConfig is not None
    
    def test_import_patterns(self):
        from agentic_ai.patterns import (
            ReActAgent,
            ChainOfThoughtAgent,
            ToolUseAgent,
        )
        assert ReActAgent is not None
        assert ChainOfThoughtAgent is not None
        assert ToolUseAgent is not None
    
    def test_import_tools(self):
        from agentic_ai.tools import ToolSet, get_all_tools
        assert ToolSet is not None
        assert get_all_tools is not None
