/**
 * Example 3: Multi-Agent Collaboration System
 */

import { MultiAgentSystem, CollaborativeAgent } from "../patterns/6_collaborative";

export async function runCollaborationExample() {
  // Create collaboration system
  const system = new MultiAgentSystem("Investment Analysis");

  // Create specialized agents
  const fundamentalAnalyst = new CollaborativeAgent({
    name: "fundamental_analyst",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    role: "fundamental analyst - analyzes company fundamentals",
  });

  const technicalAnalyst = new CollaborativeAgent({
    name: "technical_analyst",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    role: "technical analyst - analyzes price trends and patterns",
  });

  const riskAnalyst = new CollaborativeAgent({
    name: "risk_analyst",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    role: "risk analyst - identifies and assesses risks",
  });

  // Register agents with system
  system.registerAgent(fundamentalAnalyst);
  system.registerAgent(technicalAnalyst);
  system.registerAgent(riskAnalyst);

  // Add shared knowledge
  system.addSharedKnowledge("market_status", "bullish");
  system.addSharedKnowledge("volatility_index", 15.5);

  // Execute collaborative analysis
  const analysis = await system.executeCollaboration(
    "Should we invest in Tech Company XYZ?"
  );

  console.log("Collaborative Investment Analysis:");
  console.log(analysis);

  // Get collaboration context
  const context = system.getContext();
  console.log(
    "Agents Involved:",
    context.agents
  );
  console.log(
    "Total Messages:",
    context.messages.length
  );

  return analysis;
}
