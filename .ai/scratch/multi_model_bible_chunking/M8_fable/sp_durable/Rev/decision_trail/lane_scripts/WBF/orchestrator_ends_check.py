"""Does a quotation introduced as the end or the opening of a verse stand there? ends_check.py ROWS"""
import json, re, sys, unicodedata
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); T = {n: {l.split("\t", 1)[0]: l.split("\t", 1)[1].strip() for l in (R / f).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")} for n, f in (("rp", "Rev_rp.txt"), ("sbl", "Rev_sbl.txt"))}
bare = lambda s: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", s)); n = hits = 0
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"):
        t = r[f] if isinstance(r[f], str) else " ".join(map(str, r[f]))
        for s in re.split(r"(?<=[.)])\s+(?=[A-Z0-9])", t):
            for m in re.finditer(r"((?:[^\x00-\x7f’ʼ]|[ ,.;·’ʼ⸀⸂⸃])*?[Ͱ-Ͽἀ-῿](?:[^\x00-\x7f]|[ ,.;·'’ʼ])*?) \((rp|sbl):(Rev\.\d+\.\d+)\)", s):
                g, w, v = m[1].strip(" ,.;"), m[2], m[3]; c, k = v.split(".")[1:]; before = s[:m.start()][-110:]
                e = re.search(r"\b(ends|ended|ending|closes|closing|close|last words?)\b(?: (?:the verse|it|on|at|with|in|of|here|by))*[^.;()]{0,60}$", before); o = re.search(r"\b(opens|opening|heads|head|begins|starts|first words?)\b[^.;()]{0,60}$", before)
                if not (e or o): continue
                n += 1; x, y = bare(T[w].get(v, "")), bare(g)
                if e and not (o and o.start() > e.start()) and not x.endswith(y) or o and not (e and e.start() > o.start()) and not x.startswith(y): hits += 1; print(r["span"], f, "|", before[-75:], "«", g, "»", v)
print(n, "quotations tested,", hits, "to read")
