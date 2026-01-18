/**
 * PATTERN 9: Reflection & Self-Improvement Agent
 * Agent reflects on its performance and improves over time
 */

import { BaseAgent, AgentConfig } from "../core/agent";
import { LLMProvider, LLMFactory, LLMConfig } from "../core/llm";

export interface PerformanceMetric {
  timestamp: number;
  taskName: string;
  successRate: number;
  executionTime: number;
  toolsUsed: string[];
  feedback?: string;
}

export interface ReflectionInsight {
  id: string;
  timestamp: number;
  insight: string;
  improvement: string;
  applied: boolean;
}

export class ReflectionAgent extends BaseAgent {
  private llm: LLMProvider;
  private performanceMetrics: PerformanceMetric[] = [];
  private reflectionInsights: ReflectionInsight[] = [];
  private improvementStrategies: Map<string, string> = new Map();

  constructor(config: AgentConfig & { llmConfig: LLMConfig }) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
  }

  /**
   * Record performance metric
   */
  public recordPerformance(metric: PerformanceMetric): void {
    this.performanceMetrics.push(metric);
  }

  /**
   * Reflect on recent performance
   */
  public async reflect(): Promise<string> {
    const recentMetrics = this.performanceMetrics.slice(-10);

    const reflectionPrompt = `Analyze your recent performance metrics and reflect:
${JSON.stringify(recentMetrics, null, 2)}

Identify:
1. Patterns of success and failure
2. Areas for improvement
3. New strategies to try
4. Misconceptions to correct`;

    this.addMessage("user", reflectionPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    const insight: ReflectionInsight = {
      id: `insight_${Date.now()}`,
      timestamp: Date.now(),
      insight: response.content,
      improvement: "",
      applied: false,
    };

    this.reflectionInsights.push(insight);
    return response.content;
  }

  /**
   * Apply insights to improve behavior
   */
  public async applyInsights(): Promise<string> {
    const unappliedInsights = this.reflectionInsights.filter((i) => !i.applied);

    if (unappliedInsights.length === 0) {
      return "No new insights to apply";
    }

    const improvementPrompt = `Based on these insights, suggest specific improvements:
${unappliedInsights.map((i) => i.insight).join("\n\n")}

For each insight, provide:
1. Specific behavior change
2. Implementation method
3. Expected outcome`;

    this.addMessage("user", improvementPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    // Mark insights as applied
    unappliedInsights.forEach((i) => (i.applied = true));

    return response.content;
  }

  /**
   * Evaluate effectiveness of improvement
   */
  public async evaluateImprovement(
    strategy: string,
    results: any
  ): Promise<string> {
    const evaluationPrompt = `Evaluate the effectiveness of this improvement strategy:
Strategy: ${strategy}
Results: ${JSON.stringify(results, null, 2)}

Determine:
1. Was it effective?
2. What changed?
3. Should we keep or discard it?
4. How to refine it further?`;

    this.addMessage("user", evaluationPrompt);

    const response = await this.llm.call(
      this.state.messages.map((m) => ({
        role: m.role as "system" | "user" | "assistant",
        content: m.content,
      }))
    );

    return response.content;
  }

  async think(input: string): Promise<string> {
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
    const startTime = Date.now();
    const response = await this.think(input);

    // Record performance
    this.recordPerformance({
      timestamp: Date.now(),
      taskName: input.substring(0, 50),
      successRate: 0.8,
      executionTime: Date.now() - startTime,
      toolsUsed: [],
      feedback: response,
    });

    return response;
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }

  /**
   * Get performance summary
   */
  public getPerformanceSummary(): {
    totalTasks: number;
    avgSuccessRate: number;
    avgExecutionTime: number;
  } {
    if (this.performanceMetrics.length === 0) {
      return {
        totalTasks: 0,
        avgSuccessRate: 0,
        avgExecutionTime: 0,
      };
    }

    const totalTasks = this.performanceMetrics.length;
    const avgSuccessRate =
      this.performanceMetrics.reduce((sum, m) => sum + m.successRate, 0) /
      totalTasks;
    const avgExecutionTime =
      this.performanceMetrics.reduce((sum, m) => sum + m.executionTime, 0) /
      totalTasks;

    return {
      totalTasks,
      avgSuccessRate,
      avgExecutionTime,
    };
  }

  /**
   * Get insights log
   */
  public getInsights(): ReflectionInsight[] {
    return this.reflectionInsights;
  }
}
