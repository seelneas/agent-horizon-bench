import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import NoisyMockAgent
from src.ledger.scaffolds.scaffolds import CombinedScaffold
from src.ledger.scaffolds.evaluate import evaluate_episode


def test_combined_scaffold_executes_valid_actions():
    initial_balances, steps = make_task(seed=42, length=30)
    env = LedgerEnv(initial_balances, steps)

    agents = [
        NoisyMockAgent(error_probability=0.2, seed=100 + i)
        for i in range(3)
    ]

    scaffold = CombinedScaffold(
        agents=agents,
        num_candidates=3,
        max_retries=1,
    )

    results = evaluate_episode(env, scaffold)

    assert results["total_steps"] == 30
    assert results["successful_steps"] == 30
    assert results["error_count"] == 0
    assert scaffold.voting.vote_count >= 90
