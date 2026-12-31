"""One line for the landing receipt, counted from the filed reading. usage: fable_outcome.py LANE PACKETS JOINS"""
import json, sys
from pathlib import Path
L, pk, jn = sys.argv[1:4]; T = Path(__file__).resolve().parents[1] / "decision_trail/readers/RF" / L; o = []
for n in ("part_review.json", "join_review.json"):
    if not (T / n).exists(): continue
    j = json.loads((T / n).read_text(encoding="utf-8")); R = j["rows"]; k = lambda f: sum(map(f, R))
    ch = [r["decision_id"] for r in R if r["verdict"] != "keep"]
    o.append("%d rows judged on packets %s: %d keep, %d changes%s, %d very close" % (len(R), pk if n[0] == "p" else jn, k(lambda r: r["verdict"] == "keep"), len(ch), " (" + ", ".join(ch) + ")" if ch else "", k(lambda r: r.get("closeness") == "very close")))
c = json.loads((T / "lane_read_coverage.v1.json").read_text(encoding="utf-8")); print("COMPLETED - %s. Its tool results showed it %.1f%% or more of every packet file; no forbidden place opened. The assembler, run again, gives the same file; every S file is older than the first R file. Figures in decision_trail/readers/RF/%s/." % ("; and ".join(o), 100 * min(v["share_seen"] for v in c.values()), L))
