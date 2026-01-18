/**
 * Language Model Interface
 * Abstracts LLM interactions for different providers
 */

export interface LLMConfig {
  provider: "openai" | "anthropic" | "local";
  model: string;
  apiKey?: string;
  baseUrl?: string;
  temperature?: number;
  maxTokens?: number;
}

export interface LLMMessage {
  role: "system" | "user" | "assistant";
  content: string;
}

export interface LLMResponse {
  content: string;
  stopReason: string;
  usage?: {
    inputTokens: number;
    outputTokens: number;
  };
}

/**
 * Abstract LLM class for different providers
 */
export abstract class LLMProvider {
  protected config: LLMConfig;

  constructor(config: LLMConfig) {
    this.config = config;
  }

  abstract call(messages: LLMMessage[]): Promise<LLMResponse>;
  abstract callWithTools(
    messages: LLMMessage[],
    tools: any[]
  ): Promise<LLMResponse>;
  abstract stream(
    messages: LLMMessage[]
  ): AsyncGenerator<string, void, unknown>;
}

/**
 * Mock LLM for development and testing
 */
export class MockLLM extends LLMProvider {
  async call(messages: LLMMessage[]): Promise<LLMResponse> {
    // Simulate LLM response
    const lastMessage = messages[messages.length - 1];
    return {
      content: `Mock response to: ${lastMessage.content}`,
      stopReason: "end_turn",
      usage: {
        inputTokens: 100,
        outputTokens: 50,
      },
    };
  }

  async callWithTools(messages: LLMMessage[], tools: any[]): Promise<LLMResponse> {
    return this.call(messages);
  }

  async *stream(messages: LLMMessage[]): AsyncGenerator<string, void, unknown> {
    const response = await this.call(messages);
    for (const char of response.content) {
      yield char;
    }
  }
}

/**
 * Factory for creating LLM instances
 */
export class LLMFactory {
  static create(config: LLMConfig): LLMProvider {
    switch (config.provider) {
      case "openai":
        return new MockLLM(config);
      case "anthropic":
        return new MockLLM(config);
      case "local":
        return new MockLLM(config);
      default:
        return new MockLLM(config);
    }
  }
}
