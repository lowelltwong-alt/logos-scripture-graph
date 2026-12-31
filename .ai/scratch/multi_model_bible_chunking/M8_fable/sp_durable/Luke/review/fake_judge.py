"""Test of assemble_ruling.py with a made-up judge: one good answer must pass, nine broken ones must be refused. usage: fake_judge.py TODO.json SCRATCH_DIR"""
import copy, json, shutil, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent; D = Path(sys.argv[2]); P = "One. Two. Three. Four."
def rl(s, c): return {"seam": s, "cut": c, "confidence": "low", "ruling_in_plain_words": P, "decided_by": "x", "best_case_against": "x", "why_it_did_not_win": "x", "what_would_change_it": "x", "still_open": "nothing", "wrong_in_the_arguments": [],
                      "evidence": [{"claim": "x", "ref": "21:34", "words": "Προσέχετε δὲ ἑαυτοῖς"}, {"claim": "x", "ref": "21:20", "words": "Ὅταν δὲ ἴδητε"}, {"claim": "x", "ref": "21:33", "words": "my words will by no means pass away"}]}
G = {"FIRST.json": {"seams": ["21:9/21:10"], "why": {"21:9/21:10": "x"}}, "ANSWERS.json": {"rulings": [rl("21:19/21:20", False), rl("21:33/21:34", True)], "rule_followed": "x", "are_the_two_places_alike": "x", "other_cuts_seen": []}, "AFTER_ROWS.json": {"ruling_changes": False, "why": "x", "wrong_in_the_rows": []}}
def go(o):
    shutil.rmtree(D, ignore_errors=True); D.mkdir(parents=True)
    for n, x in o.items():
        if x is not None: (D / n).write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
    r = subprocess.run([sys.executable, "-X", "utf8", "-B", str(H / "assemble_ruling.py"), "--todo", sys.argv[1], "--out-dir", str(D), "--model", "test"], capture_output=True, text=True, encoding="utf-8"); return r.returncode, (r.stdout + r.stderr).strip()
def br(f):
    o = copy.deepcopy(G); f(o); return o
A = "ANSWERS.json"; ok, msg = go(G); print("good:", ok, msg[-230:])
B = {"no after-rows file": lambda o: o.update({"AFTER_ROWS.json": None}), "word not in verse": lambda o: o[A]["rulings"][0]["evidence"][0].update(words="Ἐγένετο"), "seams swapped": lambda o: o[A]["rulings"].reverse(), "two pieces of evidence": lambda o: o[A]["rulings"][1]["evidence"].pop(),
     "cut not a boolean": lambda o: o[A]["rulings"][0].update(cut="yes"), "first seam outside": lambda o: o["FIRST.json"].update(seams=["22:1/22:2"], why={"22:1/22:2": "x"}), "first seam not adjacent": lambda o: o["FIRST.json"].update(seams=["21:9/21:11"], why={"21:9/21:11": "x"}), "no rule named": lambda o: o[A].update(rule_followed=""), "changed without new rulings": lambda o: o["AFTER_ROWS.json"].update(ruling_changes=True)}
bad = [k for k, f in B.items() if go(br(f))[0] == 0]; print("refused %d of %d" % (len(B) - len(bad), len(B)), bad); shutil.rmtree(D, ignore_errors=True); sys.exit(1 if ok or bad else 0)
