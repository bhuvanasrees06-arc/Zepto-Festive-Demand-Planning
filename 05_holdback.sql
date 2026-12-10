-- Focus-SKU risk and top-up analysis.
-- Assumption: normal approximation using sample SD of clean baseline weeks,
-- scaled by category uplift. 2-sigma planning buffer (~97.7% one-sided coverage under a normal approximation).
WITH baseline AS (
 SELECT sku_id, AVG(units_sold) AS baseline_units, COUNT(*) AS clean_n,
        CASE WHEN COUNT(*)>1 THEN
          sqrt((SUM(units_sold*units_sold)-SUM(units_sold)*SUM(units_sold)*1.0/COUNT(*))/(COUNT(*)-1))
          ELSE 0 END AS baseline_sd
 FROM weekly_sales
 WHERE week_no BETWEEN 77 AND 88 AND stockout_days=0
 GROUP BY sku_id
),
festive AS (
 SELECT sku_id, AVG(units_sold) AS festive_avg
 FROM weekly_sales WHERE week_no BETWEEN 37 AND 40 AND stockout_days=0 GROUP BY sku_id
),
pre AS (
 SELECT sku_id, AVG(units_sold) AS pre_avg
 FROM weekly_sales WHERE week_no BETWEEN 25 AND 36 AND stockout_days=0 GROUP BY sku_id
),
sku_uplift AS (
 SELECT b.sku_id,b.baseline_units,b.baseline_sd,b.clean_n,
        f.festive_avg/p.pre_avg AS sku_uplift
 FROM baseline b JOIN festive f USING(sku_id) JOIN pre p USING(sku_id)
 WHERE p.pre_avg>0
),
category_uplift AS (
 SELECT s.category,AVG(u.sku_uplift) AS category_uplift
 FROM sku_uplift u JOIN skus s USING(sku_id) GROUP BY s.category
),
plan AS (
 SELECT s.sku_id,s.sku_name,s.category,s.unit_price_inr,s.lead_time_days,
        u.baseline_units,u.baseline_sd,u.clean_n,u.sku_uplift,c.category_uplift,
        ROUND(u.baseline_units*c.category_uplift) AS planned_weekly_units,
        co.committed_weekly_units
 FROM sku_uplift u JOIN skus s USING(sku_id)
 JOIN category_uplift c USING(category)
 JOIN committed_orders co USING(sku_id)
),
ranked AS (
 SELECT *, ROW_NUMBER() OVER(PARTITION BY category ORDER BY planned_weekly_units DESC,sku_id) AS rank_in_category
 FROM plan
)
SELECT *, planned_weekly_units-committed_weekly_units AS gap_units,
       baseline_sd*category_uplift AS planned_sd,
       CASE WHEN committed_weekly_units>=planned_weekly_units THEN 'Point estimate covered'
            ELSE 'Top-up needed' END AS point_estimate_decision,
       CAST(ROUND(planned_weekly_units+2.0*baseline_sd*category_uplift) AS INTEGER) AS approximate_2sigma_cover_level,
       MAX(0,CAST(ROUND(planned_weekly_units+2.0*baseline_sd*category_uplift) AS INTEGER)-committed_weekly_units) AS topup_units_to_2sigma
FROM ranked
WHERE rank_in_category<=2
ORDER BY category,rank_in_category;
