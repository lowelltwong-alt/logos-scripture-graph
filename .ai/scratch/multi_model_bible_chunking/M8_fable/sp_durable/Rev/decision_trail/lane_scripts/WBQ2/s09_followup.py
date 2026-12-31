"""Follow-up: build ruling_WBQ2_followup.json, test the standing correction set on private copies, validate part 4."""
import hashlib, json, os, re, subprocess, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2"
WORK = os.path.join(OUT, "work")
SRC = {"W4": "draft_W4_rows.jsonl", "W8": "W8_rows.jsonl", "W9": "W9_rows.jsonl", "W10": "W10_rows.jsonl"}
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("ς", "σ")
def J(p):
    with open(p, "r", encoding="utf-8") as f:
        return json.load(f)
first = J(os.path.join(OUT, "ruling_WBQ2.json"))
with open(os.path.join(OUT, "ruling_WBQ2.json"), "rb") as f:
    first_sha = hashlib.sha256(f.read()).hexdigest()
t = J(os.path.join(WORK, "followup_text.json"))
s1 = J(os.path.join(WORK, "followup_step1.json"))
withdrawn = {x["n"] for x in t["corrections_withdrawn"]}
repl = {c["replaces"]: c for c in t["corrections"] if c["replaces"]}
standing = []
for c in first["corrections_on_draft"]:
    if c["n"] in withdrawn:
        continue
    standing.append(repl.get(c["n"], c))
standing += [c for c in t["corrections"] if not c["replaces"]]
runs, after, log = [], {}, []
for part, fn in SRC.items():
    with open(os.path.join(WORK, fn), "rb") as f:
        raw = f.read()
    rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l]
    for c in [c for c in standing if c["part"] == part]:
        r = [r for r in rows if r["decision_id"] == c["row_id"]][0]
        n = r[c["field"]].count(c["old"])
        log.append(n)
        assert n == 1, (c["row_id"], n)
        r[c["field"]] = r[c["field"]].replace(c["old"], c["new"])
    new = ("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n").encode("utf-8")
    with open(os.path.join(WORK, "fu_%s_rows.jsonl" % part), "wb") as f:
        f.write(new)
    after[part] = hashlib.sha256(new).hexdigest()
runs.append("s09_followup.py, no args, rc 0: %d standing corrections applied to private copies of parts 4, 8, 9 and 10, each old string found exactly once (%s)" % (len(standing), log))
same = {p: after[p] == first["draft_rows_sha256_after"][p] for p in after}
runs.append("s09_followup.py: corrected copies of parts 8, 9 and 10 are byte-identical to those validated in the first ruling: %s; part 4 differs as expected: %s" % (all(same[p] for p in ("W8", "W9", "W10")), not same["W4"]))
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
f4 = os.path.join(WORK, "fu_W4_rows.jsonl")
p1 = subprocess.run([sys.executable, "-B", os.path.join(SP, "Rev", "writer_lanes", "_validate_writer_part_rev.py"), f4, "--part", "W4"], capture_output=True, text=True, encoding="utf-8", cwd=WORK, env=env)
o1 = json.loads(p1.stdout)
runs.append("_validate_writer_part_rev.py fu_W4_rows.jsonl --part W4, rc %d: verdict %s, problems %s, warnings %d" % (p1.returncode, o1.get("verdict"), o1.get("problems"), len(o1.get("warnings", []))))
p2 = subprocess.run([sys.executable, "-B", os.path.join(SP, "Rev", "tools", "run_validator_suite.py"), f4], capture_output=True, text=True, encoding="utf-8", cwd=WORK, env=env)
rep = J(f4 + ".validator_report.json")
base = J(os.path.join(WORK, "base_W4_rows.jsonl.validator_report.json"))
st = sorted(set(v.get("status") for v in rep.values() if isinstance(v, dict) and "status" in v))
def wl(r):
    return ((r.get("refs_mirror") or {}).get("counts") or {}).get("worklist_citations_total")
def nflags(r):
    return {k: len(v["flags"]) for k, v in r.items() if isinstance(v, dict) and isinstance(v.get("flags"), list)}
runs.append("run_validator_suite.py fu_W4_rows.jsonl, rc %d: member statuses %s; refs_mirror worklist citations %s (uncorrected copy %s); flag counts %s (uncorrected copy %s)" % (p2.returncode, st, wl(rep), wl(base), nflags(rep), nflags(base)))
rp = {}
with open(os.path.join(SP, "Rev", "Rev_rp.txt"), "r", encoding="utf-8") as f:
    for line in f:
        m = re.match(r"^Rev\.(\d+)\.(\d+)\t(.*)$", line.rstrip("\n"))
        if m:
            rp[(int(m.group(1)), int(m.group(2)))] = strip(m.group(3))
chk = ("αγγελ" not in rp[(8, 1)] and "σαλπιγγ" not in rp[(8, 1)], all(x in rp[v] for v in ((8, 2), (8, 6)) for x in ("αγγελ", "σαλπιγγ")))
runs.append("s09_followup.py byte check on Rev_rp.txt: 8:1 holds no angel word and no trumpet word: %s; 8:2 and 8:6 both hold both: %s" % chk)
doc = {"attempt_id": "rev_review_wbq2_a1", "step": "follow-up", "book": "Rev",
       "step1": {"edges": s1["edges"], "rows": s1["rows"]}, "step2": t["step2"],
       "q5_rule_final": t["q5_rule_final"], "rule_changed": t["rule_changed"],
       "what_becomes_of_7:9-7:12": t["what_becomes_of_7:9-7:12"], "reason_from_8:6": t["reason_from_8:6"],
       "for_the_next_strategy_q5": t["for_the_next_strategy_q5"],
       "corrections_added_or_replaced": t["corrections"], "corrections_withdrawn": t["corrections_withdrawn"],
       "tool_runs": runs + ["first deliverable ruling_WBQ2.json left unchanged, sha256 " + first_sha,
                            "draft_rows_sha256_after with the standing corrections: " + json.dumps(after)],
       "summary": t["summary"], "unresolved_uncertainty": t["unresolved_uncertainty"], "e19_selfreport": t["e19_selfreport"]}
text = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
greek = re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF]+", text)
doc["tool_runs"].append("s09_followup.py Greek scan of this file: %d Greek-script runs" % len(greek))
data = (json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in data
with open(os.path.join(OUT, "ruling_WBQ2_followup.json"), "wb") as f:
    f.write(data)
for r in runs:
    print(r[:420])
print("greek runs", len(greek), "| standing", len(standing), "| W4 after", after["W4"])
print("DELIVERABLE sha256", hashlib.sha256(data).hexdigest(), "bytes", len(data), "| first sha", first_sha[:16])
