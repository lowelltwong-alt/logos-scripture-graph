"""Tests of check_sign_answers.py and measure_signs.py on answers and records made here. usage, from SP: test_sign_tools.py PACKET_DIR"""
import copy, importlib.util, json, subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).resolve().parent; PK = Path(sys.argv[1]).resolve(); sp = importlib.util.spec_from_file_location("sc", H / "sign_check.py"); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); T = json.loads((PK / "todo_S1.json").read_text(encoding="utf-8")); ok = n = 0
good = {p["part"]: {"part": p["part"], "reviewer_model": "claude-sonnet-5-5", "rows": [{"decision_id": k, "verdict": "pass", "note": "", "signs": [{"at": q, "signed": m.SG[tuple(map(int, q.split(":")))], "new_sentence_true": True} for q in T["verses"].get(k, [])]} for k in p["rows"]]} for p in T["parts"]}
def run(A, *x):
    with tempfile.TemporaryDirectory() as q:
        for i, d in A.items(): (Path(q) / ("A%02d.json" % i)).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", "-B", str(H / "check_sign_answers.py"), "--todo", str(PK / "todo_S1.json"), "--dir", q] + [v.replace("@", q) for v in x], capture_output=True, text=True, encoding="utf-8"); c = Path(q) / "c.json"; return r.returncode, r.stdout + r.stderr, json.loads(c.read_text(encoding="utf-8")) if c.exists() else None
def t(name, cond):
    global ok, n
    n += 1; ok += bool(cond); print("PASS" if cond else "FAIL", name)
def bad(f): A = copy.deepcopy(good); f(A); return run(A)
r = run(good, "--out", "@/c.json"); t("full answers are taken", r[0] == 0 and r[2]["verdict"] == "pass" and len(r[2]["rows"]) == 43 and r[2]["rows_sha256"] == T["rows_sha256"]); r = run(good, "--compare", "@/c.json"); t("the copied words match the script's", r[0] == 0 and r[2]["verses"] and not r[2]["differ"])
t("a row left out", bad(lambda A: A[1]["rows"].pop())[0] == 2); t("a row twice", bad(lambda A: A[1]["rows"].append(A[1]["rows"][0]))[0] == 2); t("a verse left out", bad(lambda A: A[1]["rows"][0]["signs"].pop())[0] == 2); t("a fail with no note", bad(lambda A: A[1]["rows"][0].update(verdict="fail"))[0] == 2); t("not true, passed in silence", bad(lambda A: A[1]["rows"][0]["signs"][0].update(new_sentence_true=False))[0] == 2); t("another model's name", bad(lambda A: A[1].update(reviewer_model="x"))[0] == 2); t("a part not there", bad(lambda A: A.pop(3))[0] == 2)
A = copy.deepcopy(good); A[1]["rows"][0].update(verdict="fail", kind="fact", note="At this verse the sign stands on another word."); r = run(A, "--out", "@/c.json"); t("one fail makes the whole fail", r[0] == 0 and r[2]["verdict"] == "fail")
A = copy.deepcopy(good); A[1]["rows"][0]["signs"][0]["signed"] = ["Ἰησοῦς"]; r = run(A, "--compare", "@/c.json"); t("a wrong copied word is reported", len(r[2]["differ"]) == 1)
with tempfile.TemporaryDirectory() as q:
    q = Path(q); D = [(PK / p["file"]).read_text(encoding="utf-8") for p in T["parts"]]
    for name, texts, want in (("a whole read is taken", D, 0), ("a cut read is refused", D[:-1] + [D[-1][:-3000]], 1)):
        f = q / (name[:7] + ".jsonl"); f.write_text("\n".join(json.dumps({"timestamp": "2026-12-21T00:00:00Z", "message": {"content": [{"type": "tool_result", "tool_use_id": "x%d" % i, "content": x}]}}) for i, x in enumerate(texts)), encoding="utf-8"); r = subprocess.run([sys.executable, "-X", "utf8", "-B", str(H / "measure_signs.py"), str(f), str(PK), str(PK / "todo_S1.json"), str(q / (name[:7] + ".json"))], capture_output=True, text=True, encoding="utf-8"); t(name, r.returncode == want and "least share" in r.stdout)
print(ok, "of", n); sys.exit(ok != n)
