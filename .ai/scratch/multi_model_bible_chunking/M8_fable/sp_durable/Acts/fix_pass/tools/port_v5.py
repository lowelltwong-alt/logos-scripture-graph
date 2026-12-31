"""Port the record-check tools to shares of two parts (2026-12-29: claude-sonnet-5-6 readers are compacted near 165,000 tokens, so a four-part share loses what it read;
R212 point 1 and R243 point 5: M8-Acts-048 has an entry, written by claude-opus-5-6). Every replacement must match the stated number of times. Create-only.
usage (from SP): port_v5.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); TL = Path("Acts/fix_pass/tools"); h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:90]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(), dst; p.write_bytes(t.encode("utf-8")); print(dst, hashlib.sha256(t.encode("utf-8")).hexdigest()[:12])
S1, S2, S3, S4, S5, S6 = "mk_record_packet_acts_v3.py", "BRIEF_RECORD_ACTS.v4.template.md", "build_record_launch_acts_v4.py", "assemble_record_check_acts_v2.py", "land_record_v2.py", "part_windows.py"
port(S1, "mk_record_packet_acts_v4.py", [
    ("# v3 (R212: six shares;", "# v4 (shares given by hand with --shares, each a reader and its parts, L for Q_last.md: a two-part share fits a claude-sonnet-5-6 reader's context), made by\n# port_v5.py from mk_record_packet_acts_v3.py sha256 %s\n# v3 (R212: six shares;" % h(S1), 1),
    ('ap.add_argument("--readers", type=int, required=True)', 'ap.add_argument("--readers", type=int, default=1)', 1), ('ap.add_argument("--first-reader", type=int, required=True)', 'ap.add_argument("--first-reader", type=int, default=1)', 1),
    ('ap.add_argument("--own-part", action="append", default=[]);', 'ap.add_argument("--own-part", action="append", default=[]); ap.add_argument("--shares", default="");', 1),
    ('base = {"book": "Acts",', """NAMES = ["K%d" % (i + a.first_reader) for i in range(R)]
if a.shares:     # --shares "K7=14+26;K16=35+L": every part of --only-parts once, Q_last.md (L) once
    sh = [(x.split("=")[0], x.split("=")[1].split("+")) for x in a.shares.split(";")]; NAMES = [k for k, _ in sh]; every = [y for _, v in sh for y in v]
    assert len(set(NAMES)) == len(NAMES) and all(re.fullmatch(r"K\\d+", k) for k in NAMES) and every.count("L") == 1 and sorted(int(y) for y in every if y != "L") == sorted(byp), (NAMES, sorted(every), sorted(byp))
    lanes = [[byp[n] for n in sorted(int(y) for y in v if y != "L")] for _, v in sh]; lastq = ["L" in v for _, v in sh]; assert all(lanes)
