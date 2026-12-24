## Paper 6 — Huang et al. (2023)
### Large Language Models Cannot Self-Correct Reasoning Yet

**Paper:** https://arxiv.org/abs/2310.01798

### 1. Research problem

This paper investigates whether language models can identify and correct their own reasoning mistakes without receiving external feedback.

The central question is whether asking a model to reconsider its answer is sufficient to improve its correctness.

The paper distinguishes between:
- Self-correction based on the model's own reasoning.
- Correction supported by external feedback or verification.

### 2. Main findings

The authors show that intrinsic self-correction is not reliably effective for reasoning tasks.

In some cases, asking a model to reconsider its answer can fail to improve performance or can even make the answer worse.

This suggests that a model's ability to generate a correction does not necessarily mean that the correction is accurate.

External feedback can provide information that the model cannot reliably obtain from its own reasoning alone.

### 3. What I will reuse

- Distinguishing self-verification from externally grounded verification.
- Measuring whether a verification step actually improves correctness.
- Testing whether a model can detect its own mistakes.
- Separating confidence or self-assessment from objectively measured correctness.

### 4. What I will change or extend

My project will compare different forms of verification.

For example:

**Model-only verification**

The agent reviews its proposed action and decides whether it is correct.

**Environment-grounded verification**

A deterministic checker evaluates the proposed action against the Ledger rules and current state.

These approaches must be kept separate.

If the environment provides the correct answer or detailed corrective feedback, that is external feedback rather than purely intrinsic self-correction.

I will investigate whether verification improves execution reliability and whether the benefit justifies its additional overhead.

