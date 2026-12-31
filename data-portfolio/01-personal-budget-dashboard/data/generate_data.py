"""Generate reproducible, fully synthetic household transactions for 2026.

No real person, bank account, or financial record is used.
Run from the project folder: python data/generate_data.py
Only the Python standard library is required.
"""

import calendar
import csv
import random
from datetime import date
from pathlib import Path

SEED = 2026
YEAR = 2026
DATA_DIR = Path(__file__).resolve().parent

# Normal monthly spending targets in USD. Savings is a transfer goal, not an expense.
TARGETS = {
    "Housing": 1750,
    "Utilities": 480,
    "Groceries": 850,
    "Dining": 350,
    "Transportation": 360,
    "Insurance": 560,
    "Healthcare": 180,
    "Childcare": 900,
    "Entertainment": 170,
    "Shopping": 300,
    "Subscriptions": 80,
    "Debt Payment": 650,
    "Savings": 1000,
}


def main():
    rng = random.Random(SEED)
    rows = []

    def add(month, day, description, category, subcategory, amount, account, method):
        day = min(day, calendar.monthrange(YEAR, month)[1])
        rows.append({
            "date": date(YEAR, month, day).isoformat(),
            "description": description,
            "category": category,
            "subcategory": subcategory,
            "amount": f"{amount:.2f}",
            "account": account,
            "payment_method": method,
        })

    def expense(month, day, description, category, subcategory, low, high,
                account="Credit Card", method=None):
        if method is None:
            method = "Credit Card" if account == "Credit Card" else "Debit Card"
        value = round(rng.uniform(low, high), 2)
        add(month, day, description, category, subcategory, -value, account, method)

    def fixed(month, day, description, category, subcategory, value,
              account="Checking", method="Autopay"):
        add(month, day, description, category, subcategory, -value, account, method)

    # Cooling costs peak in summer; heating raises gas bills in winter.
    electricity = {1: 115, 2: 105, 3: 100, 4: 110, 5: 140, 6: 185,
                   7: 215, 8: 205, 9: 165, 10: 120, 11: 105, 12: 120}
    gas = {1: 95, 2: 85, 3: 65, 4: 45, 5: 35, 6: 30,
           7: 30, 8: 30, 9: 35, 10: 50, 11: 70, 12: 90}

    for m in range(1, 13):
        # Two earners, each paid twice a month. Amounts are take-home pay.
        for day in (15, 31):
            add(m, day, "Employer A payroll", "Income", "Salary - Earner 1",
                4800 / 2, "Checking", "Direct Deposit")
            add(m, day, "Employer B payroll", "Income", "Salary - Earner 2",
                round(1850 + rng.uniform(-25, 25), 2), "Checking", "Direct Deposit")
        add(m, 31, "Savings account interest", "Income", "Interest",
            round(rng.uniform(8, 14), 2), "Savings", "Interest Credit")

        fixed(m, 1, "Apartment rent", "Housing", "Rent", 1750)
        expense(m, 8, "Electric utility", "Utilities", "Electricity",
                electricity[m] * 0.93, electricity[m] * 1.07, "Checking", "Autopay")
        expense(m, 9, "Gas utility", "Utilities", "Natural Gas",
                gas[m] * 0.93, gas[m] * 1.07, "Checking", "Autopay")
        expense(m, 10, "Water utility", "Utilities", "Water",
                45, 65, "Checking", "Autopay")
        fixed(m, 12, "Home internet", "Utilities", "Internet", 65)
        fixed(m, 14, "Mobile phone plan", "Utilities", "Phone", 110)

        fixed(m, 3, "Auto insurance", "Insurance", "Auto Insurance", 145)
        fixed(m, 3, "Health insurance premium", "Insurance", "Health Insurance", 390)
        fixed(m, 3, "Renters insurance", "Insurance", "Renters Insurance", 20)

        fixed(m, 1, "After-school care", "Childcare", "After-School Care", 450)
        fixed(m, 15, "After-school care", "Childcare", "After-School Care", 450)

        for name, sub, value, day in (
            ("Streaming video", "Video Streaming", 17.99, 5),
            ("Music streaming", "Music Streaming", 16.99, 7),
            ("Cloud storage", "Cloud Storage", 9.99, 11),
            ("Fitness membership", "Fitness", 29.99, 18),
        ):
            fixed(m, day, name, "Subscriptions", sub, value, "Credit Card", "Autopay")

        fixed(m, 5, "Car loan payment", "Debt Payment", "Car Loan", 400)
        fixed(m, 6, "Student loan payment", "Debt Payment", "Student Loan", 250)
        # Record each transfer once, from checking. Exclude it from expenses.
        fixed(m, 16, "Transfer to emergency fund", "Savings", "Emergency Fund",
              1000, "Checking", "Internal Transfer")

        for _ in range(rng.randint(9, 11)):
            store = rng.choice(["Neighborhood Grocery", "Warehouse Market", "Farmers Market"])
            if store == "Farmers Market":
                expense(m, rng.randint(1, 31), store, "Groceries", "Fresh Produce",
                        30, 55, "Checking", "Debit Card")
            elif store == "Warehouse Market":
                expense(m, rng.randint(1, 31), store, "Groceries", "Bulk Groceries",
                        95, 145)
            else:
                expense(m, rng.randint(1, 31), store, "Groceries", "Weekly Groceries",
                        55, 105, "Checking", "Debit Card")

        dining_count = rng.randint(6, 8) + (2 if m == 12 else 0)
        for _ in range(dining_count):
            kind = rng.choice(["Restaurant", "Takeout", "Coffee Shop"])
            if kind == "Restaurant":
                expense(m, rng.randint(1, 31), "Family restaurant", "Dining", "Restaurants", 40, 85)
            elif kind == "Takeout":
                expense(m, rng.randint(1, 31), "Food delivery", "Dining", "Takeout", 25, 55)
            else:
                expense(m, rng.randint(1, 31), "Coffee shop", "Dining", "Coffee", 6, 16,
                        "Checking", "Debit Card")

        for _ in range(rng.randint(4, 6)):
            expense(m, rng.randint(1, 31), "Fuel station", "Transportation", "Fuel",
                    38, 58, "Checking", "Debit Card")
        fixed(m, 2, "Transit pass", "Transportation", "Public Transit", 45)
        if m in (4, 10):
            expense(m, 20, "Auto service", "Transportation", "Car Maintenance", 110, 190)
        else:
            expense(m, rng.randint(1, 31), "Parking", "Transportation", "Parking", 8, 25,
                    "Checking", "Mobile Payment")

        for _ in range(rng.randint(1, 3)):
            expense(m, rng.randint(1, 31), "Pharmacy", "Healthcare", "Pharmacy", 15, 45)
        if m in (1, 3, 6, 9, 11):
            expense(m, rng.randint(1, 31), "Medical or dental visit", "Healthcare",
                    "Medical Visits", 80, 180 if m == 1 else 140, "Checking", "Debit Card")

        for _ in range(rng.randint(2, 3) + (1 if m in (6, 7) else 0)):
            expense(m, rng.randint(1, 31), "Family outing", "Entertainment", "Family Activities",
                    25, 65)

        for _ in range(rng.randint(3, 4)):
            sub = rng.choice(["Household Supplies", "Clothing", "Personal Items"])
            expense(m, rng.randint(1, 31), "General store", "Shopping", sub, 25, 75)

        if m == 8:
            expense(m, 5, "School supplies", "Shopping", "Back to School", 140, 190)
            expense(m, 9, "School clothes and shoes", "Shopping", "Back to School", 180, 240)
            expense(m, 12, "Backpacks and lunch boxes", "Shopping", "Back to School", 70, 110)
        if m == 11:
            expense(m, 24, "Thanksgiving groceries", "Groceries", "Holiday Groceries", 130, 180)
            expense(m, 27, "Holiday sale shopping", "Shopping", "Holiday Gifts", 150, 250)
        if m == 12:
            for day in (6, 13, 20):
                expense(m, day, "Holiday gifts", "Shopping", "Holiday Gifts", 140, 280)
            expense(m, 22, "Holiday groceries", "Groceries", "Holiday Groceries", 140, 200)
            expense(m, 2, "Winter decorations", "Shopping", "Holiday Decorations", 50, 90)

    rows.sort(key=lambda r: r["date"])  # Stable sort preserves seeded order within a day.

    fields = ["date", "description", "category", "subcategory", "amount",
              "account", "payment_method"]
    with (DATA_DIR / "transactions.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    with (DATA_DIR / "budget_targets.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["category", "monthly_target"])
        for category, target in TARGETS.items():
            writer.writerow([category, f"{target:.2f}"])

    print(f"Wrote {len(rows)} synthetic transactions and {len(TARGETS)} budget targets.")


if __name__ == "__main__":
    main()
