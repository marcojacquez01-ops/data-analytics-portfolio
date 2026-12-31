"""Measure what SPY did in the 5 trading days after each big daily drop.

Run from the project folder:  python data/analyze_dips.py path/to/spy_prices.csv
The input needs two columns: date (YYYY-MM-DD) and close (dividend-adjusted).
Writes data/dip_events.csv and data/summary.csv. Needs: pandas.
"""
import sys
from pathlib import Path

import pandas as pd

DROP = -0.02   # a close-to-close fall of 2% or more
HOLD = 5       # trading days held after the drop

prices = pd.read_csv(sys.argv[1]).sort_values("date").set_index("date")["close"]
daily = prices.pct_change()
forward = prices.shift(-HOLD) / prices - 1

events = pd.DataFrame({"drop_pct": daily * 100, "return_next_5d_pct": forward * 100})
events = events[daily <= DROP].dropna().round(2)
baseline = (forward * 100).dropna()


def describe(name, r):
    return [name, len(r), int((r > 0).sum()), round((r > 0).mean() * 100, 1), round(r.mean(), 2)]


after = (forward * 100)[daily <= DROP].dropna()
summary = pd.DataFrame(
    [describe("After a 2%+ drop", after), describe("Any day", baseline)],
    columns=["group_name", "days", "days_higher", "win_rate_pct", "avg_return_pct"],
)
out = Path(__file__).resolve().parent
events.to_csv(out / "dip_events.csv")
summary.to_csv(out / "summary.csv", index=False)
print(summary.to_string(index=False))
