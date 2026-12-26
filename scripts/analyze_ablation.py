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
        accuracy=("step_accuracy", "mean"),
        task_success=("task_success", "mean"),
        mean_horizon=("error_free_prefix", "mean"),
        mean_retries=("retry_count", "mean"),
        mean_votes=("vote_count", "mean"),
        validation_failures=("validation_failures", "mean"),
        verification_failures=("verification_failures", "mean"),
    )
    .reset_index()
)

summary.to_csv(
    "results/ablation_summary.csv",
    index=False,
)

print("\nABLATION SUMMARY\n")
print(summary.round(4).to_string(index=False))

print("\nPAIRED COMPARISON: C5 vs VOTING + VERIFICATION")

for length in [30, 60]:
    subset = df[df["length"] == length]

    pivot = subset.pivot(
        index="seed",
        columns="condition",
        values="step_accuracy",
    )

    differences = (
        pivot["combined"] - pivot["voting_verification"]
    )

    print(f"\nLength: {length}")
    print("Mean accuracy difference:",
          round(differences.mean() * 100, 4), "pp")
    print("Identical across all seeds:",
          bool((differences == 0).all()))

print("\nSaved results/ablation_summary.csv")
