"""Add M8-Acts-028 to the decision_ids of Acts-R178-RF-06 and Acts-R178-RS-06 (verse 7:1), keeping M8-Acts-027, with a note (coordinating session's ruling of
2026-12-22 on Acts_2026-12-22T0724Z_repins_and_7_1.md). Refuses unless exactly those two items change and nothing else. Create-only.
usage: add_028_r178.py IN.jsonl OUT.jsonl"""
import json, sys
from pathlib import Path
src, dst = sys.argv[1:3]; lines = Path(src).read_text(encoding="utf-8").splitlines(); out, n = [], 0
NOTE = ("FX1 moved the boundary at 7:1 after the readers wrote: M8-Acts-027 is now 6:8-6:15 and 7:1 begins M8-Acts-028, so both are listed "
        "(coordinating session's ruling, 2026-12-22).")
for l in lines:
    e = json.loads(l)
    if e["id"] in ("Acts-R178-RF-06", "Acts-R178-RS-06"):
        if e["decision_ids"] != ["M8-Acts-027"] or e["verse"] != "7:1": raise SystemExit("REFUSED: %s is not as expected" % e["id"])
        e["decision_ids"] = ["M8-Acts-027", "M8-Acts-028"]; e["note"] = NOTE; n += 1; l = json.dumps(e, ensure_ascii=False)
    out.append(l)
if n != 2: raise SystemExit("REFUSED: %d items changed, not 2" % n)
with open(dst, "xb") as fh: fh.write(("\n".join(out) + "\n").encode("utf-8"))
print("changed 2 of %d" % len(out))
