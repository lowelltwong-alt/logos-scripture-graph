"""Make build_record_launch_acts_pilot.py (R206: one small measured share, the lean form) from Acts/fix_pass/tools/build_record_launch_acts.py by exact substitutions,
each found exactly once. The pilot reader is P1; its packet is review/record_check/pilot_P1 (mk_pilot.py); its template is BRIEF_RECORD_ACTS_LEAN.template.md (port_lean.py).
usage (from SP): port_pilot.py OUT.py"""
import hashlib, sys
from pathlib import Path
src = Path("Acts/fix_pass/tools/build_record_launch_acts.py"); s = src.read_text(encoding="utf-8"); h = hashlib.sha256(src.read_bytes()).hexdigest()
SUBS = [
 ('"""Build one record-check reader\'s brief', '"""PILOT (R206; made by port_pilot.py from build_record_launch_acts.py sha256 %s): one small measured share in the lean form.\nBuild one record-check reader\'s brief' % h),
 ('usage: build_record_launch_acts.py --reader K1..K9 --packet REL', 'usage: build_record_launch_acts_pilot.py --reader P1 --packet review/record_check/pilot_P1'),
 ('assert re.fullmatch(r"K[1-9]", K), K', 'assert K == "P1", K'),
 ('TEMPLATE = "BRIEF_RECORD_ACTS.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS_LEAN.template.md"'),
 ('SHARE = "**Your share.** The record is read by %d fresh readers. You are %s, with parts %02d to %02d: %d hard decisions%s. Do not open any other part.\\n\\n" % (T["readers"], K, p1, p2, n_dec, " and %d others" % len(T["sample"]) if T["sample"] else "")',
  'assert (T["readers"], p1, p2, T["sample"], T["last_part"]) == (1, 1, 1, [], False), "REFUSED: the pilot is part 01 alone"\nSHARE = "**Your share.** You are %s, a fresh reader of part %02d alone: %d hard decisions. Your work is also measured, to price the rest of the record check. Do not open any other part.\\n\\n" % (K, p1, n_dec)'),
 ('order = ["Q_marks.md"] + [f for p in T["parts"] for f in p["files"]]', 'order = [f for p in T["parts"] for f in p["files"]]'),
 ('"READ whole, in this order"', '"READ whole, once, in one call, in this order"'),
 ('"{{N_PARTS}}": str(len(T["parts"])), ', ''),
 ('"{{CALLS}}": str(60 + 2 * len(T["ids"]))', '"{{CALLS}}": "15 (aim for under 10)"'),
]
for old, new in SUBS:
    n = s.count(old); assert n == 1, (n, old[:80]); s = s.replace(old, new)
assert "\r" not in s; Path(sys.argv[1]).write_bytes(s.encode("utf-8")); print("written", len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12])
