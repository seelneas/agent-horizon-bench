# Error Correlation Experiment

## Objective

Investigate how correlation between agent errors affects
the effectiveness of majority voting.

## Experimental Conditions

- Baseline: one noisy agent.
- Independent: three agents with independent errors.
- Partial correlation: three agents with controlled
  partial error correlation.
- Full correlation: three agents sharing error events.

## Statistical Results

All six paired comparisons between independent voting
and the other conditions were statistically significant
after Holm correction (adjusted p = 0.0003).

At 30 steps:
- Independent vs partial: +9.17 percentage points.
- Independent vs full: +12.17 percentage points.
- Independent vs baseline: +11.83 percentage points.

At 60 steps:
- Independent vs partial: +8.75 percentage points.
- Independent vs full: +14.08 percentage points.
- Independent vs baseline: +12.08 percentage points.

## Interpretation

Majority voting benefits from independent agent errors.
As error correlation increases, the ability of voting
to correct individual mistakes decreases.

## Limitations

- Agents are simulated rather than real language models.
- Results use 20 paired seeds.
- The correlation mechanism is controlled and synthetic.
- Findings may not generalize directly to real LLM agents.
