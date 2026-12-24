import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import ContextAwareMockAgent
from src.ledger.scaffolds.context import ExecutionContext
from src.ledger.scaffolds.evaluate import evaluate_episode


def run_experiment(compact_every=None):
    initial_balances, steps = make_task(seed=42, length=30)

    env = LedgerEnv(initial_balances, steps)

    agent = ContextAwareMockAgent()

    context = ExecutionContext(
        initial_balances,
        compact_every=compact_every,
    )

    results = evaluate_episode(
        env,
        agent,
        context_manager=context,
    )

    return results


print("FULL HISTORY")
full_results = run_experiment(compact_every=None)

for key, value in full_results.items():
    print(f"{key}: {value}")


print("\nCOMPACTION EVERY 10 STEPS")
compact_results = run_experiment(compact_every=10)

for key, value in compact_results.items():
    print(f"{key}: {value}")


print("\nCOMPARISON")
print(
    "Full history maximum context:",
    full_results["max_context_size"],
)
print(
    "Compacted maximum context:",
    compact_results["max_context_size"],
)
print(
    "Full history task success:",
    full_results["task_success"],
)
print(
    "Compacted task success:",
    compact_results["task_success"],
)
