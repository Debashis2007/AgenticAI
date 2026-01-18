/**
 * Example 1: Customer Service Agent using ReAct
 */

import { ReActAgent } from "../patterns/1_react";
import {
  calculatorTool,
  searchTool,
  createCustomTool,
} from "../tools/standard_tools";

// Create a custom tool for customer database
const customerLookupTool = createCustomTool(
  "lookup_customer",
  "Lookup customer information",
  {
    type: "object",
    properties: {
      customerId: { type: "string" },
    },
    required: ["customerId"],
  },
  async (input: any) => {
    return {
      customerId: input.customerId,
      name: "John Doe",
      accountStatus: "active",
      memberSince: "2020-01-15",
    };
  }
);

const checkOrderStatusTool = createCustomTool(
  "check_order",
  "Check order status",
  {
    type: "object",
    properties: {
      orderId: { type: "string" },
    },
    required: ["orderId"],
  },
  async (input: any) => {
    return {
      orderId: input.orderId,
      status: "shipped",
      trackingNumber: "TRACK123456",
    };
  }
);

export async function runCustomerServiceExample() {
  const agent = new ReActAgent({
    name: "customer-service",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    systemPrompt: `You are a helpful customer service agent.
Use available tools to help customers with their inquiries.
Always be polite and try to resolve issues.`,
  });

  // Register tools
  agent.registerTools([
    customerLookupTool,
    checkOrderStatusTool,
    searchTool,
  ]);

  // Handle customer inquiry
  const result = await agent.act(
    "Customer ID: CUST123 is asking about order ORD456"
  );
  console.log("Customer Service Result:", result);

  return result;
}
