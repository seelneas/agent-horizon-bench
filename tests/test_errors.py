
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv

initial_balances, steps = make_task(seed=42, length=10)
env = LedgerEnv(initial_balances, steps)

# Intentionally submit an incorrect amount.
wrong_action = env.expected_action()

if "amount" in wrong_action:
    wrong_action["amount"] += 1
elif wrong_action["type"] == "balance_check":
    wrong_action["expected_balance"] += 1
else:
    raise RuntimeError("Unexpected action format for this test.")

result = env.step(wrong_action)

print("Action result:", result)
print("Episode summary:", env.summary())
