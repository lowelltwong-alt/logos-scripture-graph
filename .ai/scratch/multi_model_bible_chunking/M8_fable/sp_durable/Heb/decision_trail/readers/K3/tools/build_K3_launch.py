"""Build the brief and launch message of record checker K3 in its own folder, and check both. It launches nothing. usage: build_K3_launch.py HEB_FOLDER HEB_TREE LANE_FOLDER MAP.json"""
import hashlib, importlib.util, json, re, shutil, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); H, T, L, MP = (Path(x).resolve() for x in sys.argv[1:5]); SP = H.parent; M8 = SP.parent; HERE = Path(__file__).resolve().parent; MODEL = "claude-sonnet-5-5"; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def die(m): raise SystemExit("build_K3_launch: REFUSED: " + m)
s = importlib.util.spec_from_file_location("lcl", H / "p0_scripts/launch_check_lean.py"); lcl = importlib.util.module_from_spec(s); s.loader.exec_module(lcl); lmc = lcl.load(); I, O = L / "in", L / "out"; M = json.loads(MP.read_bytes()); C = SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"
if any(O.iterdir()): die("the out folder is not empty")
if sha(T / "disputes.json") != M["disputes_sha256"] or sha(T / "review/Heb_rows.v3.jsonl") != M["rows_sha256"]: die("the packets were made from another record")
(I / "records").mkdir(exist_ok=True); [p.unlink() for p in (I / "records").iterdir()]; RECS = ["review/Heb_rows.v3.jsonl", "decision_trail/readers/RF/review_RF.json", "decision_trail/readers/RS/review_RS.json", "decision_trail/readers/C1/confirm_C1.json", "decision_trail/readers/C2/confirm_C2.json", "decision_trail/readers/C3/confirm_C3.json", "decision_trail/readers/B1/marks_B1.v1.json", "decision_trail/request_origin.v3.json", "disputes.json", "decision_trail/greek_disagreements.v6.json", "book_strategy_Heb.md", "fable_end_review/label_corrections.v2.json", "fable_end_review/breaks_from_the_bare_text.v1.json", "NOTES.md", "DISPUTES_Heb.md", "review/Heb_rows.v1.jsonl", "review/Heb_rows.v2.jsonl", "Heb_rp.txt", "Heb_sbl.txt", "Heb_web_clean.txt"]
for r in RECS:
    src = T / r if (T / r).exists() else H / r; b = src.read_bytes()
    if b"\r" in b: die("CR bytes in " + r)
    (I / "records" / Path(r).name).write_bytes(b)
shutil.copyfile(HERE / "search.py", I / "search.py"); have = sorted(p.name for p in I.iterdir() if p.name not in ("records", "search.py", "BRIEF_K3.md", "launch_message_K3.txt"))
if have != sorted(M["files"]): die("the folder holds other packets than the map")
for n, f in M["files"].items():
    if sha(I / n) != f["sha256"]: die("differs from the map: " + n)
P = sorted(n for n in M["files"] if n[0] == "P"); pins = ["| `IN\\%s` | `%s` |" % (n, M["files"][n]["sha256"]) for n in P + ["W1.md", "D1.md", "N1.md", "L1.md"]] + ["| `IN\\search.py` | `%s` |" % sha(I / "search.py")] + ["| `IN\\records\\%s` | `%s` |" % (Path(r).name, sha(I / "records" / Path(r).name)) for r in RECS] + ["| `SP\\campaign\\%s` | `%s` |" % (C.name, sha(C))]
t = (HERE / "BRIEF_K3.template.md").read_text(encoding="utf-8")
for k, v in {"MODEL": MODEL, "OUT": str(O), "IN": str(I), "CONTRACT": str(C), "CONTRACT_SHA": sha(C), "N_DEC": str(len(M["decisions"])), "N_HARD": str(len(M["hard"])), "N_REST": str(63 - len(M["hard"])), "SAMPLE": " and ".join("`%s`" % x for x in M["sample"]), "LAST_P": P[-1], "N_WORDS": str(M["words"]), "PINS": "\n".join(pins) + "\n\n`SP` stands for `%s`. The contract is the only file there that you may open." % SP, "DISPUTES_SHA": M["disputes_sha256"], "ROWS_SHA": M["rows_sha256"]}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t: die("a placeholder is left: " + t[t.index("{{"):][:30])
(I / "BRIEF_K3.md").write_bytes(t.encode("utf-8")); m = (H / "writer_lanes/launch_message_W8.txt").read_bytes().decode("utf-8"); wb = re.search(r"^BRIEF: (\S.*?) sha256 ([0-9a-f]{64})$", m, re.M); wo = re.search(r"^EFFICIENCY-OUT: (.+?)\r?$", m, re.M)
for a, b in [("dividing the book into candidate reading units (chunk rows) with byte-cited boundary evidence", "checking the saved record of why each candidate reading unit of the book was divided as it was"), ("Every role runs on claude-opus-5-5, as a recorded grader_fallback (OW-25).", lmc.lane_sentence("Heb", lcl.ROLE, MODEL, M8)), (wb.group(0), "BRIEF: %s sha256 %s" % (I / "BRIEF_K3.md", sha(I / "BRIEF_K3.md"))), (wo.group(0), "EFFICIENCY-OUT: %s" % O)]:
    if m.count(a) != 1: die("%d matches for %r" % (m.count(a), a[:50]))
    m = m.replace(a, b)
(I / "launch_message_K3.txt").write_bytes(m.encode("utf-8")); p = subprocess.run([sys.executable, "-B", str(H / "p0_scripts/launch_check_lean.py"), "--book", "Heb", "--message", str(I / "launch_message_K3.txt"), "--lane-model", MODEL], capture_output=True, text=True, encoding="utf-8")
r = json.loads(p.stdout); print(json.dumps({"brief_sha256": sha(I / "BRIEF_K3.md"), "brief_bytes": (I / "BRIEF_K3.md").stat().st_size, "message_sha256": sha(I / "launch_message_K3.txt"), "pins": len(pins), "check": r["verdict"], "gaps": r["gaps"]}, indent=1)); sys.exit(p.returncode)
