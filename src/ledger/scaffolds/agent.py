
"""Deterministic mock agent for controlled experiments."""

from copy import deepcopy


class MockAgent:
    """
    A deterministic agent that can introduce controlled errors.

    error_steps uses zero-based indices.
    Example: {2, 5} introduces errors at operations 3 and 6.
    """

    def __init__(self, error_steps=None, error_type="wrong_amount"):
        self.error_steps = set(error_steps or [])
        self.error_type = error_type

    def act(self, expected_action, step_index):
        """Generate an action for the current instruction."""

        action = deepcopy(expected_action)

        if step_index not in self.error_steps:
            return action

        if self.error_type == "wrong_amount":
            if "amount" in action:
                action["amount"] += 1
            elif "expected_balance" in action:
                action["expected_balance"] += 1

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
            action["type"] = "invalid_operation"

        else:
            raise ValueError(
                f"Unsupported error type: {self.error_type}"
            )

        return action
