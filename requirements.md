# Requirements & Business Rules
Clean week: stockout_days=0. Baseline: average clean sales weeks 77–88.
SKU uplift: average clean festive sales weeks 37–40 / average clean pre-festive sales weeks 25–36.
Category uplift: unweighted average of eligible SKU uplifts.
Planned demand: ROUND(baseline x category uplift,0).
Focus SKUs: top two planned-demand SKUs per category.
Risk uses a normal approximation with 80% coverage threshold; confirm against LMS instructions.
