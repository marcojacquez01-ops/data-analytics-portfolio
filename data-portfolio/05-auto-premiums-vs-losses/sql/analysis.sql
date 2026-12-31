-- 05 Auto Premiums vs. Losses (SQLite)

-- Query 1: Check the data. Expect 51 rows (50 states and DC).
SELECT COUNT(*) AS states, MIN(avg_premium_2011) AS min_premium, MAX(avg_premium_2011) AS max_premium
FROM state_auto_insurance;

-- Query 2: Five most expensive states and their collision losses.
SELECT state, avg_premium_2011, collision_loss_2010
FROM state_auto_insurance ORDER BY avg_premium_2011 DESC LIMIT 5;

-- Query 3: Collision losses per $100 of premium, highest first. This is not a loss ratio.
SELECT state, ROUND(100.0 * collision_loss_2010 / avg_premium_2011, 1) AS collision_loss_per_100_premium
FROM state_auto_insurance ORDER BY collision_loss_per_100_premium DESC LIMIT 5;

-- Query 4: New York compared with Oklahoma.
SELECT ROUND(100.0 * (ny.avg_premium_2011 / ok.avg_premium_2011 - 1), 1) AS premium_diff_pct,
       ROUND(100.0 * (ny.collision_loss_2010 / ok.collision_loss_2010 - 1), 1) AS loss_diff_pct
FROM state_auto_insurance AS ny JOIN state_auto_insurance AS ok
  ON ny.state = 'New York' AND ok.state = 'Oklahoma';

-- Query 5: R-squared between premium and collision losses.
WITH m AS (SELECT AVG(avg_premium_2011) AS mp, AVG(collision_loss_2010) AS ml FROM state_auto_insurance)
SELECT ROUND(SUM((avg_premium_2011 - mp) * (collision_loss_2010 - ml)) * SUM((avg_premium_2011 - mp) * (collision_loss_2010 - ml))
  / (SUM((avg_premium_2011 - mp) * (avg_premium_2011 - mp)) * SUM((collision_loss_2010 - ml) * (collision_loss_2010 - ml))), 2) AS r_squared
FROM state_auto_insurance CROSS JOIN m;