base = {"book": "Acts",""", 1),
    ('"K%d" % (i + a.first_reader - 1)', "NAMES[i - 1]", 2), ('"todo_K%d.json" % (i + a.first_reader - 1)', '"todo_%s.json" % NAMES[i - 1]', 1)])
W = """**Finish one part before you open the next.** Your context is cut back when it grows too long, and what you had read is then gone: a grade or an answer written after that counts only if the file it rests on was read again. Your whole share fits if every file is opened once. Open `Q_marks.md` and the first part's reasons file in one reply. Then, for each part:
1. read its reasons file whole;
2. save its G file and, in the same reply and after it, run the command in FINISH with `--so-far` added. It checks only what is saved. If it names a fault in the G file, correct it now, before you open any records file;
3. read its records file whole;
4. save its E file and, in the same reply and after it, run the command with `--so-far` again. Correct whatever it names while this part's files are still in front of you.

Only then open the next part. Never open two parts' files in one reply, and never a records file in the same reply as a reasons file. Every reply reads your whole context again, so the number of replies sets the cost: put the word lookups of one step into one reply where you can. This is not a limit: if you need more replies, take them."""
t = (TL / S2).read_text(encoding="utf-8"); i = t.index("**Work in few replies.**"); OLDW = t[i:t.index("\n", i)]
i = t.index("**If your context is compacted:**"); OLDC = t[i:t.index("\n\n", i)]
C = """**If your context is compacted:** first re-read this brief whole by its exact path, then your own files, `{{OUT}}\\G{{FIRST}}.json`, `{{OUT}}\\E{{FIRST}}.json` and so on, then go on with the first part that lacks one.
If its G file is not saved, read its reasons file whole again before you save it. If its G file is saved and its E file is not, read its records file whole again before you save it, and leave the G file as it is.
Before you correct an E file you saved earlier, read that part's records file whole again. Nothing else may be used to rebuild. Say in your final message that it happened, and how often."""
port(S2, "BRIEF_RECORD_ACTS.v5.template.md", [
    ("<!-- v4 (R212:", "<!-- v5 (one part finished before the next is opened; M8-Acts-048's story writer named), made by port_v5.py from BRIEF_RECORD_ACTS.v4.template.md sha256 %s -->\n<!-- v4 (R212:" % h(S2), 1),
    (OLDW, W, 1), (OLDC, C, 1), ("A shell wildcard is a glob.", "A shell wildcard is a glob, also in a harmless command such as `wc -c *`.", 1),
    ("The stories were written by the Opus model that ran the work.", "The stories were written by the Opus model that ran the work (claude-opus-5-5); the entry and story of M8-Acts-048 were written later, by its newer version, claude-opus-5-6, from the same records.", 1),
    ("before you go on, and do not change it afterwards.", "before you go on. Once the part's records file is open, do not change it.", 1),
    ("a G file may not be changed after it is saved", "a G file may not be changed once its part's records file is open", 1),
    ("Copy every seam word from the reasons file", "Save every answer file with the Write tool, not from a script, so that its lines end as they should.\n\nCopy every seam word from the reasons file", 1),
    ("Run `python -B SP\\Acts\\fix_pass\\tools\\assemble_record_check_acts_v2.py", "After your last part, without `--so-far`, run `python -B SP\\Acts\\fix_pass\\tools\\assemble_record_check_acts_v3.py", 1)])
port(S3, "build_record_launch_acts_v5.py", [
    ("# v4 (R212, R231:", "# v5 (two-part shares, brief template v5, assembler v3, readers K7 on), made by port_v5.py from build_record_launch_acts_v4.py sha256 %s\n# v4 (R212, R231:" % h(S3), 1),
    ("usage: build_record_launch_acts_v4.py --reader K4..K9 --packet review/record_check/packet_v3", "usage: build_record_launch_acts_v5.py --reader K7..K16 --packet review/record_check/packet_v4", 1),
    ('re.fullmatch(r"K[1-9]", K)', 're.fullmatch(r"K\\d+", K)', 1), ('"BRIEF_RECORD_ACTS.v4.template.md"', '"BRIEF_RECORD_ACTS.v5.template.md"', 1), ("assemble_record_check_acts_v2.py", "assemble_record_check_acts_v3.py", 1),
    ('str(60 + 2 * len(T["ids"]))', 'str(35 + 3 * len(T["ids"]))', 1), ("RUN once at the end, as FINISH says; do not edit", "RUN after each file you save, with --so-far, and once at the end without it, as THE CHECK and FINISH say; do not edit", 1)])
port(S4, "assemble_record_check_acts_v3.py", [
    ('"""v2 (R231:', '"""v3 (--so-far checks what is saved and writes nothing, so a fault is seen while the part is still in front of the reader), made by port_v5.py from assemble_record_check_acts_v2.py sha256 %s.\nv2 (R231:' % h(S4), 1),
    ('("todo", "packet", "dir", "attempt", "out")]; a = ap.parse_args()', '("todo", "packet", "dir", "attempt", "out")]; ap.add_argument("--so-far", action="store_true"); a = ap.parse_args(); left = []', 1),
    ('g, e = load("G%02d.json" % n), load("E%02d.json" % n);', 'half = a.so_far and not (O / ("E%02d.json" % n)).is_file()\n    if half: left.append("E%02d.json" % n)\n    if half and not (O / ("G%02d.json" % n)).is_file(): left.insert(-1, "G%02d.json" % n); continue\n    g, e = load("G%02d.json" % n), {} if half else load("E%02d.json" % n);', 1),
    ('if x.get("grade") != "real" and (not f', 'if x.get("grade") != "real" and not half and (not f', 1), ('    if [x.get("decision_id") for x in e.get("records") or []] != want:', '    if not half and [x.get("decision_id") for x in e.get("records") or []] != want:', 1),
    ('if T["last_part"]:', 'if T["last_part"] and a.so_far and not (O / "L.json").is_file(): left.append("L.json")\nelif T["last_part"]:', 1),
    ("print(\"\\n\".join(bad[:40])); sys.exit(1)", "print(\"\\n\".join(bad[:40])); sys.exit(1)\nif a.so_far: print(\"SO FAR: no fault in what is saved; nothing was written. Still to come: %s\" % (\", \".join(left) or \"nothing: run it once more without --so-far\")); sys.exit(0)", 1),
    ('"Acts/fix_pass/tools/assemble_record_check_acts.py"', '"Acts/fix_pass/tools/assemble_record_check_acts_v3.py"', 1)])
port(S5, "land_record_v3.py", [
    ("# v2: the packet of K4 to K9 is packet_v3,", "# v3: packet_v4 (readers K7 on) and part_windows_v2.py: which parts stand if the reader's context was compacted. record_order_acts.py is no longer run: it read a listing that names a\n# records file as an opening of it and reported a false order fault for K4, K5 and K6 (2026-12-29). Made by port_v5.py from land_record_v2.py sha256 %s\n# v2: the packet of K4 to K9 is packet_v3," % h(S5), 1),
    ('r"RECORD_(K[4-9])(?:_e\\d+)?$"', 'r"RECORD_(K\\d+)(?:_e\\d+)?$"', 1), ('else "packet_v3")', 'else "packet_v4")', 1),
    ('run("order", ["Acts/fix_pass/tools/record_order_acts.py", str(REC), ",".join(str(p["part"]) for p in T["parts"]), str(stage / "order.json")])',
     'run("part_windows", ["Acts/fix_pass/tools/part_windows_v2.py", str(REC), PK, str(OUT), ",".join(["%02d" % p["part"] for p in T["parts"]] + (["L"] if T["last_part"] else [])), str(stage / "part_windows.json"), given[0]])', 1),
    ("[-3:]; print(", "[-4:]; print(", 1)])
S7 = "scan_record_packet.py"
port(S7, "scan_record_packet_v2.py", [('NAME = re.compile(', '# v2 (readers with two digits), made by port_v5.py from scan_record_packet.py sha256 %s\nNAME = re.compile(' % h(S7), 1), ('todo_K\\d\\.json")', 'todo_K\\d+\\.json")', 1)])
port(S6, "part_windows_v2.py", [
    ('"""Which parts of a record-check', '"""v2 (the last file, Q_last.md with L.json, is judged too: give it as the part L), made by port_v5.py from part_windows.py sha256 %s.\nWhich parts of a record-check' % h(S6), 1),
    ("def selftest():", '''def judge_last(res, comp, text, t):     # Q_last.md came back whole in the window in which L.json was last written, after the brief if that window follows a compaction
    seg = lambda x: sum(1 for c in comp if c < x); why = []  # noqa: E731
    def share(f):
        w = {norm(l) for l in text[f].split("\\n") if norm(l)}; got = set().union(*([s & w for u, s in res if u <= t and seg(u) == seg(t)] or [set()])); return round(sum(map(len, got)) / max(1, sum(map(len, w))), 4)
    if not t: return {"part": "L", "stands": False, "why": ["L.json missing"], "measures": {}, "grade_saved": None, "answers_saved": None, "windows": [None, None]}
    m = {"last_file_in_the_answer_window": share("Q_last.md")}
    if m["last_file_in_the_answer_window"] < 0.99: why.append("L.json saved without the whole of Q_last.md in the same window (%.0f%%)" % (100 * m["last_file_in_the_answer_window"]))
    if seg(t) and share("BRIEF") < 0.99: why.append("brief not read again whole after the compaction, before L.json was last saved")
    return {"part": "L", "stands": not why, "why": why, "measures": m, "grade_saved": None, "answers_saved": t, "windows": [None, seg(t)]}


def selftest():''', 1),
    ('print("selftest %d cases, wrong: %s" % (len(T), bad or "none"))', '''Y = {"Q_last.md": L("last"), "BRIEF": br}; q = Y["Q_last.md"]
    U = [("last clean", E((1, q)), [], 2, True), ("last, compacted between", E((1, q)), [1.5], 2, False), ("last, reread with the brief", E((1, q), (1.6, br), (1.7, q)), [1.5], 2, True), ("last, reread without the brief", E((1, q), (1.7, q)), [1.5], 2, False), ("last, half", E((1, half(q, 0))), [], 2, False), ("last missing", E((1, q)), [], None, False)]
    bad += [x[0] for x in U if judge_last(x[1], x[2], Y, x[3])["stands"] != x[4]]; print("selftest %d cases, wrong: %s" % (len(T) + len(U), bad or "none"))''', 1),
    ('    for p in parts.split(","):\n', '''    for p in parts.split(","):
        if p == "L":
            f = Path(od, "L.json"); J.append(judge_last(res, comp, {"Q_last.md": Path(pk, "Q_last.md").read_text(encoding="utf-8"), "BRIEF": Path(br).read_text(encoding="utf-8")}, f.stat().st_mtime if f.exists() else None)); continue
''', 1)])
