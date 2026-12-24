
"""Ledger environment with independent action validation."""

from copy import deepcopy
from dataclasses import asdict

from src.ledger.scaffolds.tasks import Step


class LedgerEnv:
    """Execute and validate sequential Ledger operations."""

    def __init__(self, initial_balances, steps):
        self.initial_balances = deepcopy(initial_balances)
        self.balances = deepcopy(initial_balances)
        self.steps = list(steps)
        self.current_step = 0
        self.errors = []
        self.history = []

    @property
    def done(self):
        return self.current_step >= len(self.steps)

    def expected_action(self):
        """Return the exact action required by the current instruction."""
        if self.done:
            raise RuntimeError("Episode is already complete.")

        step = self.steps[self.current_step]
        action = {"type": step.kind}

        if step.kind == "transfer":
            action.update({
                "from": step.account,
                "to": step.target,
                "amount": step.amount,
            })

        elif step.kind in ("deposit", "withdraw"):
            action.update({
                "account": step.account,
                "amount": step.amount,
            })

        elif step.kind == "balance_check":
            action["account"] = step.account
            action["expected_balance"] = self.balances[step.account]

        return action

    def step(self, action):
        """Validate and execute one agent action."""

        if self.done:
            raise RuntimeError("Episode is already complete.")

        if not isinstance(action, dict):
            return self._record_error("Action must be a dictionary.")

        expected = self.expected_action()

        if action != expected:
            return self._record_error(
                f"Action mismatch. Expected {expected}, got {action}"
            )

        operation = expected["type"]

        if operation == "deposit":
            account = expected["account"]
            self.balances[account] += expected["amount"]

        elif operation == "withdraw":
            account = expected["account"]
            self.balances[account] -= expected["amount"]

        elif operation == "transfer":
            source = expected["from"]
            target = expected["to"]
            amount = expected["amount"]

            self.balances[source] -= amount
            self.balances[target] += amount

        # Balance checks do not modify account balances.

        self.history.append({
            "step": self.current_step + 1,
            "action": deepcopy(action),
            "balances": deepcopy(self.balances),
            "correct": True,
        })

        self.current_step += 1

        return {
            "correct": True,
            "done": self.done,
            "balances": deepcopy(self.balances),
        }

    def _record_error(self, message):
        """Record an invalid action without changing account balances."""

        error = {
            "step": self.current_step + 1,
            "message": message,
        }

        self.errors.append(error)

        self.history.append({
            "step": self.current_step + 1,
            "correct": False,
            "error": message,
            "balances": deepcopy(self.balances),
        })

        # Advance past the failed instruction.
        self.current_step += 1

        return {
            "correct": False,
            "done": self.done,
            "error": message,
            "balances": deepcopy(self.balances),
        }

    def summary(self):
        """Return a summary of the episode."""

        return {
            "total_steps": len(self.steps),
            "processed_steps": self.current_step,
            "successful_steps": sum(
                item["correct"] for item in self.history
            ),
            "error_count": len(self.errors),
            "final_balances": deepcopy(self.balances),
            "errors": deepcopy(self.errors),
        }
