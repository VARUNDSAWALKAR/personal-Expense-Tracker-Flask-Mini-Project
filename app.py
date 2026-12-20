from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)

# Allowed expense categories
CATEGORIES = ["Food", "Transport", "Books & Study", "Bills & Utilities", "Entertainment", "Other"]

# Default monthly budget threshold (in INR) used for meaningful budget feedback
MONTHLY_BUDGET = 10000.0

# In-memory storage pre-seeded with two sample entries so GET routes show
# meaningful data immediately upon launch (no database required).
expenses = [
    {
        "id": 1,
        "title": "Campus Cafeteria Lunch",
        "category": "Food",
        "amount": 180.0,
        "date": "2026-10-18",
        "notes": "Lunch with project teammates",
    },
    {
        "id": 2,
        "title": "Metro Smart Card Top-Up",
        "category": "Transport",
        "amount": 350.0,
        "date": "2026-10-19",
        "notes": "Weekly commute pass",
    },
]


def compute_summary(expense_list):
    """Compute aggregate totals, category breakdown, and budget status."""
    total_spent = round(sum(item["amount"] for item in expense_list), 2)
    count = len(expense_list)

    category_totals = {}
    for item in expense_list:
        cat = item["category"]
        category_totals[cat] = round(category_totals.get(cat, 0.0) + item["amount"], 2)

    category_breakdown = []
    for cat, amt in sorted(category_totals.items(), key=lambda x: x[1], reverse=True):
        pct = round((amt / total_spent) * 100, 1) if total_spent > 0 else 0.0
        category_breakdown.append({"category": cat, "amount": amt, "percentage": pct})

    top_category = category_breakdown[0]["category"] if category_breakdown else "None"
    remaining_budget = round(MONTHLY_BUDGET - total_spent, 2)
    budget_used_pct = round((total_spent / MONTHLY_BUDGET) * 100, 1) if MONTHLY_BUDGET > 0 else 0.0

    if total_spent > MONTHLY_BUDGET:
        budget_status = "Over Budget"
    elif budget_used_pct >= 80:
        budget_status = "Near Limit"
    else:
        budget_status = "Within Budget"

    return {
        "total_spent": total_spent,
        "count": count,
        "top_category": top_category,
        "remaining_budget": remaining_budget,
        "budget_used_pct": budget_used_pct,
        "budget_status": budget_status,
        "monthly_budget": MONTHLY_BUDGET,
        "category_breakdown": category_breakdown,
    }


@app.route("/", methods=["GET"])
def index():
    """Homepage: display expense entry form, summary KPIs, and recent expenses."""
    summary = compute_summary(expenses)
    recent_expenses = list(reversed(expenses))[:5]
    today_str = datetime.now().strftime("%Y-%m-%d")
    return render_template(
        "index.html",
        categories=CATEGORIES,
        summary=summary,
        recent_expenses=recent_expenses,
        form_data={"date": today_str},
        errors=[],
    )


@app.route("/add", methods=["POST"])
def add_expense():
    """Process submitted expense form with validation and display result."""
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()
    amount_raw = request.form.get("amount", "").strip()
    date_str = request.form.get("date", "").strip()
    notes = request.form.get("notes", "").strip()

    errors = []
    amount = None

    # Validate title
    if not title:
        errors.append("Please enter an expense title (for example, 'Coffee' or 'Bus Ticket').")
    elif len(title) > 80:
        errors.append("Expense title must be 80 characters or fewer.")

    # Validate category
    if category not in CATEGORIES:
        errors.append("Please select a valid expense category from the dropdown list.")

    # Validate amount
    if not amount_raw:
        errors.append("Please enter an amount in INR.")
    else:
        try:
            amount = round(float(amount_raw), 2)
            if amount <= 0:
                errors.append("Amount must be a positive number greater than 0.")
            elif amount > 1000000:
                errors.append("Amount cannot exceed ₹10,00,000 for a single entry.")
        except ValueError:
            errors.append("Amount must be a valid number (for example, 250 or 99.50).")

    # Validate date
    if not date_str:
        errors.append("Please choose a valid date for the expense.")
    else:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            errors.append("Date must follow the YYYY-MM-DD format.")

    if errors:
        summary = compute_summary(expenses)
        recent_expenses = list(reversed(expenses))[:5]
        return (
            render_template(
                "index.html",
                categories=CATEGORIES,
                summary=summary,
                recent_expenses=recent_expenses,
                form_data={
                    "title": title,
                    "category": category,
                    "amount": amount_raw,
                    "date": date_str,
                    "notes": notes,
                },
                errors=errors,
            ),
            400,
        )

    new_expense = {
        "id": len(expenses) + 1,
        "title": title,
        "category": category,
        "amount": amount,
        "date": date_str,
        "notes": notes or "—",
    }
    expenses.append(new_expense)

    summary = compute_summary(expenses)
    category_total = next(
        (c["amount"] for c in summary["category_breakdown"] if c["category"] == category),
        amount,
    )
    category_pct = next(
        (c["percentage"] for c in summary["category_breakdown"] if c["category"] == category),
        100.0,
    )

    return render_template(
        "result.html",
        expense=new_expense,
        summary=summary,
        category_total=category_total,
        category_pct=category_pct,
    )


@app.route("/expenses", methods=["GET"])
def view_expenses():
    """Display all recorded expenses with optional category filtering."""
    selected_category = request.args.get("category", "").strip()
    if selected_category and selected_category in CATEGORIES:
        filtered = [e for e in expenses if e["category"] == selected_category]
    else:
        selected_category = "All"
        filtered = list(expenses)

    summary = compute_summary(expenses)
    filtered_total = round(sum(e["amount"] for e in filtered), 2)

    return render_template(
        "expenses.html",
        expenses=list(reversed(filtered)),
        categories=CATEGORIES,
        selected_category=selected_category,
        filtered_total=filtered_total,
        summary=summary,
    )


@app.route("/about", methods=["GET"])
def about():
    """Display project overview, route table, and validation rules."""
    return render_template("about.html", monthly_budget=MONTHLY_BUDGET)


if __name__ == "__main__":
    app.run(debug=True)
