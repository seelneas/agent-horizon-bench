## Paper 7 — Wang et al. (2022)
### Self-Consistency Improves Chain of Thought Reasoning in Language Models

**Paper:** https://arxiv.org/abs/2203.11171

### 1. Task design

This paper introduces self-consistency as a way to improve reasoning performance.

Instead of relying on a single generated reasoning path, the model generates multiple candidate reasoning paths.

The final answer is selected by aggregating the results, commonly using a majority vote.

The authors evaluate the approach on several reasoning benchmarks, including:
- GSM8K.
- SVAMP.
- AQuA.
- StrategyQA.
- ARC.

### 2. Main idea

The central idea is that different reasoning paths may lead to different answers.

Even if an individual reasoning path is incorrect, multiple independent attempts may produce the correct answer more consistently.

The final answer is selected based on agreement among the generated candidates.

This can improve accuracy when different reasoning attempts provide useful diversity.

### 3. What I will reuse

- Generating multiple candidate outputs.
- Aggregating candidate results.
- Using majority voting.
- Comparing single-attempt execution with multiple-attempt execution.
- Measuring whether additional computation improves reliability.

### 4. What I will change or extend

I will investigate majority voting for structured Ledger actions.

For an operation, the agent could generate three candidate JSON actions.

The system would then select the action supported by the majority.

However, the candidates must be generated under comparable conditions, and the voting process must operate on valid structured outputs.

I will measure:
- Whether voting improves action accuracy.
- Whether it reduces full-episode failure.
- Whether it introduces additional latency.
- Whether the improvement justifies the additional computation.

Because my project has a zero-spending constraint, the initial implementation will use mock or deterministic candidate generators rather than making multiple paid model calls.

