# Build the Personal Budget Dashboard in Power BI Desktop

Use free Power BI Desktop on Windows. All data in this project is synthetic (fake).

Work through one section at a time. Press **Ctrl + S** at the end of each section.

Menu names can vary slightly between Power BI Desktop versions.

## 1. Import the transactions

1. Open **Power BI Desktop**.
2. Click **File > Save as**.
3. Save the report as `01-personal-budget-dashboard/powerbi/personal_budget.pbix`.
4. Click **Home > Get Data > Text/CSV**.
5. Open `01-personal-budget-dashboard/data/transactions.csv`.
6. Set **File origin** to **65001: Unicode (UTF-8)**.
7. Set **Delimiter** to **Comma**.
8. Click **Transform Data**.

## 2. Clean the transactions in Power Query

1. In the **Queries** pane, select the imported query.
2. In **Query Settings**, set **Name** to `transactions`.
3. If the first row still contains the column names, click **Home > Use First Row as Headers**. Otherwise, leave the headers as they are.
4. In **Applied Steps**, remove any existing **Changed Type** step by clicking the **X** beside it.
5. Right-click the `date` column.
6. Click **Change Type > Using Locale**.
7. Choose **Date** and **English (United States)**, then click **OK**.
8. Right-click the `amount` column.
9. Click **Change Type > Using Locale**.
10. Choose **Fixed decimal number** and **English (United States)**, then click **OK**.
11. Select `description`, `category`, `subcategory`, `account`, and `payment_method` while holding **Ctrl**.
12. Click **Transform > Data Type > Text**.
13. With those five columns still selected, click **Transform > Format > Trim**.
14. Click **View > Column quality**.
15. Confirm that every column shows **0% Error**. If Power Query checks only the top 1,000 rows, this dataset still fits because it has 690 rows.
16. Keep the signs in `amount`: negative values are expenses or savings transfers, and positive values are income.
17. Keep every row. Do not remove savings transfers; the measures handle them separately.

## 3. Import and clean the budget

1. In Power Query, click **Home > New Source > Text/CSV**.
2. Open `01-personal-budget-dashboard/data/budget_targets.csv`.
3. Click **OK**.
4. Rename the new query to `budget_targets`.
5. Promote the first row to headers only if the headers were not promoted automatically.
6. Set `category` to **Text**.
7. Click **Transform > Format > Trim** on `category`.
8. Right-click `monthly_target`.
9. Use **Change Type > Using Locale** to set it to **Fixed decimal number**, **English (United States)**.
10. Click **Home > Close & Apply**.
11. Check that `transactions` has 690 rows and `budget_targets` has 13 rows.

## 4. Create the Date table

1. In Power BI Desktop, click **Modeling > New table**.
2. Paste this formula into the formula bar and press **Enter**:

```dax
Date =
VAR CalendarTable = CALENDAR ( DATE ( 2026, 1, 1 ), DATE ( 2026, 12, 31 ) )
RETURN
    GENERATE (
        CalendarTable,
        VAR CurrentDate = [Date]
        RETURN
            ROW (
                "Year", YEAR ( CurrentDate ),
                "Month Number", MONTH ( CurrentDate ),
                "Month", FORMAT ( CurrentDate, "MMM", "en-US" ),
                "Month Start", DATE ( YEAR ( CurrentDate ), MONTH ( CurrentDate ), 1 )
            )
    )
```

3. Select the **Date** table in the **Data** pane.
4. Click **Table tools > Mark as date table > Mark as date table**.
5. Select the **Date** column and save.
6. Select **Date[Month]**.
7. Click **Column tools > Sort by column > Month Number**.
8. Select **Date[Month Start]**.
9. Set its data type to **Date** if it is not already a date.
10. In **Column tools > Format**, enter the custom format `MMM yyyy` if your version supports custom formats.

## 5. Create the relationships

1. Click **Model view** in the left navigation bar.
2. Delete any automatically created relationships that are not one of the two listed in this section.
3. Drag **Date[Date]** onto **transactions[date]**.
4. Double-click that relationship line.
5. Set **Cardinality** to **One to many (1:*)**.
6. Set **Cross-filter direction** to **Single**.
7. Check **Make this relationship active**, then click **Save** or **OK**.
8. Drag **budget_targets[category]** onto **transactions[category]**.
9. Double-click that relationship line.
10. Set it to **One to many (1:*)**, **Single**, and **Active**.
11. Save the relationship.

