# Agentic AI - Python Implementation

Complete implementation of 10 agentic AI patterns in Python with async/await support.

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run an example
python -m examples.customer_service
```

## Project Structure

```
/python/
├── agentic_ai/
│   ├── core/
│   │   ├── agent.py          # BaseAgent abstract class
│   │   ├── llm.py            # LLM provider abstraction
│   │   └── __init__.py
│   ├── patterns/
│   │   ├── react.py          # 1. ReAct pattern
│   │   ├── chain_of_thought.py  # 2. Chain of Thought
│   │   ├── tool_use.py       # 3. Tool Use
│   │   ├── planning.py       # 4. Planning
│   │   ├── hierarchical.py   # 5. Hierarchical
│   │   ├── collaborative.py  # 6. Collaborative
│   │   ├── memory_augmented.py  # 7. Memory-Augmented
│   │   ├── specialized_agents.py # 8. Specialized
│   │   ├── reflection.py     # 9. Reflection
│   │   ├── loops.py          # 10. Loop-based
│   │   └── __init__.py
│   ├── tools/
│   │   ├── standard_tools.py # 8 standard tools
│   │   └── __init__.py
│   └── __init__.py
├── examples/
│   ├── customer_service.py   # Example 1
│   ├── research_analysis.py  # Example 2
│   ├── collaboration.py      # Example 3
│   ├── learning_agent.py     # Example 4
│   └── planning_agent.py     # Example 5
├── tests/
│   ├── test_core.py          # Core framework tests
│   ├── test_patterns.py      # Pattern tests
│   ├── test_tools.py         # Tool tests
│   └── __init__.py
├── setup.py                   # Package setup
├── requirements.txt           # Dependencies
└── pytest.ini                 # Pytest configuration
```

## 10 Agentic AI Patterns

### 1. **ReAct** (Reasoning + Acting)
- Alternates between thinking and acting
- Uses external tools to gather information
- Pattern: Thought → Action → Observation

### 2. **Chain of Thought**
- Step-by-step reasoning
- Breaks down complex problems
- Explicit intermediate steps

### 3. **Tool Use / Function Calling**
- Structured function calling
- Tool invocation with arguments
- Result observation

### 4. **Planning**
- Plan-then-execute approach
- Decomposes tasks into steps
- Tracks plan progress

### 5. **Hierarchical**
- Master-delegation architecture
- Coordinates sub-agents
- Hierarchical task decomposition

### 6. **Collaborative**
- Peer-to-peer agent coordination
- Inter-agent messaging
- Shared knowledge base

### 7. **Memory-Augmented**
- 4-layer memory system
- Short-term, long-term, episodic, semantic
- Memory consolidation

### 8. **Specialized Agents**
- Domain expertise
- Specialist pool routing
- Confidence scoring

### 9. **Reflection**
- Self-improvement through reflection
- Learning from experiences
- Pattern tracking

### 10. **Loop-Based**
- Structured iteration
- Conditional loops
- Data stream processing

## Standard Tools

1. **Calculator** - Math operations
2. **Memory Search** - Search stored memories
3. **Get Time** - Current timestamp
4. **Web Fetch** - Fetch URLs (simulated)
5. **JSON Parser** - Parse JSON data
6. **Summarizer** - Text summarization
7. **Storage** - Store data
8. **Retrieval** - Retrieve stored data

## Running Examples

```bash
# Customer Service Agent
python -m examples.customer_service

# Research Analysis Agent
python -m examples.research_analysis

# Multi-Agent Collaboration
python -m examples.collaboration

# Learning Agent with Reflection
python -m examples.learning_agent

# Planning Agent
python -m examples.planning_agent
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=agentic_ai

# Run specific test file
pytest tests/test_core.py

# Run specific test
pytest tests/test_core.py::test_agent_creation
```

## Configuration

### Environment Variables

Create a `.env` file:

```bash
# LLM Configuration
LLM_PROVIDER=mock  # or openai, anthropic
LLM_MODEL=gpt-4
LLM_TEMPERATURE=0.7
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
```

### Creating Custom Agents

```python
from agentic_ai.core.agent import BaseAgent, AgentConfig
from agentic_ai.core.llm import LLMFactory, LLMConfig

class CustomAgent(BaseAgent):
    async def think(self, input_text: str) -> str:
        # Your thinking logic
        pass
    
    async def act(self, input_text: str) -> str:
        # Your action logic
        pass
    
    async def observe(self, result: str) -> None:
        # Your observation logic
        pass

# Usage
config = AgentConfig(name="Custom")
llm_config = LLMConfig(provider="mock", model="gpt-4")
agent = CustomAgent(config, llm_config)
result = await agent.act("Your task here")
```

## API Reference

### BaseAgent

```python
class BaseAgent(ABC):
    # Core methods
    async def think(self, input_text: str) -> str
    async def act(self, input_text: str) -> str
    async def observe(self, result: str) -> None
    
    # Tool management
    def register_tool(self, name: str, func: Callable)
    async def execute_tool(self, tool_name: str, input_data: Any)
    
    # Memory operations
    def remember(self, key: str, value: Any)
    def recall(self, key: str) -> Any
    def forget(self, key: str)
    
    # State management
    def get_state(self) -> AgentState
    def reset(self)
    def add_message(self, role: str, content: str)
```

### LLMFactory

```python
# Create LLM provider
llm = LLMFactory.create(LLMConfig(
    provider="openai",  # or mock, anthropic
    model="gpt-4",
    temperature=0.7
))

# Call LLM
response = await llm.call([
    LLMMessage("system", "You are helpful"),
    LLMMessage("user", "Hello!")
])
```

## Installation & Setup

```bash
# Clone repository
git clone <repo-url>
cd python

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .

# Install development dependencies
pip install -e ".[dev]"

# For LLM provider support
pip install -e ".[llm]"
```

## Contributing

1. Create feature branch
2. Write tests
3. Follow code style (black, flake8)
4. Submit pull request

## License

MIT License - See LICENSE file for details
