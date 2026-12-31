"""Make Acts' record-check assembler from Mark's, by exact substitutions each found exactly once (Mark's file is read, never written).
usage (from SP): port_assembler.py OUT.py"""
import hashlib, sys
from pathlib import Path
src = Path("Mark/review/assemble_record_check.py"); s = src.read_text(encoding="utf-8"); h = hashlib.sha256(src.read_bytes()).hexdigest()
SUBS = [
    ('"""Check one record-check reader\'s answer files', '"""Acts: made from Mark/review/assemble_record_check.py (sha256 %s) by S/acts_p0/trail1/port_assembler.py. Acts has no opening page in the packet, so there are no page faults to answer.\nCheck one record-check reader\'s answer files' % h),
    ('the list, the Greek words and the opening page are answered too.', 'the list and the Greek words are answered too.'),
    ('"story"); txt = {}; ansh = {}', '"story", "about", "positions", "before_after", "end_review_items"); txt = {}; ansh = {}'),
    ('if T.get("corrected"): WHERE += ("before_after", "positions")\n', ''),
    ('    for k in ("missing_from_list", "page_faults"):\n        if not isinstance(L.get(k), list): bad.append("L.json: %s must be a list" % k)\n', '    if not isinstance(L.get("missing_from_list"), list): bad.append("L.json: missing_from_list must be a list")\n'),
    ('    for x in L.get("page_faults") or []:\n        if sq(x.get("text")) not in sq(txt["Q_last.md"]): bad.append("L.json: a page fault is not quoted word for word: %s" % sq(x.get("text"))[:60])\n', ''),
    ('L.get("missing_from_list") or L.get("page_faults") or any(', 'L.get("missing_from_list") or any('),
    ('"book": "Mark"', '"book": "Acts"'),
    ('for k in ("words", "others", "missing_from_list", "page_faults") if k in L}', 'for k in ("words", "others", "missing_from_list") if k in L}'),
    ('"assembled_by": "assemble_record_check.py"', '"assembled_by": "Acts/fix_pass/tools/assemble_record_check_acts.py"'),
]
for old, new in SUBS:
    n = s.count(old); assert n == 1, (n, old[:60]); s = s.replace(old, new)
assert "page_fault" not in s and "Mark" not in s.split('"""', 2)[2], "a Mark-only piece is left"
Path(sys.argv[1]).write_bytes(s.encode("utf-8")); print("written", len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12])
