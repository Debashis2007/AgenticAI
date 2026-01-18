/**
 * PATTERN 6: Multi-Agent Collaboration
 * Multiple agents work together, communicating and coordinating
 * Enables collective problem-solving
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface CollaborativeAgentConfig extends AgentConfig {
  llmConfig: LLMConfig;
  role: string; // specialized role like "researcher", "validator", "synthesizer"
}

export interface Message {
  from: string;
  to: string;
  content: string;
  timestamp: number;
  type: "query" | "response" | "feedback" | "broadcast";
}

export interface CollaborationContext {
  topic: string;
  agents: string[];
  messages: Message[];
  sharedKnowledge: Map<string, any>;
  consensus: Map<string, any>;
}

export class CollaborativeAgent extends BaseAgent {
  private llm: LLMProvider;
  private role: string;
  private inbox: Message[] = [];
  private outbox: Message[] = [];

  constructor(config: CollaborativeAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.role = config.role;
  }

  /**
   * Receive a message from another agent
   */
  public receiveMessage(message: Message): void {
    this.inbox.push(message);
  }

  /**
   * Send a message to another agent
   */
  public sendMessage(
    to: string,
    content: string,
    type: "query" | "response" | "feedback" | "broadcast" = "response"
  ): Message {
    const message: Message = {
      from: this.config.name,
      to,
      content,
      timestamp: Date.now(),
      type,
    };

    this.outbox.push(message);
    return message;
  }

  /**
   * Process messages from inbox
   */
  public async processInbox(): Promise<string[]> {
    const responses: string[] = [];

    while (this.inbox.length > 0) {
      const message = this.inbox.shift();
      if (!message) break;

      const response = await this.respond(message);
      responses.push(response);
    }

    return responses;
  }

  /**
   * Respond to a message based on agent role
   */
  private async respond(message: Message): Promise<string> {
    const prompt = `You are a ${this.role} agent in a collaboration.
Message from ${message.from}: ${message.content}

Respond appropriately based on your role.`;

    this.addMessage("system", prompt);
    this.addMessage("user", message.content);

    const llmResponse = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    const response = llmResponse.content;
    this.addMessage("assistant", response);

    // Send response back
    this.sendMessage(message.from, response, "response");

    return response;
  }

  /**
   * Propose an idea to all agents (broadcast)
   */
  public proposeIdea(idea: string): void {
    this.sendMessage("*", idea, "broadcast");
  }

  /**
   * Query another agent for expertise
   */
  public async queryAgent(agentName: string, question: string): Promise<void> {
    this.sendMessage(agentName, question, "query");
  }

  async think(input: string): Promise<string> {
    const roleContext = `You are a ${this.role} agent. Your expertise is in this domain.`;
    this.addMessage("system", roleContext);
    this.addMessage("user", input);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    // First think about the problem
    const thought = await this.think(input);
    this.addMessage("assistant", thought);

    // Process any messages in inbox
    const responses = await this.processInbox();

    return thought;
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }

  /**
   * Get agent role
   */
  public getRole(): string {
    return this.role;
  }

  /**
   * Get inbox
   */
  public getInbox(): Message[] {
    return this.inbox;
  }

  /**
   * Get outbox
   */
  public getOutbox(): Message[] {
    return this.outbox;
  }

  /**
   * Get all messages
   */
  public getAllMessages(): Message[] {
    return [...this.inbox, ...this.outbox];
  }
}

/**
 * Multi-Agent System Coordinator
 */
export class MultiAgentSystem {
  private agents: Map<string, CollaborativeAgent> = new Map();
  private collaborationContext: CollaborationContext;

  constructor(topic: string) {
    this.collaborationContext = {
      topic,
      agents: [],
      messages: [],
      sharedKnowledge: new Map(),
      consensus: new Map(),
    };
  }

  /**
   * Register an agent
   */
  public registerAgent(agent: CollaborativeAgent): void {
    const agentName = agent.config.name;
    this.agents.set(agentName, agent);
    this.collaborationContext.agents.push(agentName);
  }

  /**
   * Send message between agents
   */
  public routeMessage(message: Message): void {
    if (message.to === "*") {
      // Broadcast to all agents
      for (const [, agent] of this.agents) {
        if (agent.config.name !== message.from) {
          agent.receiveMessage(message);
        }
      }
    } else {
      // Direct message
      const recipient = this.agents.get(message.to);
      if (recipient) {
        recipient.receiveMessage(message);
      }
    }

    this.collaborationContext.messages.push(message);
  }

  /**
   * Execute collaboration
   */
  public async executeCollaboration(task: string): Promise<string> {
    // Each agent thinks about the task
    const thoughts: Record<string, string> = {};

    for (const [name, agent] of this.agents) {
      const thought = await agent.act(task);
      thoughts[name] = thought;
    }

    // Agents communicate
    for (const [, agent] of this.agents) {
      const outbox = agent.getOutbox();
      for (const message of outbox) {
        this.routeMessage(message);
      }
    }

    return JSON.stringify(thoughts, null, 2);
  }

  /**
   * Get collaboration context
   */
  public getContext(): CollaborationContext {
    return this.collaborationContext;
  }

  /**
   * Add shared knowledge
   */
  public addSharedKnowledge(key: string, value: any): void {
    this.collaborationContext.sharedKnowledge.set(key, value);
  }

  /**
   * Get shared knowledge
   */
  public getSharedKnowledge(key: string): any {
    return this.collaborationContext.sharedKnowledge.get(key);
  }
}
