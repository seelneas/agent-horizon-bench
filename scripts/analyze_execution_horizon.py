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
        episodes=("seed", "count"),
        mean_horizon=("error_free_prefix", "mean"),
        median_horizon=("error_free_prefix", "median"),
        max_horizon=("error_free_prefix", "max"),
        full_success_rate=("task_success", "mean"),
    )
    .reset_index()
)

summary["full_success_rate"] *= 100

print("\nEXECUTION HORIZON ANALYSIS\n")
print(summary.to_string(index=False))

summary.to_csv(
    "results/execution_horizon_summary.csv",
    index=False,
)

print("\nSaved results/execution_horizon_summary.csv")
