# v2: the packet of K4 to K9 is packet_v3, and the order check (grades saved before the records were opened) runs too; made by port_land.py from Acts/fix_pass/tools/land_record.py sha256 ddc5f9a3b96078df5833f03bc1c37da68ac75c0142b0a3a87f00dbfff570c4a6
"""Measure one landed Acts record-check reader: reading coverage of every file it was given (acts_src_cover.py, 99% floor), tool calls against its report
(call_gap.py), real use (usage.py), and CR/BOM bytes in its answer files. Writes the three tools' outputs into STAGE; prints a few short lines. Read-only elsewhere.
usage (from SP): land_record.py LANE AGENT_ID REPORTED_CALLS STAGE_DIR     e.g. RECORD_K2 a7dad... 32 S/acts_p0/lnd/RECORD_K2"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
lane, aid, calls, stage = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]); stage.mkdir(parents=True, exist_ok=True)
K = re.match(r"RECORD_(K[4-9])(?:_e\d+)?$", lane).group(1); SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad"); OUT = SCR / "acts_w" / ("lane_" + lane)
REC = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37\subagents") / ("agent-%s.jsonl" % aid)
PK = "Acts/review/record_check/" + ("pilot_%s" % K if K.startswith("P") else "packet_v3"); T = json.loads(Path(PK, "todo_%s.json" % K).read_text(encoding="utf-8"))
given = ["Acts/review/BRIEF_%s.md" % lane, "%s/todo_%s.json" % (PK, K)] + ["%s/%s" % (PK, f) for f in T["files"]]
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
def run(name, args):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", env=env); (stage / (name + ".out")).write_bytes((r.stdout + r.stderr).replace("\r\n", "\n").encode("utf-8"))   # LF only: installs refuse CR
    tail = [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-3:]; print("%s rc %d | %s" % (name, r.returncode, " || ".join(x[:240] for x in tail)))
run("cover", ["Acts/fix_pass/tools/acts_src_cover.py", str(REC), str(stage / "cover.json"), *given])
run("call_gap", ["Acts/fix_pass/tools/call_gap.py", str(REC), calls, str(stage / "call_gap.json")])
run("usage", ["Acts/fix_pass/tools/usage.py", "%s=%s" % (lane, REC)])
run("order", ["Acts/fix_pass/tools/record_order_acts.py", str(REC), ",".join(str(p["part"]) for p in T["parts"]), str(stage / "order.json")])
ans = sorted(OUT.glob("[GE][0-9][0-9].json")) + sorted(OUT.glob("L.json")) + sorted(OUT.glob("record_check_*.json"))
crs = {f.name: f.read_bytes().count(b"\r") for f in ans}; boms = [f.name for f in ans if f.read_bytes().startswith(b"\xef\xbb\xbf")]
print("answer files %d: %s | with CR: %s | BOM: %s" % (len(ans), " ".join(f.name for f in ans), {k: v for k, v in crs.items() if v} or "none", boms or "none"))
