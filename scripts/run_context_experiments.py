import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    
"""Run multi-seed context compaction experiments."""

import csv
from pathlib import Path

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import ContextAwareMockAgent
from src.ledger.scaffolds.context import ExecutionContext
from src.ledger.scaffolds.evaluate import evaluate_episode


SEEDS = [0, 1, 2, 3, 4]
TASK_LENGTHS = [30, 60]

CONDITIONS = {
    "full_history": None,
    "compact_every_10": 10,
}


def run_experiment(seed, length, condition, compact_every):
    initial_balances, steps = make_task(
        seed=seed,
        length=length,
    )

    env = LedgerEnv(initial_balances, steps)
    agent = ContextAwareMockAgent()

    context = ExecutionContext(
        initial_balances,
        compact_every=compact_every,
    )

    results = evaluate_episode(
        env,
        agent,
        context_manager=context,
    )

    return {
        "seed": seed,
        "task_length": length,
        "condition": condition,
        "successful_steps": results["successful_steps"],
        "error_count": results["error_count"],
        "step_accuracy": results["step_accuracy"],
        "error_free_prefix": results["error_free_prefix"],
        "task_success": results["task_success"],
        "context_compactions": results["context_compactions"],
        "mean_context_size": results["mean_context_size"],
        "max_context_size": results["max_context_size"],
        "latency_seconds": results["latency_seconds"],
        "final_balances": str(results["final_balances"]),
    }


def main():
    all_results = []

    for length in TASK_LENGTHS:
        for seed in SEEDS:
            for condition, compact_every in CONDITIONS.items():
                result = run_experiment(
                    seed,
                    length,
                    condition,
                    compact_every,
                )

                all_results.append(result)

                print(
                    f"Length={length} | Seed={seed} | "
                    f"Condition={condition} | "
                    f"Accuracy={result['step_accuracy']:.3f} | "
                    f"Max context={result['max_context_size']}"
                )

    output_dir = Path("results")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "context_compaction_results.csv"

    with output_file.open("w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=all_results[0].keys(),
        )
        writer.writeheader()
        writer.writerows(all_results)

    print("\nExperiment completed.")
    print(f"Total runs: {len(all_results)}")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()
