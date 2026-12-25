# C4 — Statistical Analysis

## Objective

Determine whether majority voting consistently improves step-level execution accuracy compared with a single noisy agent.

## Method

- 20 matched task seeds per task length.
- Paired comparison of baseline and majority-voting accuracy.
- 10,000 bootstrap resamples for confidence intervals.
- 20,000 paired permutation tests.
- Random seed: 42.

## Results

| Task Length | Mean Improvement | 95% Bootstrap CI | Permutation p-value |
|---|---:|---:|---:|
| 30 | +8.50 percentage points | [6.50, 10.67] | <0.0001 |
| 60 | +9.58 percentage points | [8.17, 11.00] | <0.0001 |

## Interpretation

Majority voting produced a positive average accuracy improvement at both task lengths.

Both bootstrap confidence intervals exclude zero, and both permutation tests provide strong evidence against a zero average paired improvement under the simulated experimental conditions.

## Limitations

- Only 20 task seeds were evaluated.
- Agents are simulated rather than real LLMs.
- Independent error injection may overestimate the benefits of voting when real agents make correlated errors.
- Majority voting uses three candidate generations per step, increasing computational overhead.

## Conclusion

The statistical results support the effectiveness of majority voting under the experiment's independent-noise assumptions. Further evaluation with correlated errors and real language models would be necessary to establish broader applicability.
