
"""Public execution context and periodic context compaction."""

from copy import deepcopy


class ExecutionContext:
    def __init__(self, initial_balances, compact_every=None):
        self.initial_balances = deepcopy(initial_balances)
        self.compact_every = compact_every

        self.history = []
        self.summary = None
        self.compaction_count = 0

    def add(self, step_index, step, action, result):
        """Add one completed operation to public context."""

        entry = {
            "step": step_index + 1,
            "instruction": {
                "kind": step.kind,
                "account": step.account,
                "target": step.target,
                "amount": step.amount,
            },
            "action": deepcopy(action),
            "correct": result["correct"],
        }

        self.history.append(entry)

        if (
            self.compact_every is not None
            and len(self.history) >= self.compact_every
        ):
            self.compact(result["balances"])

    def compact(self, current_balances):
        """Replace accumulated history with a compact state summary."""

        previous_entries = len(self.history)

        self.summary = {
            "completed_steps": (
                self.summary["completed_steps"] + previous_entries
                if self.summary else previous_entries
            ),
            "current_balances": deepcopy(current_balances),
            "total_recorded_operations": (
                self.summary["total_recorded_operations"] + previous_entries
                if self.summary else previous_entries
            ),
            "successful_operations": (
                sum(item["correct"] for item in self.history)
                + (
                    self.summary["successful_operations"]
                    if self.summary else 0
                )
            ),
        }

        self.history = []
        self.compaction_count += 1

    def get_context(self):
        """Return a copy of the context visible to the agent."""

        return {
            "summary": deepcopy(self.summary),
            "recent_history": deepcopy(self.history),
        }
