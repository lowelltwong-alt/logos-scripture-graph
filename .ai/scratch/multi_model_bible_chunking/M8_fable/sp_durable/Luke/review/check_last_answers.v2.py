"""Version 2: the edges and the neighbours come from the todo file. Does the last reader's A01.json answer every statement and every verse once? It says what is missing or badly formed, and never whether an answer is right.
usage: check_last_answers.py --todo T --dir OUT [--out confirm.json]   |   --todo T --dir OUT --compare REPORT.json (orchestrator only)"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); ap = argparse.ArgumentParser(); [ap.add_argument("--" + k) for k in ("todo", "dir", "out", "compare")]; a = ap.parse_args()
T = json.loads(Path(a.todo).read_text(encoding="utf-8")); E = []; f = Path(a.dir) / "A01.json"
try: d = json.loads(f.read_text(encoding="utf-8"))
except (OSError, ValueError) as x: print("NOT READY"); print("- A01.json cannot be read:", x); sys.exit(2)
if d.get("reviewer_model") != "claude-sonnet-5-5": E.append("reviewer_model")
if d.get("decision_id") != T["decision_id"]: E.append("decision_id")
def once(name, got, want):
    if sorted(got) != sorted(want): E.append("%s: missing %s, not asked or twice %s" % (name, [w for w in want if w not in got], sorted({g for g in got if g not in want or got.count(g) > 1}, key=str)))
st, sg, ed = d.get("statements", []), d.get("signs", []), d.get("edges", {}); once("statements", [x.get("n") for x in st], T["statements"]); once("signs", [x.get("at") for x in sg], T["verses_of_the_row"])
for x in st:
    if x.get("answer") not in ("true", "false", "cannot_tell"): E.append("%s: answer must be true, false or cannot_tell" % x.get("n"))
    if len(str(x.get("why") or "").split()) < 3: E.append("%s: why is missing" % x.get("n"))
for x in sg:
    if not isinstance(x.get("signed"), list): E.append("%s: signed must be a list" % x.get("at"))
for k in T["edges"]:
    if (ed.get(k) or {}).get("holds") not in (True, False) or len(str((ed.get(k) or {}).get("why") or "").split()) < 4: E.append("edges, %s: holds true or false, and why" % k)
nb = d.get("neighbours", []); once("neighbours", [x.get("decision_id") for x in nb], T["neighbours"])
for x in nb:
    if x.get("agrees") not in (True, False) or len(str(x.get("why") or "").split()) < 4: E.append("neighbours, %s: agrees true or false, and why" % x.get("decision_id"))
v = d.get("verdict"); F = [x["n"] for x in st if x.get("answer") == "false"]; B = [k for k in ed if (ed[k] or {}).get("holds") is False]
if v not in ("pass", "fail"): E.append("verdict")
if v == "pass" and (F or B): E.append("the row passes although these are answered false: %s" % (F + B))
if v == "fail" and (d.get("kind") not in ("fact", "boundary") or len(str(d.get("note") or "").split()) < 6): E.append("a fail needs kind fact or boundary, and a note")
if E: print("NOT READY"); [print("-", e) for e in E]; sys.exit(2)
if a.compare:
    n = lambda s: re.sub(r"[^\w ]", "", "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))).lower().strip()  # noqa: E731
    import importlib.util; sp = importlib.util.spec_from_file_location("sc", Path(__file__).resolve().parent / "sign_check.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    D = [{"at": x["at"], "script": y, "reader": x["signed"]} for x in sg for y in [[n(s) for s in m.SG[tuple(map(int, x["at"].split(":")))]]] if sorted(y) != sorted(n(s) for s in x["signed"])]
    Path(a.compare).open("x", encoding="utf-8", newline="\n").write(json.dumps({"schema": "m8_luke_sign_compare.v1", "verses": len(sg), "differ": D}, ensure_ascii=False, indent=1) + "\n"); print(len(sg), "verses compared;", len(D), "differ")
if a.out:
    b = (json.dumps({"schema": "m8_luke_last_confirm.v1", "book": "Luke", "reviewer_model": d["reviewer_model"], "writer_model": "claude-opus-5-5", "rows_sha256": T["rows_sha256"], "checked_decision_ids": [T["decision_id"]], "verdict": v, "rows": [d], "left_behind": [{"decision_id": T["decision_id"], "what": "%s: %s" % (x["n"], x["why"])} for x in st if x["answer"] == "false"] + [{"decision_id": T["decision_id"], "what": "%s: %s" % (k, ed[k]["why"])} for k in B], "text_read": "RP, SBLGNT and WEB, " + T["text"], "neighbours_that_disagree": [x["decision_id"] for x in nb if x["agrees"] is False]}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b); print("confirm.json sha256", hashlib.sha256(b).hexdigest())
print("READY", len(st), "statements,", len(F), "false;", len(sg), "verses; verdict", v)
