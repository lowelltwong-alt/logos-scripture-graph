"""SBLGNT critical signs per verse, from the Acts words file (signs are carried on the sbl tokens, as check_signs_and_forms_acts.py reads them).
usage (from sp_durable): sign_tokens.py CH:V ...   prints, per verse, the sbl tokens carrying any of the signs, and the file's sha256."""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SIGNS = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
F = Path("Acts/lexical/acts_words.v1.jsonl"); b = F.read_bytes(); want = {tuple(map(int, a.split(":"))): [] for a in sys.argv[1:]}; seen = {k: 0 for k in want}
for ln in b.decode("utf-8").splitlines():
    if not ln.strip(): continue
    r = json.loads(ln)
    if r.get("witness") != "sbl": continue
    v = tuple(map(int, r["ref"].split(".")[-2:]))
    if v in want:
        seen[v] += 1
        if any(s in r["token"] for s in SIGNS): want[v].append(r["token"])
print("file", F.as_posix(), hashlib.sha256(b).hexdigest()[:12])
for v, t in want.items():
    print(f"{v[0]}:{v[1]} sbl tokens {seen[v]} | signed {len(t)}: {' '.join(t) if t else '-'}")
