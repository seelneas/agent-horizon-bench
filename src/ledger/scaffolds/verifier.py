
"""Independent semantic verification of Ledger actions."""

def derive_expected_action(step, current_balances):
    if step.kind == "deposit":
        return {
            "type": "deposit",
            "account": step.account,
            "amount": step.amount,
        }

    if step.kind == "withdraw":
        return {
            "type": "withdraw",
            "account": step.account,
            "amount": step.amount,
        }

    if step.kind == "transfer":
        return {
            "type": "transfer",
            "from": step.account,
            "to": step.target,
            "amount": step.amount,
        }

    if step.kind == "balance_check":
        return {
            "type": "balance_check",
            "account": step.account,
            "expected_balance": current_balances[step.account],
        }

    raise ValueError(f"Unknown step kind: {step.kind}")


def verify_action(action, step, current_balances):
    expected = derive_expected_action(step, current_balances)
    return action == expected
