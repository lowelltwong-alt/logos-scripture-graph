"""Independent Greek quotation check on a strategy md (the orchestrator's own, not the lane's): every «...» quotation
must be a substring of Acts_rp.txt or Acts_sbl.txt (verbatim, no normalization), and every run of Greek letters outside
«» is listed with its line so it can be read. Also lists every double-quoted English phrase of 3+ words that is not a
substring of Acts_web_clean.txt, for reading (many are the md's own words, not WEB quotations).
usage: quote_check_a2.py MD"""
import json
import re
import sys
from pathlib import Path

A = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts")
rp = (A / "Acts_rp.txt").read_text(encoding="utf-8")
sbl = (A / "Acts_sbl.txt").read_text(encoding="utf-8")
web = (A / "Acts_web_clean.txt").read_text(encoding="utf-8")
md = Path(sys.argv[1]).read_text(encoding="utf-8")
GREEK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]+")
quotes, bad = 0, []
for m in re.finditer(r"«([^»]*)»", md):
    q = m.group(1)
    if not GREEK.search(q):
        continue
    quotes += 1
    src = "RP" if q in rp else ("SBLGNT" if q in sbl else None)
    if src is None:
        bad.append({"line": md.count("\n", 0, m.start()) + 1, "quote": q[:80]})
outside = []
for i, line in enumerate(md.splitlines(), 1):
    rest = re.sub(r"«[^»]*»", "", line)
    for g in GREEK.findall(rest):
        if len(g) > 1:
            outside.append("%d:%s" % (i, g))
eng = []
for m in re.finditer(r'"([^"\n]{12,160})"', md):
    q = m.group(1)
    if len(q.split()) >= 3 and q not in web and not GREEK.search(q):
        eng.append("%d:%s" % (md.count("\n", 0, m.start()) + 1, q[:70]))
print(json.dumps({"greek_quotations": quotes, "not_a_slice": bad, "greek_outside_quotes": outside,
                  "english_3plus_not_in_web": len(eng), "english_sample": eng[:40]}, ensure_ascii=False, indent=1))
