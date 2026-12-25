
"""Mock agents that act from public task information."""

from copy import deepcopy
import random



def action_from_public_input(step, balances):
    """Construct an action using only the public instruction and balances."""
    if step.kind == "deposit":
        return {
            "type": "deposit",
            "account": step.account,
            "amount": step.amount,
        }

    if step.kind == "withdraw":
        return {
            "type": "withdraw",
            "account": step.account,
            "amount": step.amount,
        }

    if step.kind == "transfer":
        return {
            "type": "transfer",
            "from": step.account,
            "to": step.target,
            "amount": step.amount,
        }

    if step.kind == "balance_check":
        return {
            "type": "balance_check",
            "account": step.account,
            "expected_balance": balances[step.account],
        }

    raise ValueError(f"Unknown step kind: {step.kind}")


class MockAgent:
    """Produces actions from public instructions, with optional injected errors."""

    def __init__(self, error_steps=None, error_type="wrong_amount"):
        self.error_steps = set(error_steps or [])
        self.error_type = error_type

    def act(self, step, balances, step_index):
        action = action_from_public_input(step, balances)

        if step_index in self.error_steps:
            action = self.inject_error(action)

        return action

    def inject_error(self, action):
        action = deepcopy(action)

        if self.error_type == "wrong_amount":
            if "amount" in action:
                action["amount"] += 1

        elif self.error_type == "wrong_account":
            if "account" in action:
                action["account"] = (
                    "B" if action["account"] != "B" else "A"
                )
            elif "from" in action:
                action["from"] = (
                    "B" if action["from"] != "B" else "A"
                )

        elif self.error_type == "wrong_type":
            action["type"] = "invalid"

        else:
            raise ValueError(f"Unknown error type: {self.error_type}")

        return action



class RetryAwareMockAgent:
    """Injects a first-attempt error, then returns a valid action."""

    def __init__(
        self,
        error_steps=None,
        malformed_steps=None,
        error_type="wrong_amount",
    ):
        self.error_steps = set(error_steps or [])
        self.malformed_steps = set(malformed_steps or [])
        self.error_type = error_type
        self.attempts = {}

    def act(self, step, balances, step_index):
        attempt = self.attempts.get(step_index, 0)
        self.attempts[step_index] = attempt + 1

        action = action_from_public_input(step, balances)

        if attempt == 0 and step_index in self.malformed_steps:
            # Remove a required field to create a schema error.
            action.pop(next(iter(action)))

        elif attempt == 0 and step_index in self.error_steps:
            # Inject a semantic error.
            helper = MockAgent(error_type=self.error_type)
            action = helper.inject_error(action)

        return action



class ContextAwareMockAgent:
    """Mock agent that receives public execution context."""

    def __init__(self, error_steps=None, error_type="wrong_amount"):
        self.error_steps = set(error_steps or [])
        self.error_type = error_type
        self.context_sizes = []

    def act(self, step, balances, step_index, context):
        # Record the amount of context received at each step.
        context_size = (
            len(context["recent_history"])
            + (1 if context["summary"] is not None else 0)
        )
        self.context_sizes.append(context_size)

        action = action_from_public_input(step, balances)

        if step_index in self.error_steps:
            helper = MockAgent(error_type=self.error_type)
            action = helper.inject_error(action)

        return action

class NoisyMockAgent:
    """Mock agent that produces independently sampled action errors."""

    def __init__(self, error_probability=0.2, seed=42):
        self.error_probability = error_probability
        self.rng = random.Random(seed)

    def act(self, step, balances, step_index):
        action = action_from_public_input(step, balances)

        if self.rng.random() < self.error_probability:
            error_type = self.rng.choice([
                "wrong_amount",
                "wrong_account",
                "wrong_type",
            ])

            helper = MockAgent(error_type=error_type)
            action = helper.inject_error(action)

        return action

