
"""Scaffolding techniques for Ledger agents."""

from src.ledger.scaffolds.verifier import (
    verify_action,
    derive_expected_action,
)


def validate_action(action, expected):
    """Validate action structure and data types."""

    if not isinstance(action, dict):
        return False

    if set(action.keys()) != set(expected.keys()):
        return False

    for key, expected_value in expected.items():
        if type(action[key]) is not type(expected_value):
            return False

    return True


class ValidationScaffold:
    """Validate an action and retry invalid outputs."""

    def __init__(self, agent, max_retries=1):
        self.agent = agent
        self.max_retries = max_retries
        self.retry_count = 0
        self.validation_failures = 0

    def act(self, step, balances, step_index):
        expected_schema = derive_expected_action(step, balances)
        last_action = None

        for attempt in range(self.max_retries + 1):
            action = self.agent.act(
                step,
                balances.copy(),
                step_index,
            )

            last_action = action

            if validate_action(action, expected_schema):
                return action

            self.validation_failures += 1

            if attempt < self.max_retries:
                self.retry_count += 1

        return last_action


class VerificationScaffold:
    """Verify candidate actions and retry incorrect ones."""

    def __init__(self, agent, max_retries=1):
        self.agent = agent
        self.max_retries = max_retries
        self.retry_count = 0
        self.verification_failures = 0

    def act(self, step, balances, step_index):
        last_action = None

        for attempt in range(self.max_retries + 1):
            action = self.agent.act(
                step,
                balances.copy(),
                step_index,
            )

            last_action = action

            if verify_action(action, step, balances):
                return action

            self.verification_failures += 1

            if attempt < self.max_retries:
                self.retry_count += 1

        return last_action
