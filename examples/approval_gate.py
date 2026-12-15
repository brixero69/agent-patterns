"""Risky tools wait for a human. Safe tools run immediately."""
SAFE = {"read_invoice"}
RISKY = {"send_email", "issue_refund"}

def execute(tool, args):
    if tool in SAFE:
        return f"ran {tool}({args})"
    if tool in RISKY:
        answer = input(f"Approve {tool}({args})? [y/N] ").strip().lower()
        return f"ran {tool}({args})" if answer == "y" else f"{tool} denied"
    raise ValueError(f"unknown tool: {tool}")

if __name__ == "__main__":
    for call in [("read_invoice", {"id": 7}), ("issue_refund", {"id": 7, "amount": 30})]:
        print(execute(*call))
