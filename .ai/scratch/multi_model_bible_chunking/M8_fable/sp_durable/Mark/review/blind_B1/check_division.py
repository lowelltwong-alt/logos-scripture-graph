"""Check the form of a file of breaks. It looks only at the form: it knows no division and judges none.
usage: check_division.py FILE.json"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); bad = []
for k, need in (("breaks", ("after", "before", "how_sure", "words", "why", "rival")), ("unsure", ("after", "before", "leaning", "why"))):
    last = 0
    for i, x in enumerate(d.get(k) if isinstance(d.get(k), list) else bad.append("no list called " + k) or [], 1):
        w = "%s, entry %d" % (k, i); a, b = x.get("after"), x.get("before")
        if not (isinstance(a, int) and isinstance(b, int) and 1 <= a <= 677 and b == a + 1): bad.append(w + ": after and before must be two neighbouring verse numbers"); continue
        if a <= last: bad.append(w + ": not in order, or given twice")
        last = a
        bad += [w + ": %s is missing or empty" % f for f in need if x.get(f) in (None, "", [])]
        if k == "breaks" and x.get("how_sure") not in ("clear", "likely", "close"): bad.append(w + ": how_sure must be clear, likely or close")
        if k == "unsure" and x.get("leaning") not in ("break", "no break"): bad.append(w + ": leaning must be break or no break")
both = {x.get("after") for x in d.get("breaks") or []} & {x.get("after") for x in d.get("unsure") or []}
if both: bad.append("in both lists: after " + ", ".join(map(str, sorted(both))))
print("FORM OK" if not bad else "FORM FAULTS:\n" + "\n".join(bad)); sys.exit(bool(bad))
