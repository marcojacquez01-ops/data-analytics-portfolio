"""Load the project CSVs into a temporary SQLite database and run analysis.sql.

Run from the project folder:  python sql/load_sqlite.py
Uses only the Python standard library.
"""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
conn = sqlite3.connect(":memory:")
for path in sorted((ROOT / "data").glob("*.csv")):
    with path.open(newline="", encoding="utf-8-sig") as f:
        header, *rows = list(csv.reader(f))
    text = {"state", "date", "group_name"}
    cols = ", ".join(f"{c} {'TEXT' if c in text else 'REAL'}" for c in header)
    conn.execute(f"CREATE TABLE {path.stem} ({cols})")
    conn.executemany(f"INSERT INTO {path.stem} VALUES ({','.join('?' * len(header))})", rows)

current, number = "", 0
for line in (ROOT / "sql" / "analysis.sql").read_text(encoding="utf-8").splitlines(True):
    current += line
    if sqlite3.complete_statement(current):
        number += 1
        cur = conn.execute(current)
        print(f"\n=== Query {number} ===")
        print(" | ".join(c[0] for c in cur.description))
        for row in cur:
            print(" | ".join(str(v) for v in row))
        current = ""
