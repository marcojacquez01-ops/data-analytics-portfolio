-- 06 SPY Dip Test (SQLite)

-- Query 1: After a drop vs. any day.
SELECT * FROM summary;

-- Query 2: Recalculate the win rate and average from the individual events.
SELECT COUNT(*) AS drops, SUM(return_next_5d_pct > 0) AS higher,
       ROUND(100.0 * AVG(return_next_5d_pct > 0), 1) AS win_rate_pct,
       ROUND(AVG(return_next_5d_pct), 2) AS avg_return_pct
FROM dip_events;

-- Query 3: Results by year. Shows how much the answer depends on the period.
SELECT substr(date, 1, 4) AS year, COUNT(*) AS drops, SUM(return_next_5d_pct > 0) AS higher,
       ROUND(AVG(return_next_5d_pct), 2) AS avg_return_pct
FROM dip_events GROUP BY year ORDER BY year;

-- Query 4: Five worst outcomes.
SELECT * FROM dip_events ORDER BY return_next_5d_pct LIMIT 5;
