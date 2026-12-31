"""v5 (mk73a.py, mk73c.py): takes the final message from the hand-back call (save_final.v2.py); also measures what the reader really ran under E-19 (conduct.v1.py) and says so in the landing row; stops if a step left its own folder. One landing of a lean record reader with its own plan (land_lean.v4.py, made by mk_lean_k71.py; K71-K73): save the final message, read the model from the transcript, measure (measure_lean.v5.py), sum the real use (usage.py), write the outcome from the reader's own report,
write the landing row (append_review_row.py), and add the files to file to PENDING. Stops at the first failure.
usage: land_lean.v5.py SP S P REC LANE AGENT_ID TOKENS TOOLS MS PENDING.txt"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
SP, S, P, REC, lane, aid, tok, tools, ms, pend = sys.argv[1:11]; SP, S, P = Path(SP), Path(S), Path(P); L = S / "matt_trail/lean"; O = S / ("matt_rv/trailread_" + lane); A = P / ("agent-%s.jsonl" % aid)
def run(args, cwd=None):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode: sys.exit("STOP at %s: %s" % (args[1], (r.stdout + r.stderr)[-400:]))
    return r.stdout
py = sys.executable; mf = L / ("measure_%s.json" % lane); plan = json.loads((SP / ("Matt/decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())).read_text(encoding="utf-8"))
ran = sorted({(json.loads(l).get("message") or {}).get("model") for l in A.read_text(encoding="utf-8").split("\n") if l.strip()} - {None, "<synthetic>"})
ordered = [x["model"] for x in (json.loads(l) for l in Path(REC).read_text(encoding="utf-8").split("\n") if l.strip()) if x.get("attempt_id") == "matt_trailread_%s_a1" % lane and x.get("record_kind") == "launch"]
if len(ran) != 1 or len(ordered) != 1 or ran != ordered: sys.exit("STOP: the transcript names %s, the launch row ordered %s" % (ran, ordered))
have = [O / n for n in ("final_message.json", "final_message.md") if (O / n).exists()]; assert len(have) <= 1, have
fm = have[0] if have else O / run([py, str(SP / "Matt/p0_scripts/trail/save_final.v2.py"), str(A), str(O)]).split()[0]; assert fm.name in ("final_message.json", "final_message.md") and fm.exists(), fm
m = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else json.loads(run([py, "Matt/p0_scripts/trail/measure_lean.v5.py", lane, str(A), str(mf)], cwd=SP).strip().splitlines()[-1])
u = run([py, str(SP / "Matt/p0_scripts/trail/usage.py"), "%s=%s" % (lane, A)]); real = int(re.search(r"\| all (\d+)", u).group(1)); calls = int(re.search(r" calls (\d+)", u).group(1))
cf = L / ("conduct_%s.json" % lane)
if not cf.exists(): run([py, str(SP / "Matt/p0_scripts/trail/conduct.v1.py"), lane, str(A), str(O), str(cf)])
c = json.loads(cf.read_text(encoding="utf-8"))
if c["hits_outside_own_folder"] or c["transcript"] != A.name: sys.exit("STOP: %s" % c["sentence"])
rc = O / ("record_check_%s.json" % lane); r = json.loads(rc.read_text(encoding="utf-8")); D = r["decisions"]; ids = [d["decision_id"][-3:] for d in D]
g = {k: sum(1 for d in D if d.get("grade") == k) for k in ("real", "thin", "false")}
marks = ["%s %s %s" % (d["decision_id"][-3:], f, d.get(f)) for d in D for f in ("entry", "story") if d.get(f) not in (True, "true")]
other = {k: len(r.get(k) or []) for k in ("boundary_wrong", "row_statements_false", "decisions_missing", "front_faults")}
acc = "accepted" if m["accepted"] else "REFUSED under R48 (least decision %.1f%%: %s); the share goes once to a new reader" % (100 * m["least_share"], ", ".join(m["under_99"]))
text = ("COMPLETED - lean record reader %s (decisions %s of %s, plan lean_reading_plan.%s.v1, %s characters; model read from the transcript: %s): %d real, %d thin, %d false; marks not true: %s; other findings: %s. Measured on landing against rc_view.v5: share %.1f%%, %s (measure_lean.v5.py). Real use %s tokens over %d calls."
        % (lane, ", ".join(ids), plan["disputes_sha256"][:12], lane.lower(), format(plan["chars"], ","), ran[0], g["real"], g["thin"], g["false"], "; ".join(marks) or "none", ", ".join("%s %d" % kv for kv in other.items()), 100 * m["share"], acc, format(real, ","), calls)) + " " + c["sentence"] + (" The statements_checked numbers are estimates, by the reader's own word." if "approximate" in str(r.get("note")) else "")
of = L / ("outcome_%s.txt" % lane)
if of.exists(): assert of.read_text(encoding="utf-8") == text + "\n", "outcome file differs"
else: of.open("x", encoding="utf-8", newline="\n").write(text + "\n")
exp = hashlib.sha256(Path(REC).read_bytes()).hexdigest()
row = run([py, "append_review_row.py", "landing", "--lane", "TRAILREAD_" + lane, "--attempt", "matt_trailread_%s_a1" % lane, "--execution", "1", "--model", ran[0], "--agent-id", aid,
           "--outcome-file", str(of), "--tokens", tok, "--tools", tools, "--ms", ms, "--output", str(rc), "--output", str(fm), "--expect-before", exp], cwd=SP / "Matt/review")
with open(pend, "a", encoding="utf-8", newline="\n") as w:
    for src, dst in ((rc, "record_check_%s.json"), (fm, "final_message_%s" + fm.suffix), (mf, "measure_lean_%s.json"), (cf, "conduct_%s.json")): w.write("%s decision_trail/readers/%s/%s\n" % (src.as_posix(), lane, dst % lane))
print(json.dumps({"lane": lane, "accepted": m["accepted"], "share": m["share"], "least": m["least_share"], "real_tokens": real, "calls": calls, "grades": g, "marks_not_true": marks, "other": other,
                  "row": json.loads(row.strip().splitlines()[-1]).get("execution")}, ensure_ascii=False))
