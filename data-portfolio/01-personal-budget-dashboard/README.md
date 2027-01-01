# 01 — Personal Budget Dashboard

**All data in this project is synthetic (fake).** It was generated with Python for a fictional two-earner household. It does not describe Marco Jacquez or any real person.

Status: Complete. The finished Power BI report is [`powerbi/personal_budget.pbix`](powerbi/personal_budget.pbix).

## Business question

Where does a household's money go during the year, how closely does spending follow its budget, and how do seasonal costs affect its savings rate?

## Data

| File | Contents |
|---|---|
| `data/transactions.csv` | 690 synthetic transactions from January 1 through December 31, 2026 |
| `data/budget_targets.csv` | 13 synthetic monthly targets: 12 expense categories and 1 savings-transfer goal |
| `data/generate_data.py` | Seeded generator (seed `2026`) that recreates both CSV files |

Columns in `transactions.csv`:

| Column | Meaning |
|---|---|
| `date` | Transaction date, YYYY-MM-DD |
| `description` | Fictional merchant or transaction description |
| `category` | Main category |
| `subcategory` | More detailed category |
| `amount` | USD. Negative = money out; positive = income |
| `account` | Checking, Credit Card, or Savings |
| `payment_method` | How the transaction was paid or received |

The same monthly budget applies to every month. Seasonal spending is included for back-to-school costs in August, utilities, and the November–December holidays.

### Definitions

- **Income:** transactions in the Income category, representing take-home pay and savings interest.
- **Expenses:** all categories except Income and Savings, shown as positive dollars in results.
- **Net savings:** income minus expenses. This includes planned savings transfers and unassigned cash.
- **Savings rate:** net savings divided by income.
- **Budget variance:** budget minus actual expenses. A negative variance means over budget.

Debt payments count as expenses. Each savings transfer is recorded once as a negative amount from Checking. The matching deposit is omitted so the transfer is not counted as new income. The Savings account shows only interest credits. Credit card purchases are recorded when made; payments from Checking to the credit card are omitted to avoid counting the same spending twice.

## Tools

- Python (standard library for data generation and loading)
- SQL (SQLite)
- Power BI Desktop and DAX
- Excel (optional exploration)

## Steps

1. Generate the synthetic data with `data/generate_data.py`.
2. Load both CSV files into SQLite with `sql/load_sqlite.py`.
3. Review the eight queries in `sql/analysis.sql`.
4. Build the dashboard by following [`powerbi/BUILD_STEPS.md`](powerbi/BUILD_STEPS.md).
5. Add the ten measures from [`powerbi/measures.dax`](powerbi/measures.dax).
6. Save a screenshot and a PDF of the finished dashboard.

Optional Excel check: open `data/transactions.csv` in Excel, insert a PivotTable, put `category` in Rows, and put `amount` in Values as Sum.

## Key findings

**These findings are from synthetic data for January–December 2026**, calculated with the project's SQL queries and cross-checked in pandas.

- **Income and savings:** The household received $102,151.49 and spent $75,982.53. Net savings were **$26,168.96**, a savings rate of **25.62%**. Of that amount, $12,000.00 was transferred to savings.
- **Largest expense:** Housing was the largest expense category at **$21,000.00**, or **27.64%** of expenses. Childcare was second at $10,800.00.
- **Budget performance:** Annual expenses were **$3,577.47** below the $79,560.00 annual budget. Groceries was the only category over budget for the full year, by $41.12 ($10,241.12 spent versus $10,200.00 budgeted).
- **August back-to-school costs:** Shopping reached **$727.65** in August against a $300.00 monthly target. Back-to-school purchases accounted for $505.51.
- **December holidays:** December had the highest expenses, **$7,037.00**, up **9.45%** from November. Its savings rate was the lowest of the year at **17.14%**. December shopping was $875.37 against the $300.00 target.

A possible next step for this household is to set aside money earlier in the year for August and December, and to track grocery spending monthly.

## Screenshots

![Personal Budget Dashboard in Power BI, built on synthetic 2026 data](screenshots/overview.png)

## How to reproduce

Use Python 3.10 or later. The project scripts need no extra Python packages.

1. Open the `01-personal-budget-dashboard` folder in File Explorer.
2. Click the File Explorer address bar.
3. Type `powershell` and press **Enter**.
4. Run `py data/generate_data.py` to regenerate the CSV files.
5. Run `py sql/load_sqlite.py` to run all eight SQL queries in a temporary database.
6. Follow [`powerbi/BUILD_STEPS.md`](powerbi/BUILD_STEPS.md) to build the report.

On macOS or Linux, use `python3` instead of `py`.

To save the SQLite database and open it in DB Browser for SQLite or another SQLite tool:

```bash
py sql/load_sqlite.py --db budget.db
```

Rerunning the loader with an existing database replaces that database's `transactions` and `budget_targets` tables. Use a database dedicated to this project. If you use the SQLite command-line tool, run `.read sql/analysis.sql` after opening the saved database.

The generated CSV files are included, so you can start directly with Power BI or SQL without regenerating them.
