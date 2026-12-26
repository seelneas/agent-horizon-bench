import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import csv

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import NoisyMockAgent
from src.ledger.scaffolds.scaffolds import (
    ValidationScaffold,
    VerificationScaffold,
    MajorityVotingScaffold,
    CombinedScaffold,
    VotingVerificationScaffold,
)
from src.ledger.scaffolds.evaluate import evaluate_episode


SEEDS = range(20)
LENGTHS = [30, 60]
ERROR_PROBABILITY = 0.2
NUM_CANDIDATES = 3
MAX_RETRIES = 1



def make_agents(seed, count=1, error_probability=ERROR_PROBABILITY):
    return [
        NoisyMockAgent(
            error_probability=error_probability,
            seed=seed * 100 + i,
        )
        for i in range(count)
    ]



def run_episode(seed, length, condition, error_probability=ERROR_PROBABILITY):
    initial_balances, steps = make_task(seed=seed, length=length)
    env = LedgerEnv(initial_balances, steps)

    agents = make_agents(
    seed,
    NUM_CANDIDATES if condition in (
        "majority_voting",
        "voting_verification",
        "combined",
    ) else 1,
    error_probability=error_probability,
)

    if condition == "baseline":
        agent = agents[0]


    elif condition == "validation":
        agent = ValidationScaffold(
            agents[0],
            max_retries=MAX_RETRIES,
        )

    elif condition == "verification":
        agent = VerificationScaffold(
            agents[0],
            max_retries=MAX_RETRIES,
        )

    elif condition == "majority_voting":
        agent = MajorityVotingScaffold(
            agents,
            num_candidates=NUM_CANDIDATES,
        )
    elif condition == "voting_verification":
        agent = VotingVerificationScaffold(
            agents,
            num_candidates=NUM_CANDIDATES,
            max_retries=MAX_RETRIES,
        )
    elif condition == "combined":
        agent = CombinedScaffold(
            agents,
            num_candidates=NUM_CANDIDATES,
            max_retries=MAX_RETRIES,
        )

    else:
        raise ValueError(f"Unknown condition: {condition}")

    results = evaluate_episode(env, agent)

    results.update({
        "seed": seed,
        "length": length,
        "condition": condition,
        "retry_count": getattr(agent, "retry_count", 0),
        "validation_failures": getattr(
            agent, "validation_failures", 0
        ),
        "verification_failures": getattr(
            agent, "verification_failures", 0
        ),
        "vote_count": getattr(
    agent,
    "vote_count",
    getattr(
        getattr(agent, "voting", None),
        "vote_count",
        length if condition == "baseline" else 0,
        ),
    ),
    "tie_count": getattr(
        agent,
        "tie_count",
        getattr(
            getattr(agent, "voting", None),
            "tie_count",
            0,
        ),
),
    })

    return results



def main():
    all_results = []

    error_probabilities = [0.05, 0.10, 0.20, 0.30]

    conditions = [
        "baseline",
        "validation",
        "verification",
        "majority_voting",
        "voting_verification",
        "combined",
    ]

    for error_probability in error_probabilities:
        for length in LENGTHS:
            for seed in SEEDS:
                for condition in conditions:
                    result = run_episode(
                        seed,
                        length,
                        condition,
                        error_probability=error_probability,
                    )

                    result["error_probability"] = error_probability
                    all_results.append(result)

                    print(
                        f"Noise={error_probability:.2f} | "
                        f"Length={length} | Seed={seed} | "
                        f"Condition={condition} | "
                        f"Accuracy={result['step_accuracy']:.3f} | "
                        f"Success={result['task_success']}"
                    )

    output_path = Path(
        "results/error_probability_experiments.csv"
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=all_results[0].keys(),
        )
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\nTotal episodes: {len(all_results)}")
    print(f"Saved results to {output_path}")


if __name__ == "__main__":
    main()
