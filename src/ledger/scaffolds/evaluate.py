
"""Evaluation utilities for Ledger agent experiments."""

import time


def evaluate_episode(env, agent):
    """Run one episode and collect reliability metrics."""

    start_time = time.perf_counter()

    while not env.done:
        index = env.current_step
        expected = env.expected_action()

        action = agent.act(expected, index)
        env.step(action)

    elapsed = time.perf_counter() - start_time
    summary = env.summary()

    total = summary["total_steps"]
    successful = summary["successful_steps"]
    errors = summary["error_count"]

    # Consecutive successful operations from the beginning.
    prefix = 0
    for item in env.history:
        if not item["correct"]:
            break
        prefix += 1

    # Recovery: a correct operation immediately after an error.
    recoveries = 0
    for previous, current in zip(
        env.history,
        env.history[1:],
    ):
        if not previous["correct"] and current["correct"]:
            recoveries += 1

    recovery_rate = (
        recoveries / errors if errors > 0 else None
    )

    return {
        "total_steps": total,
        "successful_steps": successful,
        "error_count": errors,
        "step_accuracy": successful / total if total else 0,
        "error_free_prefix": prefix,
        "task_success": errors == 0,
        "recoveries": recoveries,
        "recovery_rate": recovery_rate,
        "latency_seconds": elapsed,
        "final_balances": summary["final_balances"],
    }
