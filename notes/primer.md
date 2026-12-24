# Scaffold Primer

## Purpose

This project investigates whether scaffolding techniques can improve the reliability of long-horizon AI agents.

A scaffold is an additional mechanism surrounding an agent that helps it produce, check, or manage its actions.

I will compare four scaffolding techniques.

## 1. Schema Validation and Retry

**What it does:**

Checks whether the agent's generated JSON action follows the required schema.

If the output is invalid, the system asks the agent to generate a corrected action.

**Problem it targets:**

Incorrectly formatted JSON, missing fields, invalid values, and other output-format errors.

**Expected effect:**

- Improves the validity of generated actions.
- Reduces failures caused by formatting mistakes.
- May have little effect when the model already produces valid JSON consistently.

**Overhead:**

Additional validation and occasional retry processing.

## 2. Per-Step Self-Verification

**What it does:**

Before executing an action, the agent independently re-derives the expected operation and checks whether its proposed action matches.

For example, it checks the relevant balances and recalculates the transfer amount.

This is more than simply asking the model, "Are you sure?"

**Problem it targets:**

Incorrect calculations, wrong account selection, and reasoning mistakes.

**Expected effect:**

- May catch errors before execution.
- May improve individual-step accuracy.
- May introduce additional errors if the verifier repeats the original mistake.

**Overhead:**

Additional verification processing for each step.

## 3. Context Compaction

**What it does:**

Reduces the amount of conversation history retained during execution.

In my experiment, compaction happens every 10 operations.

The system creates a concise record of completed instructions and important information, then replaces the growing execution history with that record.

The record must preserve information needed for future operations, including references to earlier steps.

**Problem it targets:**

Long-context retrieval difficulties and the influence of previous incorrect information.

**Expected effect:**

- Keeps the context smaller.
- May make important information easier to retrieve.
- May reduce the influence of previous errors.
- Could cause failures if important historical information is removed.

**Overhead:**

Additional processing to create and maintain the compact record.

## 4. Majority Voting

**What it does:**

Generates three candidate actions for the same operation and selects the action supported by the majority.

For example:

- Candidate 1: Transfer 20.
- Candidate 2: Transfer 20.
- Candidate 3: Transfer 30.

The selected action is to transfer 20.

Invalid outputs are excluded from voting unless all candidates are invalid.

**Problem it targets:**

Unreliable individual decisions and occasional incorrect actions.

**Expected effect:**

- May improve action accuracy.
- May reduce the influence of one incorrect candidate.
- May fail when candidates make the same mistake.

**Overhead:**

Three candidate-generation attempts instead of one, plus voting and validation.

## 5. Combined Scaffolding

After evaluating the individual techniques, I will test a combination of the most effective approaches.

For example:

- Schema validation + context compaction.
- Another combination selected using development results.

The combination should improve reliability without introducing excessive overhead.

## 6. Experimental Comparison

| Scaffold | Main problem targeted | Expected benefit | Main overhead |
|---|---|---|---|
| Validation and retry | Invalid output format | Fewer format errors | Occasional retries |
| Self-verification | Calculation and reasoning errors | More accurate actions | Extra verification |
| Context compaction | Growing and unreliable context | Better information management | Compaction processing |
| Majority voting | Unreliable individual decisions | Better action selection | Three candidates |

## 7. Important Research Considerations

These are hypotheses, not guaranteed outcomes.

- Validation may help weaker models more than stronger models.
- Self-verification may provide smaller gains relative to its overhead.
- Context compaction may extend the error-free execution horizon.
- Majority voting may improve step accuracy but introduce substantial overhead.
- Combining scaffolds may provide the best overall reliability.

All experiments will use mock or deterministic agents during development and remain within the project's zero-spending constraint.

The goal is to determine which techniques actually improve long-horizon execution reliability, rather than assuming that additional scaffolding always helps.