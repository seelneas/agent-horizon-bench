from collections import Counter
from copy import deepcopy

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


class MajorityVotingScaffold:
    """Select the most frequently generated candidate action."""

    def __init__(self, agents, num_candidates=3):
        if len(agents) < num_candidates:
            raise ValueError("Not enough agents for the requested candidates.")

        self.agents = agents
        self.num_candidates = num_candidates
        self.vote_count = 0
        self.tie_count = 0

    def act(self, step, balances, step_index):
        candidates = []

        for agent in self.agents[:self.num_candidates]:
            action = agent.act(
                step,
                balances.copy(),
                step_index,
            )
            candidates.append(action)

        self.vote_count += len(candidates)

        # Convert actions into comparable representations.
        counts = Counter(
            repr(sorted(action.items())) if isinstance(action, dict)
            else repr(action)
            for action in candidates
        )

        highest_votes = max(counts.values())
        winners = [
            action_key
            for action_key, count in counts.items()
            if count == highest_votes
        ]

        if len(winners) > 1:
            self.tie_count += 1

        # Deterministic tie-breaking: choose the first candidate
        # among those receiving the highest number of votes.
        for candidate in candidates:
            key = (
                repr(sorted(candidate.items()))
                if isinstance(candidate, dict)
                else repr(candidate)
            )
            if key in winners:
                return deepcopy(candidate)


class CombinedScaffold:
    """Combine majority voting, schema validation, and verification."""

    def __init__(
        self,
        agents,
        num_candidates=3,
        max_retries=1,
    ):
        if len(agents) < num_candidates:
            raise ValueError("Not enough agents for the requested candidates.")

        self.voting = MajorityVotingScaffold(
            agents=agents,
            num_candidates=num_candidates,
        )

        self.max_retries = max_retries
        self.validation_failures = 0
        self.verification_failures = 0
        self.retry_count = 0

    def act(self, step, balances, step_index):
        expected_schema = derive_expected_action(step, balances)
        last_action = None

        for attempt in range(self.max_retries + 1):
            action = self.voting.act(
                step,
                balances,
                step_index,
            )

            last_action = action

            if not validate_action(action, expected_schema):
                self.validation_failures += 1

            elif not verify_action(action, step, balances):
                self.verification_failures += 1

            else:
                return action

            if attempt < self.max_retries:
                self.retry_count += 1

        return last_action


class VotingVerificationScaffold:
    """Combine majority voting with semantic verification and retry."""

    def __init__(
        self,
        agents,
        num_candidates=3,
        max_retries=1,
    ):
        if len(agents) < num_candidates:
            raise ValueError("Not enough agents for the requested candidates.")

        self.voting = MajorityVotingScaffold(
            agents=agents,
            num_candidates=num_candidates,
        )

        self.max_retries = max_retries
        self.verification_failures = 0
        self.retry_count = 0

    def act(self, step, balances, step_index):
        last_action = None

        for attempt in range(self.max_retries + 1):
            action = self.voting.act(
                step,
                balances,
                step_index,
            )

            last_action = action

            if verify_action(action, step, balances):
                return action

            self.verification_failures += 1

            if attempt < self.max_retries:
                self.retry_count += 1

        return last_action
