"""Assemble the old-and-new file: part12 (its {{SHA:root/rel}} placeholders filled with the first 12 hex of each file's sha256, roots SP and W), then part3, then part 4 under its heading.
usage: assemble.py SP W PART12 PART3 PART4 OUT (create-only)"""
import hashlib, re, sys
from pathlib import Path
SP, W = Path(sys.argv[1]), Path(sys.argv[2]); t = open(sys.argv[3], encoding="utf-8").read()
def sha(m): root, rel = m.group(1).split("/", 1); p = (SP if root == "SP" else W) / rel; return hashlib.sha256(p.read_bytes()).hexdigest()[:12]
t = re.sub(r"\{\{SHA:([^}]+)\}\}", lambda m: sha(m), t); assert "{{" not in t
p4 = open(sys.argv[5], encoding="utf-8").read()
out = t.rstrip("\n") + "\n\n" + open(sys.argv[4], encoding="utf-8").read().rstrip("\n") + "\n\n" + p4
open(sys.argv[6], "x", encoding="utf-8", newline="\n").write(out); print("bytes", len(out.encode("utf-8")), "sha", hashlib.sha256(out.encode("utf-8")).hexdigest()[:12])
