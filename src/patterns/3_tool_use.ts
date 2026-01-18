/**
 * PATTERN 3: Tool Use / Function Calling
 * Agent decides which tools to use and in what order to accomplish goals
 */

import { BaseAgent, AgentConfig, ToolDefinition } from "../core/agent";
import { LLMProvider, LLMMessage, LLMFactory, LLMConfig } from "../core/llm";

export interface ToolUseConfig extends AgentConfig {
  llmConfig: LLMConfig;
}

export interface ToolCall {
  toolName: string;
  arguments: Record<string, any>;
  id: string;
}

export class ToolUseAgent extends BaseAgent {
  private llm: LLMProvider;
  private systemPrompt: string;
  private toolCallStack: ToolCall[] = [];

  constructor(config: ToolUseConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.systemPrompt = config.systemPrompt || this.getDefaultSystemPrompt();
  }

  private getDefaultSystemPrompt(): string {
    return `You are a tool-using agent. You have access to various tools to accomplish tasks.
Always respond in valid JSON format with tool calls.

When you need to use a tool, respond with:
{
  "type": "tool_use",
  "tool_name": "tool_name",
  "arguments": { ... }
}

When you have the final answer:
{
  "type": "final_answer",
  "answer": "..."
}`;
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

    const response = await this.llm.callWithTools(messages, this.state.tools);
    return response.content;
  }

  async act(input: string): Promise<string> {
    let iteration = 0;

    while (iteration < this.maxIterations) {
      iteration++;

      const response = await this.think(input);
      this.addMessage("assistant", response);

      try {
        const parsed = JSON.parse(response);

        if (parsed.type === "final_answer") {
          return parsed.answer;
        }

        if (parsed.type === "tool_use") {
          const toolCall: ToolCall = {
            toolName: parsed.tool_name,
            arguments: parsed.arguments,
            id: `call_${Date.now()}_${iteration}`,
          };

          this.toolCallStack.push(toolCall);

          try {
            const result = await this.executeTool(
              parsed.tool_name,
              parsed.arguments
            );
            await this.observe(JSON.stringify(result));
          } catch (error) {
            await this.observe(JSON.stringify({ error: String(error) }));
          }
        }
      } catch (error) {
        await this.observe(`Error parsing response: ${error}`);
      }
    }

    return "Max iterations reached";
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Tool Result: ${result}`);
  }

  /**
   * Get tool call history
   */
  public getToolCalls(): ToolCall[] {
    return this.toolCallStack;
  }
}
