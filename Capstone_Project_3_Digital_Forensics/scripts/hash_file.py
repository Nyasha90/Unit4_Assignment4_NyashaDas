import argparse, hashlib
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("file"); p.add_argument("--algorithm",choices=["sha256","sha1","md5"],default="sha256")
a=p.parse_args(); f=Path(a.file); h=hashlib.new(a.algorithm)
with f.open("rb") as stream:
    for chunk in iter(lambda:stream.read(1024*1024),b""): h.update(chunk)
print("File:",f); print("Size:",f.stat().st_size); print(a.algorithm.upper()+":",h.hexdigest())
