
"""Evaluate agents with optional execution-context management."""

import time


def evaluate_episode(env, agent, context_manager=None):
    start_time = time.perf_counter()

    successful_steps = 0
    recoveries = 0
    previous_step_failed = False

    while not env.done:
        step_index = env.current_step
        public_step = env.steps[step_index]
        public_balances = env.balances.copy()

        if context_manager is None:
            action = agent.act(
                public_step,
                public_balances,
                step_index,
            )
        else:
            public_context = context_manager.get_context()

            action = agent.act(
                public_step,
                public_balances,
                step_index,
                public_context,
            )

        result = env.step(action)
        correct = result["correct"]

        if context_manager is not None:
            context_manager.add(
                step_index,
                public_step,
                action,
                result,
            )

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

    results = {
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

    if context_manager is not None:
        sizes = agent.context_sizes

        results.update({
            "context_compactions": context_manager.compaction_count,
            "mean_context_size": (
                sum(sizes) / len(sizes) if sizes else 0
            ),
            "max_context_size": max(sizes, default=0),
        })

    return results
