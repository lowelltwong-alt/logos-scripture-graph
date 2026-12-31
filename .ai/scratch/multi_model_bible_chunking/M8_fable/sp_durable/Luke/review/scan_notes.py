"""Order 3 (M8 parent, 2026-12-21): list every remark in the two readers' notes that hints at a wrong or loose statement and was not listed as a change. usage: scan_notes.py READERS_DIR"""
import json, re, sys
from pathlib import Path
T = Path(sys.argv[1]); n = h = 0
W = r"leaves? out|left out|not borne|n't|\bnot\b|overstat|understat|loose|inexact|imprecis|mislead|wrong|incorrect|mistak|\berrors?\b|\bmiss|omit|not quite|slip|too (?:strong|broad|neat)|should (?:say|read|be)|as worded|contradict|mismatch|unsupported|also stands|also has|also occurs|partly|in fact|however|\bthough\b|although|\bonly\b.*\bbut\b|rather than|actually|more than|fewer|less than|differs?|instead|exception|except"
OK = r"does not (?:rest|hang|lean|depend|open|end|close|continue)|not (?:rest|resting)|narrator (?:is|does) not|has not|is not (?:resumed|the narrator)|not in SBLGNT|do(?:es)? not name|SBLGNT (?:does not|lacks|has no)"
for f in sorted(T.glob("R[SF]/*/R[0-9][0-9].json")):
    j = json.loads(f.read_text(encoding="utf-8")); L = j if isinstance(j, list) else j.get("verdicts") or j["rows"]; who = f.parent.name
    for x in L:
        for c in x.get("checked", []):
            n += 1; t = re.sub(r'"[^"]*"|“[^”]*”', "“”", c["claim"])
            if re.search(W, t, re.I) and not re.search(OK, t): h += 1; print(who, x["decision_id"][-3:], c["ref"], "|", c["claim"][:300])
print(n, "claims;", h, "listed")
