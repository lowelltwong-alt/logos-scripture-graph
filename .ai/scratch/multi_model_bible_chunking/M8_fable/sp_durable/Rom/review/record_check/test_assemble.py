"""usage: test_assemble.py M8 PACKET WORK  - good and bad samples for assemble_record_check_rom.py, and the good report read by the trail check's own Report class."""
import copy, hashlib, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; M, P, W = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), Path(sys.argv[3]); H = Path(__file__).resolve().parent; W.mkdir(parents=True, exist_ok=False)
sys.path.insert(0, str(M / "sp_durable/campaign/decision_index")); import check_minimum_trail as C
def sample(K):
    T = json.loads((P / ("todo_%s.json" % K)).read_text(encoding="utf-8")); R = (P / ("%s_reasons.md" % K)).read_text(encoding="utf-8"); w = "It rests on words that I looked up in the text, and they stand there."
    seam = {m[1]: m[2].split("\n")[2][:40] for m in re.finditer(r"(?ms)^## (W\d-\d{3}), (.*?)(?=^## W\d-\d{3}, |\Z)", R)}
    return T, {"reviewer_model": "claude-sonnet-5-6", "grades": [dict(decision_id=k, seam_words=[seam[k].strip() or "a"], grade="real", why=w) for k in T["ids"]]}, {"reviewer_model": "claude-sonnet-5-6", "records": [dict(record_no=r["record_no"], entry="true", story="true", statements_checked=4, note="looked up every verse named") for r in T["records"]], "findings": [], "row_statements_false": [], "boundary_wrong": [], "new_sentences": [dict(n=i + 1, verdict="true", why="the text shows it in 9:24") for i in range(T["new_sentences"])], "choices": [dict(choice=c, verdict="right", why=w) for c in (["confidence", "type"] if "W5-009" in T["joined"] else [])]}
n = 0
def run(K, g, e, tag):
    global n; n += 1; d = W / ("%02d_%s" % (n, tag)); d.mkdir(); (d / "G.json").write_text(json.dumps(g, ensure_ascii=False), encoding="utf-8"); (d / "E.json").write_text(json.dumps(e, ensure_ascii=False), encoding="utf-8")
    q = subprocess.run([sys.executable, "-B", str(H / "assemble_record_check_rom.py"), "--todo", str(P / ("todo_%s.json" % K)), "--packet", str(P), "--dir", str(d), "--attempt", "rom_record_%s_a1" % K.lower(), "--out", str(d / "r.json")], capture_output=True, text=True, encoding="utf-8"); return q.returncode, (q.stdout + q.stderr).strip(), d / "r.json"
bad = []; ok = lambda name, v, more="": (bad.append(name) if not v else None, print("%s %s %s" % ("ok " if v else "BAD", name, "" if v else more[:500])))  # noqa: E731
for K in ["KR%d" % i for i in range(1, 9)]:
    T, g, e = sample(K); r, o, f = run(K, g, e, K + "_all_true"); ok("%s all true is written as a pass" % K, r == 0 and '"verdict": "pass"' in o, o)
T, g, e = sample("KR5"); PR = json.loads((P / "program_KR5.json").read_text(encoding="utf-8")); r0 = T["records"][0]; no, k0 = r0["record_no"], r0["shown_in"][0]; story = PR["entries"][str(no)]["story"][0]; ks = T["ids"][0]
fi = dict(id="KR5-01", decision_id=k0, record_no=no, where="story", kind="false", text=story[:60], record="8:17", why="the verse says something else there", fixes=[dict(old=story[:60], new="Something true stands here now")])
fr = dict(id="KR5-02", decision_id=ks, record_no=None if ks in T["step_1_only"] else T["records"][0]["record_no"], where="reasons", kind="thin", text=g["grades"][0]["seam_words"][0], record="the reasons", why="only a rule of the book is given", fixes=[dict(old="", new="A better reason stands here")])
def ch(f):
    a, b = copy.deepcopy(g), copy.deepcopy(e); f(a, b); return a, b
def good(a, b):
    rec = next(x for x in T["records"] if ks in x["shown_in"]); b["findings"] += [fi, dict(fr, record_no=rec["record_no"])]; b["records"][0]["story"] = "false"; a["grades"][0].update(grade="thin", finding="KR5-02")
