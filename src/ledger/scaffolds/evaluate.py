
"""Evaluate an agent using only public task information."""

import time


def evaluate_episode(env, agent):
    start_time = time.perf_counter()

    successful_steps = 0
    recoveries = 0
    previous_step_failed = False

    while not env.done:
        step_index = env.current_step
        public_step = env.steps[step_index]

        # Give the agent only the public instruction and a snapshot
        # of the current account balances.
        public_balances = env.balances.copy()

        action = agent.act(
            public_step,
            public_balances,
            step_index,
        )

        result = env.step(action)
        correct = result["correct"]

        if correct:
            successful_steps += 1

            if previous_step_failed:
                recoveries += 1

            previous_step_failed = False
        else:
            previous_step_failed = True

    latency = time.perf_counter() - start_time
    summary = env.summary()

    total_steps = summary["total_steps"]
    errors = summary["error_count"]

    error_free_prefix = 0
    for item in env.history:
        if not item["correct"]:
            break
        error_free_prefix += 1

    return {
        "total_steps": total_steps,
        "successful_steps": successful_steps,
        "error_count": errors,
        "step_accuracy": (
            successful_steps / total_steps if total_steps else 0
        ),
        "error_free_prefix": error_free_prefix,
        "task_success": errors == 0,
        "recoveries": recoveries,
        "recovery_rate": recoveries / errors if errors else None,
        "latency_seconds": latency,
        "final_balances": env.balances.copy(),
    }
