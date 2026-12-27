import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.agent import CorrelatedNoisyMockAgent
from src.ledger.scaffolds.tasks import make_task


def test_correlated_agent_without_errors():
    initial_balances, steps = make_task(seed=42, length=10)

    agent = CorrelatedNoisyMockAgent(
        error_probability=0.0,
        correlation=0.0,
        seed=42,
    )

    balances = initial_balances.copy()

    for index, step in enumerate(steps):
        action = agent.act(step, balances, index)

        assert isinstance(action, dict)
        assert action["type"] == step.kind
