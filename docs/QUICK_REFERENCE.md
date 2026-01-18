# Agentic AI - Quick Reference

## One-Minute Patterns Overview

### ReAct - The Problem Solver
**Loop**: Think → Act → Observe → Repeat
**Best for**: Complex tasks with tools
```typescript
const agent = new ReActAgent(config);
agent.registerTools([tool1, tool2]);
await agent.act("complex task");
```

### Chain of Thought - The Reasoner
**Loop**: Step 1 → Step 2 → ... → Answer
**Best for**: Logical reasoning
```typescript
const agent = new ChainOfThoughtAgent(config);
await agent.act("explain why...");
```

### Tool Use - The Integrator
**Loop**: Parse → Execute → Return
**Best for**: API integration
```typescript
const agent = new ToolUseAgent(config);
agent.registerTools([apiTools]);
await agent.act("fetch and process");
```

### Planning - The Organizer
**Loop**: Plan → Execute Step 1 → ... → Step N
**Best for**: Large projects
```typescript
const agent = new PlanningAgent(config);
await agent.createPlan(goal);
await agent.executePlan();
```

### Hierarchical - The Delegator
**Pattern**: Master ↔ Sub-Agents
**Best for**: Specialized teams
```typescript
const master = new HierarchicalAgent(config);
master.registerSubAgent("name", agent);
await master.delegateTask(task, "name");
```

### Collaborative - The Consensus Builder
**Pattern**: Agent A ↔ Agent B ↔ Agent C
**Best for**: Multiple perspectives
```typescript
const system = new MultiAgentSystem("topic");
system.registerAgent(agent1);
await system.executeCollaboration(task);
```

### Memory-Augmented - The Learner
**Memory**: Short-term → Long-term + Episodic + Semantic
**Best for**: Long conversations
```typescript
const agent = new MemoryAugmentedAgent(config);
agent.rememberShortTerm(key, value);
agent.consolidateMemory();
```

### Specialized - The Expert
**Types**: Research, Validate, Synthesize, Critique, Execute
**Best for**: Expertise systems
```typescript
const researcher = new ResearchAgent(config);
await researcher.act(task);
```

### Reflection - The Improver
**Loop**: Execute → Measure → Reflect → Improve
**Best for**: Optimization
```typescript
const agent = new ReflectionAgent(config);
agent.recordPerformance(metrics);
await agent.reflect();
```

### Loop-based - The Iterators
**Types**: Plan-Act-Observe, Think-Check-Refine, Ask-Answer-Verify
**Best for**: Structured iteration
```typescript
const agent = new ThinkCheckRefineAgent(config);
await agent.act(input);
```

---

## Code Snippets

### Create & Configure Agent
```typescript
import { ReActAgent } from "./src/patterns/1_react";

const agent = new ReActAgent({
  name: "my-agent",
  model: "claude-3",
  llmConfig: {
    provider: "anthropic",
    model: "claude-3-sonnet",
    apiKey: process.env.ANTHROPIC_API_KEY
  }
});
```

### Register Tools
```typescript
import { calculatorTool, searchTool } from "./src/tools/standard_tools";

agent.registerTool(calculatorTool);
agent.registerTools([searchTool, fetchTool]);
```

### Create Custom Tool
```typescript
import { createCustomTool } from "./src/tools/standard_tools";

const dbTool = createCustomTool(
  "query_db",
  "Query database",
  { properties: { query: { type: "string" } } },
  async (input) => await database.query(input.query)
);

agent.registerTool(dbTool);
```

### Run Agent
```typescript
try {
  const result = await agent.act("Your task");
  console.log(result);
} catch (error) {
  console.error("Agent error:", error);
}
```

### Use Memory
```typescript
// Store
agent.remember("key", value);
agent.rememberShortTerm("recent", data);
agent.rememberLongTerm("pattern", data);

// Retrieve
const value = agent.recall("key");
const results = agent.search("query");

// Consolidate
agent.consolidateMemory();
```

### Get History
```typescript
const history = agent.getHistory();
const messages = agent.getMessages();
const state = agent.getState();
```

### Hierarchical Delegation
```typescript
const master = new HierarchicalAgent(config);
master.registerSubAgent("specialist", specialistAgent);

const result = await master.delegateTask("task", "specialist");
const history = master.getDelegationHistory();
```

### Multi-Agent Collaboration
```typescript
const system = new MultiAgentSystem("topic");
system.registerAgent(agent1);
system.registerAgent(agent2);
system.addSharedKnowledge("key", value);

const result = await system.executeCollaboration(task);
```

### Record Performance
```typescript
agent.recordPerformance({
  timestamp: Date.now(),
  taskName: "analysis",
  successRate: 0.95,
  executionTime: 1000,
  toolsUsed: ["search", "analyze"]
});

const summary = agent.getPerformanceSummary();
```

### Reflect & Improve
```typescript
const insights = await agent.reflect();
const improvements = await agent.applyInsights();
const reflections = agent.getInsights();
```

---

## Common Workflows

