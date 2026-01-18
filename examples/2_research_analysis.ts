/**
 * Example 2: Research Analysis System using Hierarchical Agents
 */

import { HierarchicalAgent } from "../patterns/5_hierarchical";
import {
  ResearchAgent,
  ValidatorAgent,
  SynthesizerAgent,
} from "../patterns/8_specialized_agents";

export async function runResearchAnalysisExample() {
  // Create specialized agents
  const researcher = new ResearchAgent({
    name: "researcher",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    specialization: "research",
  });

  const validator = new ValidatorAgent({
    name: "validator",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    specialization: "validation",
  });

  const synthesizer = new SynthesizerAgent({
    name: "synthesizer",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
    specialization: "synthesis",
  });

  // Create master coordinator
  const masterAgent = new HierarchicalAgent({
    name: "research-coordinator",
    model: "claude-3",
    llmConfig: {
      provider: "anthropic",
      model: "claude-3-sonnet",
    },
  });

  // Register sub-agents
  masterAgent.registerSubAgent("researcher", researcher);
  masterAgent.registerSubAgent("validator", validator);
  masterAgent.registerSubAgent("synthesizer", synthesizer);

  // Delegate research task
  const research = await masterAgent.delegateTask(
    "Research the impact of AI on healthcare industry",
    "researcher"
  );

  // Validate findings
  const validation = await masterAgent.delegateTask(
    research,
    "validator"
  );

  // Synthesize results
  const synthesis = await masterAgent.delegateTask(
    validation,
    "synthesizer"
  );

  console.log("Research Analysis Complete");
  console.log("Synthesis:", synthesis);

  // Get delegation history
  const history = masterAgent.getDelegationHistory();
  console.log("Delegation History:", history);

  return synthesis;
}
