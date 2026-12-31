"""Scratch files whose bytes stand nowhere under sp_durable/Rev or sp_durable/campaign. Prints counts; writes inventory.json."""
import collections, hashlib, json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); S = Path(".").resolve()
sizes = collections.defaultdict(list); have = set()
scr = [p for p in S.rglob("*") if p.is_file() and not ({"mirror", "l3p", "__pycache__", "lane_scripts", "lane_scripts_cited", "recovered"} & set(p.relative_to(S).parts))] + [p for p in (S.parent / "rev_r").rglob("*") if p.is_file() and "__pycache__" not in p.parts]
want = {p.stat().st_size for p in scr}
for d in ("Rev", "campaign"):
    for p in (SP / d).rglob("*"):
        if p.is_file() and p.stat().st_size in want: have.add(hashlib.sha256(p.read_bytes()).hexdigest())
new = []
for p in scr:
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() not in have and hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest() not in have: new.append(p)
g = collections.Counter(); z = collections.Counter()
for p in new:
    r = p.relative_to(S.parent); k = r.parts[0] + "/" + (("lane root" if len(r.parts) == 3 else "lane work") if r.parts[0] == "rev_r" else re.sub(r"_[A-Z]*\d*[A-Z]*_?W?\d*[\w-]*$", "_*", p.stem)[:18]) + p.suffix; g[k] += 1; z[k] += p.stat().st_size
print("scratch files", len(scr), "not in the project", len(new), "MB", round(sum(p.stat().st_size for p in new) / 1e6, 1))
for k, n in g.most_common(45): print(n, z[k] // 1024, "KB", k)
json.dump([str(p.relative_to(S.parent)).replace("\\", "/") for p in new], open("inventory.json", "w"))
print("lane root:", [str(p.relative_to(S.parent / "rev_r")).replace("\\", "/") for p in new if p.relative_to(S.parent).parts[0] == "rev_r" and len(p.relative_to(S.parent).parts) == 3])