a, b = ch(good); r, o, f = run("KR5", a, b, "faults"); ok("found faults are written as a fail", r == 0 and '"verdict": "fail"' in o, o)
if r == 0:
    rel = f.resolve(); q = C.Report(Path("/"), "Rom", {"record": str(rel), "record_sha256": hashlib.sha256(f.read_bytes()).hexdigest(), "run": "rom_record_kr5_a1#e1"}); ok("Report reads it", q.why is None and q.unread == 0, str((q.why, q.unread)))
    rows = {}; [rows.setdefault((j := json.loads(x))["decision_id"], j["span"]) for x in (M / "sp_durable/Rom/rows_v1_final.jsonl").read_text(encoding="utf-8").splitlines()]
    ok("Report has every grade", [q.grade(k, rows[k]) for k in T["ids"]] == ["thin"] + ["real"] * (len(T["ids"]) - 1), str([q.grade(k, rows[k]) for k in T["ids"]])); hard = [k for k in T["ids"] if k not in T["step_1_only"]]
    ok("Report has every entry mark", all(q.mark("entry", k, rows[k]) == "true" for k in hard)); ok("Report has the false story under each passage", all(q.mark("story", k, rows[k]) == ("false" if k in r0["shown_in"] else q.mark("story", k, rows[k])) for k in hard)); ok("Report ties the fault to the story", any(m == "story" and x for (at, m), x in q.faults.items()), str(q.faults)[:300])
esc = next((v for v in PR["entries"].values() for s in v["story"] if '"' in s), None)
if esc:
    s = next(s for s in esc["story"] if '"' in s); i = s.index('"'); q1 = s[max(0, i - 20):i + 30]; num = next(int(k) for k, v in PR["entries"].items() if v is esc); sh = next(x for x in T["records"] if x["record_no"] == num)
    def esq(a, b): b["findings"].append(dict(fi, record_no=num, decision_id=sh["shown_in"][0], text=q1.replace('"', '\\"'), fixes=[dict(old=q1.replace('"', '\\"'), new="x is here")])); next(x for x in b["records"] if x["record_no"] == num)["story"] = "false"
    r, o, f = run("KR5", *ch(esq), "escaped"); ok("quotation marks copied as the view prints them pass", r == 0, o)
def E(name, want, f):
    r, o, _ = run("KR5", *ch(f), "bad"); ok("refused: " + name, r == 1 and want in o, o)
E("a passage without a grade", "one grade for each", lambda a, b: a["grades"].pop()); E("wrong order", "in this order", lambda a, b: a["grades"].reverse()); E("wrong model", "reviewer_model", lambda a, b: a.update(reviewer_model="x")); E("an unknown grade", "real, thin or false", lambda a, b: a["grades"][1].update(grade="ok")); E("a thin grade without its finding", "needs its finding", lambda a, b: a["grades"][1].update(grade="thin"))
E("seam words that stand nowhere", "stand neither", lambda a, b: a["grades"][2].update(seam_words=["zzz not there"])); E("a record left out", "one verdict for each record", lambda a, b: b["records"].pop()); E("a false story without a finding", "0 findings", lambda a, b: b["records"][1].update(story="false")); E("a finding while the mark says true", "has 1 findings", lambda a, b: b["findings"].append(fi)); E("an old text that isn't there", "old does not stand", lambda a, b: (b["findings"].append(dict(fi, fixes=[dict(old="never written", new="new words")])), b["records"][0].update(story="false")))
E("quoted text that isn't there", "text does not stand", lambda a, b: (b["findings"].append(dict(fi, text="never written")), b["records"][0].update(story="false"))); E("a finding with no fix", "no fixes", lambda a, b: (b["findings"].append(dict(fi, fixes=[])), b["records"][0].update(story="false"))); E("an unknown part", "where must be", lambda a, b: b["findings"].append(dict(fi, where="entry"))); E("a record of another passage", "not a record shown under", lambda a, b: b["findings"].append(dict(fi, record_no=0)))
E("an unanswered new sentence", "new_sentences must answer", lambda a, b: b["new_sentences"].pop()); E("a false new sentence without words", "should_say", lambda a, b: b["new_sentences"][0].update(verdict="false")); E("the two choices left out", "choices must hold", lambda a, b: b.update(choices=[])); E("a row statement that isn't there", "row statement", lambda a, b: b["row_statements_false"].append(dict(decision_id=ks, text="never written", why="it is not true at all in this verse")))
E("true written without quotation marks", "as a word in quotation marks", lambda a, b: b["records"][0].update(entry=True)); r, o, f = run("KR5", g, e, "ok"); (f.parent / "E.json").unlink(); q = subprocess.run([sys.executable, "-B", str(H / "assemble_record_check_rom.py"), "--todo", str(P / "todo_KR5.json"), "--packet", str(P), "--dir", str(f.parent), "--attempt", "x", "--out", str(f)], capture_output=True, text=True, encoding="utf-8"); ok("refused: E.json missing", q.returncode == 1 and "E.json is missing" in q.stdout, q.stdout + q.stderr)
print("TESTS", n, "BAD", len(bad), bad); sys.exit(bool(bad))
