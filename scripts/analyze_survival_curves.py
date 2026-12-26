import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import pandas as pd

df = pd.read_csv("results/combined_experiment_results.csv")

records = []

for (length, condition), group in df.groupby(
    ["length", "condition"]
):
    for step in range(1, length + 1):
        survival = (
            group["error_free_prefix"] >= step
        ).mean()

        records.append({
            "length": length,
            "condition": condition,
            "step": step,
            "survival_probability": survival,
        })

survival_df = pd.DataFrame(records)

survival_df.to_csv(
    "results/survival_curves.csv",
    index=False,
)

print("SURVIVAL PROBABILITY AT SELECTED STEPS\n")

for length in sorted(df["length"].unique()):
    print(f"\nTask length: {length}")

    subset = survival_df[
        (survival_df["length"] == length)
        & (survival_df["step"].isin(
            [1, 5, 10, 20, 30, 40, 50, 60]
        ))
    ]

    print(
        subset.pivot(
            index="step",
            columns="condition",
            values="survival_probability",
        ).round(3).to_string()
    )

print("\nSaved results/survival_curves.csv")
