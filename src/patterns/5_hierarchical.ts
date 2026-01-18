/**
 * PATTERN 5: Hierarchical Agent
 * Agent delegates tasks to sub-agents in a tree structure
 * Enables divide-and-conquer approach for complex problems
 */

import { BaseAgent, AgentConfig, ToolDefinition } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface HierarchicalAgentConfig extends AgentConfig {
  llmConfig: LLMConfig;
  subAgents?: BaseAgent[];
}

export interface DelegationTask {
  id: string;
  description: string;
  assignedAgent: string;
  status: "pending" | "running" | "completed" | "failed";
  result?: any;
}

export class HierarchicalAgent extends BaseAgent {
  private llm: LLMProvider;
  private subAgents: Map<string, BaseAgent> = new Map();
  private delegatedTasks: Map<string, DelegationTask> = new Map();

  constructor(config: HierarchicalAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);

    if (config.subAgents) {
      config.subAgents.forEach((agent, index) => {
        // Assuming agents have a config.name
        const agentName = (agent as any).config?.name || `SubAgent_${index}`;
        this.subAgents.set(agentName, agent);
      });
    }
  }

  /**
   * Register a sub-agent
   */
  public registerSubAgent(name: string, agent: BaseAgent): void {
    this.subAgents.set(name, agent);
  }

  /**
   * Get registered sub-agents
   */
  public getSubAgents(): string[] {
    return Array.from(this.subAgents.keys());
  }

  /**
   * Delegate task to a sub-agent
   */
  public async delegateTask(
    taskDescription: string,
    agentName: string
  ): Promise<any> {
    const agent = this.subAgents.get(agentName);
    if (!agent) {
      throw new Error(`Sub-agent ${agentName} not found`);
    }

    const taskId = `task_${Date.now()}_${Math.random()}`;
    const task: DelegationTask = {
      id: taskId,
      description: taskDescription,
      assignedAgent: agentName,
      status: "running",
    };

    this.delegatedTasks.set(taskId, task);

    try {
      const result = await agent.act(taskDescription);
      task.status = "completed";
      task.result = result;
      return result;
    } catch (error) {
      task.status = "failed";
      task.result = error;
      throw error;
    }
  }

  async think(input: string): Promise<string> {
    this.addMessage("user", input);

    const subAgentList = this.getSubAgents().join(", ");
    const thinkPrompt = `You are a hierarchical coordinator agent.
Available sub-agents: ${subAgentList}

Analyze the task and decide which sub-agents to involve and how to coordinate them.

Task: ${input}`;

    this.addMessage("system", thinkPrompt);
    return thinkPrompt;
  }

  async act(input: string): Promise<string> {
    await this.think(input);

    const subAgentList = this.getSubAgents();
    if (subAgentList.length === 0) {
      return "No sub-agents available for delegation";
    }

    // Simple strategy: delegate to each available sub-agent
    const results: Record<string, any> = {};

    for (const agentName of subAgentList) {
      try {
        results[agentName] = await this.delegateTask(input, agentName);
      } catch (error) {
        results[agentName] = `Error: ${error}`;
      }
    }

    await this.observe(JSON.stringify(results));
    return JSON.stringify(results, null, 2);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Delegation Results: ${result}`);
  }

  /**
   * Get delegation history
   */
  public getDelegationHistory(): DelegationTask[] {
    return Array.from(this.delegatedTasks.values());
  }

  /**
   * Get delegation status
   */
  public getDelegationStatus(taskId: string): DelegationTask | undefined {
    return this.delegatedTasks.get(taskId);
  }
}
