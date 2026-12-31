# v9: packet_v10 for reader K35 (part 37: M8-Acts-083). Made by port_v16.py from land_record_acts_v8.py sha256 1afcfc0ea2b4194486c7a8ac3838b8db1ea602f4877afea43758e28e65210d25
# v8: packet_v9 for reader K34 (part 36: M8-Acts-109 and M8-Acts-114). Made by port_v14.py from land_record_v7.py sha256 d6d8f982f9cf8dcebcc2a3d474ac6d475c0bd5b57237ddfcccc5cc54133dcb20
# v7: packet_v8 for reader K33 (part 36 also holds M8-Acts-003, one more ordinary passage); K24 stays on packet_v6. Made by port_v11.py from land_record_v6.py sha256 6a97ec9e777ec707d3375e90df95fbad78b04a15cb432820b4e9014ef346c2e3
# v6: packet_v7 for readers K30 and K32 (passage M8-Acts-152 moved from part 35 to part 33); K24 and K33 stay on packet_v6. Made by port_v8.py from land_record_v5.py sha256 3ece75d1ba297ebc828001662b0c6ef7e82348a4a429497e2359ba46aad2ae6e
# v5: packet_v6 for readers K24, K32 and K33 (passage M8-Acts-121 moved from part 27 to part 35). Made by port_v7.py from land_record_v4.py sha256 981ee68e2428fba5043ef5a6cf4091b6776f90a24e2fb493e5bd8c48899e8aa5
# v4: packet_v5 for readers K17 on (one part each), packet_v4 for K8. Made by port_v6.py from land_record_v3.py sha256 8b2b00852851552bb7a4d891e5f59f0e8c6d080e97c83ff43f6149f89d63af56
# v3: packet_v4 (readers K7 on) and part_windows_v2.py: which parts stand if the reader's context was compacted. record_order_acts.py is no longer run: it read a listing that names a
# records file as an opening of it and reported a false order fault for K4, K5 and K6 (2026-12-29). Made by port_v5.py from land_record_v2.py sha256 193429f36ff1426757c197ef3cc424fe54021fdcaed68678a6c6f29d8ea06871
# v2: the packet of K4 to K9 is packet_v3, and the order check (grades saved before the records were opened) runs too; made by port_land.py from Acts/fix_pass/tools/land_record.py sha256 ddc5f9a3b96078df5833f03bc1c37da68ac75c0142b0a3a87f00dbfff570c4a6
"""Measure one landed Acts record-check reader: reading coverage of every file it was given (acts_src_cover.py, 99% floor), tool calls against its report
(call_gap.py), real use (usage.py), and CR/BOM bytes in its answer files. Writes the three tools' outputs into STAGE; prints a few short lines. Read-only elsewhere.
usage (from SP): land_record.py LANE AGENT_ID REPORTED_CALLS STAGE_DIR     e.g. RECORD_K2 a7dad... 32 S/acts_p0/lnd/RECORD_K2"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
lane, aid, calls, stage = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]); stage.mkdir(parents=True, exist_ok=True)
K = re.match(r"RECORD_(K\d+)(?:_e\d+)?$", lane).group(1); SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad"); OUT = SCR / "acts_w" / ("lane_" + lane)
REC = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37\subagents") / ("agent-%s.jsonl" % aid)
PK = "Acts/review/record_check/" + ("pilot_%s" % K if K.startswith("P") else "packet_v10" if K == "K35" else "packet_v9" if K == "K34" else "packet_v8" if K == "K33" else "packet_v7" if K in ("K30", "K32") else "packet_v6" if K == "K24" else "packet_v5" if int(K[1:]) >= 17 else "packet_v4"); T = json.loads(Path(PK, "todo_%s.json" % K).read_text(encoding="utf-8"))
given = ["Acts/review/BRIEF_%s.md" % lane, "%s/todo_%s.json" % (PK, K)] + ["%s/%s" % (PK, f) for f in T["files"]]
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
def run(name, args):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", env=env); (stage / (name + ".out")).write_bytes((r.stdout + r.stderr).replace("\r\n", "\n").encode("utf-8"))   # LF only: installs refuse CR
    tail = [l for l in (r.stdout + r.stderr).strip().split("\n") if l.strip()][-4:]; print("%s rc %d | %s" % (name, r.returncode, " || ".join(x[:240] for x in tail)))
run("cover", ["Acts/fix_pass/tools/acts_src_cover.py", str(REC), str(stage / "cover.json"), *given])
run("call_gap", ["Acts/fix_pass/tools/call_gap.py", str(REC), calls, str(stage / "call_gap.json")])
run("usage", ["Acts/fix_pass/tools/usage.py", "%s=%s" % (lane, REC)])
run("part_windows", ["Acts/fix_pass/tools/part_windows_v2.py", str(REC), PK, str(OUT), ",".join(["%02d" % p["part"] for p in T["parts"]] + (["L"] if T["last_part"] else [])), str(stage / "part_windows.json"), given[0]])
ans = sorted(OUT.glob("[GE][0-9][0-9].json")) + sorted(OUT.glob("L.json")) + sorted(OUT.glob("record_check_*.json"))
crs = {f.name: f.read_bytes().count(b"\r") for f in ans}; boms = [f.name for f in ans if f.read_bytes().startswith(b"\xef\xbb\xbf")]
print("answer files %d: %s | with CR: %s | BOM: %s" % (len(ans), " ".join(f.name for f in ans), {k: v for k, v in crs.items() if v} or "none", boms or "none"))
