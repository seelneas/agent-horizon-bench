
"""Generate reproducible tasks for the synthetic Ledger environment."""

import random
from dataclasses import dataclass
from typing import Literal


ACCOUNTS = ("A", "B", "C")

OperationType = Literal[
    "deposit",
    "withdraw",
    "transfer",
    "balance_check",
]


@dataclass(frozen=True)
class Step:
    """One instruction in a Ledger task."""

    kind: OperationType
    account: str = ""
    target: str = ""
    amount: int = 0


def make_task(seed: int, length: int = 10):
    """
    Generate a reproducible Ledger task.

    Returns:
        start: Initial account balances.
        steps: A list of Step objects.

    The same seed and length always produce the same task.
    """
    if length <= 0:
        raise ValueError("Task length must be positive.")

    rng = random.Random(seed)

    start = {
        account: rng.randint(100, 300)
        for account in ACCOUNTS
    }

    # Track balances during generation so every generated
    # withdrawal and transfer is affordable.
    balances = start.copy()
    steps = []

    operation_types = [
        "deposit",
        "withdraw",
        "transfer",
        "balance_check",
    ]

    for _ in range(length):
        kind = rng.choice(operation_types)

        if kind == "deposit":
            account = rng.choice(ACCOUNTS)
            amount = rng.randint(10, 60)

            balances[account] += amount

            steps.append(
                Step(
                    kind="deposit",
                    account=account,
                    amount=amount,
                )
            )

        elif kind == "withdraw":
            # Only select accounts with a positive balance.
            eligible = [
                account
                for account in ACCOUNTS
                if balances[account] > 0
            ]

            account = rng.choice(eligible)
            amount = rng.randint(
                1,
                min(60, balances[account]),
            )

            balances[account] -= amount

            steps.append(
                Step(
                    kind="withdraw",
                    account=account,
                    amount=amount,
                )
            )

        elif kind == "transfer":
            eligible_sources = [
                account
                for account in ACCOUNTS
                if balances[account] > 0
            ]

            source = rng.choice(eligible_sources)

            eligible_targets = [
                account
                for account in ACCOUNTS
                if account != source
            ]

            target = rng.choice(eligible_targets)
            amount = rng.randint(
                1,
                min(60, balances[source]),
            )

            balances[source] -= amount
            balances[target] += amount

            steps.append(
                Step(
                    kind="transfer",
                    account=source,
                    target=target,
                    amount=amount,
                )
            )

        else:
            account = rng.choice(ACCOUNTS)

            steps.append(
                Step(
                    kind="balance_check",
                    account=account,
                )
            )

    return start, steps


def instruction(index: int, step: Step) -> str:
    """Convert a structured step into readable instruction text."""

    number = index + 1

    if step.kind == "deposit":
        return (
            f"Instruction {number}: "
            f"Deposit {step.amount} into account {step.account}."
        )

    if step.kind == "withdraw":
        return (
            f"Instruction {number}: "
            f"Withdraw {step.amount} from account {step.account}."
        )

    if step.kind == "transfer":
        return (
            f"Instruction {number}: "
            f"Transfer {step.amount} from account {step.account} "
            f"to account {step.target}."
        )

    if step.kind == "balance_check":
        return (
            f"Instruction {number}: "
            f"Check the balance of account {step.account}."
        )

    raise ValueError(f"Unknown operation type: {step.kind}")


def print_task(seed: int, length: int = 10) -> None:
    """Print a generated task in a readable format."""

    start, steps = make_task(seed, length)

    print(f"Task seed: {seed}")
    print(f"Initial balances: {start}")
    print()

    for index, step in enumerate(steps):
        print(instruction(index, step))
