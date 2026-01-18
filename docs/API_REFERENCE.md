# Agentic AI - API Reference

## Core Classes

### BaseAgent

Abstract base class for all agents.

#### Constructor

```typescript
constructor(config: AgentConfig)
```

**Parameters:**
- `config`: Agent configuration object

#### Methods

##### `registerTool(tool: ToolDefinition): void`

Register a single tool.

```typescript
agent.registerTool(calculatorTool);
```

##### `registerTools(tools: ToolDefinition[]): void`

Register multiple tools at once.

```typescript
agent.registerTools([calculatorTool, searchTool, fetchTool]);
```

##### `remember(key: string, value: any): void`

Store data in agent memory.

```typescript
agent.remember("user_preference", "verbose");
```

##### `recall(key: string): any`

Retrieve data from agent memory.

```typescript
const preference = agent.recall("user_preference");
```

##### `forget(key: string): void`

Remove data from agent memory.

```typescript
agent.forget("temporary_data");
```

##### `executeTool(toolName: string, input: any): Promise<any>`

Execute a registered tool.

```typescript
const result = await agent.executeTool("calculator", { expression: "10 + 5" });
```

##### `getAvailableTools(): string[]`

Get list of available tools.

```typescript
const tools = agent.getAvailableTools();
// ["calculator", "search", "fetch"]
```

##### `getState(): AgentState`

Get current agent state.

```typescript
const state = agent.getState();
```

##### `getHistory(): AgentStep[]`

Get execution history.

```typescript
const history = agent.getHistory();
```

##### `getMessages(): Array<{ role: string; content: string }>`

Get conversation history.

```typescript
const messages = agent.getMessages();
```

##### `reset(): void`

Clear agent state and start fresh.

```typescript
agent.reset();
```

#### Abstract Methods

##### `async think(input: string): Promise<string>`

Agent reasoning process. Must be implemented by subclasses.

##### `async act(input: string): Promise<string>`

Agent action process. Must be implemented by subclasses.

##### `async observe(result: string): Promise<void>`

Process observation. Must be implemented by subclasses.

---

### ReActAgent

Implements Reasoning + Acting pattern.

```typescript
import { ReActAgent } from "./src/patterns/1_react";

const agent = new ReActAgent(config);
```

**Key Methods**: Inherits from BaseAgent, implements think/act/observe loop.

---

### ChainOfThoughtAgent

Implements Chain of Thought pattern.

```typescript
import { ChainOfThoughtAgent } from "./src/patterns/2_chain_of_thought";

const agent = new ChainOfThoughtAgent({
  ...config,
  stepCount: 5
});
```

**Additional Methods:**

```typescript
extractSteps(response: string): string[]
extractFinalAnswer(response: string): string
```

---

### ToolUseAgent

Implements Tool Use / Function Calling pattern.

```typescript
import { ToolUseAgent } from "./src/patterns/3_tool_use";

const agent = new ToolUseAgent(config);
```

**Additional Methods:**

```typescript
getToolCalls(): ToolCall[]
```

---

### PlanningAgent

Implements Planning pattern with separate plan/execute phases.

```typescript
import { PlanningAgent } from "./src/patterns/4_planning";

const agent = new PlanningAgent(config);
```

**Additional Methods:**

```typescript
async createPlan(goal: string): Promise<Plan>
async executePlan(): Promise<string>
getPlan(): Plan | null
getPlanProgress(): { total: number; completed: number; percentage: number }
```

---

### HierarchicalAgent

Implements delegation to sub-agents.

```typescript
import { HierarchicalAgent } from "./src/patterns/5_hierarchical";

const agent = new HierarchicalAgent(config);
```

**Additional Methods:**

```typescript
registerSubAgent(name: string, agent: BaseAgent): void
getSubAgents(): string[]
async delegateTask(taskDescription: string, agentName: string): Promise<any>
getDelegationHistory(): DelegationTask[]
getDelegationStatus(taskId: string): DelegationTask | undefined
```

---

### CollaborativeAgent

Implements peer-to-peer collaboration.

```typescript
import { CollaborativeAgent } from "./src/patterns/6_collaborative";

const agent = new CollaborativeAgent({
  ...config,
  role: "researcher"
});
```

**Additional Methods:**

```typescript
receiveMessage(message: Message): void
sendMessage(to: string, content: string, type?: string): Message
async processInbox(): Promise<string[]>
getRole(): string
getInbox(): Message[]
getOutbox(): Message[]
getAllMessages(): Message[]
```

---

### MultiAgentSystem

Coordinates multiple collaborative agents.

```typescript
import { MultiAgentSystem } from "./src/patterns/6_collaborative";

const system = new MultiAgentSystem("topic");
system.registerAgent(agent1);
system.registerAgent(agent2);
```

