"""Make the lean record-check brief (R206) from Acts/fix_pass/tools/BRIEF_RECORD_ACTS.template.md by exact substitutions, each found exactly once.
The lean form: few files, each read once and whole; all grades in one write; the records file opened once; aim for under 10 calls. No Q_marks.md.
usage (from SP): port_lean.py OUT.md"""
import hashlib, re, sys
from pathlib import Path
src = Path("Acts/fix_pass/tools/BRIEF_RECORD_ACTS.template.md"); s = src.read_text(encoding="utf-8"); h = hashlib.sha256(src.read_bytes()).hexdigest()
LEAN = """**Work lean.** Read each of your two files once, whole, in one call each (if a tool cuts a file short, read the rest by line range at once). Save all your grades in one write, then open
the records file once, then save all your record verdicts in one write, then run the assembler. Aim for under 10 tool calls in all, word lookups included: use the lookup only where a claim
cannot be settled from the verses in your files. If you need several lookups, one script of your own may run them in one call and save their output under `{{OUT}}\\work\\`, which you then read once.

**Work through your part, {{FIRST}}."""
SUBS = [("**First** read `Q_marks.md`, the table of every first mark.\n\n**Then work through your {{N_PARTS}} parts, {{FIRST}} to {{LAST}}, in order.", LEAN),
        ("look through every line of that passage's records and `Q_marks.md` before you accept it.", "look through every line of that passage's records, its table of first marks included, before you accept it.")]
for old, new in SUBS:
    n = s.count(old); assert n == 1, (n, old[:70]); s = s.replace(old, new)
assert "Q_marks" not in s.split("-->", 1)[1], "a Q_marks mention is left"
s = s.replace("-->", "--> <!-- lean form (R206) made from BRIEF_RECORD_ACTS.template.md sha256 %s by Acts/fix_pass/tools/port_lean.py -->" % h, 1)
assert "\r" not in s; Path(sys.argv[1]).write_bytes(s.encode("utf-8")); print("written", len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12], "slots", sorted(set(re.findall(r"\{\{[A-Z_0-9]+\}\}", s))))
