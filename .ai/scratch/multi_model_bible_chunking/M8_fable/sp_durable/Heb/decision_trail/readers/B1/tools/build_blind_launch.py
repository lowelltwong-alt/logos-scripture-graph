"""Build the brief and the launch message of the bare-text reader, inside its own folder, and check both. It launches nothing. The reader is never pointed at Hebrews' folder.
usage: build_blind_launch.py HEB_FOLDER LANE_FOLDER MAP.json"""
import hashlib, importlib.util, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); H, L, MP = (Path(x).resolve() for x in sys.argv[1:4]); SP = H.parent; M8 = SP.parent; HERE = Path(__file__).resolve().parent; MODEL = "claude-sonnet-5-5"; LANE = "B1"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def die(m): raise SystemExit("build_blind_launch: REFUSED: " + m)
s = importlib.util.spec_from_file_location("lmc", SP / "campaign/_launch_message_check.py"); lmc = importlib.util.module_from_spec(s); s.loader.exec_module(lmc)
I, O = L / "in", L / "out"; F = json.loads(MP.read_text(encoding="utf-8"))["files"]; C = SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"; have = sorted(p.name for p in I.iterdir() if p.name not in ("BRIEF_B1.md", "launch_message_B1.txt")); want = sorted([f["file"] for f in F] + ["check_division.py"])
if have != want: die("the folder holds %s, wanted %s" % (have, want))
if any(O.iterdir()): die("the out folder is not empty")
for f in F:
    if sha(I / f["file"]) != f["sha256"]: die("differs from the map: " + f["file"])
pins = ["| `%s` | `%s` |" % (I / f["file"], f["sha256"]) for f in F] + ["| `%s` | `%s` |" % (I / "check_division.py", sha(I / "check_division.py")), "| `SP\\campaign\\%s` | `%s` |" % (C.name, sha(C))]
t = (HERE / "BRIEF_B1.template.md").read_text(encoding="utf-8")
for k, v in {"LANE": LANE, "MODEL": MODEL, "OUT": str(O), "IN": str(I), "N": {5: "five", 6: "six", 7: "seven", 8: "eight"}[len(F)], "LAST": "%02d" % len(F), "CONTRACT": str(C), "CONTRACT_SHA": sha(C), "PINS": "\n".join(pins) + "\n\n`SP` stands for `%s`. The contract is the only file there that you may open." % SP}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t: die("a placeholder is left")
(I / "BRIEF_B1.md").write_bytes(t.encode("utf-8")); m = (H / "writer_lanes/launch_message_W8.txt").read_bytes().decode("utf-8"); wb = re.search(r"^BRIEF: (\S.*?) sha256 ([0-9a-f]{64})$", m, re.M); wo = re.search(r"^EFFICIENCY-OUT: (.+?)\r?$", m, re.M)
for a, b in [("Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25).", lmc.lane_sentence("Heb", "reader", MODEL, M8)), (wb.group(0), "BRIEF: %s sha256 %s" % (I / "BRIEF_B1.md", sha(I / "BRIEF_B1.md"))), (wo.group(0), "EFFICIENCY-OUT: %s" % O)]:
    if m.count(a) != 1: die("%d matches for %r" % (m.count(a), a[:50]))
    m = m.replace(a, b)
(I / "launch_message_B1.txt").write_bytes(m.encode("utf-8")); p = subprocess.run([sys.executable, "-B", str(SP / "campaign/_launch_message_check.py"), "--book", "Heb", "--message", str(I / "launch_message_B1.txt"), "--lane-model", MODEL], capture_output=True, text=True, encoding="utf-8")
r = json.loads(p.stdout); print(json.dumps({"brief_sha256": sha(I / "BRIEF_B1.md"), "brief_bytes": (I / "BRIEF_B1.md").stat().st_size, "message_sha256": sha(I / "launch_message_B1.txt"), "check": r["verdict"], "gaps": r["gaps"]}, indent=1)); sys.exit(p.returncode)
