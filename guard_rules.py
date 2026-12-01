import json
import math


def calculate_metrics(budget: float, spent: float, expense: float, avg_expense: float) -> dict:
    if budget <= 0:
        raise ValueError("budget must be greater than 0")
    if avg_expense <= 0:
        raise ValueError("avg_expense must be greater than 0")
    if spent < 0 or expense < 0:
        raise ValueError("spent and expense cannot be negative")

    used_pct = (spent / budget) * 100
    jump_ratio = expense / avg_expense
    remaining_budget = budget - spent
    safe_cap = avg_expense * 1.25

    return {
        "used_pct": round(used_pct, 2),
        "jump_ratio": round(jump_ratio, 2),
        "remaining_budget": round(remaining_budget, 2),
        "safe_cap": round(safe_cap, 2),
    }


def determine_status(used_pct: float, jump_ratio: float) -> tuple[str, str, str]:
    if jump_ratio >= 2.0 and used_pct >= 80.0:
        status = "HIGH_ALERT"
        reason = "jump_ratio >= 2.0 and used_pct >= 80% both triggered"
        next_step = "Pause extra spending immediately and stay within the safe cap."
    elif jump_ratio >= 1.5 or used_pct >= 85.0:
        status = "WATCH_CLOSELY"
        reason = "jump_ratio >= 1.5 or used_pct >= 85% reached watch threshold"
        next_step = "Track upcoming entries closely and avoid large spikes."
    else:
        status = "SAFE"
        reason = "Expense jump and budget usage are within normal limits"
        next_step = "Keep following normal budget and safe cap limits."

    return status, reason, next_step


def evaluate_case(case_name: str, budget: float, spent: float, expense: float, avg_expense: float) -> dict:
    metrics = calculate_metrics(
        budget=budget,
        spent=spent,
        expense=expense,
        avg_expense=avg_expense,
    )
    status, reason, next_step = determine_status(
        used_pct=metrics["used_pct"],
        jump_ratio=metrics["jump_ratio"],
    )

    return {
        "case_name": case_name,
        "budget": round(budget, 2),
        "spent": round(spent, 2),
        "remaining_budget": metrics["remaining_budget"],
        "expense": round(expense, 2),
        "avg_expense": round(avg_expense, 2),
        "used_pct": metrics["used_pct"],
        "jump_ratio": metrics["jump_ratio"],
        "status": status,
        "safe_cap": metrics["safe_cap"],
        "reason": reason,
        "next_step": next_step,
    }


def run_all_cases(cases: list[dict]) -> list[dict]:
    reports = []
    status_counts = {"HIGH_ALERT": 0, "WATCH_CLOSELY": 0, "SAFE": 0}

    for idx, item in enumerate(cases, start=1):
        report = evaluate_case(
            case_name=item.get("name", f"Case {idx}"),
            budget=item["budget"],
            spent=item["spent"],
            expense=item["expense"],
            avg_expense=item["avg_expense"],
        )
        reports.append(report)
        status_counts[report["status"]] = status_counts.get(report["status"], 0) + 1

        print(f"[{idx}] {report['case_name']}")
        print(f"    Budget: {report['budget']} | Spent: {report['spent']} | Remaining: {report['remaining_budget']}")
        print(f"    Expense: {report['expense']} | Avg: {report['avg_expense']} | Safe Cap: {report['safe_cap']}")
        print(f"    used_pct: {report['used_pct']}% | jump_ratio: {report['jump_ratio']}x | Status: {report['status']}")
        print(f"    Reason: {report['reason']}")
        print(f"    Next Step: {report['next_step']}")
        print("-" * 60)

    print("Status Summary:", json.dumps(status_counts, ensure_ascii=False))
    return reports


SAMPLE_CASES = [
    {"name": "Low / Normal Expense", "budget": 10000, "spent": 3500, "expense": 550, "avg_expense": 600},
    {"name": "Sudden High Spike Near Limit", "budget": 10000, "spent": 8200, "expense": 1500, "avg_expense": 600},
    {"name": "Budget Usage Near Limit", "budget": 10000, "spent": 8800, "expense": 500, "avg_expense": 600},
    {"name": "Moderate Jump Ratio", "budget": 10000, "spent": 4500, "expense": 960, "avg_expense": 600},
    {"name": "High Jump But Low Budget Used", "budget": 12000, "spent": 5000, "expense": 2100, "avg_expense": 800},
    {"name": "Budget Almost Full", "budget": 6000, "spent": 5400, "expense": 450, "avg_expense": 500},
    {"name": "Exact Boundary Spike", "budget": 5000, "spent": 4000, "expense": 1000, "avg_expense": 500},
    {"name": "Small Safe Study Expense", "budget": 4000, "spent": 1200, "expense": 300, "avg_expense": 400},
]


if __name__ == "__main__":
    run_all_cases(SAMPLE_CASES)
