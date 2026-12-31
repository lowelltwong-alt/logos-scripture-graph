"""One landing of a lean record reader of plan v3 (land_lean.v3.py, made by mk_lean_v3.py): save the final message, measure (measure_lean.v2.py), sum the real use (usage.py), write the outcome from the reader's own report,
write the landing row (append_review_row.py), and add the files to file to PENDING. Stops at the first failure.
usage: land_lean.py SP S P REC LANE AGENT_ID TOKENS TOOLS MS PENDING.txt"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
SP, S, P, REC, lane, aid, tok, tools, ms, pend = sys.argv[1:11]; SP, S, P = Path(SP), Path(S), Path(P); L = S / "matt_trail/lean"; O = S / ("matt_rv/trailread_" + lane); A = P / ("agent-%s.jsonl" % aid)
def run(args, cwd=None):
    r = subprocess.run(args, cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode: sys.exit("STOP at %s: %s" % (args[1], (r.stdout + r.stderr)[-400:]))
    return r.stdout
py = sys.executable; mf = L / ("measure_%s.json" % lane)
have = [O / n for n in ("final_message.json", "final_message.md") if (O / n).exists()]; assert len(have) <= 1, have
fm = have[0] if have else O / run([py, str(S / "matt_w/save_final.py"), str(A), str(O)]).split()[0]; assert fm.name in ("final_message.json", "final_message.md") and fm.exists(), fm
m = json.loads(mf.read_text(encoding="utf-8")) if mf.exists() else json.loads(run([py, "Matt/p0_scripts/trail/measure_lean.v3.py", lane, str(A), str(mf)], cwd=SP).strip().splitlines()[-1])
u = run([py, str(SP / "Matt/p0_scripts/trail/usage.py"), "%s=%s" % (lane, A)]); real = int(re.search(r"\| all (\d+)", u).group(1)); calls = int(re.search(r" calls (\d+)", u).group(1))
rc = O / ("record_check_%s.json" % lane); r = json.loads(rc.read_text(encoding="utf-8")); D = r["decisions"]; ids = [d["decision_id"][-3:] for d in D]
g = {k: sum(1 for d in D if d.get("grade") == k) for k in ("real", "thin", "false")}
marks = ["%s %s %s" % (d["decision_id"][-3:], f, d.get(f)) for d in D for f in ("entry", "story") if d.get(f) not in (True, "true")]
other = {k: len(r.get(k) or []) for k in ("boundary_wrong", "row_statements_false", "decisions_missing", "front_faults")}
acc = "accepted" if m["accepted"] else "REFUSED under R48 (least decision %.1f%%: %s); the share goes once to a new reader" % (100 * m["least_share"], ", ".join(m["under_99"]))
text = ("COMPLETED - lean record reader %s (decisions %s-%s of 8d5d8b89d923, plan v3): %d real, %d thin, %d false; marks not true: %s; other findings: %s. Measured on landing against rc_view.v3: share %.1f%%, %s (measure_lean.v2.py). Real use %s tokens over %d calls."
        % (lane, ids[0], ids[-1], g["real"], g["thin"], g["false"], "; ".join(marks) or "none", ", ".join("%s %d" % kv for kv in other.items()), 100 * m["share"], acc, format(real, ","), calls))
of = L / ("outcome_%s.txt" % lane)
if of.exists(): assert of.read_text(encoding="utf-8") == text + "\n", "outcome file differs"
else: of.open("x", encoding="utf-8", newline="\n").write(text + "\n")
exp = hashlib.sha256(Path(REC).read_bytes()).hexdigest()
row = run([py, "append_review_row.py", "landing", "--lane", "TRAILREAD_" + lane, "--attempt", "matt_trailread_%s_a1" % lane, "--execution", "1", "--model", "claude-sonnet-5-5", "--agent-id", aid,
           "--outcome-file", str(of), "--tokens", tok, "--tools", tools, "--ms", ms, "--output", str(rc), "--output", str(fm), "--expect-before", exp], cwd=SP / "Matt/review")
with open(pend, "a", encoding="utf-8", newline="\n") as w:
    for src, dst in ((rc, "record_check_%s.json"), (fm, "final_message_%s" + fm.suffix), (mf, "measure_lean_%s.json")): w.write("%s decision_trail/readers/%s/%s\n" % (src.as_posix(), lane, dst % lane))
print(json.dumps({"lane": lane, "accepted": m["accepted"], "share": m["share"], "least": m["least_share"], "real_tokens": real, "calls": calls, "grades": g, "marks_not_true": marks, "other": other,
                  "row": json.loads(row.strip().splitlines()[-1]).get("execution")}, ensure_ascii=False))
