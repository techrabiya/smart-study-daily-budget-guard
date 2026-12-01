def evaluate_budget_guard(budget: float, spent: float, expense: float, avg_expense: float) -> dict:
    """
    Evaluate budget utilization, expense jump ratio, status, and recommended safe cap.
    """
    if budget <= 0:
        raise ValueError("budget must be greater than 0")
    if avg_expense <= 0:
        raise ValueError("avg_expense must be greater than 0")

    used_pct = (spent / budget) * 100
    jump_ratio = expense / avg_expense

    if jump_ratio >= 2.0 and used_pct >= 80:
        status = "HIGH_ALERT"
    elif jump_ratio >= 1.5 or used_pct >= 85:
        status = "WATCH_CLOSELY"
    else:
        status = "SAFE"

    safe_cap = round(avg_expense * 1.25, 2)
    remaining_budget = round(budget - spent, 2)

    return {
        "used_pct": round(used_pct, 2),
        "jump_ratio": round(jump_ratio, 2),
        "status": status,
        "safe_cap": safe_cap,
        "remaining_budget": remaining_budget,
    }


def print_guard_report(case_name: str, budget: float, spent: float, expense: float, avg_expense: float) -> dict:
    result = evaluate_budget_guard(budget, spent, expense, avg_expense)
    print(f"=== {case_name} ===")
    print(f"Budget: ₹{budget:.2f} | Spent So Far: ₹{spent:.2f} | Remaining: ₹{result['remaining_budget']:.2f}")
    print(f"New Expense: ₹{expense:.2f} | Average Expense: ₹{avg_expense:.2f}")
    print(f"used_pct: {result['used_pct']}% | jump_ratio: {result['jump_ratio']}x")
    print(f"Status: {result['status']} | Safe Cap: ₹{result['safe_cap']:.2f}")
    print("-" * 55)
    return result


if __name__ == "__main__":
    test_cases = [
        # 1. कम खर्च / सामान्य स्थिति
        {
            "name": "Case 1: Normal / Low Expense (SAFE)",
            "budget": 10000,
            "spent": 4000,
            "expense": 650,
            "avg_expense": 600,
        },
        # 2. अचानक ज़्यादा खर्च (HIGH_ALERT: jump_ratio >= 2.0 और used_pct >= 80)
        {
            "name": "Case 2: Sudden High Expense Near Budget Limit (HIGH_ALERT)",
            "budget": 10000,
            "spent": 8200,
            "expense": 1500,
            "avg_expense": 600,
        },
        # 3. बजट के करीब खर्च (WATCH_CLOSELY: used_pct >= 85)
        {
            "name": "Case 3: Near Budget Limit (WATCH_CLOSELY via used_pct >= 85)",
            "budget": 10000,
            "spent": 8800,
            "expense": 550,
            "avg_expense": 600,
        },
        # 4. मध्यम उछाल लेकिन बजट अभी सुरक्षित (WATCH_CLOSELY: jump_ratio >= 1.5)
        {
            "name": "Case 4: Moderate Jump in Expense (WATCH_CLOSELY via jump_ratio >= 1.5)",
            "budget": 10000,
            "spent": 4500,
            "expense": 960,
            "avg_expense": 600,
        },
        # 5. अतिरिक्त केस: बड़ा उछाल (2.5x), पर कुल बजट सिर्फ 50% इस्तेमाल हुआ है
        {
            "name": "Case 5: High Jump Ratio (2.5x) with Low Budget Usage (50%)",
            "budget": 12000,
            "spent": 6000,
            "expense": 2000,
            "avg_expense": 800,
        },
        # 6. अतिरिक्त केस: बजट सीमा (100%) पूरी तरह छू जाना और नया खर्च भी ज़्यादा
        {
            "name": "Case 6: Full Budget Exhausted + Heavy New Expense",
            "budget": 8000,
            "spent": 8000,
            "expense": 1600,
            "avg_expense": 500,
        },
        # 7. अतिरिक्त केस: बिल्कुल सीमा रेखा पर (jump_ratio = 2.0 और used_pct = 80%)
        {
            "name": "Case 7: Exact Boundary Case (jump_ratio = 2.0, used_pct = 80%)",
            "budget": 5000,
            "spent": 4000,
            "expense": 1000,
            "avg_expense": 500,
        },
        # 8. अतिरिक्त केस: छोटा पॉकेट/स्टडी खर्च पूरी तरह सुरक्षित
        {
            "name": "Case 8: Small Study / Pocket Expense Well Within Limits",
            "budget": 3000,
            "spent": 900,
            "expense": 250,
            "avg_expense": 300,
        },
    ]

    for tc in test_cases:
        print_guard_report(
            case_name=tc["name"],
            budget=tc["budget"],
            spent=tc["spent"],
            expense=tc["expense"],
            avg_expense=tc["avg_expense"],
        )