**Methods:**

```typescript
registerAgent(agent: CollaborativeAgent): void
routeMessage(message: Message): void
async executeCollaboration(task: string): Promise<string>
getContext(): CollaborationContext
addSharedKnowledge(key: string, value: any): void
getSharedKnowledge(key: string): any
```

---

### MemoryAugmentedAgent

Implements multi-layer memory system.

```typescript
import { MemoryAugmentedAgent } from "./src/patterns/7_memory_augmented";

const agent = new MemoryAugmentedAgent({
  ...config,
  maxShortTermMemory: 20,
  maxLongTermMemory: 200
});
```

**Memory Methods:**

```typescript
rememberShortTerm(key: string, value: any): void
rememberLongTerm(key: string, value: any): void
rememberEpisode(description: string, context: any): void
rememberFact(fact: string, value: any): void

recallShortTerm(key: string): any
recallLongTerm(key: string): any
search(query: string): MemoryEntry[]

consolidateMemory(): void
getMemoryStats(): MemoryStats
exportMemory(): object
importMemory(data: any): void
```

---

### Specialized Agents

Domain-specific agents.

```typescript
import {
  ResearchAgent,
  ValidatorAgent,
  SynthesizerAgent,
  CriticAgent,
  ExecutorAgent
} from "./src/patterns/8_specialized_agents";
```

All inherit from BaseAgent with specialized thinking and acting.

---

### ReflectionAgent

Self-improving agent.

```typescript
import { ReflectionAgent } from "./src/patterns/9_reflection";

const agent = new ReflectionAgent(config);
```

**Methods:**

```typescript
recordPerformance(metric: PerformanceMetric): void
async reflect(): Promise<string>
async applyInsights(): Promise<string>
async evaluateImprovement(strategy: string, results: any): Promise<string>
getPerformanceSummary(): PerformanceStats
getInsights(): ReflectionInsight[]
```

---

### Loop Agents

Structured iteration patterns.

```typescript
import {
  PlanActObserveAgent,
  ThinkCheckRefineAgent,
  AskAnswerVerifyAgent
} from "./src/patterns/10_loops";
```

All implement specific loop patterns in their think/act/observe methods.

---

## Types and Interfaces

### AgentConfig

```typescript
interface AgentConfig {
  name: string;
  model: string;
  temperature?: number;
  maxTokens?: number;
  systemPrompt?: string;
}
```

### LLMConfig

```typescript
interface LLMConfig {
  provider: "openai" | "anthropic" | "local";
  model: string;
  apiKey?: string;
  baseUrl?: string;
  temperature?: number;
  maxTokens?: number;
}
```

### ToolDefinition

```typescript
interface ToolDefinition {
  name: string;
  description: string;
  parameters: Record<string, any>;
  execute: (input: any) => Promise<any>;
}
```

### AgentState

```typescript
interface AgentState {
  messages: Array<{ role: string; content: string }>;
  tools: ToolDefinition[];
  memory: Map<string, any>;
  steps: AgentStep[];
  isRunning: boolean;
}
```

### AgentStep

```typescript
interface AgentStep {
  action: string;
  input: any;
  timestamp: number;
  result?: any;
}
```

### Message

```typescript
interface Message {
  from: string;
  to: string;
  content: string;
  timestamp: number;
  type: "query" | "response" | "feedback" | "broadcast";
}
```

### Plan

```typescript
interface Plan {
  goal: string;
  steps: PlanStep[];
  createdAt: number;
}
```

### PlanStep

```typescript
interface PlanStep {
  id: number;
  description: string;
  tool?: string;
  expectedOutput?: string;
  completed: boolean;
  result?: any;
}
```

### MemoryEntry

```typescript
interface MemoryEntry {
  key: string;
  value: any;
  type: "short-term" | "long-term" | "episodic" | "semantic";
  timestamp: number;
  accessCount: number;
}
```

### PerformanceMetric

```typescript
interface PerformanceMetric {
  timestamp: number;
  taskName: string;
  successRate: number;
  executionTime: number;
  toolsUsed: string[];
  feedback?: string;
}
```

---

## Tool Functions

### Standard Tools

#### `calculatorTool`

Mathematical operations.

```typescript
const result = await agent.executeTool("calculator", {
  expression: "2 * 3 + 4"
});
// { result: 10, expression: "2 * 3 + 4" }
```

#### `searchTool`

Information retrieval.

```typescript
const result = await agent.executeTool("search", {
  query: "machine learning"
});
// { query, results: [...] }
```

#### `fetchTool`

Web content fetching.

```typescript
const result = await agent.executeTool("fetch", {
  url: "https://example.com"
});
// { url, content, status }
```

#### `summarizeTool`

Text summarization.

