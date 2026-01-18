/**
 * PATTERN 7: Memory-Augmented Agent
 * Agent maintains different types of memory for learning and context
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface MemoryEntry {
  key: string;
  value: any;
  type: "short-term" | "long-term" | "episodic" | "semantic";
  timestamp: number;
  accessCount: number;
}

export interface MemoryAugmentedConfig extends AgentConfig {
  llmConfig: LLMConfig;
  maxShortTermMemory?: number;
  maxLongTermMemory?: number;
}

export class MemoryAugmentedAgent extends BaseAgent {
  private llm: LLMProvider;
  private shortTermMemory: MemoryEntry[] = [];
  private longTermMemory: MemoryEntry[] = [];
  private episodicMemory: MemoryEntry[] = []; // Experiences/events
  private semanticMemory: MemoryEntry[] = []; // Facts/knowledge
  private maxShortTermMemory: number = 10;
  private maxLongTermMemory: number = 100;

  constructor(config: MemoryAugmentedConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.maxShortTermMemory = config.maxShortTermMemory || 10;
    this.maxLongTermMemory = config.maxLongTermMemory || 100;
  }

  /**
   * Store in short-term memory
   */
  public rememberShortTerm(key: string, value: any): void {
    const entry: MemoryEntry = {
      key,
      value,
      type: "short-term",
      timestamp: Date.now(),
      accessCount: 0,
    };

    this.shortTermMemory.push(entry);

    // Enforce size limit
    if (this.shortTermMemory.length > this.maxShortTermMemory) {
      this.shortTermMemory.shift();
    }
  }

  /**
   * Store in long-term memory
   */
  public rememberLongTerm(key: string, value: any): void {
    const entry: MemoryEntry = {
      key,
      value,
      type: "long-term",
      timestamp: Date.now(),
      accessCount: 0,
    };

    this.longTermMemory.push(entry);

    // Enforce size limit
    if (this.longTermMemory.length > this.maxLongTermMemory) {
      this.longTermMemory.shift();
    }
  }

  /**
   * Store episodic memory (events/experiences)
   */
  public rememberEpisode(description: string, context: any): void {
    const entry: MemoryEntry = {
      key: `episode_${Date.now()}`,
      value: { description, context },
      type: "episodic",
      timestamp: Date.now(),
      accessCount: 0,
    };

    this.episodicMemory.push(entry);
  }

  /**
   * Store semantic memory (facts/knowledge)
   */
  public rememberFact(fact: string, value: any): void {
    const entry: MemoryEntry = {
      key: fact,
      value,
      type: "semantic",
      timestamp: Date.now(),
      accessCount: 0,
    };

    this.semanticMemory.push(entry);
  }

  /**
   * Recall from short-term memory
   */
  public recallShortTerm(key: string): any {
    const entry = this.shortTermMemory.find((m) => m.key === key);
    if (entry) {
      entry.accessCount++;
    }
    return entry?.value;
  }

  /**
   * Recall from long-term memory
   */
  public recallLongTerm(key: string): any {
    const entry = this.longTermMemory.find((m) => m.key === key);
    if (entry) {
      entry.accessCount++;
    }
    return entry?.value;
  }

  /**
   * Search across all memory
   */
  public search(query: string): MemoryEntry[] {
    const allMemory = [
      ...this.shortTermMemory,
      ...this.longTermMemory,
      ...this.episodicMemory,
      ...this.semanticMemory,
    ];

    return allMemory.filter(
      (entry) =>
        entry.key.includes(query) ||
        (typeof entry.value === "string" && entry.value.includes(query))
    );
  }

  /**
   * Get memory statistics
   */
  public getMemoryStats(): {
    shortTermSize: number;
    longTermSize: number;
    episodicSize: number;
    semanticSize: number;
    totalSize: number;
  } {
    return {
      shortTermSize: this.shortTermMemory.length,
      longTermSize: this.longTermMemory.length,
      episodicSize: this.episodicMemory.length,
      semanticSize: this.semanticMemory.length,
      totalSize:
        this.shortTermMemory.length +
        this.longTermMemory.length +
        this.episodicMemory.length +
        this.semanticMemory.length,
    };
  }

  /**
   * Consolidate short-term to long-term memory
   */
  public consolidateMemory(): void {
    // Move important short-term memories to long-term
    const important = this.shortTermMemory.filter((m) => m.accessCount > 2);

    for (const entry of important) {
      this.longTermMemory.push({
        ...entry,
        type: "long-term",
      });
    }

    // Clear old short-term memories
    this.shortTermMemory = this.shortTermMemory.filter((m) => m.accessCount <= 2);
  }

  async think(input: string): Promise<string> {
    // Recall relevant memories
    const relevantShortTerm = this.search(input).filter((m) => m.type === "short-term");
    const relevantLongTerm = this.search(input).filter((m) => m.type === "long-term");

    const context = `
Relevant Short-term Memories: ${JSON.stringify(relevantShortTerm)}
Relevant Long-term Memories: ${JSON.stringify(relevantLongTerm)}

User Input: ${input}`;

    this.addMessage("system", context);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    const response = await this.think(input);

    // Store the interaction as episodic memory
    this.rememberEpisode(`Processed: ${input}`, { response });

    // Store in short-term memory for immediate recall
    this.rememberShortTerm(`recent_${Date.now()}`, response);

    return response;
  }

  async observe(result: string): Promise<void> {
    this.rememberShortTerm(`observation_${Date.now()}`, result);
  }

  /**
   * Export memory for persistence
   */
  public exportMemory(): object {
    return {
      shortTerm: this.shortTermMemory,
      longTerm: this.longTermMemory,
      episodic: this.episodicMemory,
      semantic: this.semanticMemory,
    };
  }

  /**
   * Import memory from persistence
   */
  public importMemory(data: any): void {
    this.shortTermMemory = data.shortTerm || [];
    this.longTermMemory = data.longTerm || [];
    this.episodicMemory = data.episodic || [];
    this.semanticMemory = data.semantic || [];
  }
}
