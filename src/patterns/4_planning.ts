/**
 * PATTERN 4: Planning Agent
 * Agent creates detailed plans before execution
 * Separates planning from acting phases
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMMessage, LLMFactory, LLMConfig } from "../core/llm";

export interface PlanningAgentConfig extends AgentConfig {
  llmConfig: LLMConfig;
}

export interface Plan {
  goal: string;
  steps: PlanStep[];
  createdAt: number;
}

export interface PlanStep {
  id: number;
  description: string;
  tool?: string;
  expectedOutput?: string;
  completed: boolean;
  result?: any;
}

export class PlanningAgent extends BaseAgent {
  private llm: LLMProvider;
  private planner: LLMProvider;
  private plan: Plan | null = null;
  private currentStepIndex: number = 0;

  constructor(config: PlanningAgentConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.planner = LLMFactory.create(config.llmConfig);
  }

  /**
   * Phase 1: Create a detailed plan
   */
  async createPlan(goal: string): Promise<Plan> {
    const planningPrompt = `You are a planning agent. Create a detailed step-by-step plan to achieve the goal.

Goal: ${goal}

Available tools: ${this.state.tools.map((t) => t.name).join(", ")}

Create a plan with numbered steps. Format:
Step 1: [description]
Step 2: [description]
...

Each step should be specific and actionable.`;

    this.addMessage("user", planningPrompt);

    const messages: LLMMessage[] = [
      {
        role: "system",
        content: "You are an expert planning agent.",
      },
      { role: "user", content: planningPrompt },
    ];

    const response = await this.planner.call(messages);
    const steps = this.parsePlanSteps(response.content);

    this.plan = {
      goal,
      steps,
      createdAt: Date.now(),
    };

    return this.plan;
  }

  private parsePlanSteps(planText: string): PlanStep[] {
    const stepPattern = /Step \d+:\s*(.+?)(?=Step \d+:|$)/gs;
    const matches = Array.from(planText.matchAll(stepPattern));

    return matches.map((match, index) => ({
      id: index + 1,
      description: match[1].trim(),
      completed: false,
    }));
  }

  /**
   * Phase 2: Execute the plan
   */
  async executePlan(): Promise<string> {
    if (!this.plan) {
      throw new Error("No plan created. Call createPlan first.");
    }

    let result = "";

    for (const step of this.plan.steps) {
      this.currentStepIndex++;

      // Think about how to execute this step
      const stepThought = await this.think(step.description);
      this.addMessage("assistant", stepThought);

      // Try to execute a tool if mentioned
      const toolMatch = stepThought.match(/(\w+)\(/);
      if (toolMatch && this.state.tools.find((t) => t.name === toolMatch[1])) {
        try {
          const toolResult = await this.executeTool(toolMatch[1], {});
          step.result = toolResult;
          await this.observe(toolResult);
        } catch (error) {
          await this.observe(`Step failed: ${error}`);
        }
      }

      step.completed = true;
      result = stepThought;
    }

    return result;
  }

  async think(input: string): Promise<string> {
    const messages: LLMMessage[] = [
      { role: "user", content: input },
    ];

    const response = await this.llm.call(messages);
    return response.content;
  }

  async act(input: string): Promise<string> {
    await this.createPlan(input);
    return await this.executePlan();
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Execution Result: ${result}`);
  }

  /**
   * Get the current plan
   */
  public getPlan(): Plan | null {
    return this.plan;
  }

  /**
   * Get progress of plan execution
   */
  public getPlanProgress(): {
    total: number;
    completed: number;
    percentage: number;
  } {
    if (!this.plan) {
      return { total: 0, completed: 0, percentage: 0 };
    }

    const completed = this.plan.steps.filter((s) => s.completed).length;
    const total = this.plan.steps.length;

    return {
      total,
      completed,
      percentage: (completed / total) * 100,
    };
  }
}
