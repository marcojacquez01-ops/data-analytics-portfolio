"""Load the synthetic CSVs into SQLite and run every query in analysis.sql.

Run from the project folder:
    python sql/load_sqlite.py
    python sql/load_sqlite.py --db budget.db

Without --db, the script uses a temporary in-memory database.
With --db, it saves a database for another SQLite tool such as DB Browser for SQLite.
If that database already exists, only its transactions and budget_targets tables
are replaced. Use a dedicated database for this project.
"""

import argparse
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent


def read_csv(name):
    with (PROJECT_DIR / "data" / name).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load_database(conn):
    transactions = read_csv("transactions.csv")
    budgets = read_csv("budget_targets.csv")
    fields = ("date", "description", "category", "subcategory",
              "amount", "account", "payment_method")

    with conn:
        conn.execute("DROP TABLE IF EXISTS transactions")
        conn.execute("DROP TABLE IF EXISTS budget_targets")
        conn.execute("""
            CREATE TABLE transactions (
                date TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT NOT NULL,
                amount REAL NOT NULL,
                account TEXT NOT NULL,
                payment_method TEXT NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE budget_targets (
                category TEXT PRIMARY KEY,
                monthly_target REAL NOT NULL
            )
        """)
        conn.executemany(
            """INSERT INTO transactions
               (date, description, category, subcategory, amount, account, payment_method)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            [(r["date"], r["description"], r["category"], r["subcategory"],
              float(r["amount"]), r["account"], r["payment_method"])
             for r in transactions],
        )
        conn.executemany(
            "INSERT INTO budget_targets (category, monthly_target) VALUES (?, ?)",
            [(r["category"], float(r["monthly_target"])) for r in budgets],
        )
    return len(transactions), len(budgets)


def run_queries(conn):
    text = (PROJECT_DIR / "sql" / "analysis.sql").read_text(encoding="utf-8")
    statements = []
    current = ""
    for line in text.splitlines(keepends=True):
        current += line
        if sqlite3.complete_statement(current):
            statements.append(current.strip())
            current = ""
    if any(line.strip() and not line.strip().startswith("--") for line in current.splitlines()):
        raise ValueError("The SQL file ends with an incomplete statement.")

    for number, statement in enumerate(statements, start=1):
        cursor = conn.execute(statement)
        print(f"\n=== Query {number} ===")
        print(" | ".join(col[0] for col in cursor.description))
        for row in cursor.fetchall():
            print(" | ".join("NULL" if value is None else str(value) for value in row))
    print(f"\nAll {len(statements)} queries ran successfully.")
    return len(statements)


def main():
    parser = argparse.ArgumentParser(description="Load synthetic budget data into SQLite.")
    parser.add_argument("--db", help="Optional path for saving the SQLite database.")
    args = parser.parse_args()
    with closing(sqlite3.connect(args.db if args.db else ":memory:")) as conn:
        n_transactions, n_budgets = load_database(conn)
        print(f"Loaded {n_transactions} synthetic transactions and {n_budgets} budget targets.")
        run_queries(conn)


if __name__ == "__main__":
    main()
