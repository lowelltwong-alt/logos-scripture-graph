import json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"
names = {}
files = sorted((R / "review/landed").glob("*.json")) + sorted((R / "review/accepted").glob("*_rows.jsonl")) + sorted((R / "writer_landed").rglob("*_rows.jsonl")) + sorted((R / "phase0_landed").glob("*.json"))
for f in files:
    if ".pre_" in f.name: continue
    for m in re.finditer(r"(?<![\w.])([A-Za-z_][\w]*\.py)\b", f.read_text(encoding="utf-8", errors="replace")): names.setdefault(m[1], set()).add(f.name)
saved = {p.name for p in SP.rglob("*.py") if "rev_scratch" not in str(p)}
rr = {}
for p in Path("../rev_r").rglob("*.py"): rr.setdefault(p.name, []).append(p.parts[2])
miss = sorted(n for n in names if n not in saved)
print("cited", len(names), "saved in the project", len(names) - len(miss), "| not saved", len(miss), "| of those in rev_r", sum(n in rr for n in miss))
gone = [n for n in miss if n not in rr]; print("only in transcripts:", len(gone)); 
for n in gone[:60]: print(n, sorted(names[n])[:3])
json.dump({"miss": miss, "gone": gone, "cited_by": {n: sorted(names[n]) for n in miss}}, open("scripts_cited.json", "w"), indent=0)
