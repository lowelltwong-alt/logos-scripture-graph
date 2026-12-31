"""damage tests for assemble_prose_check_acts.py. usage: adv_asm.py ASM PACKET TESTDIR"""
import copy, json, re, subprocess, sys
from pathlib import Path
asm, pk, td = sys.argv[1:4]; T = json.loads(Path(pk, "todo_V1.json").read_text(encoding="utf-8")); td = Path(td); M = "claude-sonnet-5-6"
def text(k, lab):
    for p in T["parts"]:
        if k in p["ids"]: t = Path(pk, p["file"]).read_text(encoding="utf-8"); b = re.search(r"(?ms)^## %s, .*?(?=^What changed here )" % k, t).group(0); return p, [l for l in b.splitlines() if l.startswith(lab)][0]
base = {p["answer"]: {"reviewer_model": M, "read": [{"decision_id": k, "changed_texts_read": p["changed"][k], "findings": [], "note": "compared the text with its sources"} for k in p["ids"]], "findings": []} for p in T["parts"]}
k = T["parts"][1]["ids"][2]; p, s = text(k, "**The story.**"); w = s.replace("<<", "").replace(">>", "").split(); old = " ".join(w[8:16]); A = p["answer"]
good = copy.deepcopy(base); good[A]["findings"] = [{"id": "V1-01", "decision_id": k, "where": "story", "kind": "repeat", "text": old, "record": "the sentence before it", "why": "it says the same thing twice over", "fixes": [{"old": old, "new": "x y z"}]}]; [x["findings"].append("V1-01") for x in good[A]["read"] if x["decision_id"] == k]
def run(name, files, want, so=False, drop=()):
    d = td / name; d.mkdir(parents=True, exist_ok=True); [f.unlink() for f in d.glob("*.json")]
    for f, v in files.items():
        if f not in drop: (d / f).write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-B", asm, "--todo", pk + "/todo_V1.json", "--packet", pk, "--dir", str(d), "--attempt", "t", "--out", str(d / "out.json")] + (["--so-far"] if so else []), capture_output=True, text=True, encoding="utf-8")
    ok = (r.returncode == 0) == (want is None) and (want is None or want in r.stdout) and (want is None and not so) == (d / "out.json").is_file(); print("HOLDS" if ok else "FAILS", name, "" if ok else (r.stdout + r.stderr)[:500]); return ok
def dam(f): v = copy.deepcopy(good); f(v[A]); return v
fi = lambda v: v["findings"][0]; R = [run("clean", base, None), run("good", good, None), run("sofar", good, None, True, ("A4.json",)), run("missing_file", good, "A4.json is missing", False, ("A4.json",)),
 run("wrong_model", dam(lambda v: v.update(reviewer_model="x")), "reviewer_model"), run("dropped_passage", dam(lambda v: v["read"].pop()), "one line for each passage"), run("count", dam(lambda v: v["read"][0].update(changed_texts_read=99)), "changed_texts_read must be"),
 run("not_verbatim", dam(lambda v: fi(v).update(text="words that are not there at all")), "word for word"), run("old_absent", dam(lambda v: fi(v)["fixes"][0].update(old="words that are not there")), "stands 0 times"), run("old_twice", dam(lambda v: fi(v)["fixes"][0].update(old="the")), "must stand once"),
 run("marks_in_new", dam(lambda v: fi(v)["fixes"][0].update(new="<<x>>")), "leave the marks"), run("other_field", dam(lambda v: fi(v).update(where="outcome")), "word for word"), run("other_passage", dam(lambda v: fi(v).update(decision_id="M8-Acts-154")), "not a passage of this file"), run("bad_id", dam(lambda v: fi(v).update(id="K1-01")), "the id must be"),
 run("unlinked", dam(lambda v: [x.update(findings=[]) for x in v["read"]]), "its findings are"), run("no_fix", dam(lambda v: fi(v).update(fixes=[])), "no fixes")]
print("ALL HOLD" if all(R) else "SOME FAIL"); sys.exit(0 if all(R) else 1)
