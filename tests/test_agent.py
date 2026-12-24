import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import MockAgent

initial_balances, steps = make_task(seed=42, length=10)

env = LedgerEnv(initial_balances, steps)

# Introduce errors at operations 3 and 6.
agent = MockAgent(
    error_steps={2, 5},
    error_type="wrong_amount",
)

while not env.done:
    index = env.current_step
    expected = env.expected_action()

    action = agent.act(expected, index)
    result = env.step(action)

    print(
        f"Step {index + 1}: "
        f"correct={result['correct']}"
    )

print("\nFinal summary:")
print(env.summary())
