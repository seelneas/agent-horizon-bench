import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import csv

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import NoisyMockAgent
from src.ledger.scaffolds.scaffolds import MajorityVotingScaffold
from src.ledger.scaffolds.evaluate import evaluate_episode


SEEDS = range(20)
LENGTHS = [30, 60]
ERROR_PROBABILITY = 0.2


def run_episode(seed, length, condition):
    initial_balances, steps = make_task(seed=seed, length=length)
    env = LedgerEnv(initial_balances, steps)

    if condition == "baseline":
        agent = NoisyMockAgent(
            error_probability=ERROR_PROBABILITY,
            seed=seed * 100,
        )

    elif condition == "majority_voting":
        agents = [
            NoisyMockAgent(
                error_probability=ERROR_PROBABILITY,
                seed=seed * 100 + i,
            )
            for i in range(3)
        ]

        agent = MajorityVotingScaffold(
            agents=agents,
            num_candidates=3,
        )

    else:
        raise ValueError(f"Unknown condition: {condition}")

    results = evaluate_episode(env, agent)

    results["seed"] = seed
    results["length"] = length
    results["condition"] = condition

    if condition == "majority_voting":
        results["vote_count"] = agent.vote_count
        results["tie_count"] = agent.tie_count
    else:
        results["vote_count"] = length
        results["tie_count"] = 0

    return results


def main():
    all_results = []

    for length in LENGTHS:
        for seed in SEEDS:
            for condition in ["baseline", "majority_voting"]:
                result = run_episode(seed, length, condition)
                all_results.append(result)

                print(
                    f"Length={length} | Seed={seed} | "
                    f"Condition={condition} | "
                    f"Accuracy={result['step_accuracy']:.3f} | "
                    f"Success={result['task_success']}"
                )

    output_path = Path("results/voting_results.csv")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=all_results[0].keys(),
        )
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nSaved results to {output_path}")


if __name__ == "__main__":
    main()
