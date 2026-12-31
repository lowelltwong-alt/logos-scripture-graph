"""Candidate for Acts/p0_scripts/test_adapter_acts.py after the adapter's numbering pattern learned the underscore
prefix: re-anchor the existing mutant, add a fake-tool line and a check that MT_LAST_VERSE is flagged, and add a mutant
that drops the underscore prefix (the new check must kill it). Every edit asserted to match exactly once.
usage: gen_test_adapter_fix.py OUTFILE"""
import hashlib
import sys
from pathlib import Path

SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\p0_scripts"
           r"\test_adapter_acts.py")
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == "6f039f488c2d9a23404299c4dd7466bd67b5ddfda1156d64c9a3cada20b48ae3"
s = b.decode("utf-8")
EDITS = [
    ('I = "LAST_VERSE"\nJ = "\\u05d0"\n', 'I = "LAST_VERSE"\nL = "MT_LAST_VERSE"\nJ = "\\u05d0"\n'),
    ('    checks.append(("KEEP suppresses its line", "kept identity line" not in r))\n',
     '    checks.append(("an underscore-prefixed numbering name is flagged (MT_LAST_VERSE)", \'L = "MT_LAST_VERSE"\' in r))\n'
     '    checks.append(("KEEP suppresses its line", "kept identity line" not in r))\n'),
    ("    (\"count-vs-number flag removed\", r'|\\bLAST_VERSE\\b|\\bVERSE_COUNT\\b|\\bTOTAL_VERSES\\b', \"\"),\n",
     "    (\"count-vs-number flag removed\", r'|(?:\\b|(?<=_))(?:LAST_VERSE|VERSE_COUNT|TOTAL_VERSES)\\b', \"\"),\n"
     "    (\"underscore prefix dropped\", r'(?:\\b|(?<=_))(?:LAST_VERSE', r'\\b(?:LAST_VERSE'),\n"),
]
for old, new in EDITS:
    assert s.count(old) == 1, "anchor count %d: %r" % (s.count(old), old[:60])
    s = s.replace(old, new)
Path(sys.argv[1]).write_text(s, encoding="utf-8", newline="\n")
compile(s, "test_adapter_acts.py", "exec")
print(hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