```text
Date[Date]                  1 ---- *  transactions[date]
budget_targets[category]    1 ---- *  transactions[category]
```

Income has no budget target. The Total Income measure still includes it when no category is selected. If you show income by `budget_targets[category]`, income may appear as **(Blank)**. Use that field for expense visuals.

## 6. Add the measures

1. Open `powerbi/measures.dax` in a text editor.
2. In Power BI Desktop, right-click **transactions** in the **Data** pane.
3. Click **New measure**.
4. Copy one complete measure into the formula bar, starting with its name and excluding its comments.
5. Press **Enter**.
6. Set the format listed above that measure in `measures.dax`.
7. Repeat steps 2–6 for the remaining measures, in the order shown.
8. For each currency measure, click the measure and choose **$ English (United States)** in the currency format menu.

### Check the full-year values

Clear all filters first. These values come from the synthetic 2026 data.

| Measure | Expected value |
|---|---|
| Total Income | $102,151.49 |
| Total Expenses | $75,982.53 |
| Net Savings | $26,168.96 |
| Savings Rate % | 25.6% |
| Total Budget | $79,560.00 |
| Budget Variance | $3,577.47 |
| YTD Expenses | $75,982.53 |
| Top Category | Housing |
| Savings Transfers | $12,000.00 |

**MoM Expenses %** is blank for the full year and for January 2026. December 2026 should show **+9.5%**.

## 7. Build the one-page report

1. Open **Report view**.
2. Double-click the page tab and rename the page **Budget Overview**.
3. Click **View > Page view > Fit to page**.
4. Click **Insert > Text box** and enter **Personal Budget Dashboard — Synthetic Data, 2026**.
5. Add a **Slicer** with **Date[Month]**.
6. Add a second **Slicer** with **budget_targets[category]**.
7. Add a third **Slicer** with **transactions[account]**.
8. Add four **Card** visuals, one for each of these measures: **Total Income**, **Total Expenses**, **Net Savings**, and **Savings Rate %**.
9. Add a fifth **Card** with **Top Category**.
10. Add a **Line chart**.
11. Put **Date[Month Start]** on its X-axis. Use the field itself, not a date hierarchy.
12. Put **Total Income** and **Total Expenses** in its Y-axis.
13. Sort the line chart by **Month Start**, ascending.
14. Add a **Clustered bar chart**.
15. Put **budget_targets[category]** on its Y-axis.
16. Put **Total Expenses** on its X-axis.
17. Sort the bar chart by **Total Expenses**, descending.
18. Add a **Table**.
19. Add these fields to the table in order: **budget_targets[category]**, **Total Budget**, **Total Expenses**, and **Budget Variance**.
20. Select **Budget Variance** in the table's field well.
21. Click **Conditional formatting > Font color** and set negative values to red.
22. Optionally, add a second **Table** with **Date[Month Start]**, **Total Expenses**, **MoM Expenses %**, and **YTD Expenses**.

### Slicer notes

- The budget measure counts full months. Use the monthly slicer rather than selecting individual days.
- Selecting one expense category filters out income. Clear the category slicer to read the household savings rate.
- Budget targets are not split by account. Clear the account slicer before comparing actual spending with the budget.
- The Savings category tracks transfer goals. Budget measures exclude that category because it is not spending.

## 8. Suggested layout

```text
+-----------------------------------------------------------------------------+
| Personal Budget Dashboard — Synthetic Data, 2026                            |
| [Month slicer]              [Category slicer]          [Account slicer]     |
+---------------+---------------+---------------+---------------+-------------+
| Total Income  | Total Expenses| Net Savings   | Savings Rate% | Top Category|
+---------------+---------------+---------------+---------------+-------------+
| Line chart: monthly income vs expenses | Bar chart: expenses by category   |
|                                        |                                    |
+----------------------------------------+------------------------------------+
| Table: budget vs actual                | Table: monthly MoM % and YTD       |
+----------------------------------------+------------------------------------+
```

Use blue for income and orange for expenses, and keep those colors consistent.

## 9. Save and share

1. Clear all slicers.
2. Press **Ctrl + S**.
3. Press **Windows + Shift + S** to capture the dashboard.
4. Save the screenshot as `01-personal-budget-dashboard/screenshots/overview.png`.
5. Click **File > Export > Export to PDF**.
6. Add the screenshot to the **Screenshots** section of the project README.

If you move the project folder, update the CSV locations through **Home > Transform data > Data source settings**.
