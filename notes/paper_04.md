## Paper 4 — Yao et al. (2022)
### ReAct: Synergizing Reasoning and Acting in Language Models

**Paper:** https://arxiv.org/abs/2210.03629

### 1. Task design

ReAct introduces a framework that combines reasoning and acting.

Instead of generating an entire solution in one response, the model alternates between reasoning and interacting with an environment.

The general execution pattern is:

1. Thought.
2. Action.
3. Observation.
4. Further thought.
5. Next action.

The model uses observations from the environment to guide its next decision.

The paper evaluates this approach on several tasks, including:
- HotPotQA.
- FEVER.
- ALFWorld.
- WebShop.

These tasks involve different forms of reasoning, information retrieval, and interaction.

### 2. Main idea

The central idea is that reasoning and acting can complement each other.

Reasoning helps the model decide what to do.

Actions allow the model to interact with the environment.

Observations provide feedback that can influence the next reasoning step.

This creates an interactive execution loop instead of relying entirely on a single generated response.

### 3. What I will reuse

- Sequential thought-action-observation execution.
- Explicit environment feedback.
- One action at a time.
- Separating the agent's decision from the environment's response.
- Recording execution trajectories for later analysis.

### 4. What I will change or extend

My Ledger environment already follows a sequential interaction structure.

The agent produces one JSON action, the environment processes it, and the agent receives an observation before continuing.

I will focus less on improving general reasoning and more on measuring whether the agent can execute a long sequence of individually simple actions without accumulating errors.

The key research question is whether additional scaffolding improves the reliability of this execution loop.

