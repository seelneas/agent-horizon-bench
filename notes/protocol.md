# Research Protocol

## 1. Research question

How do different scaffolding interventions affect the reliability, execution horizon, and cost of long-horizon LLM agents?

## 2. Research environment

Ledger is a simulated banking environment where an agent receives instructions to perform account transfers.

Each episode contains up to 60 sequential instructions. The environment maintains the account balances and checks the agent's actions against the correct expected actions.

## 3. Experimental conditions

The initial experiment will compare:

1. Baseline: The agent receives the current instruction and conversation history.
2. Validation and retry: Invalid actions are checked and retried.
3. Self-verification: The agent independently checks its proposed action.
4. Compaction: The agent periodically summarizes earlier history.
5. Majority voting: Multiple candidate actions are generated and the most common action is selected.

## 4. Evaluation

The primary metric is the error-free prefix length: the number of consecutive steps completed correctly from the beginning of an episode.

Secondary metrics include:

- Step accuracy.
- Cost per episode.
- Latency per episode.
- Error-free steps per dollar.
- Accuracy after earlier mistakes.
- First-error categories.

## 5. Experimental design

All conditions will use the same task instances for paired comparisons.

Development seeds: 1000–1049.

Test seeds: 0–39.

The test set will not be used to tune prompts or select experimental settings.

Episodes will stop after eight errors to control cost.

## 6. Reproducibility

Every run will record its model version, configuration, task seed, actions, correctness, token usage, latency, and cost.

The experiment will be reproducible from saved logs without requiring new model calls.

## 7. Research integrity

The hypotheses are predictions to test, not conclusions to assume.

Results will be reported with uncertainty intervals, and unsuccessful or inconclusive hypotheses will be reported honestly.
