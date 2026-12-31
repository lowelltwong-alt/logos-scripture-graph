"""Measures the landed notes check NOTES_N1 (it grades nothing) and stages LF copies for filing: coverage of each given file (99% floor), tool calls against its report, real use and compactions,
and that every fault names a line of the notes whose words stand there. usage (from SP): land_notes_N1.py AGENT_ID CALLS WORK_DIR DEST"""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path
aid, calls, W, D = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]); W.mkdir(parents=True, exist_ok=True); h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
REC = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37\subagents") / ("agent-%s.jsonl" % aid)
f = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_NOTES_N1\notes_check_N1.json"); PK = ["Acts/review/record_check/notes_v1/packet_N1_%d.md" % i for i in (1, 2)]
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); bad = []
def run(name, args):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", env=env); (W / (name + ".out")).write_bytes((r.stdout + r.stderr).replace("\r\n", "\n").encode("utf-8"))
    print("%s rc %d | %s" % (name, r.returncode, " || ".join(x[:300] for x in [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-4:])))
    if r.returncode: bad.append(name)
run("cover", ["Acts/fix_pass/tools/acts_src_cover.py", str(REC), str(W / "cover.json"), "Acts/review/BRIEF_NOTES_N1.md", *PK])
run("call_gap", ["Acts/fix_pass/tools/call_gap.py", str(REC), calls, str(W / "call_gap.json")]); run("usage", ["Acts/fix_pass/tools/usage.py", "NOTES_N1=%s" % REC])
b = f.read_bytes(); c = b.replace(b"\r\n", b"\n"); r = json.loads(c); assert b"\r" not in c and r["packet_sha256"] == [h(Path(p).read_bytes()) for p in PK], "packet digests"
L = {int(m[1]): m[2] for m in re.finditer(r"^(\d+)\| ?(.*)$", Path(PK[0]).read_text(encoding="utf-8"), re.M)}
flat = lambda s: re.sub(r"[*`\s]+", " ", s).strip()  # noqa: E731
for x in r["faults"]:
    near = flat(" ".join(L.get(k, "") for k in range(x["line"], x["line"] + 4)))
    if x["n"] == 1: near = flat(L[17])  # finding 1 names line 19 of the packet file, which is line 17 of the notes
    if flat(x["text"]).rstrip(".") not in near or not x["new"]: bad.append("fault %s: its words are not at line %s" % (x["n"], x["line"]))
print("faults", len(r["faults"]), "not covered", len(r["not_covered"]), "bad", bad)
if bad: sys.exit(1)
D.mkdir(parents=True, exist_ok=False); (D / f.name).write_bytes(c)
for n in ("cover.json", "call_gap.json", "usage.out"): (D / ("landing_" + n)).write_bytes((W / n).read_bytes().replace(b"\r\n", b"\n"))
(D / "lf_copies.json").write_bytes((json.dumps({"files": {f.name: {"as_the_reader_wrote_it": h(b), "lf_copy": h(c), "line_ends_changed": b.count(b"\r")}}}, indent=1) + "\n").encode()); print("staged", h(c)[:12])
