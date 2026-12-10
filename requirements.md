# Requirements and calculation definitions

1. Analyze the provided 88-week history for approximately 20 SKUs across four categories.
2. Define a clean week as `stockout_days = 0`.
3. Exclude all stockout-affected SKU-weeks from baseline and uplift calculations.
4. Baseline = average weekly demand from clean baseline weeks (weeks 77–88).
5. SKU uplift = clean festive average (weeks 37–40) / clean pre-festival average (weeks 25–36).
6. Category uplift = unweighted average of eligible SKU uplifts within each category (confirm this aggregation rule with the official brief).
7. Planned weekly demand = baseline × category uplift, rounded to whole units.
8. Compare planned demand with committed weekly units and calculate the gap.
9. Rank SKUs within category and identify the two highest planned SKUs for risk review.
10. Quantify cover probability and top-up to the chosen confidence threshold; document distribution assumptions.
11. Independently recompute SQL outputs in Python and demonstrate agreement.

## Quality controls
- Check SKU/week key uniqueness, valid foreign keys, nonnegative units and stockout-day range.
- Never use stockout weeks in clean-demand averages.
- Keep SQL and Python definitions identical.
- Distinguish point-estimate coverage from probabilistic coverage.
- Record any assumptions that are not explicit in the assessment brief.
