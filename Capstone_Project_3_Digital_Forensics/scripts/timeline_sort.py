import argparse,csv
from datetime import datetime
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument("csv_file"); p.add_argument("--out",default="reports/timeline_sorted.csv"); a=p.parse_args()
rows=[]
with open(a.csv_file,newline="",encoding="utf-8-sig") as f:
 for r in csv.DictReader(f):
  try: key=datetime.fromisoformat(r["timestamp"].replace("Z","+00:00"))
  except Exception: key=datetime.max
  rows.append((key,r))
rows.sort(key=lambda x:x[0]); fields=["timestamp","source","artifact","description","timezone_or_basis"]
out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
with out.open("w",newline="",encoding="utf-8") as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
 for _,r in rows: w.writerow({k:r.get(k,"") for k in fields})
print("Sorted",len(rows),"events into",out)
