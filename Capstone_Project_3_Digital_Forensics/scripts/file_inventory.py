import argparse,csv,hashlib,mimetypes
from pathlib import Path
from datetime import datetime,timezone
p=argparse.ArgumentParser(); p.add_argument("directory"); p.add_argument("--out",default="reports/file_inventory.csv"); a=p.parse_args()
root=Path(a.directory); out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
with out.open("w",newline="",encoding="utf-8") as f:
 w=csv.writer(f); w.writerow(["relative_path","size_bytes","sha256","mime_guess","modified_utc","notes"])
 for x in sorted(root.rglob("*")):
  if x.is_file():
   h=hashlib.sha256(x.read_bytes()).hexdigest()
   w.writerow([str(x.relative_to(root)),x.stat().st_size,h,mimetypes.guess_type(x.name)[0] or "unknown",datetime.fromtimestamp(x.stat().st_mtime,timezone.utc).isoformat(),"MIME is a guess; validate in forensic tool"])
print("Saved",out)
