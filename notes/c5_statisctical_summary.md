# C5 Statistical Analysis: Combined Scaffold

## Objective

Compare the combined scaffold against majority voting and verification independently.

The primary outcome is step accuracy. Comparisons use paired results across 20 seeds for each task length.

## Statistical Method

- Paired differences across seeds.
- 10,000 bootstrap resamples for 95% confidence intervals.
- 20,000 sign-flip permutations for two-sided permutation tests.
- Random seed: 42.

## Results

| Task length | Comparison | Improvement (pp) | 95% CI | p-value |
|---|---|---:|---:|---:|
| 30 | Combined vs verification | 1.17 | [0.00, 2.50] | 0.09720 |
| 30 | Combined vs majority voting | 6.50 | [5.00, 7.83] | 0.00005 |
| 60 | Combined vs verification | 1.83 | [1.08, 2.58] | 0.00090 |
| 60 | Combined vs majority voting | 6.42 | [4.92, 7.92] | 0.00005 |

## Interpretation

The combined scaffold substantially outperforms majority voting alone at both task lengths.

Compared with verification alone, the combined scaffold shows a smaller improvement. This improvement is not statistically significant for length 30, but is statistically significant for length 60.

These findings suggest that combining candidate voting with verification and retry can improve execution reliability, particularly for longer tasks.

## Limitations

1. Agents are simulated policies rather than real language models.
2. Errors are independently sampled, which may not represent correlated LLM errors.
3. Only 20 paired seeds were evaluated.
4. Statistical significance does not establish practical generalization beyond this benchmark.
5. The permutation test uses a sign-flip assumption about paired differences.

## Conclusion

Within this controlled synthetic environment, the combined scaffold achieves the strongest step accuracy among the evaluated conditions. Its advantage over majority voting is consistent across both task lengths. Its incremental advantage over verification is more modest and is clearest on longer tasks.