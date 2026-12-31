"""Port the record-check tools to R212 (six shares; title, main rival and who held what printed for every passage of a part) and R231/R235 (claude-sonnet-5-6).
Every replacement must match exactly once (or the stated number of times). Writes new files into OUT, create-only.   usage (from SP): port_v4.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); TL = Path("Acts/fix_pass/tools")
def port(src, dst, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:80]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(); p.write_bytes(t.encode("utf-8")); print(dst, hashlib.sha256(t.encode("utf-8")).hexdigest()[:12]); return hashlib.sha256(b).hexdigest()
h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
S1, S2, S3, S4 = "mk_record_packet_acts_v2.py", "BRIEF_RECORD_ACTS.v3.template.md", "build_record_launch_acts_v3.py", "assemble_record_check_acts.py"
port(S1, "mk_record_packet_acts_v3.py", [
    ("# v2 (R209), made by port_v2.py", "# v3 (R212: six shares; a passage without an entry prints its title and who held what; a row given with --own-part gets a part of its own after the others, so\n# no part is renumbered; the share with Q_last.md is the last one and may carry --reserve characters for parts still to come), made by port_v4.py from\n# mk_record_packet_acts_v2.py sha256 %s\n# v2 (R209), made by port_v2.py" % h(S1), 1),
    ('ap.add_argument("--first-reader", type=int, required=True); a = ap.parse_args()', 'ap.add_argument("--first-reader", type=int, required=True)\nap.add_argument("--reserve", type=int, default=0); ap.add_argument("--entries", type=int, default=137); ap.add_argument("--own-part", action="append", default=[]); a = ap.parse_args()', 1),
    ("assert len(R) == 154 and len(E) == 137, (len(R), len(E))", "assert len(R) == 154 and len(E) == a.entries and all(k in E for k in a.own_part), (len(R), len(E))", 1),
    ('todo = [r["decision_id"] for r in R if r["decision_id"] in E or r["decision_id"] in sample];', 'todo = [r["decision_id"] for r in R if (r["decision_id"] in E or r["decision_id"] in sample) and r["decision_id"] not in a.own_part]; CH = [todo[j:j + a.per] for j in range(0, len(todo), a.per)] + [[k] for k in a.own_part];', 1),
    ("for j in range(0, len(todo), a.per):\n    ks = todo[j:j + a.per]; n = j // a.per + 1; want = set()", "for n, ks in enumerate(CH, 1):\n    want = set()", 1),
    ("        if k not in E: continue\n        e = E[k]; o += [", "        if k not in E:   # R212: its title and who held what, for information (it has step 1 only)\n            r = BY[k]; o += [\"## %s, Acts %s-%s (not on the list of hard decisions: no entry, no story)\" % (k, t(A(r)), t(B(r))), \"\", \"- About: %s\" % r[\"literature_type_guess\"], \"- Main rival: \\\"The best rival, and why it lost\\\" in this part's reasons file\", \"\", \"First marks, each made before the reader was shown our rows:\", \"\"] + marks(k) + [\"\", own_row(\"F\", k), \"\", own_row(\"S\", k), \"\"]; continue\n        e = E[k]; o += [", 1),
    ('items = [(sum(size[f] for f in p["files"]), p["part"]) for p in parts] + [(size["Q_last.md"], 0)]', 'items = [(sum(size[f] for f in p["files"]), p["part"]) for p in parts] + [(size["Q_last.md"] + a.reserve, 0)]', 1),
    ("ob = sorted(range(R), key=lambda b: min(k or 999 for _, k in bins[b]))", "ob = sorted(range(R), key=lambda b: (any(k == 0 for _, k in bins[b]), min(k or 999 for _, k in bins[b])))", 1),
    ('print("decisions", len(todo), ', 'print("decisions", sum(map(len, CH)), ', 1)])
port(S2, "BRIEF_RECORD_ACTS.v4.template.md", [
    ("<!-- v3 (after R209: few replies)", "<!-- v4 (R212: what a passage without an entry prints; the model comes from the builder), made by port_v4.py from BRIEF_RECORD_ACTS.v3.template.md sha256 %s -->\n<!-- v3 (after R209: few replies)" % h(S2), 1),
    ("are a fixed-rule tenth of the ones that were not hard: they have step 1 only.", "are a fixed-rule tenth of the ones that were not hard: they have step 1 only. What the two readers held on them is printed in the records file for your information.", 1),
    ("Run `python -B SP\\Acts\\fix_pass\\tools\\assemble_record_check_acts.py --todo", "Run `python -B SP\\Acts\\fix_pass\\tools\\assemble_record_check_acts_v2.py --todo", 1)])
port(S3, "build_record_launch_acts_v4.py", [
    ("# v3 (few replies), made by port_v3.py", "# v4 (R212, R231: claude-sonnet-5-6; readers K4 to K9), made by port_v4.py from build_record_launch_acts_v3.py sha256 %s\n# v3 (few replies), made by port_v3.py" % h(S3), 1),
    ("Role reader; model claude-sonnet-5-5.", "Role reader; model claude-sonnet-5-6.", 1), ("usage: build_record_launch_acts_v3.py --reader K4..K8 --packet review/record_check/packet_v2", "usage: build_record_launch_acts_v4.py --reader K4..K9 --packet review/record_check/packet_v3", 1),
    ("SP = B.SP; MODEL = lmc.SONNET;", 'SP = B.SP; MODEL = "claude-sonnet-5-6";', 1), ('TEMPLATE = "BRIEF_RECORD_ACTS.v3.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v4.template.md"', 1), ('ASM = "Acts/fix_pass/tools/assemble_record_check_acts.py"', 'ASM = "Acts/fix_pass/tools/assemble_record_check_acts_v2.py"', 1),
    ("    m2 = B.OTHER_BOOK.search(body)\n", "    # 2026-12-29: the first dry run of v4 still told the reader to run the v1 assembler, which writes another model's name; the pin table alone did not show it.\n    ran = set(re.findall(r\"python -B SP(\\\\[\\w\\\\.]+\\.py)\", body)); pinned = {\"\\\\\" + p[0].replace(\"/\", \"\\\\\") for p in PINS}\n    if not ran or ran - pinned: raise SystemExit(\"REFUSED: the brief runs a program it does not pin: %s\" % (sorted(ran - pinned) or \"none named\"))\n    m2 = B.OTHER_BOOK.search(body)\n", 1)])
port(S4, "assemble_record_check_acts_v2.py", [
    ('"""Acts: made from Mark/', '"""v2 (R231: reviewer_model claude-sonnet-5-6), made by port_v4.py from assemble_record_check_acts.py sha256 %s.\nActs: made from Mark/' % h(S4), 1), ('MODEL = "claude-sonnet-5-5"', 'MODEL = "claude-sonnet-5-6"', 1)])