### Research → Validate → Synthesize
```typescript
const researcher = new ResearchAgent(config);
const validator = new ValidatorAgent(config);
const synthesizer = new SynthesizerAgent(config);

const research = await researcher.act(topic);
const validated = await validator.act(research);
const final = await synthesizer.act(validated);
```

### Plan → Execute → Monitor
```typescript
const agent = new PlanningAgent(config);
await agent.createPlan(goal);
const result = await agent.executePlan();
const progress = agent.getPlanProgress();
```

### Think → Check → Refine
```typescript
const agent = new ThinkCheckRefineAgent(config);
const refined = await agent.act(input);
```

### Multiple Perspectives
```typescript
const system = new MultiAgentSystem("analysis");
system.registerAgent(perspectiveA);
system.registerAgent(perspectiveB);
system.registerAgent(perspectiveC);

const consensus = await system.executeCollaboration(question);
```

### Long-Term Learning
```typescript
const agent = new MemoryAugmentedAgent(config);

for (const task of tasks) {
  const result = await agent.act(task);
  agent.rememberEpisode(task, result);
  
  if (taskCount % 10 === 0) {
    agent.consolidateMemory();
  }
}
```

---

## Tool Reference

### Available Tools
- `calculator` - Math: `{ expression: "2+2" }`
- `search` - Info: `{ query: "keyword" }`
- `fetch` - Web: `{ url: "https://..." }`
- `summarize` - Summary: `{ text, length: "short|medium|long" }`
- `analyze` - Analysis: `{ data: [], type: "statistical" }`
- `decide` - Decision: `{ options: [], criteria: [] }`
- `file_ops` - Files: `{ operation: "read|write", path, content }`
- `time` - Time: `{ action: "current|sleep", duration }`

### Tool Execution
```typescript
const result = await agent.executeTool("toolName", input);
```

---

## Configuration Templates

### Basic Config
```typescript
{
  name: "agent",
  model: "claude-3",
  llmConfig: { provider: "anthropic", model: "claude-3-sonnet" }
}
```

### Full Config
```typescript
{
  name: "advanced-agent",
  model: "claude-3",
  temperature: 0.7,
  maxTokens: 2000,
  systemPrompt: "You are...",
  llmConfig: {
    provider: "anthropic",
    model: "claude-3-sonnet",
    apiKey: process.env.API_KEY,
    temperature: 0.5,
    maxTokens: 1000
  }
}
```

### Memory Config
```typescript
{
  name: "learner",
  model: "claude-3",
  llmConfig: { provider: "anthropic", model: "claude-3-sonnet" },
  maxShortTermMemory: 20,
  maxLongTermMemory: 200
}
```

---

## Performance Tips

1. **Fast Response**: Use specific prompts → reduces reasoning
2. **Quality Output**: Increase `maxIterations` → allows more steps
3. **Memory**: `consolidateMemory()` regularly → better performance
4. **Tools**: Register only needed tools → faster decisions
5. **Caching**: Cache LLM responses → reduces API calls
6. **Parallel**: Use multiple agents → faster for independent tasks
7. **Timeout**: Set execution timeout → prevents hanging
8. **Monitor**: Track performance metrics → identify bottlenecks

---

## Debugging Checklist

- [ ] Tools registered? `agent.getAvailableTools()`
- [ ] Tool names correct? Check against `executeTool()` calls
- [ ] Error handling? Try-catch around `act()`
- [ ] Memory bloat? Call `consolidateMemory()`
- [ ] Iteration count? Check max iterations setting
- [ ] LLM responding? Test `llm.call()` directly
- [ ] Tool output? Log results before/after
- [ ] State consistency? Check `agent.getState()`
- [ ] Performance? Monitor execution time

---

## Pattern Selection Guide

| Problem | Pattern | Reason |
|---------|---------|--------|
| Q&A | CoT | Clear reasoning |
| Task + Tools | ReAct | Dynamic execution |
| APIs | Tool Use | Structured calling |
| Projects | Planning | Milestone tracking |
| Teams | Hierarchical | Clear delegation |
| Consensus | Collaborative | Multiple views |
| Learning | Memory-Aug | Retention |
| Expertise | Specialized | Domain knowledge |
| Optimization | Reflection | Self-improvement |
| Complex | Any combo | Multiple approaches |

---

## Environment Setup

```bash
# Install
npm install

# Build
npm run build

# Run examples
npm run example:customer-service
npm run example:research
npm run example:collaboration
npm run example:learning
npm run example:planning

# Develop
npm run dev

# Test
npm run test

# Lint
npm run lint
```

---

## Resources

- **Main Docs**: `docs/PATTERNS.md`
- **Getting Started**: `docs/GETTING_STARTED.md`
- **API Docs**: `docs/API_REFERENCE.md`
- **Examples**: `examples/` folder
- **Source**: `src/` folder

---

## Quick Links

- 📚 [Patterns Guide](./PATTERNS.md)
- 🚀 [Getting Started](./GETTING_STARTED.md)
- 🔧 [API Reference](./API_REFERENCE.md)
- 💡 [Examples](../examples/)
- 🎯 [Core Code](../src/core/)

---

**Need Help?** Check the docs, review examples, or examine the source code!
