import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


from src.ledger.scaffolds.tasks import make_task
from src.ledger.scaffolds.env import LedgerEnv
from src.ledger.scaffolds.agent import RetryAwareMockAgent
from src.ledger.scaffolds.scaffolds import VerificationScaffold
from src.ledger.scaffolds.evaluate import evaluate_episode


def test_verification_scaffold_retries_incorrect_actions():
    initial_balances, steps = make_task(seed=42, length=10)
    env = LedgerEnv(initial_balances, steps)

    agent = RetryAwareMockAgent(
        error_steps={2, 5},
        error_type="wrong_amount",
    )

    scaffold = VerificationScaffold(agent, max_retries=1)

    results = evaluate_episode(env, scaffold)

    assert results["task_success"] is True
    assert results["successful_steps"] == 10
    assert results["error_count"] == 0
    assert scaffold.verification_failures == 2
    assert scaffold.retry_count == 2

