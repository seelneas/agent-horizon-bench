# Where Do Long-Horizon Agents Break, and What Extends Them?

## 1. Background

AI agents can perform multi-step tasks, but small errors may accumulate as the number of operations increases. Previous research has studied long-horizon execution, agent reliability, self-correction, voting, and context management.

This project investigates how scaffolding techniques affect sequential execution reliability in a controlled environment.

## 2. Research Question

Which scaffolding techniques extend the reliable execution horizon of a fixed agent, and what computational overhead do they introduce?

## 3. Proposed Method

I will develop a synthetic Ledger environment in which an agent executes sequences of account operations.

The environment will support deposits, withdrawals, transfers, and balance checks. Each action will be represented as structured JSON and evaluated using an independent correctness checker.

I will compare six experimental conditions:

1. Baseline execution.
2. Schema validation and retry.
3. Per-step self-verification.
4. Context compaction.
5. Majority voting.
6. A selected combination of scaffolding techniques.

The initial implementation will use deterministic mock agents and controlled errors. This keeps the project entirely free of paid API usage.

## 4. Evaluation

I will measure:

- Step accuracy.
- Error-free prefix length.
- Task success rate.
- 50% execution horizon (H50), where estimable.
- Recovery rate after errors.
- Failure categories.
- Execution latency and computational overhead.

All experimental conditions will use the same task instances and evaluation rules.

## 5. Expected Contribution

The project will provide a controlled comparison of several scaffolding techniques in a sequential execution environment.

It will examine not only whether a technique improves reliability, but also what additional processing it requires.

The project will distinguish infrastructure validation using mock agents from any conclusions about real language models.

## 6. Scope and Constraints

- Maximum episode length: 60 operations.
- Four types of Ledger operations.
- Reproducible tasks and fixed evaluation rules.
- Monetary budget: $0.
- No paid APIs or subscriptions.
- GitHub repository as the primary project output.

## 7. Limitations

Deterministic mock agents cannot fully represent the behavior of real language models. Therefore, mock-agent results will be interpreted as evidence about the experimental framework and controlled error scenarios, not as proof of real-world LLM performance.

A future extension could evaluate a locally available language model if suitable hardware and software are available without spending money.
