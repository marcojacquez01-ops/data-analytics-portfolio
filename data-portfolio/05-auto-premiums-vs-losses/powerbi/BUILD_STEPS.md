# Build the Auto Premiums report in Power BI Desktop

1. Click **Home > Get Data > Text/CSV** and open `data/state_auto_insurance.csv`.
2. Click **Transform Data**. Set `state` to Text and the other two columns to Decimal Number. Click **Close & Apply**.
3. Right-click the table, choose **New measure**, and add each measure from `measures.dax`.
4. Add a **Scatter chart**: `state` in **Values**, `avg_premium_2011` on the X-axis, `collision_loss_2010` on the Y-axis. Set both number fields to **Average**.
5. Add two **Cards**: **Average Premium** and **Average Collision Loss**.
6. Add a **Bar chart**: `state` on the Y-axis, **Collision Loss per 100 Premium** on the X-axis, sorted descending.
7. Add a **Slicer** with `state`.
8. Save as `powerbi/auto_premiums.pbix`.

## Check your numbers

| Selection | Average Premium | Average Collision Loss | Collision Loss per 100 Premium |
|---|---|---|---|
| New York | $1,234.31 | $150.01 | 12.2 |
| Oklahoma | $881.51 | $178.86 | 20.3 |
