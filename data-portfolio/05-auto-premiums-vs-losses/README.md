# 05 — Auto Premiums vs. Collision Losses by State

Status: First look complete. The Power BI report has not been built yet.

## Business question

Do states with higher car insurance premiums also have higher collision losses?

## Key findings

- **They move together, but loosely.** Differences in collision losses line up with about 39% of the variation in premiums (R² = 0.39).
- **New York vs. Oklahoma:** New York's average premium was 40% higher ($1,234 vs. $882), while collision losses per insured driver were 16% lower ($150 vs. $179).

![Premiums vs. collision losses](screenshots/premiums_vs_losses.png)

## Data

`data/state_auto_insurance.csv` has 51 rows: 50 states and DC.

| Column | Meaning |
|---|---|
| `state` | State name |
| `avg_premium_2011` | Average car insurance premium, USD (NAIC, 2011) |
| `collision_loss_2010` | Insurer collision losses per insured driver, USD (NAIC, 2010) |

Source: National Association of Insurance Commissioners (NAIC), as published by [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/bad-drivers). Columns were selected and renamed.

## Limits

- The data is from 2010 and 2011, and the two columns are one year apart.
- Premiums pay for more than collision coverage, so this comparison is **not a loss ratio**.
- State averages do not explain why prices differ.

## Tools

SQL (SQLite), Python (pandas, matplotlib), Power BI

## How to reproduce

From this folder (use `py` instead of `python3` on Windows):

```bash
python3 sql/load_sqlite.py
pip install pandas matplotlib
python3 charts/make_chart.py
```

To build the report, follow [`powerbi/BUILD_STEPS.md`](powerbi/BUILD_STEPS.md).
