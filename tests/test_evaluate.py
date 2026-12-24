import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import MockAgent
from src.ledger.scaffolds.evaluate import evaluate_episode

initial_balances, steps = make_task(seed=42, length=10)

env = LedgerEnv(initial_balances, steps)

agent = MockAgent(
    error_steps={2, 5},
    error_type="wrong_amount",
)

results = evaluate_episode(env, agent)

for key, value in results.items():
    print(f"{key}: {value}")
