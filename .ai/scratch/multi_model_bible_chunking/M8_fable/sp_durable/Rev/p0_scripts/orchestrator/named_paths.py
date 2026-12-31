"""(1) every file the running brief names exists; (2) every temp path a filed Revelation record names: still there or gone."""
import collections, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"
for b in ("BRIEF_PB_W9.md", "BRIEF_PB_W10.md"):
    t = (R / "review" / b).read_text(encoding="utf-8"); P = set(re.findall(r"`SP\\([^`{}*]+?\.\w+)`", t)); A = set(re.findall(r"`(C:\\[^`{}*]+?\.\w+)`", t))
    miss = [p for p in P if not (SP / p.replace("\\", "/")).exists()] + [p for p in A if not Path(p).exists()]; print(b, "names", len(P) + len(A), "files; missing:", [m[-90:] for m in miss])
hit = collections.defaultdict(set)
for f in R.rglob("*"):
    if not f.is_file() or f.suffix not in (".json", ".jsonl", ".md", ".py", ".txt") or f.stat().st_size > 6_000_000 or "extracts" in f.parts or "lane_scripts" in f.parts or ".pre_" in f.name: continue
    for m in re.finditer(r"[A-Za-z]:[\\/]+(?:[\w.\- ]+[\\/]+)*scratchpad[\\/]+([\w.\-\\/]+)", f.read_text(encoding="utf-8", errors="replace")):
        hit[re.sub(r"[\\/]+", "/", m[1]).rstrip("/.")].add(f.relative_to(R).as_posix())
S = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad"); gone = {k: v for k, v in hit.items() if not (S / k).exists()}
print("temp paths named by filed records", len(hit), "gone", len(gone)); c = collections.Counter("/".join(k.split("/")[:2]) for k in gone); print(c.most_common(60))
files = [k for k in gone if re.search(r"\.\w{2,5}$", k)]; print("gone FILES named", len(files), sorted(files)[:40])
import json
names = collections.defaultdict(list)
for p in R.rglob("*"):
    if p.is_file(): names[p.name].append(p.relative_to(SP).as_posix())
L = collections.Counter(); left = []
for k in files:
    n = k.split("/")[-1]
    if "/mirror/" in k or re.search(r"/(patched|rf|fx|m2|fixtures|runs)/", k): L["test trees and fixtures a harness built"] += 1
    elif names.get(n) : L["a file of that name is filed under Rev"] += 1
    elif re.search(r"lane_\w+/work/|/s\d|items\.jsonl|cursor\.json", k): L["a lane's working file"] += 1; left.append((k, sorted(gone[k])[:2]))
    else: L["other"] += 1; left.append((k, sorted(gone[k])[:2]))
print("CLASSES", dict(L), "| folders and prefixes", len(gone) - len(files)); print("LEFT", len(left)); [print(" ", a, "|", b) for a, b in left[:45]]
json.dump({"gone_files": sorted(files), "left": left, "gone_folders": sorted(set(gone) - set(files))}, open("gone.json", "w"), indent=0)
