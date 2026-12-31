"""Is a Dnn.json complete, before the rows of its part are opened? It says only whether every listed place has one answer in the right form. usage: check_first.py --todo todo_CK.json --file Dnn.json"""
import argparse, json, re, sys
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("--todo", required=True); ap.add_argument("--file", required=True); a = ap.parse_args(); E = []
T = json.loads(Path(a.todo).read_text(encoding="utf-8")); n = int(re.search(r"D(\d\d)\.json$", a.file)[1]); p = next(x for x in T["parts"] if x["part"] == n); w = lambda s: len(str(s or "").split())  # noqa: E731
try: x = json.loads(Path(a.file).read_text(encoding="utf-8"))
except ValueError as e: print("NOT READY: not valid JSON: %s" % e); sys.exit(2)
at = [str(q.get("at")) for q in x.get("places") or []]
if x.get("part") != n: E.append("part must be %d" % n)
if not str(x.get("reviewer_model") or "").startswith("claude-"): E.append("reviewer_model is missing")
E += ["no answer for %s" % v for v in p["places"] if v not in at] + ["%s is not on the list; put it under elsewhere" % v for v in at if v not in p["places"]] + ["%s is answered twice" % v for v in sorted(set(at)) if at.count(v) > 1]
E += ["%s: turn must be yes, close or no, with a reason of three words or more" % q.get("at") for q in x.get("places") or [] if q.get("turn") not in ("yes", "close", "no") or w(q.get("why")) < 3]
E += ["elsewhere: a verse such as 19:5 and a reason of three words or more" for q in x.get("elsewhere") or [] if not re.fullmatch(r"\d+:\d+", str(q.get("at"))) or w(q.get("why")) < 3]
print("READY: %d places answered. You may open the rows of part %02d now, and may not change this file afterwards." % (len(at), n) if not E else "NOT READY: " + "; ".join(E[:10])); sys.exit(2 if E else 0)
