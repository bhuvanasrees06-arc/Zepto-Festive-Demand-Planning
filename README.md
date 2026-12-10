# Zepto Festive Demand Planning

## Project Overview

The Zepto Festive Demand Planning project focuses on analyzing historical product sales, identifying festive demand patterns, and estimating weekly demand for inventory planning.

The objective is to reduce stockout risks and improve product availability during high-demand festive periods.

## Business Problem

Demand for products can increase significantly during festive seasons. Poor demand forecasting can result in stockouts, excess inventory, and lost sales.

This project uses historical sales and inventory information to estimate demand and identify products that may require additional stock.

## Dataset Overview

- 88 weeks of historical sales data
- 20 SKUs with sales history
- Four product categories
- Weekly sales and stockout information
- Committed inventory quantities

**Note:** The dataset is simulated for practice and does not represent actual Zepto sales data.

## Key Business Definitions

**Clean Week:** A week with zero stockout days.

**Baseline Demand:** Average weekly demand calculated using clean baseline weeks.

**Festive Uplift:** Ratio of average clean festive-period demand to average clean pre-festival demand.

**Planned Weekly Demand:** Baseline demand multiplied by the category-level festive uplift.

Stockout-affected weeks are excluded from demand calculations.

## Project Components

1. Data preparation and database creation.
2. SQL-based sales analysis.
3. Clean-week identification.
4. Baseline demand calculation.
5. Festive uplift calculation.
6. SKU-level demand planning.
7. Inventory gap analysis.
8. Python validation of SQL results.
9. Risk analysis and decision memo.

## Technologies Used

- SQL
- Python
- SQLite
- Microsoft Excel
- CSV

## Repository Structure

- `data/` – Database and source datasets.
- `sql/` – SQL analysis and demand-planning queries.
- `python/` – Data export and independent validation scripts.
- `outputs/` – Demand planning and risk analysis results.
- `zepto_inventory_analysis.xlsx` – Analysis workbook.
- `decision_memo.md` – Business recommendations.

## Expected Business Outcomes

- Identify clean historical demand patterns.
- Estimate festive demand uplift.
- Calculate planned weekly demand.
- Identify products requiring additional inventory.
- Support inventory decisions using quantitative analysis.

## Conclusion

This project demonstrates how SQL, Python, and data analytics can support demand forecasting, inventory planning, and risk-based business decisions.

## Data Disclaimer

This is an independent practice project using synthetic data. Results and assumptions must be validated against the official assessment dataset and instructions before submission.
