import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd

df = pd.read_csv("results/combined_experiment_results.csv")

summary = (
    df.groupby(["length", "condition"])
    .agg(
        episodes=("task_success", "count"),
        mean_step_accuracy=("step_accuracy", "mean"),
        task_success_rate=("task_success", "mean"),
        mean_error_free_prefix=("error_free_prefix", "mean"),
        mean_errors=("error_count", "mean"),
        mean_latency=("latency_seconds", "mean"),
        mean_retries=("retry_count", "mean"),
        mean_votes=("vote_count", "mean"),
    )
    .reset_index()
)

print("\nCombined Scaffold Experiment Summary\n")
print(summary.to_string(index=False))

output_path = "results/combined_experiment_summary.csv"
summary.to_csv(output_path, index=False)

print(f"\nSaved summary to {output_path}")
