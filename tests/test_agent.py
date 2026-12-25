
import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import MockAgent


def test_mock_agent_injects_expected_errors():
    initial_balances, steps = make_task(seed=42, length=10)
    env = LedgerEnv(initial_balances, steps)

    agent = MockAgent(
        error_steps={2, 5},
        error_type="wrong_amount",
    )

    incorrect_steps = []

    while not env.done:
        index = env.current_step
        public_step = env.steps[index]
        public_balances = env.balances.copy()

        action = agent.act(public_step, public_balances, index)
        result = env.step(action)

        if not result["correct"]:
            incorrect_steps.append(index)

    assert incorrect_steps == [2, 5]
    assert env.summary()["error_count"] == 2

