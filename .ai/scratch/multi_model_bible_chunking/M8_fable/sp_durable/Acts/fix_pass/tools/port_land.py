"""Port record_order.py (Mark) to a list of parts, and land_record.py (Acts) to packet_v3 with the order check added. Exact, counted replacements; create-only.
usage (from SP): port_land.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); H = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
def port(src, dst, note, reps):
    raw = Path(src).read_bytes(); t = raw.replace(b"\r\n", b"\n").decode("utf-8")
    for old, new in reps: assert t.count(old) == 1, (src, t.count(old), old[:70]); t = t.replace(old, new)
    t = "# %s; made by port_land.py from %s sha256 %s\n" % (note, src, H(raw)) + t; p = out / dst; assert not p.exists(); p.write_bytes(t.encode("utf-8")); print(dst, H(t.encode("utf-8"))[:12])
port("Mark/review/record_order.py", "record_order_acts.py", "Acts: the parts are given as a list, because the parts of a share need not be consecutive", [
    ("usage: record_order.py TRANSCRIPT.jsonl FIRST LAST [OUT.json]", "usage: record_order_acts.py TRANSCRIPT.jsonl PART,PART,... [OUT.json]"),
    ("def judge(C, a, b):", "def judge(C, parts):"), ("for n in range(a, b + 1):", "for n in parts:"),
    ('judge(calls("\\n".join(L)), 1, 1)[0]', 'judge(calls("\\n".join(L)), [1])[0]'),
    ('int(sys.argv[2]), int(sys.argv[3])); good', '[int(x) for x in sys.argv[2].split(",")]); good'),
    ("if len(sys.argv) > 4: open(sys.argv[4],", "if len(sys.argv) > 3: open(sys.argv[3],")])
port("Acts/fix_pass/tools/land_record.py", "land_record_v2.py", "v2: the packet of K4 to K9 is packet_v3, and the order check (grades saved before the records were opened) runs too", [
    ('"packet"); T = json', '"packet_v3"); T = json'), ('re.match(r"RECORD_([KP]\\d)", lane)', 're.match(r"RECORD_(K[4-9])(?:_e\\d+)?$", lane)'),
    ('ans = sorted(OUT.glob("[GE]', 'run("order", ["Acts/fix_pass/tools/record_order_acts.py", str(REC), ",".join(str(p["part"]) for p in T["parts"]), str(stage / "order.json")])\nans = sorted(OUT.glob("[GE]')])
