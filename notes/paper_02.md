## Paper 2 — Kwa et al. (2025)
### Measuring AI Ability to Complete Long Tasks

**Paper:** https://arxiv.org/abs/2503.14499

### 1. Task design

This paper investigates how long AI systems can work on tasks that humans would normally take a considerable amount of time to complete.

Instead of measuring task length only by the number of individual steps, the authors use the amount of time a human expert would need to complete a task.

The research evaluates AI systems on real-world tasks, including tasks from software engineering and other professional domains.

The evaluation includes:
- RE-Bench.
- HCAST.
- A collection of novel tasks.

The central idea is to measure the relationship between task duration and the probability that an AI system completes the task successfully.

### 2. Horizon length

The paper estimates the task length at which an AI system has a 50% probability of success.

Task length is represented using human expert completion time.

The authors fit a success-probability curve and estimate the 50% task horizon from that curve.

The paper reports that the measured time horizon of AI systems has been increasing over time.

**Important distinction for my project:**

The METR approach measures task length in human expert time, while my project measures task length in the number of sequential Ledger operations.

I should not treat these measurements as equivalent.

My project will use the same general idea of measuring success probability as task length increases, but with a controlled number of operations.

### 3. What I will reuse

- Measuring reliability at multiple task lengths.
- Estimating the point where success probability reaches 50%.
- Using a success-probability curve instead of reporting only one accuracy value.
- Considering uncertainty in the estimated horizon.
- Separating task difficulty from task duration.

### 4. What I will change or extend

I will use a controlled synthetic environment where task length is directly measurable.

For example:
- 5 operations.
- 10 operations.
- 20 operations.
- 30 operations.
- 40 operations.
- 60 operations.

At each length, I will measure the percentage of episodes completed without errors.

I will estimate the 50% success horizon using the resulting success rates.

I will also report uncertainty intervals so that differences between scaffolding techniques are not interpreted from small sample fluctuations.

