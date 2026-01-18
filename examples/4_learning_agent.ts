/**
 * Example 4: Learning Agent with Memory and Reflection
 */

import { MemoryAugmentedAgent } from "../patterns/7_memory_augmented";
import { ReflectionAgent } from "../patterns/9_reflection";

export async function runLearningAgentExample() {
  // Create memory-augmented agent
  const learner = new MemoryAugmentedAgent({
    name: "learning-agent",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    maxShortTermMemory: 20,
    maxLongTermMemory: 100,
  });

  // Simulate learning experiences
  console.log("=== Learning Phase ===");

  // Task 1
  const result1 = await learner.act("What is machine learning?");
  learner.rememberEpisode("Task 1 - ML Explanation", { result: result1 });
  learner.rememberFact("ML_Definition", "Machine Learning is a subset of AI");

  // Task 2
  const result2 = await learner.act("Explain neural networks");
  learner.rememberEpisode("Task 2 - Neural Networks", { result: result2 });
  learner.rememberFact(
    "Neural_Network",
    "Networks inspired by biological neurons"
  );

  // Task 3
  const result3 = await learner.act("What are transformers?");
  learner.rememberEpisode("Task 3 - Transformers", { result: result3 });
  learner.rememberFact(
    "Transformers",
    "Attention-based architecture for sequence processing"
  );

  // Display memory stats
  const memoryStats = learner.getMemoryStats();
  console.log("Memory Statistics:", memoryStats);

  // Search memory
  const aiResults = learner.search("AI");
  console.log("Search Results for 'AI':", aiResults.length, "items found");

  // Consolidate memory
  console.log("\n=== Memory Consolidation ===");
  learner.consolidateMemory();
  const afterConsolidation = learner.getMemoryStats();
  console.log("After Consolidation:", afterConsolidation);

  // Now use reflection agent
  console.log("\n=== Reflection Phase ===");
  const reflector = new ReflectionAgent({
    name: "reflector",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
  });

  // Record performance metrics
  reflector.recordPerformance({
    timestamp: Date.now(),
    taskName: "ML Explanation",
    successRate: 0.9,
    executionTime: 2000,
    toolsUsed: [],
  });

  reflector.recordPerformance({
    timestamp: Date.now(),
    taskName: "Neural Networks",
    successRate: 0.85,
    executionTime: 2500,
    toolsUsed: [],
  });

  reflector.recordPerformance({
    timestamp: Date.now(),
    taskName: "Transformers",
    successRate: 0.95,
    executionTime: 1800,
    toolsUsed: [],
  });

  // Reflect on performance
  const reflection = await reflector.reflect();
  console.log("Reflection Insights:", reflection);

  // Get performance summary
  const summary = reflector.getPerformanceSummary();
  console.log("Performance Summary:", summary);

  return { memoryStats, reflection, summary };
}
