
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import pandas as pd

df = pd.read_csv(
    "results/error_probability_experiments.csv"
)

summary = (
    df.groupby(
        ["error_probability", "length", "condition"]
    )
    .agg(
        episodes=("seed", "count"),
        accuracy=("step_accuracy", "mean"),
        task_success=("task_success", "mean"),
        mean_horizon=("error_free_prefix", "mean"),
        mean_retries=("retry_count", "mean"),
        mean_votes=("vote_count", "mean"),
    )
    .reset_index()
)

summary.to_csv(
    "results/error_probability_summary.csv",
    index=False,
)

print("\nROBUSTNESS EXPERIMENT SUMMARY\n")
print(summary.round(4).to_string(index=False))

print("\nSAVED: results/error_probability_summary.csv")
