-- Zepto festive planning: SQLite data-quality and scope checks
SELECT 'sku_master_rows' AS check_name, COUNT(*) AS observed FROM skus;
SELECT 'calendar_weeks' AS check_name, COUNT(*) AS observed FROM calendar_weeks;
SELECT 'weekly_sales_rows' AS check_name, COUNT(*) AS observed FROM weekly_sales;
SELECT 'duplicate_week_sku_pairs' AS check_name, COUNT(*) AS observed
FROM (SELECT week_no,sku_id FROM weekly_sales GROUP BY week_no,sku_id HAVING COUNT(*)>1);
SELECT 'orphan_sales_skus' AS check_name, COUNT(*) AS observed
FROM weekly_sales w LEFT JOIN skus s USING(sku_id) WHERE s.sku_id IS NULL;
SELECT 'invalid_stockout_days' AS check_name, COUNT(*) AS observed
FROM weekly_sales WHERE stockout_days NOT BETWEEN 0 AND 7;
SELECT 'invalid_units' AS check_name, COUNT(*) AS observed FROM weekly_sales WHERE units_sold<0;
SELECT 'baseline_clean_weeks_by_sku' AS check_name, sku_id, COUNT(*) AS clean_weeks
FROM weekly_sales WHERE week_no BETWEEN 77 AND 88 AND stockout_days=0 GROUP BY sku_id;
-- Stockout weeks are excluded from all clean-demand averages.
SELECT sku_id, COUNT(*) AS clean_baseline_weeks, ROUND(AVG(units_sold),2) AS baseline_units
FROM weekly_sales WHERE week_no BETWEEN 77 AND 88 AND stockout_days=0
GROUP BY sku_id ORDER BY sku_id;