```typescript
const result = await agent.executeTool("summarize", {
  text: "long text here",
  length: "short"
});
// { summary, originalLength }
```

#### `analysisTool`

Data analysis.

```typescript
const result = await agent.executeTool("analyze", {
  data: [1, 2, 3, 4, 5],
  type: "statistical"
});
// { count, mean, analysis }
```

#### `decisionTool`

Decision support.

```typescript
const result = await agent.executeTool("decide", {
  options: ["A", "B", "C"],
  criteria: ["cost", "performance"]
});
// { options, recommendation, reasoning }
```

### Custom Tool Creation

```typescript
import { createCustomTool } from "./src/tools/standard_tools";

const myTool = createCustomTool(
  "tool_name",
  "Tool description",
  {
    type: "object",
    properties: {
      param1: { type: "string" },
      param2: { type: "number" }
    },
    required: ["param1"]
  },
  async (input) => {
    // Implementation
    return result;
  }
);

agent.registerTool(myTool);
```

---

## LLM Providers

### LLMFactory

```typescript
import { LLMFactory } from "./src/core/llm";

const llm = LLMFactory.create({
  provider: "anthropic",
  model: "claude-3-sonnet",
  apiKey: process.env.ANTHROPIC_API_KEY,
  temperature: 0.7
});
```

### Supported Providers

- `openai`: OpenAI models
- `anthropic`: Anthropic Claude models
- `local`: Local models

---

## Helper Functions

### getStandardTools()

```typescript
import { getStandardTools } from "./src/tools/standard_tools";

const allTools = getStandardTools();
agent.registerTools(allTools);
```

Returns array of all standard tools.

### createCustomTool()

```typescript
import { createCustomTool } from "./src/tools/standard_tools";

const tool = createCustomTool(name, description, parameters, execute);
```

---

## Error Handling

### Common Errors

```typescript
try {
  const result = await agent.act(input);
} catch (error) {
  if (error.message.includes("Tool not found")) {
    // Handle missing tool
  } else if (error.message.includes("Max iterations")) {
    // Handle infinite loop
  } else {
    // Handle other errors
  }
}
```

### Best Practices

1. Always wrap agent calls in try-catch
2. Set `maxIterations` to prevent loops
3. Validate tool inputs/outputs
4. Log errors for debugging
5. Implement timeouts
6. Handle resource limits

---

## Code Examples

### Example 1: Basic Agent

```typescript
import { ReActAgent } from "./src/patterns/1_react";
import { calculatorTool } from "./src/tools/standard_tools";

const agent = new ReActAgent({
  name: "calculator",
  model: "claude-3",
  llmConfig: { provider: "anthropic", model: "claude-3-sonnet" }
});

agent.registerTool(calculatorTool);
const result = await agent.act("What is 15 * 3?");
```

### Example 2: Multi-Tool Agent

```typescript
import { ReActAgent } from "./src/patterns/1_react";
import {
  calculatorTool,
  searchTool,
  summarizeTool
} from "./src/tools/standard_tools";

const agent = new ReActAgent(config);
agent.registerTools([calculatorTool, searchTool, summarizeTool]);

const result = await agent.act(
  "Find and summarize recent AI breakthroughs"
);
```

### Example 3: Hierarchical System

```typescript
import { HierarchicalAgent } from "./src/patterns/5_hierarchical";
import { ResearchAgent, ValidatorAgent } from "./src/patterns/8_specialized_agents";

const master = new HierarchicalAgent(config);
const researcher = new ResearchAgent(config);
const validator = new ValidatorAgent(config);

master.registerSubAgent("researcher", researcher);
master.registerSubAgent("validator", validator);

await master.delegateTask("Research AI trends", "researcher");
```

### Example 4: Multi-Agent Collaboration

```typescript
import { MultiAgentSystem, CollaborativeAgent } from "./src/patterns/6_collaborative";

const system = new MultiAgentSystem("analysis");

const analyst1 = new CollaborativeAgent({
  ...config,
  role: "financial analyst"
});
const analyst2 = new CollaborativeAgent({
  ...config,
  role: "technical analyst"
});

system.registerAgent(analyst1);
system.registerAgent(analyst2);

const result = await system.executeCollaboration("Analyze stock XYZ");
```

---

## Tips & Tricks

1. **Memory Conservation**: Regularly consolidate and clean memory
2. **Performance**: Use specific prompts to reduce reasoning time
3. **Quality**: Increase max iterations for complex problems
4. **Debugging**: Check agent history with `getHistory()`
5. **Monitoring**: Track tool usage and performance metrics
6. **Customization**: Extend BaseAgent for custom behaviors
7. **Testing**: Mock LLM responses for unit tests
8. **Deployment**: Store state for agent recovery

---

This API reference covers all major classes and functions. For detailed examples, see the Examples section in the main README.
