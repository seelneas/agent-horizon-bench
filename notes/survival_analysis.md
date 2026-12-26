# Survival Analysis

## Objective

Measure the probability that an agent completes at least the first k steps without an execution error.

The survival probability is defined as:

\[
S(k)=P(\text{error-free prefix}\geq k)
\]

## Results: 60-Step Tasks

| Step | Baseline | Validation | Majority voting | Verification | Combined |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.70 | 0.70 | 0.85 | 0.95 | 1.00 |
| 5 | 0.35 | 0.35 | 0.55 | 0.90 | 0.90 |
| 10 | 0.25 | 0.25 | 0.40 | 0.85 | 0.85 |
| 20 | 0.05 | 0.05 | 0.15 | 0.60 | 0.80 |
| 30 | 0.00 | 0.00 | 0.10 | 0.60 | 0.75 |
| 40 | 0.00 | 0.00 | 0.05 | 0.50 | 0.75 |
| 50 | 0.00 | 0.00 | 0.05 | 0.35 | 0.70 |
| 60 | 0.00 | 0.00 | 0.05 | 0.25 | 0.70 |

## Interpretation

The combined scaffold maintains the highest survival probability across the evaluated task lengths.

At step 60, 70% of combined-scaffold episodes remain error-free, compared with 25% for verification and 5% for majority voting.

The difference between combined and verification becomes more pronounced at longer execution horizons.

Schema validation alone produces no improvement over baseline because the simulated errors are structurally valid.

## Limitations

- Each condition contains only 20 episodes.
- Results use simulated agents with independently sampled errors.
- These survival curves describe this synthetic benchmark, not real LLM performance.
- The curves are empirical estimates and should be interpreted with the limited sample size in mind.

## Conclusion

The combined scaffold provides the strongest observed execution reliability across the 60-step experiment. Survival analysis shows that its advantage is particularly pronounced at longer horizons.