"""Form for EDIT_E2: a fault in this lane stops the landing, because its texts 1 to 3 stand in the list files and not in the disputes record. Measure the landed wording check (it grades nothing) and stage LF copies for filing. Coverage of each given file (acts_src_cover.py, 99% floor), tool calls against its report, real use, compactions,
and its faults: each names a text of the packet, and its old words stand in that text of the staged record once. usage (from SP): land_edit_check.py AGENT_ID CALLS WORK_DIR STAGED_DISPUTES DEST"""
import hashlib, json, os, subprocess, sys
from pathlib import Path
aid, calls, W, REC2, D = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[5]); W.mkdir(parents=True, exist_ok=True); h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
REC = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37\subagents") / ("agent-%s.jsonl" % aid)
f = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E2\edit_check_E2.json"); PK = "Acts/review/record_check/edit_v2/packet_E2.md"
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"); bad = []
def run(name, args):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", env=env); (W / (name + ".out")).write_bytes((r.stdout + r.stderr).replace("\r\n", "\n").encode("utf-8"))
    print("%s rc %d | %s" % (name, r.returncode, " || ".join(x[:300] for x in [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-4:])))
    if r.returncode: bad.append(name)
run("cover", ["Acts/fix_pass/tools/acts_src_cover.py", str(REC), str(W / "cover.json"), "Acts/review/BRIEF_EDIT_E2.md", PK])
run("call_gap", ["Acts/fix_pass/tools/call_gap.py", str(REC), calls, str(W / "call_gap.json")]); run("usage", ["Acts/fix_pass/tools/usage.py", "EDIT_E2=%s" % REC])
b = f.read_bytes(); c = b.replace(b"\r\n", b"\n"); r = json.loads(c); assert b"\r" not in c and r["packet_sha256"] == h(Path(PK).read_bytes()), "packet digest"
E = {e["decision_id"]: e for e in json.loads(REC2.read_text(encoding="utf-8"))["entries"]}
def leafs(o):
    return [o] if isinstance(o, str) else [q for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else ()) for q in leafs(v)]
for x in r["faults"]:
    n = sum(v.count(x["old"]) for v in leafs(E[x["decision_id"]]))
    bad.append("a fault to look at by hand")
    if n != 1 or not x["new"] or x["new"] == x["old"]: bad.append("fault %s: its words stand %d times" % (x["n"], n))
print("texts read by its own count", r["texts_read"], "faults", len(r["faults"]), "bad", bad)
if bad: sys.exit(1)
D.mkdir(parents=True, exist_ok=False); (D / f.name).write_bytes(c)
for n in ("cover.json", "call_gap.json", "usage.out"): (D / ("landing_" + n)).write_bytes((W / n).read_bytes().replace(b"\r\n", b"\n"))
(D / "lf_copies.json").write_bytes((json.dumps({"files": {f.name: {"as_the_reader_wrote_it": h(b), "lf_copy": h(c), "line_ends_changed": b.count(b"\r")}}}, indent=1) + "\n").encode()); print("staged", h(c)[:12])
