/**
 * Core Agent Base Class
 * Defines the fundamental structure for all agent types
 */

export interface AgentConfig {
  name: string;
  model: string;
  temperature?: number;
  maxTokens?: number;
  systemPrompt?: string;
}

export interface ToolDefinition {
  name: string;
  description: string;
  parameters: Record<string, any>;
  execute: (input: any) => Promise<any>;
}

export interface AgentStep {
  action: string;
  input: any;
  timestamp: number;
  result?: any;
}

export interface AgentState {
  messages: Array<{ role: string; content: string }>;
  tools: ToolDefinition[];
  memory: Map<string, any>;
  steps: AgentStep[];
  isRunning: boolean;
}

/**
 * Base Agent class providing core functionality
 */
export abstract class BaseAgent {
  protected config: AgentConfig;
  protected state: AgentState;
  protected maxIterations: number = 10;
  protected iterationCount: number = 0;

  constructor(config: AgentConfig) {
    this.config = config;
    this.state = {
      messages: [],
      tools: [],
      memory: new Map(),
      steps: [],
      isRunning: false,
    };
  }

  /**
   * Register a tool with the agent
   */
  public registerTool(tool: ToolDefinition): void {
    this.state.tools.push(tool);
  }

  /**
   * Register multiple tools
   */
  public registerTools(tools: ToolDefinition[]): void {
    this.state.tools.push(...tools);
  }

  /**
   * Get the current agent state
   */
  public getState(): AgentState {
    return this.state;
  }

  /**
   * Add a message to the conversation
   */
  public addMessage(role: string, content: string): void {
    this.state.messages.push({ role, content });
  }

  /**
   * Store information in agent memory
   */
  public remember(key: string, value: any): void {
    this.state.memory.set(key, value);
  }

  /**
   * Retrieve information from agent memory
   */
  public recall(key: string): any {
    return this.state.memory.get(key);
  }

  /**
   * Clear a specific memory entry
   */
  public forget(key: string): void {
    this.state.memory.delete(key);
  }

  /**
   * Execute a tool by name
   */
  public async executeTool(toolName: string, input: any): Promise<any> {
    const tool = this.state.tools.find((t) => t.name === toolName);
    if (!tool) {
      throw new Error(`Tool ${toolName} not found`);
    }

    const step: AgentStep = {
      action: toolName,
      input,
      timestamp: Date.now(),
    };

    try {
      step.result = await tool.execute(input);
      this.state.steps.push(step);
      return step.result;
    } catch (error) {
      throw new Error(`Tool execution failed: ${error}`);
    }
  }

  /**
   * Get available tools
   */
  public getAvailableTools(): string[] {
    return this.state.tools.map((t) => t.name);
  }

  /**
   * Reset agent state
   */
  public reset(): void {
    this.state.messages = [];
    this.state.steps = [];
    this.iterationCount = 0;
    this.state.isRunning = false;
  }

  /**
   * Abstract method for agent reasoning
   */
  abstract think(input: string): Promise<string>;

  /**
   * Abstract method for agent action
   */
  abstract act(input: string): Promise<string>;

  /**
   * Abstract method for agent observation
   */
  abstract observe(result: string): Promise<void>;

  /**
   * Get execution history
   */
  public getHistory(): AgentStep[] {
    return this.state.steps;
  }

  /**
   * Get conversation messages
   */
  public getMessages(): Array<{ role: string; content: string }> {
    return this.state.messages;
  }
}
