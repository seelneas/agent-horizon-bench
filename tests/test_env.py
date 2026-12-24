import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv


initial_balances, steps = make_task(seed=42, length=10)

env = LedgerEnv(initial_balances, steps)

while not env.done:
    action = env.expected_action()
    result = env.step(action)
    print(
        f"Step {env.current_step}: "
        f"correct={result['correct']}, "
        f"balances={result['balances']}"
    )

print("\nFinal summary:")
print(env.summary())
