import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))



from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import MockAgent
from src.ledger.scaffolds.evaluate import evaluate_episode


def test_evaluator_measures_successful_execution():
    initial_balances, steps = make_task(seed=42, length=10)
    env = LedgerEnv(initial_balances, steps)

    agent = MockAgent()
    results = evaluate_episode(env, agent)

    assert results["total_steps"] == 10
    assert results["successful_steps"] == 10
    assert results["error_count"] == 0
    assert results["step_accuracy"] == 1.0
    assert results["task_success"] is True
    assert results["error_free_prefix"] == 10

