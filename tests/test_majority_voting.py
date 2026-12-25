import sys

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ledger.scaffolds.scaffolds import MajorityVotingScaffold


class FixedAgent:
    """Test agent that always returns a predetermined action."""

    def __init__(self, action):
        self.action = action
        self.calls = 0

    def act(self, step, balances, step_index):
        self.calls += 1
        return self.action.copy()


def test_majority_voting_selects_most_common_action():
    correct_action = {"type": "deposit", "account": "A", "amount": 20}
    wrong_action = {"type": "deposit", "account": "B", "amount": 20}

    agents = [
        FixedAgent(correct_action),
        FixedAgent(wrong_action),
        FixedAgent(correct_action),
    ]

    scaffold = MajorityVotingScaffold(agents)

    result = scaffold.act(None, {}, 0)

    assert result == correct_action
    assert scaffold.vote_count == 3
    assert scaffold.tie_count == 0

    for agent in agents:
        assert agent.calls == 1


def test_majority_voting_breaks_ties_deterministically():
    actions = [
        {"type": "deposit", "account": "A", "amount": 10},
        {"type": "deposit", "account": "B", "amount": 20},
        {"type": "deposit", "account": "C", "amount": 30},
    ]

    agents = [FixedAgent(action) for action in actions]
    scaffold = MajorityVotingScaffold(agents)

    result = scaffold.act(None, {}, 0)

    assert result == actions[0]
    assert scaffold.tie_count == 1
    assert scaffold.vote_count == 3
