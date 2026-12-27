import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd

INPUT = Path("results/correlation_experiments.csv")
OUTPUT = Path("results/correlation_summary.csv")

df = pd.read_csv(INPUT)

summary = (
    df.groupby(["length", "condition"])
    .agg(
        mean_accuracy=("step_accuracy", "mean"),
        std_accuracy=("step_accuracy", "std"),
        task_success_rate=("task_success", "mean"),
        mean_error_free_prefix=("error_free_prefix", "mean"),
        mean_latency=("latency_seconds", "mean"),
        episodes=("seed", "count"),
    )
    .reset_index()
)

summary["mean_accuracy_pct"] = (
    summary["mean_accuracy"] * 100
)

summary["task_success_pct"] = (
    summary["task_success_rate"] * 100
)

summary.to_csv(OUTPUT, index=False)

print("\nCORRELATION EXPERIMENT SUMMARY\n")
print(
    summary[
        [
            "length",
            "condition",
            "mean_accuracy_pct",
            "std_accuracy",
            "task_success_pct",
            "mean_error_free_prefix",
            "episodes",
        ]
    ].to_string(index=False)
)

print(f"\nSaved summary to {OUTPUT}")
