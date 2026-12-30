"""Build the brief and the launch message of the bare-text reader of Mark, inside its own folder, and check both. It launches nothing, and the reader is never pointed at Mark's folder. After Hebrews' build_blind_launch.py; the message has the form of Mark's other lanes.
usage, from sp_durable: build_mark_b1.py LANE_FOLDER MAP.json"""
import hashlib, importlib.util, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); SP = Path.cwd(); H = SP / "Mark"; L, MP = (Path(x).resolve() for x in sys.argv[1:3]); HERE = Path(__file__).resolve().parent; sys.path[:0] = [str(H / "review"), str(H / "tools")]; import build_fix_confirm_launch as bf  # noqa: E402
w = bf.w; MODEL, LANE = "claude-sonnet-5-5", "B1"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
def die(m): raise SystemExit("build_mark_b1: REFUSED: " + m)
s = importlib.util.spec_from_file_location("lmc", SP / "campaign/_launch_message_check.py"); lmc = importlib.util.module_from_spec(s); s.loader.exec_module(lmc)
I, O = L / "in", L / "out"; F = json.loads(MP.read_text(encoding="utf-8"))["files"]; C = SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"; have = sorted(p.name for p in I.iterdir()); want = sorted([f["file"] for f in F] + ["check_division.py"])
if have != want: die("the folder holds %s, wanted %s" % (have, want))
if any(O.iterdir()): die("the out folder is not empty")
for f in F:
    if sha(I / f["file"]) != f["sha256"]: die("differs from the map: " + f["file"])
pins = ["| `%s` | `%s` |" % (I / f["file"], f["sha256"]) for f in F] + ["| `%s` | `%s` |" % (I / "check_division.py", sha(I / "check_division.py")), "| `SP\\campaign\\%s` | `%s` |" % (C.name, sha(C))]; t = (HERE / "BRIEF_B1.template.md").read_text(encoding="utf-8")
for k, v in {"LANE": LANE, "MODEL": MODEL, "OUT": str(O), "IN": str(I), "N": str(len(F)), "LAST": "%02d" % len(F), "CONTRACT": str(C), "CONTRACT_SHA": sha(C), "PINS": "\n".join(pins) + "\n\n`SP` stands for `%s`. The contract is the only file there that you may open." % SP}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t: die("a placeholder is left")
w.write_once(I / "BRIEF_B1.md", t.encode("utf-8")); m = w.MESSAGE.format(authority=lmc.authority_paragraph("Mark", w.M8, role="reader", model=MODEL), brief=str(I / "BRIEF_B1.md"), sha=sha(I / "BRIEF_B1.md"), work="dividing the whole book into passages from its bare text", efficiency=w.worker_block(w.M8), out=str(O)); w.write_once(I / "launch_message_B1.txt", m.encode("utf-8"))
p = subprocess.run([sys.executable, "-B", str(SP / "campaign/_launch_message_check.py"), "--book", "Mark", "--message", str(I / "launch_message_B1.txt"), "--lane-model", MODEL], capture_output=True, text=True, encoding="utf-8"); r = json.loads(p.stdout)
print(json.dumps({"brief_sha256": sha(I / "BRIEF_B1.md"), "brief_bytes": (I / "BRIEF_B1.md").stat().st_size, "message_sha256": sha(I / "launch_message_B1.txt"), "check": r["verdict"], "gaps": r["gaps"]}, indent=1)); sys.exit(p.returncode)
