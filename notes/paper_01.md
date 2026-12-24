# Literature Review — Long-Horizon Agent Reliability

## Paper 1 — Sinha et al. (2025)
### The Illusion of Diminishing Returns: Measuring Long Horizon Execution in LLMs

**Paper:** https://arxiv.org/abs/2509.09677

### 1. Task design

The authors investigate long-horizon execution using a controlled Key-Value Dictionary Addition task.

The model receives:
- A dictionary containing keys and numerical values.
- A sequence of keys to retrieve.
- An instruction to retrieve each corresponding value and maintain a running total.

A single execution step consists of retrieving the value associated with the next key and adding it to the running total.

A conversational turn can contain multiple execution steps. The number of steps within a turn represents its complexity, denoted by \(K\).

The overall task requires the model to complete all required steps correctly.

### 2. Horizon length

The paper measures how long a model can reliably execute a sequence of steps.

The success horizon \(H_s\) represents the maximum number of sequential execution steps at which the probability of completing the task successfully remains at least \(s\).

The main threshold is \(s=0.5\), representing the 50% success horizon.

For my project, I will adapt this concept to the Ledger environment:

\[
H_{0.5} = \max\{L : \text{Task Success Rate}(L) \geq 0.5\}
\]

Here:
- \(L\) is the number of sequential Ledger operations.
- One operation represents one execution step.
- Task success means every operation is completed correctly.
- The environment's exact checker determines whether the final state is correct.

I should report success rates at different task lengths, not only the estimated horizon.

### 3. Self-conditioning experiment

The paper investigates whether previous mistakes influence a model's subsequent execution.

The authors compare model performance under different conversation-history conditions:
- A history containing correct previous execution.
- A history containing injected errors.

The purpose is to determine whether earlier mistakes make future mistakes more likely.

This is important because an agent may continue reasoning from an incorrect intermediate result instead of correcting it.

### 4. What I will reuse

- A controlled environment that isolates execution from general planning.
- Sequential tasks with clearly defined steps.
- An exact checker for determining correctness.
- A task-level success metric.
- A horizon metric based on a success-probability threshold.
- Experiments at multiple task lengths.
- Controlled error injection into previous execution history.

### 5. What I will change or extend

My project uses a synthetic Ledger environment instead of dictionary addition.

The agent receives sequential banking operations and must return structured JSON actions.

I will investigate whether different scaffolding techniques improve long-horizon execution:

1. Baseline execution.
2. Schema validation and retry.
3. Per-step self-verification.
4. Context compaction every \(K=10\) operations.
5. Majority voting with \(n=3\) candidate actions.
6. A combination of the most effective scaffolds.

I will also measure:
- Error-free prefix length.
- Success rate at different task lengths.
- Per-step accuracy.
- Recovery rate after an error.
- Failure categories.
- Token usage and latency.
- Cost per successful episode.

Because the project has a zero-spending constraint, I will use deterministic scripted agents and mock models for development and experiments rather than paid API calls.




---











