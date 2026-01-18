/**
 * Example 5: Complex Problem-Solving with Planning Agent
 */

import { PlanningAgent } from "../patterns/4_planning";
import {
  calculatorTool,
  analysisTool,
  fetchTool,
  summarizeTool,
} from "../tools/standard_tools";

export async function runPlanningAgentExample() {
  // Create planning agent
  const planner = new PlanningAgent({
    name: "project-planner",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
  });

  // Register tools
  planner.registerTools([
    calculatorTool,
    analysisTool,
    fetchTool,
    summarizeTool,
  ]);

  // Create a complex project goal
  const goal =
    "Build a real-time data processing pipeline that ingests market data, analyzes trends, and generates reports";

  console.log("=== Project Planning ===");
  console.log("Goal:", goal);
  console.log();

  // Phase 1: Create Plan
  console.log("Creating project plan...");
  const plan = await planner.createPlan(goal);
  console.log("Plan Created with", plan.steps.length, "steps:");
  plan.steps.forEach((step) => {
    console.log(`  ${step.id}. ${step.description}`);
  });
  console.log();

  // Phase 2: Execute Plan
  console.log("=== Executing Plan ===");
  const result = await planner.executePlan();

  // Track progress
  const progress = planner.getPlanProgress();
  console.log("Plan Progress:");
  console.log(`  Total Steps: ${progress.total}`);
  console.log(`  Completed: ${progress.completed}`);
  console.log(`  Progress: ${progress.percentage.toFixed(1)}%`);
  console.log();

  // Show final result
  console.log("Execution Result:", result);

  return { plan, result, progress };
}
