# Run the pinned tools on the landed and corrected copies, and the applier in digest-only mode.
import json, os, re, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W1"
W = OUT + r"\work"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def run(args):
    p = subprocess.run([sys.executable, "-B"] + args, cwd=W, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout, p.stderr
def summ(out, err):
    keys = ("hard_status", "status", "verdict", "tiling", "verses_covered", "decisions", "rows_checked", "flag_count", "warn_count", "triage_flags", "result_sha256", "rows_sha256", "sha256", "corrections", "reason", "stage")
    try:
        o = json.loads(out)
        d = {k: o[k] for k in keys if k in o}
        for k in ("problems", "warnings"):
            if k in o: d[k] = len(o[k]) if isinstance(o[k], list) else o[k]
        if "per_check" in o: d["per_check"] = {k: (v.get("status") if isinstance(v, dict) else v) for k, v in o["per_check"].items()}
        return json.dumps(d, ensure_ascii=False)
    except Exception:
        t = (out.strip() or err.strip())
        return re.sub(r"\s+", " ", t)[-420:]
res = {"runs": {}, "order": []}
T = SP + r"\Rev\tools"
for label, f in (("landed", W + r"\W1_rows.jsonl"), ("corrected", W + r"\W1_rows_corrected.jsonl")):
    for name, args in (("run_validator_suite.py", [T + r"\run_validator_suite.py", f]),
                       ("check_tiling.py", [T + r"\check_tiling.py", f, "--range", "Rev.1.1-Rev.1.20"]),
                       ("citation_sweep.py", [T + r"\citation_sweep.py", f]),
                       ("check_marks.py", [T + r"\check_marks.py", f]),
                       ("_validate_writer_part_rev.py", [SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", f, "--part", "W1"])):
        rc, out, err = run(args)
        k = label + ":" + name
        res["runs"][k] = {"rc": rc, "summary": summ(out, err)}
        res["order"].append(k)
        print(k, "rc=%d" % rc, res["runs"][k]["summary"][:600])
rc, out, err = run([SP + r"\Rev\review\apply_part_ruling.py", "--part", "W1", "--ruling", W + r"\ruling_draft.json", "--digest-only"])
print("APPLIER rc=%d out=%s err=%s" % (rc, out.strip()[:700], err.strip()[:300]))
m = re.findall(r"[0-9a-f]{64}", out)
res["applier_rc"] = rc
res["applier_digest"] = m[-1] if m else None
res["applier_all_hex"] = m
res["applier_summary"] = "rc=%d %s" % (rc, re.sub(r"\s+", " ", out.strip())[:300])
toks = []
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    unn = set(); rowsx = []
    for i, line in enumerate(f):
        if i == 0: continue
        o = json.loads(line)
        if "id" in o: rowsx.append(o)
        elif any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in o.get("lexicon", {}).get("abbott_smith", [])): unn.add(o["key"])
    for o in rowsx:
        ks = set(o.get("lexeme_keys") or []) | set(o.get("contested_keys") or [])
        if ks & unn: toks.append(o["id"])
res["unnumbered_tokens"] = toks
print("unnumbered lemma rows", len(unn), "tokens", toks)
open(W + r"\tool_results.json", "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1))
