#!/usr/bin/env python3
"""Independently recompute Zepto plan/risk outputs from SQLite and compare exports.
Method: clean weeks have zero stockout days; baseline uses weeks 77-88;
SKU uplift uses clean festive weeks 37-40 divided by clean pre-festival weeks 25-36;
category uplift is the unweighted mean of eligible SKU uplifts within category.
"""
import sqlite3, csv, math, sys
from pathlib import Path
from collections import defaultdict
from statistics import mean, stdev
from math import erf, sqrt
ROOT=Path(__file__).resolve().parents[1]
db=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"data"/"zepto_festive.db"
con=sqlite3.connect(db)
skus={r[0]:r for r in con.execute("SELECT sku_id,sku_name,category,unit_price_inr,lead_time_days FROM skus")}
weeks={r[0]:r[1] for r in con.execute("SELECT week_no,season FROM calendar_weeks")}
sales=defaultdict(dict)
for w,s,u,d in con.execute("SELECT week_no,sku_id,units_sold,stockout_days FROM weekly_sales"):
    sales[s][w]=(u,d)
comm=dict(con.execute("SELECT sku_id,committed_weekly_units FROM committed_orders"))
eligible={}
for sid in skus:
    base=[sales[sid][w][0] for w in range(77,89) if w in sales[sid] and sales[sid][w][1]==0]
    fest=[sales[sid][w][0] for w in range(37,41) if w in sales[sid] and sales[sid][w][1]==0]
    pre=[sales[sid][w][0] for w in range(25,37) if w in sales[sid] and sales[sid][w][1]==0]
    if base and fest and pre and mean(pre)>0:
        eligible[sid]={"baseline":mean(base),"sku_uplift":mean(fest)/mean(pre),"base_values":base}
cat_vals=defaultdict(list)
for sid,v in eligible.items(): cat_vals[skus[sid][2]].append(v["sku_uplift"])
cat_uplift={c:mean(v) for c,v in cat_vals.items()}
plan={}
for sid,v in eligible.items():
    name,cat,price,lead=skus[sid][1:]
    uplift=cat_uplift[cat]
    planned=round(v["baseline"]*uplift)
    commit=comm.get(sid,0)
    plan[sid]={"baseline":v["baseline"],"category_uplift":uplift,"sku_uplift":v["sku_uplift"],
       "planned":planned,"committed":commit,"gap":planned-commit,"category":cat,"name":name,
       "price":price,"lead":lead,"std":stdev(v["base_values"]) if len(v["base_values"])>1 else 0,
       "n":len(v["base_values"])}
# Read current exported plan and compare all material fields.
def read_csv(p):
    with open(p,newline="",encoding="utf-8-sig") as f: return list(csv.DictReader(f))
export=read_csv(ROOT/"sku_plan.csv")
errors=[]
for row in export:
    sid=int(row["sku_id"])
    if sid not in plan: errors.append(f"SKU {sid} absent from independent calculation"); continue
    p=plan[sid]
    for col,key in [("baseline_units","baseline"),("category_uplift","category_uplift"),
                    ("sku_uplift","sku_uplift"),("planned_weekly_units","planned"),
                    ("committed_weekly_units","committed"),("gap_units","gap")]:
        if abs(float(row[col])-float(p[key]))>0.02: errors.append(f"SKU {sid} {col}: CSV={row[col]} Python={p[key]}")
# Recompute risk for top two by rank per category, consistent with focus export.
focus=read_csv(ROOT/"focus_sku_risk.csv")
z_cover=2.0
for row in focus:
    sid=int(row["sku_id"])
    if sid not in plan: errors.append(f"Risk SKU {sid} absent"); continue
    p=plan[sid]; sd=p["std"]*p["category_uplift"]
    prob=0.5*(1+erf((p["committed"]-p["planned"])/(sd*sqrt(2)))) if sd>0 else (1.0 if p["committed"]>=p["planned"] else 0.0)
    full=math.ceil(p["planned"]+z_cover*sd)
    for col,val in [("planned_sd",sd),("cover_probability",prob),("full_cover_level",full)]:
        if abs(float(row[col])-val)>0.03: errors.append(f"Risk SKU {sid} {col}: CSV={row[col]} Python={val}")
print(f"Database SKUs: {len(skus)}; independently eligible SKUs: {len(plan)}; risk rows checked: {len(focus)}")
if errors:
    print("CROSS-CHECK FAILED")
    for e in errors[:50]: print(" -",e)
    sys.exit(1)
print("PASS: independent Python calculations match the published SKU plan and risk outputs within tolerance.")
con.close()
