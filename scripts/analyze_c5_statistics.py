import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd

df = pd.read_csv("results/combined_experiment_results.csv")

rng = np.random.default_rng(42)

N_BOOTSTRAP = 10000
N_PERMUTATIONS = 20000


def paired_analysis(group, length, comparison):
    pivot = group.pivot(
        index="seed",
        columns="condition",
        values="step_accuracy",
    )

    differences = (
        pivot["combined"] - pivot[comparison]
    ).dropna().to_numpy()

    observed = differences.mean()

    bootstrap_means = np.array([
        rng.choice(
            differences,
            size=len(differences),
            replace=True,
        ).mean()
        for _ in range(N_BOOTSTRAP)
    ])

    lower, upper = np.percentile(
        bootstrap_means,
        [2.5, 97.5],
    )

    signs = rng.choice(
        [-1, 1],
        size=(N_PERMUTATIONS, len(differences)),
    )

    permuted_means = (
        signs * differences
    ).mean(axis=1)

    p_value = (
        np.sum(np.abs(permuted_means) >= abs(observed)) + 1
    ) / (N_PERMUTATIONS + 1)

    print(f"\nLength: {length}")
    print(f"Comparison: Combined vs {comparison}")
    print(f"Paired seeds: {len(differences)}")
    print(f"Mean accuracy improvement: {observed * 100:.2f} pp")
    print(
        f"95% bootstrap CI: "
        f"[{lower * 100:.2f}, {upper * 100:.2f}]"
    )
    print(f"Permutation p-value: {p_value:.5f}")


for length, group in df.groupby("length"):
    paired_analysis(group, length, "verification")
    paired_analysis(group, length, "majority_voting")
