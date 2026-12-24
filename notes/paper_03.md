## Paper 3 — Yao et al. (2024)
### τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

**Paper:** https://arxiv.org/abs/2406.12045

### 1. Task design

τ-bench evaluates AI agents that interact with users and external tools to complete tasks in realistic environments.

The benchmark includes two main domains:
- Retail.
- Airline.

An agent receives a user request and must interact with available tools while following domain-specific policies.

The environment includes:
- A database representing the current state.
- Tools that allow the agent to interact with the environment.
- Policies that define valid behavior.
- User requests describing the desired outcome.
- An expected goal state used to evaluate the result.

The benchmark focuses on whether the agent successfully completes the requested task, not simply whether its responses sound correct.

### 2. Evaluation

The paper introduces two important evaluation metrics:

**pass@k**

Measures whether at least one successful result occurs among \(k\) attempts.

**pass^k**

Measures whether the agent succeeds consistently across \(k\) attempts.

These metrics capture different aspects of reliability.

An agent might succeed once but fail on other attempts. In that case, pass@k may be high while pass^k is low.

This distinction is important for long-horizon agents because reliability should mean consistent execution, not occasional success.

### 3. What I will reuse

- A simulated environment with a defined state.
- Tool-based interaction.
- Explicit rules governing valid actions.
- An expected final state.
- An exact evaluator that checks the environment state.
- Repeated trials to measure consistency.
- The distinction between occasional success and consistent success.

### 4. What I will change or extend

My project will use a synthetic Ledger environment.

The agent will perform sequential operations such as:
- Checking account balances.
- Transferring money between accounts.
- Updating account states.
- Following operation-specific constraints.

Each action will be represented as structured JSON.

The environment will check whether:
- The JSON action follows the required schema.
- The requested operation is valid.
- The correct accounts are used.
- The account balances are updated correctly.
- The final Ledger state matches the expected state.

I will also use repeated episodes to measure how consistently each scaffold completes tasks.

