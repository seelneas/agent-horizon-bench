# Final Experimental Inventory & Readiness Audit

**Project Title:** *Where Do Long-Horizon Agents Break, and What Extends Them? A Controlled, Cost-Aware Study of Scaffolding Interventions.*  
**Audit Date:** 2026-12-27  
**Repository Head:** `3442df9` (PR #10, `ledger/core` merged into `main`)  
**Monetary Spend:** \$0.00 (100% local deterministic/stochastic mock agents; all entries in `configs/experiments/models.yaml` are `enabled: false` with `max_usd: 0.00`).

> **Audit Scope & Integrity Note:** No source code was modified, no experiments were rerun, and no existing files were deleted, renamed, or overwritten. All numerical values below are computed directly from the existing CSV files in `results/` (primary source of truth) and cross-checked read-only against the corresponding Python scripts, unit tests, and Markdown notes.

---

## 1. Project Overview

The repository implements **Ledger**, a synthetic sequential execution benchmark in which an agent performs four structured operations (`deposit`, `withdraw`, `transfer`, `balance_check`) across three named accounts (`A`, `B`, `C`). Every action is validated against an exact expected action derived from the instruction and current account balances (`src/ledger/scaffolds/env.py`, `src/ledger/scaffolds/verifier.py`).

### Codebase Architecture

| Layer | Files | Purpose |
|---|---|---|
| Environment & tasks | `src/ledger/scaffolds/tasks.py`, `src/ledger/scaffolds/env.py` | Reproducible task generator (`make_task(seed, length)`) and sequential environment (`LedgerEnv`). Invalid actions record an error, leave balances unchanged, and advance `current_step += 1` (no episode halt on error). |
| Agents | `src/ledger/scaffolds/agent.py` | Five mock agent classes: `MockAgent`, `RetryAwareMockAgent`, `ContextAwareMockAgent`, `NoisyMockAgent`, `CorrelatedNoisyMockAgent`. All construct base actions directly from public instructions and balances via `action_from_public_input`. |
| Context management | `src/ledger/scaffolds/context.py` | `ExecutionContext` stores recent history and periodically compacts it every `compact_every` steps into a summary dict. |
| Verifier & scaffolds | `src/ledger/scaffolds/verifier.py`, `src/ledger/scaffolds/scaffolds.py` | `derive_expected_action`, `verify_action`, `validate_action`, plus five scaffold classes: `ValidationScaffold`, `VerificationScaffold`, `MajorityVotingScaffold`, `CombinedScaffold`, `VotingVerificationScaffold`. |
| Evaluator | `src/ledger/scaffolds/evaluate.py` | `evaluate_episode` executes all steps and returns accuracy, error count, error-free prefix, task success, consecutive-step recovery rate, `perf_counter` latency, and (if context manager is provided) context-size stats. |
| Configs | `configs/experiments/base.yaml`, `configs/experiments/models.yaml` | Declarative config files. **Not loaded by any runner script.** |
| Unit tests | 11 files in `tests/` | `test_agent.py`, `test_combined_scaffold.py`, `test_context_compaction.py`, `test_correlated_agent.py`, `test_env.py`, `test_errors.py`, `test_evaluate.py`, `test_majority_voting.py`, `test_validation.py`, `test_verification.py`, `test_voting_verification.py`. |
| Literature & protocol notes | `notes/paper_01.md`–`notes/paper_08.md`, `notes/env_spec.md`, `notes/positioning.md`, `notes/primer.md`, `notes/protocol.md`, `notes/research_plan.md`, `notes/tasks.md` | Literature notes (Sinha et al. 2025, Kwa et al. 2025, Yao et al. 2024, Yao et al. 2022, Shinn et al. 2023, Huang et al. 2023, Wang et al. 2022, Liu et al. 2023) and project specification docs. |
| Empty directories | `report/`, `results/figures/`, `results/raw/` | Contain no files. No raw per-step JSONL transcripts or generated plots exist. |

---

## 2. Complete Experiment Inventory

| ID | Experiment | Status | Primary CSV(s) | Summary / Stats CSV(s) | Runner Script | Analysis Script(s) | Markdown Note(s) | Associated Test(s) |
|---|---|---|---|---|---|---|---|---|
| **C0** | Baseline (no scaffold) | Embedded control in C3, C4, C5, A1, R1, R2 | Shared CSVs below | Shared CSVs below | Shared runners | Shared scripts | Shared notes | `test_agent.py`, `test_env.py`, `test_errors.py`, `test_evaluate.py` |
| **C1** | Schema validation & retry | **Complete (embedded in C5/A1/R1)**; no standalone CSV or malformed-error sweep | `combined_experiment_results.csv`, `error_probability_experiments.csv` | `combined_experiment_summary.csv`, `ablation_summary.csv`, `error_probability_summary.csv` | `scripts/run_combined_experiments.py` | `analyze_combined_experiments.py`, `analyze_ablation.py`, `analyze_error_probability.py` | `notes/survival_analysis.md` | `tests/test_validation.py` |
| **C2** | Per-step verification & retry | **Complete (embedded in C5/A1/R1)**; no standalone CSV | `combined_experiment_results.csv`, `error_probability_experiments.csv` | `combined_experiment_summary.csv`, `ablation_summary.csv`, `error_probability_summary.csv` | `scripts/run_combined_experiments.py` | `analyze_combined_experiments.py`, `analyze_ablation.py`, `analyze_error_probability.py` | `notes/survival_analysis.md`, `notes/c5_statisctical_summary.md` | `tests/test_verification.py` |
| **C3** | Context compaction | **Complete (narrow scope — deterministic, error-free, 5 seeds)** | `context_compaction_results.csv` (20 rows) | None (raw CSV only) | `scripts/run_context_experiments.py` | None | `results/summaries/context_compaction_summary.md` | `tests/test_context_compaction.py` |
| **C4** | Majority voting (3 candidates) | **Complete** (also replicated identically in C5 & R1 at `p=0.20`) | `voting_results.csv` (80 rows) | `voting_summary.csv` (4 rows) | `scripts/run_voting_experiments.py` | `analyze_voting_results.py`, `analyze_voting_statistics.py` | `notes/voting_summary.md`, `notes/voting_statistics.md` | `tests/test_majority_voting.py` |
| **C5** | Combined scaffolding (voting + validation + verification) | **Complete** (superseded original 5-condition CSV retained as `*_c5_original.csv`) | `combined_experiment_results.csv` (240 rows; 6 conditions) | `combined_experiment_summary.csv` (10 rows; 5 conditions — **outdated vs 240-row CSV**) | `scripts/run_combined_experiments.py` (now outputs `error_probability_experiments.csv`) | `analyze_combined_experiments.py`, `analyze_c5_statistics.py` | `notes/c5_statisctical_summary.md` | `tests/test_combined_scaffold.py` |
| **A1** | Ablation study (C5 vs `voting_verification`, etc.) | **Complete** (statistical test of `combined` vs `voting_verification` is degenerate: 0 difference across all seeds) | `combined_experiment_results.csv` (240 rows), `error_probability_experiments.csv` (960 rows) | `ablation_summary.csv` (12 rows) | `scripts/run_combined_experiments.py` | `scripts/analyze_ablation.py` | None dedicated | `tests/test_voting_verification.py`, `tests/test_combined_scaffold.py` |
| **R1** | Error probability robustness sweep | **Complete** | `error_probability_experiments.csv` (960 rows) | `error_probability_summary.csv` (48 rows), `robustness_statistical_analysis.csv` (72 rows) | `scripts/run_combined_experiments.py` | `analyze_error_probability.py`, `analyze_robustness_statistics.py` | None dedicated | `tests/test_combined_scaffold.py`, `tests/test_voting_verification.py` |
| **R2** | Error correlation study | **Complete, WITH CONFOUND** (mixed agent classes and mismatched baseline RNG seeds) | `correlation_experiments.csv` (160 rows) | `correlation_summary.csv` (8 rows), `correlation_statistics.csv` (6 rows) | `scripts/run_correlation_experiments.py` | `analyze_correlation_experiments.py`, `analyze_correlation_statistics.py` | `notes/correlation_analysis.md` | `tests/test_correlated_agent.py` |
| **E1 (Additional)** | Execution horizon analysis | **Complete (5 conditions only — omits `voting_verification`)** | Derived from `combined_experiment_results.csv` | `execution_horizon_summary.csv` (10 rows) | None (post-hoc) | `scripts/analyze_execution_horizon.py` | None dedicated | — |
| **E2 (Additional)** | Survival curve analysis | **Complete (5 conditions only — omits `voting_verification`)** | Derived from `combined_experiment_results.csv` | `survival_curves.csv` (450 rows) | None (post-hoc) | `scripts/analyze_survival_curves.py` | `notes/survival_analysis.md` | — |

### File Lineage: Final vs. Preliminary / Superseded CSVs

| File | Rows | Conditions | Status | Relationship |
|---|---:|---:|---|---|
| `results/context_compaction_results.csv` | 20 | 2 | **Final (C3)** | Standalone deterministic compaction run (commit `296a029`). |
| `results/voting_results.csv` | 80 | 2 | **Final (C4)** | Standalone voting run (commit `8150420`). Non-latency columns match `combined_experiment_results.csv` identically across all 80 rows. |
| `results/voting_summary.csv` | 4 | 2 | **Final (C4)** | Matches `voting_results.csv`. |
| `results/combined_experiment_results_c5_original.csv` | 200 | 5 | **Archived / Superseded** | Exact snapshot of original C5 run (commit `c92ca0c`, saved in commit `dd9d31e`). Omits `voting_verification`. All 200 shared rows match `combined_experiment_results.csv` identically on every non-latency column (max latency diff: `0.000396 s`). |
| `results/combined_experiment_results.csv` | 240 | 6 | **Final (C1, C2, C5, A1, E1, E2 at `p=0.20`)** | Updated in commit `dd9d31e` to include `voting_verification`. All 240 rows match `error_probability_experiments.csv` at `p=0.20` identically on every non-latency column (max latency diff: `0.000423 s`). |
| `results/combined_experiment_summary.csv` | 10 | 5 | **Outdated / Incomplete** | Generated before commit `dd9d31e`; omits `voting_verification`. Matches the 5 conditions in `combined_experiment_results.csv`, but `ablation_summary.csv` covers all 6. |
| `results/ablation_summary.csv` | 12 | 6 | **Final (A1)** | Matches all 6 conditions of `combined_experiment_results.csv`. |
| `results/execution_horizon_summary.csv` | 10 | 5 | **Incomplete (omits `voting_verification`)** | Generated in commit `df87950` from original 5-condition C5 CSV. Values for the 5 conditions still match `combined_experiment_results.csv`. |
| `results/survival_curves.csv` | 450 | 5 | **Incomplete (omits `voting_verification`)** | Generated in commit `df87950` from original 5-condition C5 CSV. Values for the 5 conditions still match `combined_experiment_results.csv`. |
| `results/error_probability_experiments.csv` | 960 | 6 | **Final (R1)** | Generated by current `scripts/run_combined_experiments.py` (commit `dd9d31e`). |
| `results/error_probability_summary.csv` | 48 | 6 | **Final (R1)** | Matches `error_probability_experiments.csv`. |
| `results/robustness_statistical_analysis.csv` | 72 | 3 pairs × 3 metrics × 4 `p` × 2 `L` | **Final (R1 stats)** | Generated by `scripts/analyze_robustness_statistics.py`. |
| `results/correlation_experiments.csv` | 160 | 4 | **Final on disk (R2) — see §7 & §10 confound** | Generated by `scripts/run_correlation_experiments.py` (commit `189ae61`). |
| `results/correlation_summary.csv` | 8 | 4 | **Final on disk (R2) — inherits confound** | Matches `correlation_experiments.csv`. |
| `results/correlation_statistics.csv` | 6 | 3 pairs × 2 `L` | **Final on disk (R2) — inherits confound** | Matches `correlation_experiments.csv`. |

---

## 3. Experimental Configurations

| Experiment | Research Question | Conditions | Seeds (n) | Task Lengths | Nominal Error Prob (`p`) | Agent Class & Seeding | Scaffold Params | Total Episodes | Metrics Recorded |
|---|---|---|---|---|---|---|---:|---:|---|
| **C3** (Compaction) | Does periodic compaction bound retained history without hurting accuracy? | `full_history`, `compact_every_10` | `0–4` (5) | `30, 60` | `0.00` (deterministic, no injected errors) | `ContextAwareMockAgent()` | `compact_every ∈ {None, 10}` | 20 | `step_accuracy`, `error_count`, `error_free_prefix`, `task_success`, `context_compactions`, `mean_context_size`, `max_context_size`, `latency_seconds`, `final_balances` |
| **C4** (Voting) | Does 3-candidate majority voting improve step accuracy over a single noisy agent? | `baseline`, `majority_voting` | `0–19` (20) | `30, 60` | `0.20` (independent) | `NoisyMockAgent(seed=seed*100 + i)`, `i ∈ {0,1,2}` (`i=0` for baseline) | `num_candidates=3` | 80 | `step_accuracy`, `error_count`, `error_free_prefix`, `task_success`, `recoveries`, `recovery_rate`, `latency_seconds`, `vote_count`, `tie_count`, `final_balances` |
| **C5 / C1 / C2 / A1** (Combined & Ablation) | How do individual and combined scaffolds compare on reliability and overhead? | `baseline`, `validation`, `verification`, `majority_voting`, `voting_verification`, `combined` | `0–19` (20) | `30, 60` | `0.20` (independent) | `NoisyMockAgent(seed=seed*100 + i)` | `num_candidates=3`, `max_retries=1` | 240 | All C4 metrics + `retry_count`, `validation_failures`, `verification_failures` |
| **R1** (Robustness) | How do scaffold gains and trade-offs change with error probability? | Same 6 as C5/A1 | `0–19` (20) | `30, 60` | `0.05, 0.10, 0.20, 0.30` | `NoisyMockAgent(seed=seed*100 + i)` | `num_candidates=3`, `max_retries=1` | 960 | Same as C5/A1 + `error_probability` |
| **R2** (Correlation) | How does pairwise error correlation among voters affect majority voting? | `baseline`, `majority_independent`, `majority_partial`, `majority_full` | `0–19` (20) | `30, 60` | `0.20` (corr ∈ `{0.0, 0.5, 1.0}`) | **Mixed!** `baseline`: `NoisyMockAgent(seed=seed)`; `majority_independent`: `NoisyMockAgent(seed=seed*100+i)`; `majority_partial` & `majority_full`: `CorrelatedNoisyMockAgent(seed=seed*100+i, shared rng=seed+10000)` | `num_candidates=3` | 160 | `step_accuracy`, `task_success`, `error_free_prefix`, `latency_seconds` (**no** `error_count`, `vote_count`, `tie_count`, `recovery_rate`) |

**Protocol vs. Executed Configuration Discrepancies:**
- `notes/protocol.md` planned dev seeds `1000–1049`, test seeds `0–39`, and stopping after 8 errors (`max_errors: 8` in `configs/experiments/base.yaml`).
- `configs/experiments/base.yaml` planned dev seeds `1000–1004`, test seeds `0–4`, and `max_errors: 8`.
- **Actual execution:** No script reads `base.yaml`; no dev/test split exists; `LedgerEnv` never halts on errors; seeds `0–19` (20 seeds) are used for C4/C5/A1/R1/R2 and `0–4` (5 seeds) for C3.
- **Effective Error Rate Discrepancy (`NoisyMockAgent` vs. `CorrelatedNoisyMockAgent`):** In `src/ledger/scaffolds/agent.py`, `NoisyMockAgent` delegates to `MockAgent.inject_error`, which only modifies `"amount"` on `wrong_amount` errors — leaving `balance_check` actions (which use `"expected_balance"`, 317/1200 = **26.42%** of steps across seeds `0–19`, `L=60`) **uncorrupted**. Thus its effective error rate is `p × (1 − 0.2642/3) ≈ 0.912p` (at nominal `p=0.20`, expected `p_eff ≈ 0.1824`; observed baseline error rate in C5 `L=60` is `0.1667`). `CorrelatedNoisyMockAgent` *does* modify `"expected_balance"` on `wrong_amount`, so its effective error rate equals nominal `p=0.20` (observed `majority_full` `L=60` error rate: `0.2117`). The two classes also flip account `"C"` differently on `wrong_account` (`"C" → "B"` in `MockAgent`, `"C" → "A"` in `CorrelatedNoisyMockAgent`).
- **Nested-Prefix Dependence Between `L=30` and `L=60`:** Because `make_task(seed, length)` and `NoisyMockAgent(seed=...)` draw sequentially from identical RNG streams, every `L=30` episode is an exact prefix of the corresponding `L=60` episode. At `p=0.20`, **100%** of episodes that fail within 30 steps record the exact same `error_free_prefix` at `L=30` and `L=60` (`baseline`: 20/20, `majority_voting`: 18/18, `verification`: 8/8, `combined`: 5/5, `voting_verification`: 5/5). Thus `L=30` and `L=60` are not independent replicates.
- **Inconsistent Cost Metric (`vote_count`):** `run_combined_experiments.py` records `vote_count = length` for `baseline`, `3 × (length + retry_count)` for voting scaffolds, and **`0`** for `validation` and `verification` (because those scaffolds lack a `vote_count` attribute). True agent calls must be inferred as `length + retry_count` for `validation` and `verification`.

---

## 4. Main Findings for Each Experiment

### C1: Schema Validation & Retry (`p=0.20`)
- **Sources:** `results/combined_experiment_results.csv`, `results/ablation_summary.csv`, `scripts/analyze_ablation.py`, `results/error_probability_experiments.csv`.
- **Result:** Identical to `baseline` across **every single seed, length, and error probability** (`p ∈ {0.05, 0.10, 0.20, 0.30}`): **0** `validation_failures` and **0** `retry_count` across all 160 `validation` episodes in R1.
  - `L=30, p=0.20`: accuracy `84.17%`, task success `0%`, mean horizon `4.90`, mean errors `4.75`, mean latency `0.1643 ms` (`baseline`: `0.1539 ms`).
  - `L=60, p=0.20`: accuracy `83.33%`, task success `0%`, mean horizon `4.90`, mean errors `10.00`, mean latency `0.2848 ms` (`baseline`: `0.2540 ms`).
- **Mechanism:** `NoisyMockAgent` never emits malformed schemas or missing keys — even `wrong_type` replaces `"type"` with the string `"invalid"`, which preserves both key set and `str` type, so `validate_action` always passes. Only the unit test (`tests/test_validation.py`) injects malformed outputs via `RetryAwareMockAgent(malformed_steps={2, 5})`.

### C2: Per-Step Verification & Retry (`p=0.20`)
- **Sources:** `results/combined_experiment_results.csv`, `results/ablation_summary.csv`, `results/execution_horizon_summary.csv`, `scripts/analyze_ablation.py`, `scripts/analyze_execution_horizon.py`.
- **Result:** Strongest *low-overhead* intervention (oracle verifier — see §9).
  - `L=30`: accuracy `98.00%` (SD `2.74%`), task success `60%`, mean errors `0.60`, mean horizon `21.90` (median `30.0`, max `30`), mean retries `5.35`, mean verification failures `5.95`, inferred agent calls `35.35` (`1.18×` baseline), mean latency `0.1519 ms`.
  - `L=60`: accuracy `97.50%` (SD `1.99%`), task success `25%`, mean errors `1.50`, mean horizon `34.65` (median `38.0`, max `60`), mean retries `11.20`, mean verification failures `12.70`, inferred agent calls `71.20` (`1.19×` baseline), mean latency `0.2776 ms`.

### C3: Context Compaction (`p=0.00`, deterministic)
- **Sources:** `results/context_compaction_results.csv`, `results/summaries/context_compaction_summary.md` (no analysis script).
- **Result (5 seeds, `0–4`):**

| Task Length | Condition | Episodes | Mean Accuracy | Task Success | Compactions | Mean Context Size | Max Context Size | Mean Latency (ms) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 30 | `full_history` | 5 | 100.00% | 100% | 0 | 14.50 | 29 | 1.650 |
| 30 | `compact_every_10` | 5 | 100.00% | 100% | 3 | 5.17 | 10 | 0.708 |
| 60 | `full_history` | 5 | 100.00% | 100% | 0 | 29.50 | 59 | 5.893 |
| 60 | `compact_every_10` | 5 | 100.00% | 100% | 6 | 5.33 | 10 | 1.345 |

- **Caveat:** `ContextAwareMockAgent` logs `context_sizes` but ignores context content when constructing actions (`action_from_public_input(step, balances)`), and injects zero errors. This verifies only the compaction data structure and context-entry bounding, **not** reliability improvement.

### C4: Majority Voting (`p=0.20`, independent)
- **Sources:** `results/voting_results.csv`, `results/voting_summary.csv`, `scripts/analyze_voting_results.py`, `scripts/analyze_voting_statistics.py`, `notes/voting_summary.md`, `notes/voting_statistics.md`.

| Length | Condition | Episodes | Step Accuracy | Task Success | Mean Errors | Mean Error-Free Prefix | Mean Votes | Mean Ties | Mean Latency (ms) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | `baseline` | 20 | 84.17% | 0% | 4.75 | 4.90 | 30.0 | 0.00 | 0.153 |
| 30 | `majority_voting` | 20 | 92.67% | 10% | 2.20 | 10.00 | 90.0 | 1.85 | 0.384 |
| 60 | `baseline` | 20 | 83.33% | 0% | 10.00 | 4.90 | 60.0 | 0.00 | 0.268 |
| 60 | `majority_voting` | 20 | 92.92% | 5% | 4.25 | 11.70 | 180.0 | 3.80 | 0.666 |

- Accuracy gains: **+8.50 pp** (`L=30`), **+9.58 pp** (`L=60`, exact unrounded; `notes/voting_summary.md` prints `9.59 pp` from subtracting rounded percentages).
- Error reductions: **53.68%** (`L=30`: `4.75 → 2.20`), **57.50%** (`L=60`: `10.00 → 4.25`).
- Cost: **3.00×** agent calls (`90` vs `30` at `L=30`; `180` vs `60` at `L=60`).

### C5: Combined Scaffolding (`p=0.20`, independent)
- **Sources:** `results/combined_experiment_results.csv`, `results/ablation_summary.csv`, `results/combined_experiment_summary.csv` (5-cond outdated), `scripts/analyze_combined_experiments.py`, `scripts/analyze_c5_statistics.py`, `notes/c5_statisctical_summary.md`.

| Length | Condition | Step Acc (SD) | Task Success | Mean Errors | Mean Horizon | Median Horizon | Max Horizon | Mean Retries | True Agent Calls (× Baseline) | Mean Ties | Mean Latency (ms) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 30 | `baseline` | 84.17% (6.48%) | 0% | 4.75 | 4.90 | 2.0 | 25 | 0.00 | 30.00 (1.00×) | 0.00 | 0.1539 |
| 30 | `validation` | 84.17% (6.48%) | 0% | 4.75 | 4.90 | 2.0 | 25 | 0.00 | 30.00 (1.00×) | 0.00 | 0.1643 |
| 30 | `majority_voting` | 92.67% (3.84%) | 10% | 2.20 | 10.00 | 5.5 | 30 | 0.00 | 90.00 (3.00×) | 1.85 | 0.3644 |
| 30 | `verification` | 98.00% (2.74%) | 60% | 0.60 | 21.90 | 30.0 | 30 | 5.35 | 35.35 (1.18×) | 0.00 | 0.1519 |
| 30 | `voting_verification` | 99.17% (1.48%) | 75% | 0.25 | 25.30 | 30.0 | 30 | 2.35 | 97.05 (3.23×) | 2.20 | 0.3786 |
| 30 | `combined` | 99.17% (1.48%) | 75% | 0.25 | 25.30 | 30.0 | 30 | 2.35 | 97.05 (3.23×) | 2.20 | 0.4124 |
| 60 | `baseline` | 83.33% (4.62%) | 0% | 10.00 | 4.90 | 2.0 | 25 | 0.00 | 60.00 (1.00×) | 0.00 | 0.2540 |
| 60 | `validation` | 83.33% (4.62%) | 0% | 10.00 | 4.90 | 2.0 | 25 | 0.00 | 60.00 (1.00×) | 0.00 | 0.2848 |
| 60 | `majority_voting` | 92.92% (3.58%) | 5% | 4.25 | 11.70 | 5.5 | 60 | 0.00 | 180.00 (3.00×) | 3.80 | 0.6381 |
| 60 | `verification` | 97.50% (1.99%) | 25% | 1.50 | 34.65 | 38.0 | 60 | 11.20 | 71.20 (1.19×) | 0.00 | 0.2776 |
| 60 | `voting_verification` | 99.33% (1.13%) | 70% | 0.40 | 47.15 | 60.0 | 60 | 4.35 | 193.05 (3.22×) | 4.05 | 0.6588 |
| 60 | `combined` | 99.33% (1.13%) | 70% | 0.40 | 47.15 | 60.0 | 60 | 4.35 | 193.05 (3.22×) | 4.05 | 0.6954 |

*Note:* `median_horizon` and `max_horizon` come from `results/execution_horizon_summary.csv` (5 conditions); `voting_verification` is identical to `combined` across all 20 seeds per length. True agent calls = `vote_count` for `baseline`/`majority_voting`/`voting_verification`/`combined` and `length + retry_count` for `validation`/`verification`.

### E1 & E2 (Additional): Execution Horizon & Survival Curves (`p=0.20`)
- **Sources:** `results/execution_horizon_summary.csv`, `results/survival_curves.csv`, `scripts/analyze_execution_horizon.py`, `scripts/analyze_survival_curves.py`, `notes/survival_analysis.md`.
- **Empirical Survival `S(k) = P(error_free_prefix ≥ k)` at `L=60`:**

| Step `k` | `baseline` | `validation` | `majority_voting` | `verification` | `combined` |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.70 | 0.70 | 0.85 | 0.95 | 1.00 |
| 5 | 0.35 | 0.35 | 0.55 | 0.90 | 0.90 |
| 10 | 0.25 | 0.25 | 0.40 | 0.85 | 0.85 |
| 20 | 0.05 | 0.05 | 0.15 | 0.60 | 0.80 |
| 30 | 0.00 | 0.00 | 0.10 | 0.60 | 0.75 |
| 40 | 0.00 | 0.00 | 0.05 | 0.50 | 0.75 |
| 50 | 0.00 | 0.00 | 0.05 | 0.35 | 0.70 |
| 60 | 0.00 | 0.00 | 0.05 | 0.25 | 0.70 |

- **Empirical H50 (last step `k` with `S(k) ≥ 0.50` from `survival_curves.csv`):**
  - `L=30`: `baseline` = **2** (`S(2)=0.65`, `S(3)=0.45`), `validation` = **2** (`S(2)=0.65`, `S(3)=0.45`), `majority_voting` = **6** (`S(6)=0.50`, `S(7)=0.45`), `verification` = **>30** (`S(30)=0.60`), `combined` = **>30** (`S(30)=0.75`).
  - `L=60`: `baseline` = **2** (`S(2)=0.65`, `S(3)=0.45`), `validation` = **2** (`S(2)=0.65`, `S(3)=0.45`), `majority_voting` = **6** (`S(6)=0.50`, `S(7)=0.45`), `verification` = **42** (`S(42)=0.50`, `S(43)=0.45`), `combined` = **>60** (`S(60)=0.70`).
  - *(Note: `voting_verification` is omitted from `survival_curves.csv` and `execution_horizon_summary.csv`, though its underlying values are identical to `combined`.)*

---

## 5. Statistical Evidence

All statistical scripts use **paired differences across 20 seeds**, `10,000` bootstrap resamples (`2.5%`/`97.5%` percentile 95% CI), `20,000` two-sided sign-flip permutations (`(count + 1) / 20001`), and `np.random.default_rng(42)`. Minimum attainable p-value is `1 / 20001 ≈ 0.00005`.

| Experiment | Source | Length | Comparison | Metric | Mean Diff | 95% Bootstrap CI | Raw `p` | Holm-Adj `p` | Multiple-Testing Corrected? |
|---|---|---:|---|---|---:|---:|---:|---:|---|
| **C4** | `voting_results.csv` / `analyze_voting_statistics.py` | 30 | `majority_voting` vs `baseline` | `step_accuracy` | +8.50 pp | [+6.50, +10.67] | 0.00005 | — | **No** (not saved to CSV) |
| **C4** | `voting_results.csv` / `analyze_voting_statistics.py` | 60 | `majority_voting` vs `baseline` | `step_accuracy` | +9.58 pp | [+8.17, +11.00] | 0.00005 | — | **No** (not saved to CSV) |
| **C5** | `combined_experiment_results.csv` / `analyze_c5_statistics.py` | 30 | `combined` vs `verification` | `step_accuracy` | +1.17 pp | [0.00, +2.50] | 0.09720 | — | **No** (not saved to CSV) |
| **C5** | `combined_experiment_results.csv` / `analyze_c5_statistics.py` | 30 | `combined` vs `majority_voting` | `step_accuracy` | +6.50 pp | [+5.00, +7.83] | 0.00005 | — | **No** (not saved to CSV) |
| **C5** | `combined_experiment_results.csv` / `analyze_c5_statistics.py` | 60 | `combined` vs `verification` | `step_accuracy` | +1.83 pp | [+1.08, +2.58] | 0.00090 | — | **No** (not saved to CSV) |
| **C5** | `combined_experiment_results.csv` / `analyze_c5_statistics.py` | 60 | `combined` vs `majority_voting` | `step_accuracy` | +6.42 pp | [+4.92, +7.92] | 0.00005 | — | **No** (not saved to CSV) |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 30 | `majority_independent` vs `majority_partial` | `step_accuracy` | +9.17 pp | [+7.00, +11.33] | 0.00005 | **0.00030** | Yes (6 tests) — *confounded* |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 30 | `majority_independent` vs `majority_full` | `step_accuracy` | +12.17 pp | [+10.00, +14.17] | 0.00005 | **0.00030** | Yes (6 tests) — *confounded* |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 30 | `majority_independent` vs `baseline` | `step_accuracy` | +11.83 pp | [+8.83, +15.33] | 0.00015 | **0.00030** | Yes (6 tests) — *confounded* |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 60 | `majority_independent` vs `majority_partial` | `step_accuracy` | +8.75 pp | [+6.83, +10.75] | 0.00005 | **0.00030** | Yes (6 tests) — *confounded* |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 60 | `majority_independent` vs `majority_full` | `step_accuracy` | +14.08 pp | [+11.67, +16.42] | 0.00005 | **0.00030** | Yes (6 tests) — *confounded* |
| **R2** | `correlation_statistics.csv` / `analyze_correlation_statistics.py` | 60 | `majority_independent` vs `baseline` | `step_accuracy` | +12.08 pp | [+9.25, +15.25] | 0.00005 | **0.00030** | Yes (6 tests) — *confounded* |

- **Missing statistical tests:** No formal tests exist for `verification` vs `baseline`, `verification` vs `majority_voting`, `combined` vs `baseline`, `task_success` or `error_free_prefix` in C4/C5, `validation` vs `baseline`, `majority_partial` vs `baseline` / `majority_full` in R2, or any comparison in C3.
- **Tiny Monte Carlo discrepancy (`C5` vs `R1` at `p=0.20`):** `analyze_c5_statistics.py` uses `rng.choice` sequentially across 4 tests (`L=30 combined vs verification p=0.09720`; `L=60 p=0.00090`), whereas `analyze_robustness_statistics.py` uses `rng.integers` across 72 tests (`L=30 p=0.09560`, Holm `1.0000`; `L=60 p=0.00080`, Holm `0.0264`). This is expected RNG-stream variance, not a data mismatch.

---

## 6. Ablation Findings (A1)

- **Sources:** `results/combined_experiment_results.csv`, `results/ablation_summary.csv`, `results/error_probability_experiments.csv`, `scripts/analyze_ablation.py`.
- **Key finding — Schema validation contributes zero incremental value in the combined scaffold:**
  - `combined` (`voting + validation + verification`) and `voting_verification` (`voting + verification`) produce **100% identical** `step_accuracy`, `task_success`, `error_free_prefix`, `retry_count`, `vote_count`, and `verification_failures` across **all 160 paired cells** in R1 (`p ∈ {0.05, 0.10, 0.20, 0.30}`, `L ∈ {30, 60}`, seeds `0–19`).
  - Total `validation_failures` across all 960 episodes in `error_probability_experiments.csv`: **0** in every condition.
  - Because `CombinedScaffold` still executes `derive_expected_action` + `validate_action` on every attempt, it adds minor wall-clock overhead (`0.4124 ms` vs `0.3786 ms` at `L=30, p=0.20`; `0.6954 ms` vs `0.6588 ms` at `L=60, p=0.20`) with zero reliability gain under syntactically valid errors.
  - Consequently, `voting_verification` strictly dominates `combined` on efficiency (and ties on every reliability metric) within the current benchmark.
- **Note on `validation` alone:** Identical to `baseline` everywhere (0 failures, 0 retries). Thus the active mechanisms in `combined` are exclusively **majority voting** and **oracle verification + retry**.

---

## 7. Robustness Findings (R1)

- **Sources:** `results/error_probability_experiments.csv`, `results/error_probability_summary.csv`, `results/robustness_statistical_analysis.csv`, `scripts/analyze_error_probability.py`, `scripts/analyze_robustness_statistics.py`.

### Summary Table — `L=60` (20 seeds per cell)

| Nominal `p` | Condition | Step Acc | Task Success | Mean Horizon | Mean Retries | True Agent Calls (× Baseline) |
|---:|---|---:|---:|---:|---:|---:|
| 0.05 | `baseline` / `validation` | 95.58% | 0% | 13.40 | 0.00 | 60.00 (1.00×) |
| 0.05 | `majority_voting` | 99.42% | 70% | 47.70 | 0.00 | 180.00 (3.00×) |
| 0.05 | `verification` | **100.00%** | **100%** | **60.00** | 2.95 | **62.95 (1.05×)** |
| 0.05 | `voting_verification` / `combined` | **100.00%** | **100%** | **60.00** | 0.35 | 181.05 (3.02×) |
| 0.10 | `baseline` / `validation` | 91.92% | 0% | 7.25 | 0.00 | 60.00 (1.00×) |
| 0.10 | `majority_voting` | 98.17% | 30% | 33.80 | 0.00 | 180.00 (3.00×) |
| 0.10 | `verification` | **99.92%** | **95%** | **59.60** | 4.75 | **64.75 (1.08×)** |
| 0.10 | `voting_verification` / `combined` | **99.92%** | **95%** | 57.15 | 1.05 | 183.15 (3.05×) |
| 0.20 | `baseline` / `validation` | 83.33% | 0% | 4.90 | 0.00 | 60.00 (1.00×) |
| 0.20 | `majority_voting` | 92.92% | 5% | 11.70 | 0.00 | 180.00 (3.00×) |
| 0.20 | `verification` | 97.50% | 25% | 34.65 | 11.20 | **71.20 (1.19×)** |
| 0.20 | `voting_verification` / `combined` | **99.33%** | **70%** | **47.15** | 4.35 | 193.05 (3.22×) |
| 0.30 | `baseline` / `validation` | 74.33% | 0% | 2.30 | 0.00 | 60.00 (1.00×) |
| 0.30 | `majority_voting` | 86.00% | 0% | 4.80 | 0.00 | 180.00 (3.00×) |
| 0.30 | `verification` | 93.50% | 0% | 11.25 | 14.80 | **74.80 (1.25×)** |
| 0.30 | `voting_verification` / `combined` | **97.50%** | **35%** | **33.00** | 8.15 | 204.45 (3.41×) |

### Summary Table — `L=30` (key rows; full 48 rows in `results/error_probability_summary.csv`)

| Nominal `p` | `baseline` Acc (TS) | `majority_voting` Acc (TS) | `verification` Acc (TS) | `voting_verification` Acc (TS) |
|---:|---:|---:|---:|---:|
| 0.05 | 94.83% (15%) | 99.50% (85%) | 100.00% (100%) | 100.00% (100%) |
| 0.10 | 91.33% (5%) | 98.17% (55%) | 100.00% (100%) | 99.83% (95%) |
| 0.20 | 84.17% (0%) | 92.67% (10%) | 98.00% (60%) | 99.17% (75%) |
| 0.30 | 75.83% (0%) | 86.33% (0%) | 93.33% (0%) | 97.83% (50%) |

### Holm-Corrected Significance Summary (`results/robustness_statistical_analysis.csv`, 72 tests)
- **Overall:** `53/72` raw `p < 0.05`; **`40/72`** Holm-adjusted `p < 0.05`.
- `voting_verification` vs `baseline`: `step_accuracy` **8/8**, `error_free_prefix` **8/8**, `task_success` **6/8** (not Holm-sig at `p=0.30, L=30` `p_adj=0.0576` and `p=0.30, L=60` `p_adj=0.4104`).
- `voting_verification` vs `majority_voting`: `step_accuracy` **5/8**, `error_free_prefix` **5/8**, `task_success` **3/8** (non-sig at `p=0.05, 0.10` where voting alone is already strong; strongly sig at `p=0.20, 0.30`).
- `voting_verification` vs `verification`: `step_accuracy` **3/8** (Holm-sig **only** at `p=0.20 L=60` `p_adj=0.0264`, `p=0.30 L=30` `p_adj=0.0066`, `p=0.30 L=60` `p_adj=0.0036`), `error_free_prefix` **2/8** (`p=0.30 L=30` `p_adj=0.0047`, `p=0.30 L=60` `p_adj=0.0047`), `task_success` **0/8** Holm-sig (raw `p < 0.05` in 3/8 cells, including `p=0.20 L=60` `p_adj=0.2925`, `p=0.30 L=30` `p_adj=0.0666`, `p=0.30 L=60` `p_adj=0.4104`).
- **Cost-aware takeaway:** Under low noise (`p=0.05, 0.10`), `verification` alone matches or beats `voting_verification` at **~1/3 the agent calls** (`1.05×–1.08×` vs `3.02×–3.05×`). Adding voting only provides a statistically significant accuracy advantage once base error rates become high (`p ≥ 0.20` at `L=60`, `p = 0.30` at `L=30`).

---

## 8. Error Correlation Findings (R2) — **Confounded**

- **Sources:** `results/correlation_experiments.csv`, `results/correlation_summary.csv`, `results/correlation_statistics.csv`, `scripts/run_correlation_experiments.py`, `scripts/analyze_correlation_experiments.py`, `scripts/analyze_correlation_statistics.py`, `notes/correlation_analysis.md`.

| Length | Condition | Agent Class & Seed | Step Acc (SD) | Task Success | Mean Horizon | Median Horizon | Mean Latency (ms) |
|---:|---|---|---:|---:|---:|---:|---:|
| 30 | `baseline` | `NoisyMockAgent(seed=seed)` | 80.83% (7.71%) | 0% | 4.75 | 3.5 | 0.135 |
| 30 | `majority_independent` | `NoisyMockAgent(seed=seed*100+i)` | 92.67% (3.84%) | 10% | 10.00 | 5.5 | 0.343 |
| 30 | `majority_partial` (`r=0.5`) | `CorrelatedNoisyMockAgent(seed=seed*100+i)` | 83.50% (6.26%) | 0% | 5.50 | 2.5 | 0.294 |
| 30 | `majority_full` (`r=1.0`) | `CorrelatedNoisyMockAgent(seed=seed*100+i)` | 80.50% (4.87%) | 0% | 3.70 | 2.0 | 0.307 |
| 60 | `baseline` | `NoisyMockAgent(seed=seed)` | 80.83% (5.66%) | 0% | 4.75 | 3.5 | 0.250 |
| 60 | `majority_independent` | `NoisyMockAgent(seed=seed*100+i)` | 92.92% (3.58%) | 5% | 11.70 | 5.5 | 0.648 |
| 60 | `majority_partial` (`r=0.5`) | `CorrelatedNoisyMockAgent(seed=seed*100+i)` | 84.17% (5.14%) | 0% | 5.90 | 2.5 | 0.596 |
| 60 | `majority_full` (`r=1.0`) | `CorrelatedNoisyMockAgent(seed=seed*100+i)` | 78.83% (4.69%) | 0% | 2.95 | 1.5 | 0.597 |

### **CRITICAL CONFOUNDS IDENTIFIED IN R2**
1. **Effective error-rate mismatch (`NoisyMockAgent` vs `CorrelatedNoisyMockAgent`):** `majority_independent` and `baseline` use `NoisyMockAgent` (cannot corrupt `balance_check` with `wrong_amount`, expected `p_eff ≈ 0.1824`), while `majority_partial` and `majority_full` use `CorrelatedNoisyMockAgent` (corrupts `balance_check`, `p_eff = 0.2000`). Theoretical 3-agent independent majority-voting accuracy is **93.05%** at `p_eff=0.1824` (observed `92.67%` / `92.92%`) vs **91.73%** at `p_eff=0.2000` — meaning **~1.32 pp** of the reported gap between independent and correlated voting is attributable to the agent-class bug rather than correlation.
2. **Baseline RNG-seed mismatch:** R2's `baseline` uses `seed=seed` (accuracy **80.83%** at both lengths) instead of `seed=seed*100` used in C4/C5/R1 (accuracy **84.17%** at `L=30`, **83.33%** at `L=60`). That single seed change inflates `majority_independent vs baseline` from **+8.50 / +9.58 pp** (C4/C5) to **+11.83 / +12.08 pp** (R2), and makes `majority_full` appear slightly *worse* than `baseline` (`-0.33 pp` at `L=30`, `-2.00 pp` at `L=60`) even though full correlation is mathematically equivalent to a single `CorrelatedNoisyMockAgent`.
3. **Unused parameter & dead code:** `CorrelatedNoisyMockAgent.correlation` is validated and stored in `__init__` but never read inside `act()` (correlation is controlled externally via `shared_mode_schedule` in `run_correlation_experiments.py`). `make_shared_errors()` in `run_correlation_experiments.py` is dead code.
4. **Missing overhead columns:** `correlation_experiments.csv` omits `error_count`, `vote_count`, `tie_count`, and `recovery_rate`.
5. **Bottom line:** The *qualitative* direction (error correlation severely degrades majority voting gains) is robust and much larger than the ~1.3–2.0 pp confound, **but the exact point estimates and CIs in `correlation_statistics.csv` and `notes/correlation_analysis.md` should NOT be reported as unconfounded causal effect sizes without re-running R2 using a single unified agent class and matched RNG seeds.**

---

## 9. Limitations to Acknowledge in the Paper

1. **Simulated mock agents instead of real LLMs:** Every experiment uses deterministic or synthetic-noise Python functions calling `action_from_public_input(step, balances)`. No real language model, prompt, tokenizer, or tool-calling API is evaluated. Results characterize scaffolding *mechanisms* under controlled error models, not real LLM capabilities or failure modes.
2. **Oracle verifier assumption:** `VerificationScaffold`, `VotingVerificationScaffold`, and `CombinedScaffold` call `verify_action(action, step, balances)`, which uses `derive_expected_action` — mathematically identical to the environment's ground-truth `LedgerEnv.expected_action()`. Real-world self-verification is imperfect and can suffer correlated false negatives/false positives (cf. Huang et al. 2023). Thus C2/C5/R1 represent an **upper bound** on single-retry verification when errors are independent across attempts.
3. **Independence & correlation assumptions:** C4, C5, A1, and R1 assume i.i.d. error draws across candidates and retries. Real LLM outputs exhibit strong prompt-, context-, and instruction-dependent error correlation, which R2 shows erodes majority voting benefits. Additionally, R2 tests only one synthetic mixture-of-shared-and-independent error mechanism at a single nominal `p=0.20` with no correlation × verification interaction.
4. **Context compaction limitations (C3):** `ContextAwareMockAgent` ignores the context dictionary when acting and injects zero errors, with only 5 seeds (`0–4`) and `context_entries` as a proxy for tokens. C3 cannot test error propagation, retrieval degradation, or loss of critical history after compaction.
5. **Non-halting environment & lack of error compounding:** `LedgerEnv._record_error` leaves balances untouched and advances to the next instruction. Errors never corrupt downstream balance state (unlike real stateful agents where one bad transfer corrupts every subsequent balance check). Note also that `recovery_rate` is `None` whenever `error_count == 0` (e.g., 124/160 rows each for `combined` and `voting_verification` in R1) and reflects only independent noise reverting on the next step rather than genuine recovery.
6. **Sample size, seed count, and nested-prefix dependence:** All main experiments use `n = 20` seeds per cell (C3 uses `n = 5`). Binary `task_success` at `n = 20` has wide uncertainty (e.g., 1 episode = 5 pp; 0/8 Holm-significant differences between `voting_verification` and `verification` on `task_success` in R1). Because `L=30` episodes are exact prefixes of `L=60` episodes, the two horizons are **not independent replicates**.
7. **Statistical testing assumptions:** Two-sided sign-flip permutation tests assume symmetry of paired differences around zero under the null, which can be strained for skewed metrics like `error_free_prefix` or bounded `task_success`. C4 and C5 scripts lack multiple-testing correction, and `robustness_statistical_analysis.csv` applies Holm correction across all 72 tests simultaneously (making power conservative for `task_success`).
8. **Latency & cost measurement limitations:** Measured latencies (`0.12–0.74 ms` per episode via `time.perf_counter`) reflect local Python dict/copy execution noise, not LLM inference latency, queueing, or token costs. Cost-awareness is therefore best framed in terms of **agent-call multiplier** (`1.00×` to `3.41×`) rather than wall-clock milliseconds or dollars.
9. **Generalizability:** Findings are limited to a 3-account, 4-operation synthetic ledger with exact deterministic semantics, horizon ≤ 60, `num_candidates = 3`, `max_retries = 1`, and uniform error-type sampling. Open-ended tasks, ambiguous instructions, noisy verifiers, larger candidate counts, and higher retry budgets remain untested.

---

## 10. Missing Information, Inconsistencies & Unresolved Issues

| # | Issue | Severity | Evidence |
|---|---|---|---|
| 1 | **R2 agent-class & baseline-seed confound** (`NoisyMockAgent` vs `CorrelatedNoisyMockAgent`; `seed=seed` vs `seed=seed*100`) | **High** | `scripts/run_correlation_experiments.py` lines 95–125; `src/ledger/scaffolds/agent.py` lines 55–80 vs 214–234; `results/correlation_experiments.csv`. |
| 2 | **Oracle verifier / zero verifier error rate** — C2/C5/R1 assume a perfect verifier, leaving imperfect verification unmeasured | **High** | `src/ledger/scaffolds/verifier.py`; `src/ledger/scaffolds/scaffolds.py`. |
| 3 | **`NoisyMockAgent` silently skips `wrong_amount` on `balance_check`** (~26.4% of steps), making effective error rate `≈ 0.912 ×` nominal `p` | **Medium-High** | `src/ledger/scaffolds/agent.py` line 60–62; observed vs nominal baseline error rates across all `p` in `error_probability_experiments.csv`. |
| 4 | **`C1` never tested with malformed schema inputs in any experiment CSV** (0 failures in 960 episodes) | **Medium** | `results/error_probability_experiments.csv` (`validation_failures == 0` for all 6 conditions). |
| 5 | **`C3` lacks error injection, context-dependent behavior, and any analysis script** | **Medium** | `src/ledger/scaffolds/agent.py` (`ContextAwareMockAgent`); `scripts/run_context_experiments.py`. |
| 6 | **Outdated/incomplete summary CSVs** (`combined_experiment_summary.csv`, `execution_horizon_summary.csv`, `survival_curves.csv` omit `voting_verification`) | **Medium** | 5 conditions vs 6 in `combined_experiment_results.csv` and `ablation_summary.csv`. |
| 7 | **Inconsistent `vote_count` logging** (`0` for `validation` and `verification`; `length` for `baseline`) | **Medium** | `scripts/run_combined_experiments.py` lines 102–112. |
| 8 | **Protocol & config drift:** `configs/experiments/base.yaml` unused; no dev/test seed split (`1000–1049` vs `0–39` planned, `0–19` used); `max_errors: 8` not enforced; `notes/env_spec.md` omits `expected_balance` from `balance_check` schema | **Medium** | `configs/experiments/base.yaml`, `notes/protocol.md`, `notes/env_spec.md`, `src/ledger/scaffolds/env.py`. |
| 9 | **Minor doc/filename issues:** `notes/c5_statisctical_summary.md` typo (`statisctical`); `notes/voting_summary.md` rounds `9.58 pp` gain to `9.59 pp`; `notes/voting_statistics.md` prints `<0.0001` instead of `0.00005`; C4/C5 statistical scripts don't save CSVs or apply Holm correction; `notes/survival_analysis.md` omits `L=30`. | **Low** | Direct comparison with CSVs and scripts. |
| 10 | **Missing raw outputs & artifacts:** `results/raw/`, `results/figures/`, and `report/` are empty; no failure-category breakdown CSVs exist (despite `env_spec.md` & `protocol.md` listing failure categories as a metric). | **Low-Medium** | Directory listing. |
| 11 | **Missing tests on R1/R2 claims:** No unit test asserts that `CorrelatedNoisyMockAgent` produces correlated errors when given `shared_mode_schedule` (only `error_probability=0.0` is tested in `test_correlated_agent.py`). | **Low** | `tests/test_correlated_agent.py`. |

---

## 11. Recommended Final Tables and Figures for the Paper

### Recommended Tables
1. **Table 1 — Benchmark & Scaffold Design Matrix:** Summarizing C0–C5, A1, R1, R2, conditions, error-model assumptions, oracle vs non-oracle components, seeds, lengths, and exact CSV sources (note `voting_verification` vs `combined` and R2's caveat).
2. **Table 2 — Core Comparison at `p=0.20` (`L=30, 60`, `n=20`):** `step_accuracy` (mean ± SD), `task_success`, `mean/median/max error_free_prefix`, `H50`, `mean_errors`, `mean_retries`, **true agent calls (× baseline)**, and `mean_ties` from `results/combined_experiment_results.csv`, `ablation_summary.csv`, `execution_horizon_summary.csv`, and `survival_curves.csv`. *(Highlight that `validation == baseline` and `combined == voting_verification`.)*
3. **Table 3 — Robustness & Cost-Aware Frontier (`p ∈ {0.05, 0.10, 0.20, 0.30}`, `L=60`):** From `results/error_probability_summary.csv` and `error_probability_experiments.csv`, contrasting reliability (`step_accuracy`, `task_success`, `mean_horizon`) against **true agent calls (`1.00×` to `3.41×`)**. Include `L=30` in Appendix.
4. **Table 4 — Paired Statistical Inference Summary:** Unified table showing mean paired difference, 95% bootstrap CI, raw `p`, and Holm-adjusted `p` for C4, C5, and R1 (`results/robustness_statistical_analysis.csv` — key cells in main text, full 72-row table in Appendix).
5. **Table 5 — Context Compaction Mechanics (Appendix or Short Subsection):** `results/context_compaction_results.csv` showing `mean/max_context_size` and `compactions`, explicitly framed as a data-structure check rather than reliability evidence.
6. **Table 6 — Error Correlation Sensitivity (ONLY after fixing R2 confound, or clearly labeled preliminary):** `results/correlation_summary.csv` + `results/correlation_statistics.csv`.

### Recommended Figures *(none generated yet — `results/figures/` is empty)*
1. **Figure 1 — Empirical Survival Curves `S(k)` (`L=60`, `p=0.20`):** Plot `S(k) = P(error_free_prefix ≥ k)` for `k=1..60` across `baseline`, `validation`, `majority_voting`, `verification`, and `voting_verification` (= `combined`), with horizontal dashed line at `S(k)=0.50` marking `H50`. *(Source: `results/survival_curves.csv`.)*
2. **Figure 2 — Reliability vs. Nominal Error Probability (`R1`, `L=30` & `L=60`):** Two-panel plot of `step_accuracy` and `task_success` (or `mean_error_free_prefix`) across `p ∈ {0.05, 0.10, 0.20, 0.30}` with bootstrap/SE error bars. *(Source: `results/error_probability_experiments.csv`.)*
3. **Figure 3 — Cost-Aware Pareto Frontier (Accuracy / `task_success` vs. True Agent Calls `× Baseline`):** Multi-facet plot by `p ∈ {0.05, 0.10, 0.20, 0.30}` at `L=60`, visually showing the regime shift where `verification` (`1.05×–1.08×`) dominates at low `p` while `voting_verification` (`3.22×–3.41×`) pulls ahead at high `p`. *(Source: `results/error_probability_experiments.csv`.)*
4. **Figure 4 — Error Correlation Degradation Curve (`R2`):** Bar/line chart of `step_accuracy` and `mean_error_free_prefix` vs pairwise correlation (`0.0, 0.5, 1.0`) alongside `baseline`. *(Should be plotted from a **re-run, de-confounded** R2 experiment.)*

---

## 12. Final Assessment (Part 6 Questions)

1. **Which experiments are complete?**
   - **Data-complete and internally verified:** **C4** (majority voting), **C5** (combined scaffolding, `combined_experiment_results.csv`), **A1** (ablation study, `ablation_summary.csv`), and **R1** (error probability robustness + 72 Holm-corrected tests).
   - **Complete within narrow synthetic scope (limitations must be stated):** **C1** (schema validation — zero malformed inputs tested), **C2** (oracle verification — embedded in C5/R1), **C3** (context compaction — deterministic, error-free, 5 seeds), **E1** & **E2** (horizon and survival — missing `voting_verification` row/series, though identical to `combined`).
   - **Complete on disk but confounded:** **R2** (error correlation).

2. **Which experiments need further verification (or clean re-run before final submission)?**
   - **R2 (highest priority):** Re-run with a **single unified agent class** (e.g., `CorrelatedNoisyMockAgent` across all 4 conditions including `baseline` and `majority_independent`) and **matched RNG seeds**, and log `error_count`, `vote_count`, and `tie_count`.
   - **Imperfect verifier ablation (strongly recommended for paper strength):** Currently C2/C5/R1 assume an oracle verifier. Testing even synthetic verifier false-negative rates (e.g., 5%–20%) would substantially strengthen claims for a cost-aware scaffolding study.
   - **Optional cleanups:** Regenerate `execution_horizon_summary.csv`, `survival_curves.csv`, and `combined_experiment_summary.csv` (or retire `combined_experiment_summary.csv`) so all 6 conditions appear consistently; add malformed-action rate if claiming anything about C1; add statistical test CSVs with Holm correction for C4/C5.
   - **If making real-world LLM claims:** Requires at least a small validation run with a local open-weight model (not yet run).

3. **Are there any results we should exclude from the paper?**
   - **Exclude as superseded/duplicate:** `results/combined_experiment_results_c5_original.csv` (archived 5-condition snapshot), `results/combined_experiment_summary.csv` (outdated 5-condition summary).
   - **Do NOT present as causal evidence without qualification/re-run:**
     - **R2 exact point estimates** (`correlation_statistics.csv`, `notes/correlation_analysis.md`) until the `NoisyMockAgent` vs `CorrelatedNoisyMockAgent` and `seed=seed` confounds are resolved.
     - **C3** as evidence of improved long-horizon *reliability* (only valid as a context-size bounding check).
     - **C1** as evidence that schema validation is generally ineffective (only valid for *syntactically valid* errors).
     - **Wall-clock latency (`latency_seconds`)** as a proxy for real LLM serving cost/latency (use true agent-call multiplier instead).
     - **`combined` vs `voting_verification` as distinct empirical wins** (they are numerically identical on every metric).

4. **What are the strongest research findings?**
   1. **Oracle verification + retry dominates the cost–reliability frontier at low error rates:** At `L=60`, `p=0.05` (`100%` TS, `62.95` calls = `1.05×`) and `p=0.10` (`95%` TS, `64.75` calls = `1.08×`), `verification` matches `voting_verification` at roughly **one-third the agent calls** (`3.02×–3.05×`).
   2. **Voting + verification shines specifically under higher noise and longer horizons:** At `L=60, p=0.20`, `voting_verification` reaches `99.33%` accuracy (`70%` TS, `H=47.15`, `H50 > 60`) vs `verification` (`97.50%`, `25%` TS, `H=34.65`, `H50=42`; Holm `p_adj=0.0264` on accuracy) and `majority_voting` (`92.92%`, `5%` TS, `H=11.70`, `H50=6`; Holm `p_adj=0.0036`). At `p=0.30`, the accuracy gap over `verification` grows to `+4.00 pp` (`L=60`, `p_adj=0.0036`) and `+4.50 pp` (`L=30`, `p_adj=0.0066`), and `error_free_prefix` increases by `+21.75` steps (`L=60`, `p_adj=0.0047`).
   3. **Schema validation provides zero benefit when errors are syntactically valid (A1):** `0` validation failures across all `960` episodes in R1; `voting_verification` matches `combined` identically across every seed, length, and noise level.
   4. **Qualitative fragility of majority voting under correlated errors (R2, pending de-confounded re-run):** Introducing error correlation sharply reduces majority voting accuracy relative to independent voting, demonstrating that independence assumptions drive much of voting's benefit.
   5. **Compounding gap between step accuracy and full-task success:** Even at `~93%` step accuracy (`majority_voting`, `p=0.20, L=60`), full-episode error-free success collapses to **`5%`** (and `0%` at `baseline`'s `83.33%`), illustrating why step accuracy alone masks long-horizon fragility.

5. **What important limitations should we acknowledge?**
   - Mock agents (no real LLMs), oracle verifier (no verifier error), independent-error assumptions in C4/C5/R1, non-halting environment without state corruption propagation, effective error-rate discrepancy in `NoisyMockAgent`, R2 agent-class/seed confound, passive/error-free C3, small seed count (`n=20`; `n=5` for C3), nested `L=30`/`L=60` prefixes, non-LLM `latency_seconds`, and single synthetic Ledger task family.

6. **Are we ready to begin writing the research paper?**
   - **Not quite yet for a submission-ready draft — YES for a scoped methodology/position paper *after* one targeted fix.**
   - All existing CSV numbers for C4, C5, A1, and R1 are internally consistent, reproducible, and statistically verified.
   - **Before writing the Results section**, resolve **one critical blocker** (re-run R2 with a unified agent class and matched seeds so the correlation effect sizes are unconfounded) and decide whether the paper's framing is **(a) a controlled simulation / benchmark study** (honestly scoped to synthetic agents + oracle verification, optionally adding a small imperfect-verifier sweep and figures in `results/figures/`), which is very close to ready, or **(b) an empirical LLM reliability paper**, which is **not ready** without real model evaluations.
