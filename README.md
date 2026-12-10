# Zepto Festive Demand Planning

## Project objective
Build an auditable SKU-level weekly demand plan for a festive period, excluding stockout-affected observations from demand estimation, then compare the plan with committed supply and quantify risk.

## Dataset and provenance
The included SQLite database contains a **synthetic practice dataset** (88 sales weeks, 20 SKUs with sales history plus one additional master record, four categories). It is not real Zepto data and is not an official Masai assessment dataset. Use the official LMS dataset if the assessment specifies one.

## Calculation policy
- Clean week: `stockout_days = 0`.
- Baseline: mean units sold in clean weeks 77–88.
- SKU uplift: mean clean festive sales in weeks 37–40 divided by mean clean pre-festival sales in weeks 25–36.
- Category uplift: unweighted mean of eligible SKU-level uplifts in that category.
- Planned weekly demand: rounded baseline × category uplift.
- Focus risk: top two planned SKUs per category. Normal approximation uses sample SD of clean baseline weeks scaled by category uplift; a 2-sigma planning buffer is used (approximately 97.7% one-sided coverage under a normal approximation). This is an explicit modelling assumption, not a universal confidence guarantee.

## Repository map
- `data/`: SQLite database and source CSV exports.
- `sql/`: SQL analysis, plan and holdback queries.
- `python/`: independent Python cross-check and CSV exporter.
- `outputs/`: result CSVs.
- `zepto_inventory_analysis.xlsx`: analysis workbook.
- `decision_memo.md`: planning recommendation and risks.

## Reproduce / validate
Python 3.9+ and SQLite.
```bash
python python/cross_check.py
```
Export source tables:
```bash
python python/generate_data.py
```
Run SQL files against `data/zepto_festive.db`.

## Submission note
Confirm all date windows, clean-week definition, category aggregation, risk methodology and required filenames against the official LMS brief. This package is structured for assessment review but cannot guarantee 100 marks.
