"""Port SP/Rom/phase0_lanes/build_launch.py -> Rev: token swaps (current book Rom -> Rev first, then predecessor
John -> Rom), count-asserted line-range and fact fixes, then the hand-written Revelation blocks (docstring, zone
sentences, witness face, libraries) from blk_doc.txt and blk_zone.txt. Writes the result beside this script only.
usage: port_build_launch.py <expected sha256 of the Romans builder>"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\phase0_lanes"
           r"\build_launch.py")
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == sys.argv[1], hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")

# ---- step a: the current book, Romans -> Revelation ----
s = re.sub(r"(?<![A-Za-z])Romans(?![a-z'])", "Revelation", s)
s = s.replace("Rom/", "Rev/").replace("ROMLIB", "REVLIB")
s = re.sub(r"(?<![A-Za-z0-9])Rom(?![a-z])", "Rev", s)
s = re.sub(r"(?<![A-Za-z0-9])rom(?![a-z])", "rev", s)
s = re.sub(r"(?<![A-Za-z0-9])ROM(?![A-Z])", "REV", s)
# ---- step b: the predecessor, John -> Romans ----
s = s.replace("John's", "Romans'").replace("the John ", "the Romans ").replace("John/", "Rom/")
s = re.sub(r"(?<![A-Za-z0-9])John(?![a-z])", "Rom", s)
s = re.sub(r"(?<![A-Za-z0-9])john(?![a-z])", "rom", s)

Q3 = '"' * 3
FIX = [
    ('"READ ONLY - NEVER RUN; lines 40-60, 300-345, 395-420 and 495-510 only"',
     '"READ ONLY - NEVER RUN; lines 44-55, 320-420, 565-580, 735-760 and 795-820 only"', 1),
    ('"READ lines 202-227 only"', '"READ lines 210-242 only"', 1),
    ('"READ lines 43-104 only"', '"READ lines 45-109 only"', 1),
    ('"READ lines 24-104 and 228-242 only"', '"READ lines 25-109 and 243-257 only"', 1),
    ('"READ lines 1-87; lines 88-227 only as needed"', '"READ lines 1-108; lines 109-253 only as needed"', 1),
    ('hardness_batch_02.json", "READ lines 279-311 only', 'hardness_batch_04.json", "READ lines 258-290 only', 3),
    ("(Paul's \\\nletter to the Revelation, in Greek with a public-domain English translation)",
     "(the Apocalypse, \\\nthe book of Revelation, in Greek with a public-domain English translation)", 1),
    ("the 14:24-26 and 16:25 zones", "the 12:18 and 13:1 zones", 2),  # LIBS (replaced below) and REVLIB_USE
    ("(WEB face, equal to RP verse for verse; SBLGNT lacks 14:24-26)",
     "(WEB face, equal to RP verse for verse; SBLGNT also prints 12:18)", 1),
    ("765481833964", "436798171448", 1),
    ('"the reconciled strategy (a2)"', '"the reconciled, accepted strategy"', 1),
    ("\"the reconciled strategy's plan (a2)\"", "\"the reconciled, accepted strategy's plan\"", 1),
    ("the BINDING Revelation strategy (a3): ", "the BINDING Revelation strategy (accepted): ", 1),
    ("the Revelation strategy plan (a3): ", "the Revelation strategy plan (accepted): ", 1),
    # The swaps turned the OW-36 list into "1 Corinthians, Rom, Revelation, Revelation"; caught at the D gate, unlaunched.
    ("six books: 1 Corinthians, Rom, Revelation, Revelation, Hebrews and Matthew.",
     "six books: 1 Corinthians, John, Romans, Revelation, Hebrews and Matthew.", 1),
    (Q3 + "\nWORK = ", Q3 + "\n" + (HERE / "blk_guard.txt").read_text(encoding="utf-8") + "WORK = ", 1),
]
for old, new, n in FIX:
    c = s.count(old)
    assert c == n, (old[:70], c, n)
    s = s.replace(old, new)

doc_new = (HERE / "blk_doc.txt").read_text(encoding="utf-8").rstrip("\n")
i = s.index('"""Build one Revelation Phase 0 lane')
j = s.index('"""\nimport argparse') + 3
s = s[:i] + doc_new + s[j:]
zone_new = (HERE / "blk_zone.txt").read_text(encoding="utf-8")
k = s.index("def _zone_text():")
m = s.index('SOURCE = "READ ONLY')
s = s[:k] + zone_new + s[m:]

compile(s, "build_launch.py", "exec")
for pat in ("John", "1Cor", r"\b43[03]\b", r"14:2\d", r"16:2\d", "oxolog", "Paul", r"\(a[123]\)", "DOXOLOGY", "Rom"):
    hits = [(n, ln.strip()[:150]) for n, ln in enumerate(s.splitlines(), 1) if re.search(pat, ln)]
    print("%-12s %d" % (pat, len(hits)))
    for n, h in hits[:12]:
        print("    %4d %s" % (n, h))
out = HERE / "build_launch.py"
out.write_bytes(s.encode("utf-8"))
print("wrote", hashlib.sha256(s.encode("utf-8")).hexdigest())
