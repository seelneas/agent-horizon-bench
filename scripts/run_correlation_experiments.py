import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import csv
import random

from src.ledger.scaffolds.agent import (
    NoisyMockAgent,
    CorrelatedNoisyMockAgent,
)
from src.ledger.scaffolds.scaffolds import MajorityVotingScaffold
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.evaluate import evaluate_episode


SEEDS = range(20)
LENGTHS = [30, 60]
ERROR_PROBABILITY = 0.20
NUM_AGENTS = 3
CORRELATIONS = [0.0, 0.5, 1.0]


def make_shared_errors(seed, length):
    """Generate common error events and error types for each step."""
    rng = random.Random(seed + 10000)

    schedule = {
        step: rng.random() < ERROR_PROBABILITY
        for step in range(length)
    }

    error_types = {
        step: rng.choice([
            "wrong_amount",
            "wrong_account",
            "wrong_type",
        ])
        for step, has_error in schedule.items()
        if has_error
    }

    return schedule, error_types



def make_agents(seed, length, correlation):
    rng = random.Random(seed + 10000)

    shared_mode_schedule = {
        step: rng.random() < correlation
        for step in range(length)
    }

    schedule = {
        step: rng.random() < ERROR_PROBABILITY
        for step in range(length)
    }

    error_types = {
        step: rng.choice([
            "wrong_amount",
            "wrong_account",
            "wrong_type",
        ])
        for step, has_error in schedule.items()
        if has_error
    }

    return [
        CorrelatedNoisyMockAgent(
            error_probability=ERROR_PROBABILITY,
            correlation=correlation,
            seed=seed * 100 + agent_id,
            shared_schedule=schedule,
            shared_error_types=error_types,
            shared_mode_schedule=shared_mode_schedule,
        )
        for agent_id in range(NUM_AGENTS)
    ]



def run_episode(seed, length, condition):
    initial_balances, steps = make_task(seed=seed, length=length)

    if condition == "baseline":
        agent = NoisyMockAgent(
            error_probability=ERROR_PROBABILITY,
            seed=seed,
        )

    elif condition == "majority_independent":
        agents = [
            NoisyMockAgent(
                error_probability=ERROR_PROBABILITY,
                seed=seed * 100 + i,
            )
            for i in range(NUM_AGENTS)
        ]
        agent = MajorityVotingScaffold(agents)

    else:
        correlation = {
            "majority_partial": 0.5,
            "majority_full": 1.0,
        }[condition]

        agents = make_agents(seed, length, correlation)
        agent = MajorityVotingScaffold(agents)

    env = LedgerEnv(initial_balances, steps)
    result = evaluate_episode(env, agent)

    return {
        "seed": seed,
        "length": length,
        "condition": condition,
        "error_probability": ERROR_PROBABILITY,
        "step_accuracy": result["step_accuracy"],
        "task_success": result["task_success"],
        "error_free_prefix": result["error_free_prefix"],
        "latency_seconds": result["latency_seconds"],
    }


def main():
    conditions = [
        "baseline",
        "majority_independent",
        "majority_partial",
        "majority_full",
    ]

    output_path = Path("results/correlation_experiments.csv")
    output_path.parent.mkdir(exist_ok=True)

    rows = []

    for length in LENGTHS:
        for condition in conditions:
            for seed in SEEDS:
                result = run_episode(seed, length, condition)
                rows.append(result)

                print(
                    f"Length={length} | "
                    f"Condition={condition} | "
                    f"Seed={seed} | "
                    f"Accuracy={result['step_accuracy']:.4f} | "
                    f"Success={result['task_success']}"
                )

    with output_path.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=rows[0].keys(),
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nSaved {len(rows)} episodes to {output_path}")


if __name__ == "__main__":
    main()
