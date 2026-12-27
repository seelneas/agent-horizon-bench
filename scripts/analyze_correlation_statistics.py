import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd


INPUT = Path("results/correlation_experiments.csv")
OUTPUT = Path("results/correlation_statistics.csv")

df = pd.read_csv(INPUT)

BOOTSTRAPS = 10000
PERMUTATIONS = 20000

comparisons = [
    ("majority_independent", "majority_partial"),
    ("majority_independent", "majority_full"),
    ("majority_independent", "baseline"),
]

rng = np.random.default_rng(42)


def paired_test(a, b):
    differences = np.asarray(a) - np.asarray(b)
    n = len(differences)

    observed = differences.mean()

    bootstrap_means = np.array([
        rng.choice(differences, size=n, replace=True).mean()
        for _ in range(BOOTSTRAPS)
    ])

    ci_low, ci_high = np.percentile(
        bootstrap_means, [2.5, 97.5]
    )

    signs = rng.choice(
        [-1, 1],
        size=(PERMUTATIONS, n)
    )

    permuted_means = (
        signs * differences
    ).mean(axis=1)

    p_value = (
        np.sum(np.abs(permuted_means) >= abs(observed)) + 1
    ) / (PERMUTATIONS + 1)

    return observed, ci_low, ci_high, p_value


def holm_correction(p_values):
    p_values = np.asarray(p_values)
    n = len(p_values)

    order = np.argsort(p_values)
    sorted_p = p_values[order]

    adjusted = np.maximum.accumulate(
        (n - np.arange(n)) * sorted_p
    )
    adjusted = np.minimum(adjusted, 1.0)

    result = np.empty(n)
    result[order] = adjusted

    return result


results = []

for length in [30, 60]:
    subset = df[df["length"] == length]

    for condition_a, condition_b in comparisons:
        a = (
            subset[subset["condition"] == condition_a]
            .sort_values("seed")
        )

        b = (
            subset[subset["condition"] == condition_b]
            .sort_values("seed")
        )

        assert list(a["seed"]) == list(b["seed"])

        difference, low, high, p_value = paired_test(
            a["step_accuracy"].values,
            b["step_accuracy"].values,
        )

        results.append({
            "length": length,
            "comparison": f"{condition_a} vs {condition_b}",
            "mean_improvement_pp": difference * 100,
            "ci_low_pp": low * 100,
            "ci_high_pp": high * 100,
            "p_value": p_value,
        })

results_df = pd.DataFrame(results)

results_df["holm_p_value"] = holm_correction(
    results_df["p_value"].values
)

results_df["significant"] = (
    results_df["holm_p_value"] < 0.05
)

results_df.to_csv(OUTPUT, index=False)

print("\nCORRELATION STATISTICAL ANALYSIS\n")
print(results_df.to_string(index=False))

print(f"\nSaved results to {OUTPUT}")
