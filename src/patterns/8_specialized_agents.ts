/**
 * PATTERN 8: Specialized Agents
 * Different agents specialized for specific tasks
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface SpecializedAgentConfig extends AgentConfig {
  llmConfig: LLMConfig;
  specialization: string;
}

/**
 * Research Agent - specializes in information gathering and analysis
 */
export class ResearchAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: SpecializedAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  async think(input: string): Promise<string> {
    const prompt = `You are a research specialist. Analyze and research the following:
${input}

Provide comprehensive analysis with:
1. Key findings
2. Sources and evidence
3. Relevant context
4. Gaps in knowledge`;

    this.addMessage("user", prompt);
    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    return await this.think(input);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Research findings: ${result}`);
  }
}

/**
 * Validator Agent - specializes in verification and quality checks
 */
export class ValidatorAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: SpecializedAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  async think(input: string): Promise<string> {
    const prompt = `You are a validation specialist. Review and validate the following:
${input}

Check for:
1. Correctness and accuracy
2. Completeness
3. Consistency
4. Potential issues

Provide a validation report.`;

    this.addMessage("user", prompt);
    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    return await this.think(input);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Validation result: ${result}`);
  }
}

/**
 * Synthesizer Agent - specializes in combining information into coherent outputs
 */
export class SynthesizerAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: SpecializedAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  async think(input: string): Promise<string> {
    const prompt = `You are a synthesis specialist. Combine and synthesize the following information:
${input}

Create a coherent, comprehensive summary that:
1. Integrates all viewpoints
2. Identifies key themes
3. Highlights important conclusions
4. Provides actionable insights`;

    this.addMessage("user", prompt);
    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    return await this.think(input);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Synthesis: ${result}`);
  }
}

/**
 * Critic Agent - specializes in critical analysis and improvement suggestions
 */
export class CriticAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: SpecializedAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  async think(input: string): Promise<string> {
    const prompt = `You are a critical analysis specialist. Provide constructive criticism:
${input}

Analyze:
1. Strengths and weaknesses
2. Potential improvements
3. Alternative approaches
4. Specific recommendations`;

    this.addMessage("user", prompt);
    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    return await this.think(input);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Criticism: ${result}`);
  }
}

/**
 * Executor Agent - specializes in taking action and implementation
 */
export class ExecutorAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: SpecializedAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  async think(input: string): Promise<string> {
    const prompt = `You are an execution specialist. Plan execution for:
${input}

Create an execution plan with:
1. Immediate actions
2. Dependencies and prerequisites
3. Timeline and milestones
4. Success criteria`;

    this.addMessage("user", prompt);
    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async act(input: string): Promise<string> {
    return await this.think(input);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Execution plan: ${result}`);
  }
}
