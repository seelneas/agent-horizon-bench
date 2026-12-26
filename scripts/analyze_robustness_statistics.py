import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd

df = pd.read_csv(
    "results/error_probability_experiments.csv"
)

TARGET = "voting_verification"
COMPARISONS = [
    "baseline",
    "majority_voting",
    "verification",
]

METRICS = [
    "step_accuracy",
    "task_success",
    "error_free_prefix",
]

BOOTSTRAPS = 10000
PERMUTATIONS = 20000

rng = np.random.default_rng(42)


def paired_statistics(target, comparison):
    differences = (
        np.asarray(target, dtype=float)
        - np.asarray(comparison, dtype=float)
    )
    n = len(differences)

    observed = differences.mean()

    bootstrap_indices = rng.integers(
        0, n, size=(BOOTSTRAPS, n)
    )
    bootstrap_means = differences[bootstrap_indices].mean(axis=1)

    ci_low, ci_high = np.percentile(
        bootstrap_means, [2.5, 97.5]
    )

    signs = rng.choice(
        [-1, 1], size=(PERMUTATIONS, n)
    )
    permuted_means = (
        differences[None, :] * signs
    ).mean(axis=1)

    p_value = (
        np.sum(np.abs(permuted_means) >= abs(observed))
        + 1
    ) / (PERMUTATIONS + 1)

    return observed, ci_low, ci_high, p_value


rows = []

for probability in sorted(df["error_probability"].unique()):
    for length in sorted(df["length"].unique()):

        subset = df[
            (df["error_probability"] == probability)
            & (df["length"] == length)
        ]

        for comparison in COMPARISONS:

            for metric in METRICS:

                pivot = subset.pivot(
                    index="seed",
                    columns="condition",
                    values=metric,
                )

                difference, low, high, p = paired_statistics(
                    pivot[TARGET],
                    pivot[comparison],
                )

                rows.append({
                    "error_probability": probability,
                    "length": length,
                    "comparison": f"{TARGET} vs {comparison}",
                    "metric": metric,
                    "mean_improvement": difference,
                    "ci_low": low,
                    "ci_high": high,
                    "p_value": p,
                })

results = pd.DataFrame(rows)


# Holm-Bonferroni correction across all statistical tests
def holm_correction(p_values):
    p_values = np.asarray(p_values, dtype=float)
    n = len(p_values)

    order = np.argsort(p_values)
    adjusted = np.empty(n)

    sorted_p = p_values[order]
    sorted_adjusted = np.maximum.accumulate(
        (n - np.arange(n)) * sorted_p
    )

    sorted_adjusted = np.minimum(sorted_adjusted, 1.0)
    adjusted[order] = sorted_adjusted

    return adjusted


results["holm_adjusted_p"] = holm_correction(
    results["p_value"].values
)


results.to_csv(
    "results/robustness_statistical_analysis.csv",
    index=False,
)

print("\nROBUSTNESS STATISTICAL ANALYSIS\n")
print(results.round(5).to_string(index=False))

print("\nSaved results/robustness_statistical_analysis.csv")
