#!/usr/bin/env python3
"""Export the included Zepto practice SQLite database into reproducible CSV source files.
The underlying dataset is synthetic, not real Zepto data or an official assessment dataset.
"""
import sqlite3, csv, argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument("--db",default=str(ROOT/"data"/"zepto_festive.db"))
ap.add_argument("--output-dir",default=str(ROOT/"data"/"exports"))
args=ap.parse_args()
out=Path(args.output_dir);out.mkdir(parents=True,exist_ok=True)
con=sqlite3.connect(args.db)
for table in ("skus","calendar_weeks","weekly_sales","committed_orders"):
    cur=con.execute(f"SELECT * FROM {table}")
    with open(out/f"{table}.csv","w",newline="",encoding="utf-8") as f:
        w=csv.writer(f);w.writerow([x[0] for x in cur.description]);w.writerows(cur.fetchall())
    print(f"Exported {table}")
con.close()
