"""Check by script what the confirm readers could not see (Acts, 2026-12-22): the paragraph marks of the verses whose mark claims they judged on content only,
from pmarks_Acts.json (the file check_marks.py reads), and I038's G1861 at 7:5 in the word layer; plus check_marks' status in a validator report.
usage, from sp_durable: check_reader_gaps.py REPORT.json"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
pm = json.loads(next(p for p in (Path("Acts/pmarks_Acts.json"), Path("Acts/phase0/pmarks_Acts.json")) if p.is_file()).read_text(encoding="utf-8"))
keys = ("rp_paragraph_starts", "rp_paragraph_midverse", "web_paragraph_starts", "web_paragraph_midverse")
norm = lambda v: v.replace("Acts.", "").replace(".", ":") if isinstance(v, str) else v  # noqa: E731
sets = {k: {norm(x) for x in (pm.get(k) or [])} for k in keys}
for item, verse in (("I014", "4:1"), ("I016", "4:23"), ("I165/I166", "5:27"), ("I167", "7:30"), ("I028", "7:2"), ("I168", "12:15"), ("I169", "16:6"), ("I170", "20:7"), ("I129", "22:6")):
    print(item, verse, " ".join(k for k in keys if verse in sets[k]) or "NO MARK")
print("sample keys:", {k: sorted(sets[k])[:2] for k in keys})
w = [x for x in map(json.loads, open("Acts/lexical/acts_words.v1.jsonl", encoding="utf-8")) if x.get("ref") == "Acts.7.5" and x.get("witness") == "rp" and "G1861" in (x.get("strongs") or {}).get("value", [])]
print("G1861 at rp:Acts.7.5:", [(x["id"], x["token"]) for x in w] or "NONE")
rep = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); s = json.dumps(rep)
i = s.find("check_marks"); print("check_marks in report:", s[i:i + 160] if i >= 0 else "NOT FOUND")
