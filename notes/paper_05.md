## Paper 5 — Shinn et al. (2023)
### Reflexion: Language Agents with Verbal Reinforcement Learning

**Paper:** https://arxiv.org/abs/2303.11366

### 1. Task design

Reflexion introduces a framework that allows language agents to improve their performance through verbal feedback.

Instead of updating the model's parameters, the agent uses feedback from previous attempts to generate textual reflections.

The general process is:

1. The agent attempts a task.
2. The environment or evaluator provides feedback.
3. The agent generates a reflection about its performance.
4. The reflection is stored as memory.
5. The agent uses that memory during a later attempt.

The paper evaluates the approach on tasks including:
- ALFWorld.
- HotPotQA.
- Coding benchmarks.

### 2. Main idea

The important idea is that an agent can use information from previous failures to improve future attempts without changing its model weights.

The reflection acts as an additional source of information that can guide future decisions.

This is different from simply retrying the same task.

The agent attempts to identify what went wrong and use that information in a later attempt.

### 3. What I will reuse

- Using feedback to identify execution failures.
- Storing information about previous mistakes.
- Evaluating whether feedback improves future performance.
- Measuring the effect of memory on task completion.
- Comparing approaches with and without additional memory.

### 4. What I will change or extend

My project will initially focus on within-episode scaffolding rather than learning across many separate episodes.

For example, I will investigate:
- Per-step verification.
- Context compaction.
- Recovery after an incorrect operation.
- Whether an agent can continue successfully after receiving corrective feedback.

I should distinguish two different ideas:

**Context compaction:** Reducing or reorganizing the information retained during one long execution.

**Reflexion-style memory:** Storing lessons from previous attempts and using them in later attempts.

These are not the same intervention.

A later experiment could investigate whether reflection-based memory improves recovery, but it should be evaluated separately from context compaction.

