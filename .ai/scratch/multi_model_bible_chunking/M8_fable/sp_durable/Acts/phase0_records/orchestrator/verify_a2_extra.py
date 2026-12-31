"""Orchestrator checks on the a2: (1) Greek words the md cites outside «» stand in RP at the verses it names;
(2) a path-level diff of the a1 and a2 plans (changed, added and removed paths, values truncated).
usage: verify_a2_extra.py A2_PLAN"""
import json
import sys
from pathlib import Path

A = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts")
rp = {}
for line in (A / "Acts_rp.txt").read_text(encoding="utf-8").splitlines():
    if "\t" in line:
        ref, text = line.split("\t", 1)
        _, c, v = ref.split(".")
        rp["%s:%s" % (c, v)] = text
CLAIMS = [("1:8", "ἐσχάτου τῆς γῆς"), ("13:47", "ἐσχάτου τῆς γῆς"), ("16:5", "τῷ ἀριθμῷ"), ("28:21", "ἐδεξάμεθα"),
          ("28:22", "Ἀξιοῦμεν"), ("28:25", "ἡμῶν"), ("20:21", "ἡμῶν"), ("27:1", "ἡμᾶς"), ("6:7", "λόγος"),
          ("6:7", "ηὔξανεν"), ("12:24", "ηὔξανεν"), ("19:20", "ηὔξανεν")]
res = {"claims": {"%s %s" % (r, w): (w in rp.get(r, "")) for r, w in CLAIMS},
       "verses_with_eschatou_tes_ges": sorted(r for r, t in rp.items() if "ἐσχάτου τῆς γῆς" in t),
       "rp_28_31_last_word": rp["28:31"].split()[-1]}


def walk(a, b, path, out):
    if type(a) is not type(b):
        out.append(("changed", path, str(a)[:120], str(b)[:160]))
    elif isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a:
                out.append(("added", path + "." + k, "", json.dumps(b[k], ensure_ascii=False)[:160]))
            elif k not in b:
                out.append(("removed", path + "." + k, json.dumps(a[k], ensure_ascii=False)[:120], ""))
            else:
                walk(a[k], b[k], path + "." + k, out)
    elif isinstance(a, list):
        if len(a) != len(b):
            out.append(("list_len", path, str(len(a)), str(len(b))))
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, "%s[%d]" % (path, i), out)
        for i in range(len(a), len(b)):
            out.append(("added", "%s[%d]" % (path, i), "", json.dumps(b[i], ensure_ascii=False)[:160]))
    elif a != b:
        out.append(("changed", path, str(a)[:120], str(b)[:160]))


p1 = json.loads((A / "strategy_candidate" / "strategy_plan_Acts.a1.json").read_text(encoding="utf-8"))
p2 = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = []
walk(p1, p2, "$", out)
res["plan_diff_count"] = len(out)
res["plan_diff"] = out
print(json.dumps(res, ensure_ascii=False, indent=1))
