"""Do the answer files of the one reader after the second fix round answer every row and every verse once? Writes confirm.json when --out is given and all parts are there.
It says whether answers are missing or badly formed, and never whether they are right. usage: check_sign_answers.py --todo T --dir OUT [--part N | --out confirm.json]   |   --todo T --dir OUT --compare REPORT.json (orchestrator only)"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(); [ap.add_argument("--" + k) for k in ("todo", "dir", "out", "compare")]; ap.add_argument("--part", type=int); a = ap.parse_args()
T = json.loads(Path(a.todo).read_text(encoding="utf-8")); E, rows = [], []
def one(p):
    f = Path(a.dir) / ("A%02d.json" % p["part"])
    try: d = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError) as x: E.append("%s: cannot be read: %s" % (f.name, x)); return
    if d.get("reviewer_model") != "claude-sonnet-5-5": E.append("%s: reviewer_model" % f.name)
    got = [r.get("decision_id") for r in d.get("rows", [])]
    if sorted(got) != sorted(p["rows"]): E.append("%s: rows missing %s, not asked or twice %s" % (f.name, sorted(set(p["rows"]) - set(got)), sorted({g for g in got if g not in p["rows"] or got.count(g) > 1})))
    for r in d.get("rows", []):
        k = r.get("decision_id"); v = r.get("verdict")
        if v not in ("pass", "fail"): E.append("%s: verdict %r" % (k, v))
        if v == "fail" and (r.get("kind") not in ("boundary", "fact") or len(str(r.get("note") or "").split()) < 6): E.append("%s: a fail needs kind boundary or fact, and a note" % k)
        want = T["verses"].get(k, []); at = [x.get("at") for x in r.get("signs", [])]
        if sorted(at) != sorted(want): E.append("%s: signs answers %s, wanted %s" % (k, at, want))
        for x in r.get("signs", []):
            if not isinstance(x.get("signed"), list) or x.get("new_sentence_true") not in (True, False): E.append("%s %s: signed must be a list, new_sentence_true true or false" % (k, x.get("at")))
            if x.get("new_sentence_true") is False and v == "pass" and not str(r.get("note") or "").strip(): E.append("%s %s: not true, but the row passes without a note" % (k, x.get("at")))
        rows.append(r | {"part": p["part"]})
[one(p) for p in T["parts"] if a.part in (None, p["part"])]
if E: print("NOT READY"); [print("-", e) for e in E[:40]]; sys.exit(2)
if a.compare:
    n = lambda s: re.sub(r"[^\w ]", "", "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))).lower().strip()  # noqa: E731
    import importlib.util; sp = importlib.util.spec_from_file_location("sc", HERE / "sign_check.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); D, c = [], 0
    for r in rows:
        for x in r.get("signs", []):
            c += 1; mine = [n(s) for s in m.SG[tuple(map(int, x["at"].split(":")))]]; his = [n(s) for s in x["signed"]]
            if len(mine) != len(his) or any(not any(h in s or s in h for s in mine) for h in his): D.append({"row": r["decision_id"], "at": x["at"], "script": mine, "reader": x["signed"]})
    Path(a.compare).write_text(json.dumps({"schema": "m8_luke_sign_compare.v1", "verses": c, "differ": D}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(c, "verses compared;", len(D), "differ")
fails = [r for r in rows if r["verdict"] == "fail"]
if a.out:
    b = (json.dumps({"schema": "m8_luke_sign_confirm.v1", "book": "Luke", "reviewer_model": "claude-sonnet-5-5", "writer_model": "claude-opus-5-5", "rows_sha256": T["rows_sha256"], "checked_decision_ids": [r["decision_id"] for r in rows], "verdict": "fail" if fails else "pass", "rows": rows, "text_read": "SBLGNT of each row's verses"}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b); print("confirm.json sha256", hashlib.sha256(b).hexdigest())
print("READY", len(rows), "rows,", len(fails), "fail")
