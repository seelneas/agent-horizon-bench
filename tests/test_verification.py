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

# Generate a reproducible task.
initial_balances, steps = make_task(seed=42, length=10)
env = LedgerEnv(initial_balances, steps)

# Inject wrong amounts on the first attempts at steps 2 and 5.
agent = RetryAwareMockAgent(
    error_steps={2, 5},
    error_type="wrong_amount",
)

# Enable one retry per failed verification.
scaffold = VerificationScaffold(
    agent,
    max_retries=1,
)

results = evaluate_episode(env, scaffold)

print("Evaluation results:")
for key, value in results.items():
    print(f"{key}: {value}")

print("Verification failures:", scaffold.verification_failures)
print("Retry count:", scaffold.retry_count)

