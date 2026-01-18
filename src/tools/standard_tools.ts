/**
 * Common Tools for Agent Use
 */

import { ToolDefinition } from "../core/agent";

/**
 * Create a calculator tool
 */
export const calculatorTool: ToolDefinition = {
  name: "calculator",
  description: "Performs mathematical calculations",
  parameters: {
    type: "object",
    properties: {
      expression: {
        type: "string",
        description: "Mathematical expression to evaluate",
      },
    },
    required: ["expression"],
  },
  execute: async (input: any) => {
    try {
      // Simple evaluation - in production use a safe evaluator
      const result = eval(input.expression);
      return { result, expression: input.expression };
    } catch (error) {
      return { error: String(error), expression: input.expression };
    }
  },
};

/**
 * Create a search tool
 */
export const searchTool: ToolDefinition = {
  name: "search",
  description: "Searches for information about a topic",
  parameters: {
    type: "object",
    properties: {
      query: {
        type: "string",
        description: "Search query",
      },
    },
    required: ["query"],
  },
  execute: async (input: any) => {
    // Mock search implementation
    return {
      query: input.query,
      results: [
        { title: "Result 1", url: "https://example.com/1" },
        { title: "Result 2", url: "https://example.com/2" },
      ],
    };
  },
};

/**
 * Create a web fetch tool
 */
export const fetchTool: ToolDefinition = {
  name: "fetch",
  description: "Fetches content from a URL",
  parameters: {
    type: "object",
    properties: {
      url: {
        type: "string",
        description: "URL to fetch",
      },
    },
    required: ["url"],
  },
  execute: async (input: any) => {
    // Mock fetch implementation
    return {
      url: input.url,
      content: "Mock content from URL",
      status: 200,
    };
  },
};

/**
 * Create a summarize tool
 */
export const summarizeTool: ToolDefinition = {
  name: "summarize",
  description: "Summarizes text content",
  parameters: {
    type: "object",
    properties: {
      text: {
        type: "string",
        description: "Text to summarize",
      },
      length: {
        type: "string",
        enum: ["short", "medium", "long"],
        description: "Summary length",
      },
    },
    required: ["text"],
  },
  execute: async (input: any) => {
    const length = input.length || "medium";
    return {
      summary: `${length} summary of the provided text`,
      originalLength: input.text.length,
    };
  },
};

/**
 * Create a file operations tool
 */
export const fileOpsTool: ToolDefinition = {
  name: "file_ops",
  description: "File read/write operations",
  parameters: {
    type: "object",
    properties: {
      operation: {
        type: "string",
        enum: ["read", "write", "delete"],
      },
      path: {
        type: "string",
      },
      content: {
        type: "string",
      },
    },
    required: ["operation", "path"],
  },
  execute: async (input: any) => {
    // Mock file operations
    return {
      operation: input.operation,
      path: input.path,
      success: true,
    };
  },
};

/**
 * Create a time tool
 */
export const timeTool: ToolDefinition = {
  name: "time",
  description: "Get current time and schedule tasks",
  parameters: {
    type: "object",
    properties: {
      action: {
        type: "string",
        enum: ["current", "sleep", "schedule"],
      },
      duration: {
        type: "number",
      },
    },
    required: ["action"],
  },
  execute: async (input: any) => {
    if (input.action === "current") {
      return {
        currentTime: new Date().toISOString(),
        timestamp: Date.now(),
      };
    }

    return {
      action: input.action,
      duration: input.duration,
      scheduled: true,
    };
  },
};

/**
 * Create a data analysis tool
 */
export const analysisTool: ToolDefinition = {
  name: "analyze",
  description: "Analyzes data and provides statistics",
  parameters: {
    type: "object",
    properties: {
      data: {
        type: "array",
        description: "Data to analyze",
      },
      type: {
        type: "string",
        enum: ["statistical", "trend", "correlation"],
      },
    },
    required: ["data"],
  },
  execute: async (input: any) => {
    const data = input.data || [];
    return {
      count: data.length,
      mean: data.length > 0 ? data.reduce((a: number, b: number) => a + b, 0) / data.length : 0,
      analysis: "Analysis complete",
    };
  },
};

/**
 * Create a decision tool
 */
export const decisionTool: ToolDefinition = {
  name: "decide",
  description: "Helps make decisions by evaluating options",
  parameters: {
    type: "object",
    properties: {
      options: {
        type: "array",
        description: "Options to evaluate",
      },
      criteria: {
        type: "array",
        description: "Decision criteria",
      },
    },
    required: ["options"],
  },
  execute: async (input: any) => {
    return {
      options: input.options,
      recommendation: input.options?.[0] || "No options provided",
      reasoning: "Based on provided criteria",
    };
  },
};

/**
 * Get all standard tools
 */
export function getStandardTools(): ToolDefinition[] {
  return [
    calculatorTool,
    searchTool,
    fetchTool,
    summarizeTool,
    fileOpsTool,
    timeTool,
    analysisTool,
    decisionTool,
  ];
}

/**
 * Create a custom tool
 */
export function createCustomTool(
  name: string,
  description: string,
  parameters: any,
  execute: (input: any) => Promise<any>
): ToolDefinition {
  return {
    name,
    description,
    parameters,
    execute,
  };
}
