"""v3 (v2 named the packet folder prose_v1 for every reader and was never used). Measure one landed prose reader (V1 to V4) and, with --stage, stage LF copies of its answers for filing. Reading coverage of every given file (acts_src_cover.py, 99% floor), tool calls against its
report (call_gap.py), real use (usage.py), and for each part: its file came back whole and then, with no compaction between, its answer file was last written; after a compaction the brief came back whole
before that write (the rule of part_windows_v2.py for a file without a second half). Prints figures only; reads no reasoning text.
usage (from SP): land_prose_acts.py V1 AGENT_ID REPORTED_CALLS STAGE_DIR [--stage DEST]"""
import hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); V, aid, calls, stage = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]); stage.mkdir(parents=True, exist_ok=True); assert V in ("V1", "V2", "V3", "V4")
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad"); OUT = SCR / "acts_w" / ("lane_PROSE_" + V); PK = "Acts/review/record_check/" + ("prose_v1" if V in ("V1", "V2") else "prose_v2"); h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
REC = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37\subagents") / ("agent-%s.jsonl" % aid)
T = json.loads(Path(PK, "todo_%s.json" % V).read_text(encoding="utf-8")); brief = "Acts/review/BRIEF_PROSE_%s.md" % V; given = [brief, "%s/todo_%s.json" % (PK, V)] + ["%s/%s" % (PK, f) for f in T["files"]]
for f, d in T["files"].items(): assert h(Path(PK, f).read_bytes()) == d, f
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); bad = 0
def run(name, args):
    global bad
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", env=env); (stage / (name + ".out")).write_bytes((r.stdout + r.stderr).replace("\r\n", "\n").encode("utf-8"))
    tail = [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-4:]; print("%s rc %d | %s" % (name, r.returncode, " || ".join(x[:240] for x in tail))); bad += r.returncode != 0
run("cover", ["Acts/fix_pass/tools/acts_src_cover.py", str(REC), str(stage / "cover.json"), *given])
run("call_gap", ["Acts/fix_pass/tools/call_gap.py", str(REC), calls, str(stage / "call_gap.json")])
run("usage", ["Acts/fix_pass/tools/usage.py", "PROSE_%s=%s" % (V, REC)])
sp = importlib.util.spec_from_file_location("pw", "Acts/fix_pass/tools/part_windows_v2.py"); sys.argv = ["part_windows_v2.py", "--none"]; src = Path("Acts/fix_pass/tools/part_windows_v2.py").read_text(encoding="utf-8")
ns = {"__name__": "pw"}; exec(compile(src.split("\ndef selftest():")[0], "part_windows_v2.py", "exec"), ns)      # its events() and norm() only
res, comp = ns["events"](REC.read_text(encoding="utf-8").splitlines()); norm = ns["norm"]; seg = lambda x: sum(1 for c in comp if c < x); parts = []  # noqa: E731
def share(path, t):
    w = {norm(l) for l in Path(path).read_text(encoding="utf-8").split("\n") if norm(l)}; got = set().union(*([s & w for u, s in res if u <= t and seg(u) == seg(t)] or [set()])); return round(sum(map(len, got)) / max(1, sum(map(len, w))), 4)
for p in T["parts"]:
    f = OUT / p["answer"]; why = []; m = {}
    if not f.exists(): why.append("answer file missing")
    else:
        t = f.stat().st_mtime; m = {"part_file_in_the_answer_window": share("%s/%s" % (PK, p["file"]), t), "answers_saved": t, "window": seg(t)}
        if m["part_file_in_the_answer_window"] < 0.99: why.append("answers saved without the whole part in the same window (%.0f%%)" % (100 * m["part_file_in_the_answer_window"]))
        if seg(t) and share(brief, t) < 0.99: why.append("brief not read again whole after the compaction, before the answers were last saved")
    parts.append({"part": p["part"], "file": p["file"], "stands": not why, "why": why, "measures": m}); print("part %s stands %s %s" % (p["part"], not why, why or m["part_file_in_the_answer_window"])); bad += bool(why)
(stage / "part_windows.json").write_bytes((json.dumps({"compactions": comp, "parts": parts}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("compactions", len(comp))
ans = [OUT / p["answer"] for p in T["parts"]] + [OUT / ("prose_check_%s.json" % V)]; miss = [f.name for f in ans if not f.exists()]; assert not miss, miss
r = json.loads(ans[-1].read_bytes()); print("report %s findings %d by kind %s" % (h(ans[-1].read_bytes())[:12], len(r["findings"]), {k: sum(1 for x in r["findings"] if x["kind"] == k) for k in sorted({x["kind"] for x in r["findings"]})}))
print("RESULT", "ALL WHOLE" if not bad else "LOOK: %d" % bad)
if "--stage" in os.sys.orig_argv:
    D = Path(os.sys.orig_argv[os.sys.orig_argv.index("--stage") + 1]); D.mkdir(parents=True, exist_ok=False); lf = {}
    for f in ans:
        b = f.read_bytes(); c = b.replace(b"\r\n", b"\n"); assert b"\r" not in c and not c.startswith(b"\xef\xbb\xbf") and json.loads(b) == json.loads(c), f; (D / f.name).write_bytes(c); lf[f.name] = {"as_the_reader_wrote_it": h(b), "lf_copy": h(c), "line_ends_changed": b.count(b"\r")}
    for n in ("cover.json", "call_gap.json", "usage.out", "part_windows.json"): (D / ("landing_" + n)).write_bytes((stage / n).read_bytes().replace(b"\r\n", b"\n"))
    (D / "lf_copies.json").write_bytes((json.dumps({"note": "The digests of the answer files inside prose_check_*.json are those of the bytes as the reader wrote them.", "files": lf}, indent=1) + "\n").encode()); print("staged", len(lf), "answers;", sum(1 for x in lf.values() if x["line_ends_changed"]), "with line ends changed")
sys.exit(1 if bad else 0)
