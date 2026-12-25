import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv


def test_environment_executes_valid_actions():
    initial_balances, steps = make_task(seed=42, length=10)
    env = LedgerEnv(initial_balances, steps)

    while not env.done:
        action = env.expected_action()
        result = env.step(action)
        assert result["correct"] is True

    summary = env.summary()

    assert summary["successful_steps"] == 10
    assert summary["error_count"] == 0
    assert summary["final_balances"] == {
        "A": 191,
        "B": 182,
        "C": 222,
    }
