# Zepto Festive Demand Planning

Capstone Project 2 — Festive demand estimation and inventory risk planning.

## Contents
- `data/`: practice weekly sales dataset and Python demand-plan output
- `sql/`: SQL queries for clean-week baseline and festive uplift
- `analysis/`: reproducible data generator, Python validation, and Excel workbook
- `reports/`: decision memo template
- `dashboard/`: dashboard specification

## Run the analysis
From this folder, install dependencies and run:

```bash
pip install -r requirements.txt
python analysis/validate.py
```

The script reads `data/weekly_sales.csv` and writes `data/demand_plan_python.csv`.

## SQL
Import `data/weekly_sales.csv` into SQLite as a table named `weekly_sales`, then run `sql/zepto_analysis.sql`.

## Important data note
The included dataset is synthetic practice data generated for this starter repository. It is not the official LMS dataset. Replace it with the official course dataset, use the supplier commitment data required by the brief, and verify the exact definitions and checkpoints before graded submission. Do not manually edit generated CSV exports; correct the source code instead.

## Key definitions
- Clean week: zero stockout days.
- Baseline: average demand across clean non-festival weeks.
- Uplift: clean festival sales divided by clean pre-festival sales, using the pairing rule documented in the SQL/Python scripts.
- Planned weekly demand: baseline × uplift.

Confirm the exact pre-festival comparison window and confidence threshold from the official LMS brief before finalizing decisions.
