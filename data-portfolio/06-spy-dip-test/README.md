# 06 — Tested, Not Guessed: Does Buying the Dip in SPY Work?

Status: First test complete. The Power BI report has not been built yet.

## Question

After SPY falls 2% or more in one day, is it more likely to be higher 5 trading days later?

## Key findings

| Group | Days | Higher after 5 days | Win rate | Average return |
|---|---|---|---|---|
| After a 2%+ drop | 38 | 23 | 60.5% | 0.50% |
| Any day | 1,195 | 699 | 58.5% | 0.26% |

- **The win rate barely changed.** The average return was higher after a drop, but 38 events are too few to prove an edge.
- **The period matters.** In 2022, 9 of 20 drops were followed by a gain. From 2023 through 2026, it was 14 of 18.
- **The range was wide:** from -9.1% to +7.2% in five days.

![SPY returns after big drops](screenshots/spy_dip_test.png)

## Method

- Daily closes adjusted for dividends, March 21, 2022 to December 30, 2026.
- A drop is a close-to-close fall of 2% or more. The return runs from that close to the close 5 trading days later.
- "Any day" includes every day with 5 later trading days, including the drop days.

## Limits

- Some 5-day windows overlap, so the 38 events are not fully independent.
- Trading costs and taxes are not included.
- Past results are not a forecast.

## Data

| File | Contents |
|---|---|
| `data/dip_events.csv` | The 38 drops, each with its size and the following 5-day return, in percent |
| `data/summary.csv` | The comparison table above |
| `data/analyze_dips.py` | Script that creates both files from daily prices |

The daily prices came from Webull and are not included here. To rerun the test, supply a CSV with `date` and `close` columns. Another source may give slightly different results.

## Tools

Python (pandas, matplotlib), SQL (SQLite), Power BI

## How to reproduce

From this folder (use `py` instead of `python3` on Windows):

```bash
python3 sql/load_sqlite.py
pip install pandas matplotlib
python3 data/analyze_dips.py path/to/spy_prices.csv
python3 charts/make_chart.py
```

To build the report, follow [`powerbi/BUILD_STEPS.md`](powerbi/BUILD_STEPS.md).
