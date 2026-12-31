"""Test of assemble_ruling.py with a made-up judge: two good answers must pass (no cut, and a cut), ten broken ones must be refused. usage: fake_judge.py TODO.json SCRATCH_DIR"""
import copy, json, os, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = Path(sys.argv[2]); P = "One. Two. Three. Four."
EV = [{"claim": "x", "ref": "21:39", "words": "ἐπίτρεψόν μοι λαλῆσαι πρὸς τὸν λαόν"}, {"claim": "x", "ref": "21:40", "words": "ἐπιτρέψαντος δὲ αὐτοῦ"}, {"claim": "x", "ref": "21:40", "words": "When he had given him permission"}]
def rl(c): return {"seam": "21:39/21:40", "cut": c, "confidence": "medium_low", "ruling_in_plain_words": P, "decided_by": "x", "best_case_against": "x", "why_it_did_not_win": "x", "what_would_change_it": "x", "still_open": "nothing", "wrong_in_the_arguments": [], "evidence": copy.deepcopy(EV)}
FIRST = {"seams": ["21:26/21:27", "21:36/21:37", "22:5/22:6"], "unsure": ["21:39/21:40"], "why": {"21:26/21:27": "x", "21:36/21:37": "x", "22:5/22:6": "x"}}
GOOD = {"ANSWERS.json": {"rulings": [rl(False)], "rule_followed": "x", "other_cuts_seen": []}, "AFTER_ROWS.json": {"ruling_changes": False, "why": "x", "wrong_in_the_rows": []}}
def run(step):
    r = subprocess.run([sys.executable, "-X", "utf8", "-B", str(H / "assemble_ruling.py"), "--todo", sys.argv[1], "--out-dir", str(D), "--model", "test", "--step", step], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ)); return r.returncode, (r.stdout + r.stderr).strip()
def go(first, rest, freeze=True, change_after=None):
    shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True); (D / "FIRST.json").write_text(json.dumps(first, ensure_ascii=False), encoding="utf-8")
    if freeze:
        c, t = run("first")
        if c: return c, t
    if change_after: (D / "FIRST.json").write_text(json.dumps(change_after, ensure_ascii=False), encoding="utf-8")
    for n, x in rest.items():
        if x is not None: (D / n).write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
    return run("final")
bad, out = [], []
c, t = go(FIRST, GOOD); out.append(("good, no cut", c, t[:160]))
if c or '"Acts.21.37-Acts.22.5"' not in t: bad.append("good, no cut")
g2 = copy.deepcopy(GOOD); g2["ANSWERS.json"]["rulings"] = [rl(True)]; c, t = go(FIRST, g2); out.append(("good, a cut", c, t[:160]))
if c or '"Acts.21.37-Acts.21.39", "Acts.21.40-Acts.22.5"' not in t: bad.append("good, a cut")
def broken(name, first=FIRST, rest=GOOD, **k):
    c, t = go(first, rest, **k); out.append((name, c, t[:160]))
    if c == 0: bad.append(name)
broken("final without a frozen first", freeze=False)
broken("first changed after freezing", change_after={**FIRST, "seams": FIRST["seams"][:2], "why": {s: "x" for s in FIRST["seams"][:2]}})
broken("seam outside the stretch", first={"seams": ["21:5/21:6"], "unsure": [], "why": {"21:5/21:6": "x"}})
broken("seam of verses that do not follow each other", first={"seams": ["21:30/21:32"], "unsure": [], "why": {"21:30/21:32": "x"}})
broken("a why missing", first={"seams": ["21:26/21:27"], "unsure": [], "why": {}})
for name, f in (("words not in the verse", lambda x: x["rulings"][0]["evidence"][0].update(words="ὁ λόγος τοῦ θεοῦ ηὔξανεν")), ("two pieces of evidence", lambda x: x["rulings"][0].update(evidence=EV[:2])),
                ("two sentences in plain words", lambda x: x["rulings"][0].update(ruling_in_plain_words="One. Two.")), ("another seam ruled", lambda x: x["rulings"][0].update(seam="22:1/22:2")), ("confidence not on the scale", lambda x: x["rulings"][0].update(confidence="very")) ):
    r = copy.deepcopy(GOOD); f(r["ANSWERS.json"]); broken(name, rest=r)
r = copy.deepcopy(GOOD); r["AFTER_ROWS.json"] = {"ruling_changes": False, "wrong_in_the_rows": []}; broken("after the rows without why", rest=r)
for x in out: print(x)
print("selftest", "FAIL" if bad else "PASS", len(out), bad); sys.exit(1 if bad else 0)
