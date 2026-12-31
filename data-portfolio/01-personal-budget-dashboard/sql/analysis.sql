-- 01 Personal Budget Dashboard
-- SQLite queries. All data is synthetic (fake), January-December 2026.
-- Run from the project folder: python sql/load_sqlite.py
--
-- Definitions used throughout this project:
--   Income      = category 'Income'
--   Expenses    = every category except 'Income' and 'Savings'
--   Net savings = income - expenses (includes savings transfers and unassigned cash)
--   Budget variance = budget - actual; positive means under budget.
-- Savings transfers are money set aside. They are not counted as expenses.

-- Query 1: Check the data.
-- Count transactions and find the first and last dates.
SELECT
    COUNT(*) AS transaction_count,
    MIN(date) AS first_date,
    MAX(date) AS last_date,
    COUNT(DISTINCT substr(date, 1, 7)) AS month_count
FROM transactions;

-- Query 2: Monthly income, expenses, and savings transfers.
-- CASE WHEN lets one query split the transactions into groups.
SELECT
    substr(date, 1, 7) AS month,
    ROUND(SUM(CASE WHEN category = 'Income' THEN amount ELSE 0 END), 2) AS income,
    ROUND(-SUM(CASE WHEN category NOT IN ('Income', 'Savings') THEN amount ELSE 0 END), 2) AS expenses,
    ROUND(-SUM(CASE WHEN category = 'Savings' THEN amount ELSE 0 END), 2) AS savings_transfers
FROM transactions
GROUP BY substr(date, 1, 7)
ORDER BY month;

-- Query 3: Top 5 expense categories for the full year.
-- Show expenses as positive dollars so they are easier to read.
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(-SUM(amount), 2) AS total_expenses,
    ROUND(100.0 * SUM(amount) /
        (SELECT SUM(amount) FROM transactions
         WHERE category NOT IN ('Income', 'Savings')), 2) AS pct_of_expenses
FROM transactions
WHERE category NOT IN ('Income', 'Savings')
GROUP BY category
ORDER BY total_expenses DESC
LIMIT 5;

-- Query 4: Full-year budget vs actual for each expense category.
-- Multiply each monthly target by the number of months in the data.
WITH months AS (
    SELECT COUNT(DISTINCT substr(date, 1, 7)) AS n
    FROM transactions
),
actual AS (
    SELECT category, -SUM(amount) AS expenses
    FROM transactions
    WHERE category NOT IN ('Income', 'Savings')
    GROUP BY category
)
SELECT
    b.category,
    ROUND(b.monthly_target * months.n, 2) AS budget,
    ROUND(COALESCE(a.expenses, 0), 2) AS actual,
    ROUND(b.monthly_target * months.n - COALESCE(a.expenses, 0), 2) AS variance,
    CASE
        WHEN COALESCE(a.expenses, 0) > b.monthly_target * months.n THEN 'Over budget'
        ELSE 'Within budget'
    END AS status
FROM budget_targets AS b
CROSS JOIN months
LEFT JOIN actual AS a ON a.category = b.category
WHERE b.category <> 'Savings'
ORDER BY variance ASC;

-- Query 5: Monthly savings rate.
-- Aggregate income and expenses first, then divide.
WITH monthly AS (
    SELECT
        substr(date, 1, 7) AS month,
        SUM(CASE WHEN category = 'Income' THEN amount ELSE 0 END) AS income,
        -SUM(CASE WHEN category NOT IN ('Income', 'Savings') THEN amount ELSE 0 END) AS expenses
    FROM transactions
    GROUP BY substr(date, 1, 7)
)
SELECT
    month,
    ROUND(income - expenses, 2) AS net_savings,
    ROUND(100.0 * (income - expenses) / NULLIF(income, 0), 2) AS savings_rate_pct
FROM monthly
ORDER BY month;

-- Query 6: Month-over-month change in expenses.
-- LAG gets the previous month's value. January has no previous month here.
WITH monthly AS (
    SELECT
        substr(date, 1, 7) AS month,
        -SUM(amount) AS expenses
    FROM transactions
    WHERE category NOT IN ('Income', 'Savings')
    GROUP BY substr(date, 1, 7)
),
with_previous AS (
    SELECT
        month,
        expenses,
        LAG(expenses) OVER (ORDER BY month) AS previous_expenses
    FROM monthly
)
SELECT
    month,
    ROUND(expenses, 2) AS expenses,
    ROUND(previous_expenses, 2) AS previous_expenses,
    ROUND(expenses - previous_expenses, 2) AS change_usd,
    ROUND(100.0 * (expenses - previous_expenses) / NULLIF(previous_expenses, 0), 2) AS change_pct
FROM with_previous
ORDER BY month;

-- Query 7: Full-year income, expenses, net savings, and savings rate.
WITH totals AS (
    SELECT
        SUM(CASE WHEN category = 'Income' THEN amount ELSE 0 END) AS income,
        -SUM(CASE WHEN category NOT IN ('Income', 'Savings') THEN amount ELSE 0 END) AS expenses,
        -SUM(CASE WHEN category = 'Savings' THEN amount ELSE 0 END) AS savings_transfers
    FROM transactions
)
SELECT
    ROUND(income, 2) AS total_income,
    ROUND(expenses, 2) AS total_expenses,
    ROUND(income - expenses, 2) AS net_savings,
    ROUND(100.0 * (income - expenses) / NULLIF(income, 0), 2) AS savings_rate_pct,
    ROUND(savings_transfers, 2) AS savings_transfers
FROM totals;

-- Query 8: Seasonal shopping by month.
-- August includes back-to-school purchases; November and December include holidays.
SELECT
    substr(date, 1, 7) AS month,
    ROUND(-SUM(amount), 2) AS shopping_expenses,
    b.monthly_target AS shopping_budget,
    ROUND(b.monthly_target + SUM(amount), 2) AS variance
FROM transactions AS t
JOIN budget_targets AS b ON b.category = t.category
WHERE t.category = 'Shopping'
GROUP BY substr(date, 1, 7), b.monthly_target
ORDER BY month;
