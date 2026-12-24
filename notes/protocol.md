

# Experimental Protocol

## 1. Research Question

Which scaffolding techniques extend the reliable execution horizon of a fixed agent in a sequential Ledger environment, and what computational overhead do they introduce?

## 2. Budget Constraint

- Total monetary budget: **$0**.
- No paid model APIs.
- No subscriptions or paid services.
- All initial experiments use locally executed deterministic mock agents.
- Measure execution time and processing overhead where possible.
- Do not estimate or report hypothetical API spending as actual project cost.

## 3. Environment

- Environment: Synthetic Ledger.
- Maximum episode length: 60 operations.
- Operation types: deposit, withdrawal, transfer, and balance check.
- Each action must follow the specified JSON schema.
- An independent checker evaluates every action.

## 4. Experimental Conditions

The following conditions will be compared:

| ID | Condition | Description |
|---|---|---|
| C0 | Baseline | Agent acts without additional scaffolding. |
| C1 | Validation | Validate action schema and retry invalid outputs. |
| C2 | Verification | Independently re-derive and check the expected action. |
| C3 | Compaction | Summarize relevant history every 10 operations. |
| C4 | Voting | Generate three candidate actions and select the majority. |
| C5 | Combination | Combine selected scaffolds based on development results. |

The combination condition will be selected using development results, not test results.

## 5. Agent Setup

Initial experiments will use deterministic mock agents.

The mock agents will support controlled behavior, including:

- Correct actions.
- Invalid JSON or malformed actions.
- Incorrect operation types.
- Incorrect account selection.
- Incorrect amounts.
- Errors after a specified number of successful steps.

This allows the environment and scaffolding mechanisms to be tested without paid model access.

Results from mock agents will be described as controlled simulations, not as evidence of real LLM performance.

## 6. Task Design

- Maximum task length: 60 operations.
- Development seeds: 1000–1049.
- Test seeds: 0–39.
- Every experimental condition receives the same test tasks.
- Development tasks may be used to debug and select the combination scaffold.
- Test tasks must not be used to tune the scaffolds.

Tasks should include all four instruction types and repeated references to previously used accounts.

## 7. Execution Rules

- Each episode is evaluated in operation order.
- The agent is not stopped after its first error.
- An episode stops after eight errors or when all operations are completed.
- Every operation is checked against the expected state.
- The first incorrect action and subsequent errors are recorded.
- All conditions use the same environment and correctness checker.

## 8. Evaluation Metrics

The main metrics are:

1. **Step accuracy:** Fraction of correct actions.
2. **Error-free prefix length:** Number of consecutive correct operations before the first error.
3. **Task success rate:** Fraction of episodes with no errors up to a specified length.
4. **H50:** The task length at which the estimated probability of error-free execution reaches 50%, when the available results support this estimate.
5. **Failure categories:** Distribution of different error types.
6. **Recovery rate:** Fraction of errors followed by a correct action on the next operation.
7. **Execution latency:** Time required to process actions.
8. **Processing overhead:** Additional work caused by each scaffold.

Monetary cost will remain $0 and will be reported separately from computational overhead.

## 9. Experimental Fairness

- Use identical task instances across conditions.
- Keep initial account balances identical.
- Keep the environment checker unchanged.
- Record configuration and random seeds.
- Do not change test tasks after experiments begin.
- Report unsuccessful and negative results.

## 10. Combination Selection Rule

The combination scaffold will be chosen using development results.

The selection will consider:

- Improvement in error-free execution.
- Reduction in failure frequency.
- Additional processing time.
- Implementation complexity.

The selected combination will be frozen before evaluating the test tasks.

## 11. Limitations

The initial mock-agent experiments evaluate the correctness of the environment, harness, and scaffolding implementations.

They cannot establish that the same improvements will occur with real language models.

Any conclusions will clearly distinguish between:

- Results from deterministic mock agents.
- Results from any future local language-model experiments, if feasible.

## 12. Reproducibility

The project will record:

- Configuration files.
- Random seeds.
- Task definitions.
- Agent behavior settings.
- Scaffold settings.
- Raw execution records.
- Evaluation scripts.
- Final results.

The protocol will be committed to Git before the main experiments begin.

