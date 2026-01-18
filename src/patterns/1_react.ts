/**
 * PATTERN 1: ReAct (Reasoning + Acting)
 * Agent reasons about problems and takes actions to solve them
 * Loop: Thought -> Action -> Observation -> Repeat
 */

import { BaseAgent, AgentConfig, ToolDefinition } from "../core/agent";
import { LLMProvider, LLMMessage, LLMFactory, LLMConfig } from "../core/llm";

export interface ReActConfig extends AgentConfig {
  llmConfig: LLMConfig;
}

export class ReActAgent extends BaseAgent {
  private llm: LLMProvider;
  private systemPrompt: string;

  constructor(config: ReActConfig) {
    super(config);
    this.llm = LLMFactory.create(config.llmConfig);
    this.systemPrompt = config.systemPrompt || this.getDefaultSystemPrompt();
  }

  private getDefaultSystemPrompt(): string {
    return `You are a reasoning and acting agent. 
For each problem:
1. Think step by step about the problem
2. Decide on an action to take
3. Observe the result
4. Repeat until the problem is solved

Format your response as:
Thought: [your reasoning]
Action: [tool_name(input)]
Observation: [result from tool]
...repeat...
Final Answer: [final solution]`;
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
    let result = "";
    this.iterationCount = 0;

    while (this.iterationCount < this.maxIterations) {
      this.iterationCount++;

      const thought = await this.think(input);
      this.addMessage("assistant", thought);

      // Parse action from thought
      const actionMatch = thought.match(/Action: (\w+)\((.*?)\)/);
      if (!actionMatch) {
        // No more actions, return final answer
        const finalMatch = thought.match(/Final Answer: ([\s\S]*?)(?:\n|$)/);
        result = finalMatch ? finalMatch[1] : thought;
        break;
      }

      const [, toolName, toolInput] = actionMatch;
      try {
        const toolResult = await this.executeTool(toolName, toolInput);
        await this.observe(toolResult);
      } catch (error) {
        await this.observe(`Error: ${error}`);
      }
    }

    return result;
  }

  async observe(result: string): Promise<void> {
    this.addMessage("system", `Observation: ${result}`);
  }
}
