
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv


def test_environment_rejects_incorrect_action():
    initial_balances, steps = make_task(seed=42, length=10)
    env = LedgerEnv(initial_balances, steps)

    wrong_action = env.expected_action()

    if "amount" in wrong_action:
        wrong_action["amount"] += 1
    elif wrong_action["type"] == "balance_check":
        wrong_action["expected_balance"] += 1
    else:
        raise AssertionError("Unexpected action format.")

    result = env.step(wrong_action)

    assert result["correct"] is False
    assert env.summary()["error_count"] == 1
