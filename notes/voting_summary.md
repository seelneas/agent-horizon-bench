# C4 — Majority Voting Experiment Results

## Experimental Setup

Compared a single noisy mock agent against a majority-voting scaffold using three independently seeded noisy agents.

- Task lengths: 30 and 60 operations
- Task seeds: 20
- Error probability per candidate: 0.2
- Conditions: baseline and majority voting
- Total episodes: 80
- Paid API calls: 0

## Results

| Length | Condition | Step Accuracy | Task Success | Mean Errors | Mean Error-Free Prefix |
|---|---|---:|---:|---:|---:|
| 30 | Baseline | 84.17% | 0% | 4.75 | 4.9 |
| 30 | Majority Voting | 92.67% | 10% | 2.20 | 10.0 |
| 60 | Baseline | 83.33% | 0% | 10.00 | 4.9 |
| 60 | Majority Voting | 92.92% | 5% | 4.25 | 11.7 |

## Main Findings

1. Majority voting improved step accuracy by 8.50 percentage points for length 30 and 9.59 percentage points for length 60.
2. Mean errors decreased by approximately 53.7% and 57.5%, respectively.
3. Mean error-free prefix increased from 4.9 to 10.0 steps for length 30 and from 4.9 to 11.7 steps for length 60.
4. Majority voting increased action-generation overhead because it evaluated three candidates per step.

## Limitations

The agents are deterministic mock policies with independently sampled injected errors, not real language models. The experiment therefore measures voting under an independent-noise assumption.

Real LLM errors may be correlated. The experiment does not establish that the same improvement will occur with real LLM agents.

## Conclusion

Under the simulated independent-noise setting, majority voting improved step-level execution reliability and reduced the number of incorrect operations. However, complete task success remained low, illustrating the difficulty of maintaining perfect execution over long sequences.
