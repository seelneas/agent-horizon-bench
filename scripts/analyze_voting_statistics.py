import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    
import numpy as np
import pandas as pd

df = pd.read_csv("results/voting_results.csv")

rng = np.random.default_rng(42)
N_BOOTSTRAP = 10000
N_PERMUTATIONS = 20000


def analyze_length(group, length):
    baseline = (
        group[group["condition"] == "baseline"]
        .set_index("seed")
        .sort_index()
    )

    voting = (
        group[group["condition"] == "majority_voting"]
        .set_index("seed")
        .sort_index()
    )

    common_seeds = baseline.index.intersection(voting.index)

    differences = (
        voting.loc[common_seeds, "step_accuracy"].to_numpy()
        - baseline.loc[common_seeds, "step_accuracy"].to_numpy()
    )

    observed = differences.mean()

    # Bootstrap confidence interval for paired mean difference.
    bootstrap_means = np.array([
        rng.choice(differences, size=len(differences), replace=True).mean()
        for _ in range(N_BOOTSTRAP)
    ])

    lower, upper = np.percentile(bootstrap_means, [2.5, 97.5])

    # Two-sided paired permutation test using sign flips.
    signs = rng.choice(
        [-1, 1],
        size=(N_PERMUTATIONS, len(differences))
    )

    permuted_means = (signs * differences).mean(axis=1)

    p_value = (
        np.sum(np.abs(permuted_means) >= abs(observed)) + 1
    ) / (N_PERMUTATIONS + 1)

    print(f"\nTask length: {length}")
    print(f"Paired seeds: {len(common_seeds)}")
    print(f"Mean accuracy improvement: {observed * 100:.2f} percentage points")
    print(f"95% bootstrap CI: [{lower * 100:.2f}, {upper * 100:.2f}]")
    print(f"Permutation test p-value: {p_value:.4f}")


for length, group in df.groupby("length"):
    analyze_length(group, length)
