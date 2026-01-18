/**
 * PATTERN 10: Loop-based Agents
 * Agents with different loop implementations for problem-solving
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface LoopAgentConfig extends AgentConfig {
  llmConfig: LLMConfig;
  loopType: "plan-act-observe" | "think-check-refine" | "ask-answer-verify";
}

/**
 * Plan-Act-Observe Loop Agent
 */
export class PlanActObserveAgent extends BaseAgent {
  private llm: LLMProvider;
  private plan: string[] = [];
  private currentStep: number = 0;

  constructor(config: LoopAgentConfig & { llmConfig: LLMConfig }) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  private async planPhase(goal: string): Promise<void> {
    const planPrompt = `Create a step-by-step plan for: ${goal}
Return plan as numbered steps.`;

    this.addMessage("user", planPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    // Parse steps
    const stepPattern = /\d+\.\s*(.+?)(?=\d+\.|$)/g;
    const matches = Array.from(response.content.matchAll(stepPattern));
    this.plan = matches.map((m) => m[1].trim());
  }

  private async actPhase(): Promise<string> {
    if (this.currentStep >= this.plan.length) {
      return "Plan completed";
    }

    const step = this.plan[this.currentStep];
    this.addMessage("system", `Executing step ${this.currentStep + 1}: ${step}`);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  private async observePhase(result: string): Promise<void> {
    this.addMessage("system", `Result: ${result}`);
    this.currentStep++;
  }

  async think(input: string): Promise<string> {
    return input;
  }

  async act(input: string): Promise<string> {
    await this.planPhase(input);

    let result = "";
    while (this.currentStep < this.plan.length) {
      result = await this.actPhase();
      await this.observePhase(result);
    }

    return result;
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }
}

/**
 * Think-Check-Refine Loop Agent
 */
export class ThinkCheckRefineAgent extends BaseAgent {
  private llm: LLMProvider;
  private maxRefinements: number = 3;

  constructor(config: LoopAgentConfig & { llmConfig: LLMConfig }) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  private async thinkPhase(input: string): Promise<string> {
    this.addMessage("user", input);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  private async checkPhase(thought: string): Promise<{ isValid: boolean; issues: string[] }> {
    const checkPrompt = `Review this thought for validity and issues:
${thought}

List any issues or problems.`;

    this.addMessage("user", checkPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    // Simple validation - in production would parse response
    return {
      isValid: response.content.toLowerCase().includes("valid"),
      issues: [response.content],
    };
  }

  private async refinePhase(thought: string, issues: string[]): Promise<string> {
    const refinePrompt = `Refine this thought addressing these issues:
Original: ${thought}
Issues: ${issues.join(", ")}

Provide improved version.`;

    this.addMessage("user", refinePrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async think(input: string): Promise<string> {
    return input;
  }

  async act(input: string): Promise<string> {
    let thought = await this.thinkPhase(input);
    let refinements = 0;

    while (refinements < this.maxRefinements) {
      const checkResult = await this.checkPhase(thought);

      if (checkResult.isValid) {
        break;
      }

      thought = await this.refinePhase(thought, checkResult.issues);
      refinements++;
    }

    return thought;
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }
}

/**
 * Ask-Answer-Verify Loop Agent
 */
export class AskAnswerVerifyAgent extends BaseAgent {
  private llm: LLMProvider;

  constructor(config: LoopAgentConfig & { llmConfig: LLMConfig }) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  private async askPhase(topic: string): Promise<string[]> {
    const askPrompt = `Generate 3 key clarifying questions about: ${topic}`;

    this.addMessage("user", askPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    // Parse questions
    const questionPattern = /\d+\.\s*(.+?)(?=\d+\.|$)/g;
    const matches = Array.from(response.content.matchAll(questionPattern));
    return matches.map((m) => m[1].trim());
  }

  private async answerPhase(questions: string[]): Promise<Record<string, string>> {
    const answers: Record<string, string> = {};

    for (const question of questions) {
      this.addMessage("user", question);

      const response = await this.llm.call(
        this.state.messages.map((m) => ({
          role: m.role as "system" | "user" | "assistant",
          content: m.content,
        }))
      );

      answers[question] = response.content;
    }

    return answers;
  }

  private async verifyPhase(answers: Record<string, string>): Promise<boolean> {
    const verifyPrompt = `Verify these answers are consistent and complete:
${JSON.stringify(answers, null, 2)}

Are they valid? Return YES or NO.`;

    this.addMessage("user", verifyPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content.toUpperCase().includes("YES");
  }

  async think(input: string): Promise<string> {
    return input;
  }

  async act(input: string): Promise<string> {
    const questions = await this.askPhase(input);
    const answers = await this.answerPhase(questions);
    const isValid = await this.verifyPhase(answers);

    return JSON.stringify({ questions, answers, verified: isValid }, null, 2);
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }
}
