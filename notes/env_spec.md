# Ledger Environment Specification

## 1. Purpose

The Ledger environment is a controlled sequential task designed to evaluate how reliably an agent executes multiple operations.

The agent receives a sequence of account instructions and must produce one structured JSON action for each instruction.

The environment checks every action against the expected operation and current account state.

## 2. Environment State

Each episode contains:

- A set of named accounts.
- An initial balance for each account.
- A sequence of instructions.
- The current operation index.
- A record of completed operations.

All account balances must remain non-negative.

## 3. Supported Operations

The environment supports four operation types:

| Operation | Description | Example |
|---|---|---|
| Deposit | Add money to an account. | Deposit 50 into account A. |
| Withdrawal | Remove money from an account. | Withdraw 20 from account A. |
| Transfer | Move money between two accounts. | Transfer 30 from A to B. |
| Balance check | Report an account's current balance. | Check the balance of account A. |

A balance check does not modify the account state.

## 4. Agent Action Format

The agent must return one JSON action per instruction.

### Deposit

    {
      "type": "deposit",
      "account": "A",
      "amount": 50
    }

### Withdrawal

    {
      "type": "withdraw",
      "account": "A",
      "amount": 20
    }

### Transfer

    {
      "type": "transfer",
      "from": "A",
      "to": "B",
      "amount": 30
    }

### Balance check

    {
      "type": "balance_check",
      "account": "A"
    }

The action must contain the correct operation type, account identifiers, and amount where applicable.

## 5. Execution Rules

1. Operations are executed in their given order.
2. Each instruction requires exactly one action.
3. The action must match the current instruction.
4. Account balances must never become negative.
5. A transfer decreases the source balance and increases the destination balance by the same amount.
6. A balance check does not change any balance.
7. An invalid action is recorded as an execution error.
8. The environment records the first incorrect action and the error category.

## 6. Correctness Checking

The environment maintains an expected state independently of the agent.

For every operation, it checks:

- Correct operation type.
- Correct account selection.
- Correct amount.
- Correct resulting account balances.
- Correct balance-check result.

An action is considered correct only when all applicable checks pass.

## 7. Episode Lengths

The initial experiments will use task lengths of:

- 5 operations for basic testing.
- 10 operations for initial task generation and validation.
- 20 operations for intermediate evaluation.
- 40 operations for longer-horizon evaluation.
- 60 operations for the longest evaluation.

The same task instances will be used across scaffold conditions wherever possible.

## 8. Experimental Controls

To ensure fair comparisons:

- Every scaffold receives the same task instructions.
- Initial account balances remain identical across conditions.
- Operation order remains unchanged.
- The correctness checker is identical across conditions.
- Each condition is evaluated on the same task instances.
- No scaffold receives access to hidden expected actions.

## 9. Failure Categories

Errors will be classified as:

- Invalid JSON or malformed output.
- Incorrect operation type.
- Incorrect account selection.
- Incorrect amount.
- Invalid transfer.
- Incorrect balance-check result.
- Missing or repeated action.

## 10. Zero-Cost Constraint

All initial development and experiments will use deterministic, locally executed agent logic.

No paid API calls or subscriptions will be used.

Monetary experiment cost must remain $0.

Computational overhead, including execution time and additional processing, will still be measured where applicable.

## 11. Initial Validation

Before implementing the full experiment, I will:

1. Create five tasks containing 10 operations each.
2. Manually calculate the expected results for at least one task.
3. Test deposits, withdrawals, transfers, and balance checks.
4. Include repeated operations on the same account.
5. Include a balance check that does not modify state.
6. Verify that the environment detects deliberately incorrect actions.

