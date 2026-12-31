"""Read-only re-measure of K1-D1 and K1-D2. argv[1] = SP/Acts.
D1: occurrences of the letters sigma-epsilon-lambda-alpha in each Greek witness, raw and after acts_lib.strip_accents
    (lower-cased), with the verse refs of the stripped hits.
D2: U+2019 in Acts_web_clean.txt: total, between two letters, and the other contexts (counted by kind)."""
import json
import sys
import unicodedata
from collections import Counter
from pathlib import Path

BK = Path(sys.argv[1])
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402

PAT = "σελα"
out = {}
for name in ("Acts_rp.txt", "Acts_sbl.txt"):
    raw = (BK / name).read_text(encoding="utf-8")
    hits = []
    for ln in raw.splitlines():
        ref, _, text = ln.partition("\t")
        s = A.strip_accents(text).lower()
        if PAT in s:
            hits.append((ref, s.count(PAT)))
    out[name] = {"raw_lower": raw.lower().count(PAT), "stripped": sum(n for _, n in hits), "refs": hits}
w = (BK / "Acts_web_clean.txt").read_text(encoding="utf-8")
kinds = Counter()
for i, ch in enumerate(w):
    if ch != "’":
        continue
    a = w[i - 1] if i else ""
    b = w[i + 1] if i + 1 < len(w) else ""
    la, lb = a.isalpha(), b.isalpha()
    kinds["letter_letter" if la and lb else "after_letter_not_before" if la else "before_letter_not_after" if lb
          else "neither"] += 1
out["u2019"] = {"total": w.count("’"), "kinds": dict(kinds), "u0027": w.count("'"),
                "u2018": w.count("‘")}
print(json.dumps(out, ensure_ascii=False))
_ = unicodedata
