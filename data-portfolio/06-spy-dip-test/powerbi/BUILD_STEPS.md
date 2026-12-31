# Build the SPY Dip Test report in Power BI Desktop

1. Click **Home > Get Data > Text/CSV** and open `data/dip_events.csv`.
2. Click **Transform Data**. Set `date` to Date and the other two columns to Decimal Number. Click **Close & Apply**.
3. Right-click the table, choose **New measure**, and add each measure from `measures.dax`.
4. Repeat step 1 for `data/summary.csv`. Do not create a relationship between the tables.
5. Add three **Cards**: **Drops**, **Win Rate**, and **Average 5-Day Return**.
6. Add a **Column chart**: `date` on the X-axis (the field itself, not the hierarchy) and `return_next_5d_pct` on the Y-axis.
7. Add a **Table** with every column from `summary`.
8. Add a **Slicer** with the year of `date`.
9. Save as `powerbi/spy_dip_test.pbix`.

## Check your numbers

| Measure | No filters | 2022 only |
|---|---|---|
| Drops | 38 | 20 |
| Win Rate | 60.5% | 45.0% |
| Average 5-Day Return | 0.50 | -0.55 |
