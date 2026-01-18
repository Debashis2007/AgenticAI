/**
 * PATTERN 2: Chain of Thought (CoT)
 * Agent breaks down complex problems into sequential steps
 * Focuses on explicit step-by-step reasoning without tool use
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMMessage, LLMFactory, LLMConfig } from "../core/llm";

export interface ChainOfThoughtConfig extends AgentConfig {
  llmConfig: LLMConfig;
  stepCount?: number;
}

export class ChainOfThoughtAgent extends BaseAgent {
  private llm: LLMProvider;
  private systemPrompt: string;
  private stepCount: number;

  constructor(config: ChainOfThoughtConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.stepCount = config.stepCount || 5;
    this.systemPrompt = config.systemPrompt || this.getDefaultSystemPrompt();
  }

  private getDefaultSystemPrompt(): string {
    return `You are a step-by-step reasoning agent.
Break down complex problems into logical sequential steps.
Show your reasoning at each step clearly.

Format:
Step 1: [description and analysis]
Step 2: [description and analysis]
...
Final Answer: [synthesized solution]`;
  }

  async think(input: string): Promise<string> {
    this.addMessage("user", input);

    const messages: LLMMessage[] = [
      { role: "system", content: this.systemPrompt },
      ...this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      })),
    ];

    const response = await this.llm.call(messages);
    return response.content;
  }

  async act(input: string): Promise<string> {
    const response = await this.think(input);
    this.addMessage("assistant", response);
    return response;
  }

  async observe(result: string): Promise<void> {
    // In CoT, observation is minimal - we focus on reasoning chain
    this.addMessage("system", `Noted: ${result}`);
  }

  /**
   * Extract steps from chain of thought response
   */
  public extractSteps(response: string): string[] {
    const stepPattern = /Step \d+:([^\n]*(?:\n(?!Step \d+:)[^\n]*)*)/g;
    const matches = response.match(stepPattern) || [];
    return matches.map((match) => match.trim());
  }

  /**
   * Get the final answer from response
   */
  public extractFinalAnswer(response: string): string {
    const finalMatch = response.match(/Final Answer:\s*([\s\S]*?)(?:\n\n|$)/);
    return finalMatch ? finalMatch[1].trim() : response;
  }
}
