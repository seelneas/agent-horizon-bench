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

    return evaluate_episode(
        env,
        agent,
        context_manager=context,
    )


def test_context_compaction_reduces_context_size():
    full_results = run_experiment(compact_every=None)
    compact_results = run_experiment(compact_every=10)

    assert full_results["task_success"] is True
    assert compact_results["task_success"] is True

    assert full_results["step_accuracy"] == 1.0
    assert compact_results["step_accuracy"] == 1.0

    assert (
        compact_results["max_context_size"]
        < full_results["max_context_size"]
    )

    assert compact_results["context_compactions"] == 3
