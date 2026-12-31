"""Planted cases for --owner-exception in Matthew's part validator. usage: test_exc.py VALIDATOR OLD_VALIDATOR SP_MATT ROWS EXC.json RULED_V2.json NEW_WORK_DIR"""
import copy, json, os, subprocess, sys
from pathlib import Path
V, OV, BK, RW, EX, RU, W = (Path(x).resolve() for x in sys.argv[1:8]); W.mkdir(parents=True); R = [json.loads(l) for l in RW.read_text(encoding="utf-8").splitlines() if l.strip()]; X = json.loads(EX.read_text(encoding="utf-8")); fails = n = 0
def run(name, edit=None, exc=X, part="W05", v=V, extra=None, ruled=True):
    out = []
    for r in copy.deepcopy([r for r in R if r["writer_part"] == part]):
        k = r["decision_id"][-3:]; r = {a: b for a, b in r.items() if a not in ("continuation", "writer_model")}; r["review_status"] = "pending"
        out += [r if q is None else {**r, **q} for q in ((edit or {}).get(k) or [None])]
    for i, q in enumerate(out, 1): q.update(decision_id="%s-%03d" % (part, i), chunk_index_in_book=i)
    f = W / (name + ".jsonl"); f.write_bytes("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in out).encode("utf-8")); c = [sys.executable, "-B", str(v), str(f), "--part", part, "--book-dir", str(BK)] + (["--ruled", str(RU)] if ruled else [])
    if exc is not None: e = W / (name + "_exc.json"); e.write_text(json.dumps(exc, ensure_ascii=False), encoding="utf-8"); c += ["--owner-exception", str(e)]
    g = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"), stdin=subprocess.DEVNULL); return g.stdout.replace(str(f), "F").replace(name, "N") + g.stderr[-300:]
def P(o): return json.loads(o[o.index("{"):])["problems"] if "{" in o else ["STOP " + o.strip()[-200:]]
def case(name, want, o):
    global fails, n; n += 1; p = P(o); ok = not p if want is None else all(any(w in str(x) for x in p) for w in ([want] if isinstance(want, str) else want)); fails += not ok; print("ok  " if ok else "FAIL", name, "|", "" if ok else str(p)[:500])
def ch(**kw):  # a changed exception file
    e = copy.deepcopy(X)
    for k, v in kw.items(): a, b = k.split("__"); e[a][b] = v
    return e
case("1 the right row passes", None, run("t1")); case("2 the right row without the option is refused", ["(C1)", "(C7)", "straddles"], run("t2", exc=None))
case("3 13:53-13:57 is refused", ["(C1)", "straddles"], run("t3", {"089": [{"span": "Matt.13.53-Matt.13.57"}, {"span": "Matt.13.58-Matt.13.58"}]}))
case("4 13:53 alone is refused", "(C1)", run("t4", {"089": [{"span": "Matt.13.53-Matt.13.53"}, {"span": "Matt.13.54-Matt.13.58"}]})); case("5 another type is refused", ["(C1)", "straddles"], run("t5", {"089": [{"unit_type": "discourse_unit"}]}))
case("6 another writer row id is refused", "(C1)", run("t6", {"089": [{"writer_decision_id": "W05-18"}]})); case("7 no owner words", "lacks the owner", run("t7", exc=ch(owner__words=""))); case("8 no owner time", "lacks the owner", run("t8", exc=ch(owner__at="yesterday evening")))
case("9 a changed judge sentence", "does not quote the judge", run("t9", exc=ch(judge__words=X["judge"]["words"].replace("one place", "first place")))); case("10 another ruling digest", "does not quote the judge", run("t10", exc=ch(judge__sha256="0" * 64)))
case("11 a file that names 19:1-19:3", "names something other", run("t11", exc=ch(row__to="19:3"))); e = copy.deepcopy(X); e["rules_not_applied_to_this_row"].append("C2"); case("12 a file that asks for one more rule", "names something other", run("t12", exc=e))
s2 = [r for r in R if r["writer_part"] == "W07"]; ks = {r["span"]: r["decision_id"][-3:] for r in s2}; case("13 19:1-19:2 passes under the ruling", None, run("t13", part="W07")); case("14 19:1-19:2 without the ruling is refused", "(C1)", run("t14", part="W07", ruled=False))
k3 = next(r["decision_id"][-3:] for r in s2 if r["span"].startswith("Matt.19.1-")); case("15 19:1-19:3 as one row is refused", "(C1)", run("t15", {k3: [{"span": "Matt.19.1-Matt.19.3"}]}, part="W07"))
o1 = [r for r in R if r["writer_part"] == "W05"]; case("16 another row across a section start is refused", "straddles", run("t16", {"089": [{}], "088": [{"span": "Matt.13.47-Matt.13.52"}], "090": [{"span": "Matt.13.36-Matt.13.43"}]}) if False else run("t16", {o1[0]["decision_id"][-3:]: [{"span": "%s-%s" % (o1[0]["span"].split("-")[0], "Matt.13.35")}]}))
B4 = [json.loads(l) for l in Path(sys.argv[8]).read_text(encoding="utf-8").splitlines() if l.strip()]; same = 0
R = B4
for p in sorted({r["writer_part"] for r in B4}): a, b = (run("s%s_%d" % (p, i), exc=None, part=p, v=v, ruled=False) for i, v in enumerate((OV, V))); same += a.replace("_0", "_1") == b
n += 1; ok = same == 10 or same == len({r["writer_part"] for r in B4}); fails += not ok; print("ok  " if ok else "FAIL", "17 without the option old and new validator say the same on the rows of batch 4,", same, "parts"); print(n, "cases,", fails, "failed")
