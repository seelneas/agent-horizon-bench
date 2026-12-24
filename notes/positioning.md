# Research Positioning

## 1. What Previous Research Has Already Shown

Previous research has established several important findings about long-horizon AI agent reliability.

### Long-horizon execution

Sinha et al. demonstrate that small execution errors can accumulate over long sequences and that previous mistakes can influence subsequent model behavior.

### Measuring task horizons

METR provides a framework for measuring how long AI systems can successfully complete tasks. It estimates the task duration at which the probability of success reaches 50%.

### Agent evaluation

τ-bench demonstrates the importance of evaluating agents through actual environment states rather than relying only on their generated responses.

### Agent interaction

ReAct establishes a reasoning-action-observation framework for interacting with external environments.

### Reliability interventions

Previous research investigates several approaches relevant to improving agent reliability:

- Reflexion: Learning from feedback and previous attempts.
- Self-correction: Examining the limitations of asking models to correct their own reasoning.
- Self-consistency: Combining multiple generated attempts through voting.
- Lost in the Middle: Demonstrating that relevant information can become harder to retrieve in long contexts.

## 2. What My Project Will Add

My project investigates whether inexpensive scaffolding techniques can extend the reliable execution horizon of a fixed agent.

I will use a controlled synthetic Ledger environment in which an agent performs sequential account operations through structured JSON actions.

An exact environment checker will determine whether each operation is correct.

I will compare the following conditions:

1. Baseline execution.
2. Schema validation and retry.
3. Per-step self-verification.
4. Context compaction every 10 operations.
5. Majority voting with three candidates.
6. A combination of selected scaffolding techniques.

## 3. Evaluation and Measurements

I will evaluate the approaches using:

- Task success rate at different sequence lengths.
- Error-free prefix length.
- 50% execution horizon (H50).
- Per-step accuracy.
- Recovery rate after errors.
- Failure categories.
- Execution latency.
- Token usage, where measurable.
- Monetary cost, maintained at zero.

Experiments will use the same task instances and controlled conditions wherever possible to make comparisons fair.

## 4. Research Gap and Contribution

Existing research has investigated long-horizon execution, agent evaluation, self-correction, voting, and context management.

My project brings these ideas into a controlled sequential execution environment and compares several scaffolding interventions under consistent evaluation conditions.

The main contribution is an empirical comparison of how different scaffolding techniques affect execution reliability, how much they extend the error-free execution horizon, and what computational overhead they introduce.

The project will not assume that every intervention improves performance. Each technique will be evaluated independently, and conclusions will be based on experimental results.