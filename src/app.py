def calculate_balance(income: float, expenses: list[float]) -> float:
    return round(income - sum(expenses), 2)

def summarize_expenses(records: list[dict]) -> dict[str, float]:
    summary = {}
    for item in records:
        cat = item.get("category", "General")
        summary[cat] = round(summary.get(cat, 0.0) + float(item["amount"]), 2)
    return summary

def check_budget_status(spent: float, limit: float) -> str:
    if spent > limit:
        return "EXCEEDED"
    if spent >= 0.8 * limit:
        return "WARNING"
    return "HEALTHY"

def export_summary_csv(summary: dict[str, float]) -> str:
    lines = ["Category,Amount"]
    for category, amount in summary.items():
        lines.append(f"{category},{amount:.2f}")
    return "\n".join(lines)
