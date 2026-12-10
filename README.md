# Zepto Festive Demand Planning
Independent project using deterministic **simulated** data, not real Zepto sales.
21 SKU records (20 with sales history), 92 calendar weeks, 88 weeks of sales.
Baseline: clean weeks 77–88; uplift: clean festive weeks 37–40 / clean pre-festive weeks 25–36.
Category uplift is the unweighted average of eligible SKU uplifts. Planned demand = rounded baseline x category uplift.
Focus SKUs: top two per category. Risk uses a normal approximation and 80% coverage threshold.
The Python cross-check is a starter and must be completed before claiming full reconciliation.
Dataset design informed by https://github.com/krishvarlani09/zepto-festive-demand-plan. Validate against official Masai LMS files before submission.
