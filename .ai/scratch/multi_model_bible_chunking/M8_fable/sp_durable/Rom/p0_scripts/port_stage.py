"""Port SP/John/_stage_phase0_john.py -> SP/Rom/_stage_phase0_rom.py by exact, count-asserted replacements.
Writes the staged copy to scratch only; the orchestrator installs it create-only after review."""
import hashlib, sys
from pathlib import Path

SP = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\SP")
SRC = SP / "John" / "_stage_phase0_john.py"
SRC_SHA = "744adf4f5b7309a8db58ff2a17733833dc4f686eb71d8e6a6856ab0109443b00"
OUT = Path(__file__).resolve().parent / "_stage_phase0_rom.py"

b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == SRC_SHA, hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")

R = [
    ('"""JOHN PHASE 0 STAGING - every input derived from source bytes, none carried from another book.\n\nPorted 2026-11-04 from 1Cor/_stage_phase0_1cor.py (itself adapted from Dan/_stage_phase0_dan.py). Only the book\nconstants, the member pin, the output names and this book\'s notes changed; every 1Cor amendment is kept.',
     '"""ROMANS PHASE 0 STAGING - every input derived from source bytes, none carried from another book.\n\nPorted 2026-12-09 from John/_stage_phase0_john.py 744adf4f5b73 (itself ported from 1Cor/_stage_phase0_1cor.py). Only\nthe book constants, the member pin, the output names and this book\'s notes changed; every earlier amendment is kept.', 1),
    ("committed Greek substrate (OW-31/OW-35)", "committed Greek substrate (OW-31/OW-35)", 1),
    ("John is an NT book", "Romans is an NT book", 1),
    ("The WEB member digest was MEASURED at this staging from the member itself (2026-11-04), exactly as 1Cor's was.",
     "The WEB member digest was MEASURED at this staging from the member itself (2026-12-09), exactly as John's was.", 1),
    ("Produces, in SP/John/:", "Produces, in SP/Rom/:", 1),
    ("  John_web.usfm   ", "  Rom_web.usfm    ", 1),
    ("  John_web_clean.txt  ", "  Rom_web_clean.txt   ", 1),
    ("  John_rp.txt   ", "  Rom_rp.txt    ", 1),
    ("  John_sbl.txt  ", "  Rom_sbl.txt   ", 1),
    ("  john_stage_report.json  ", "  rom_stage_report.json   ", 1),
    ('BOOK = "John"\nBANNER = "JOHN"', 'BOOK = "Rom"\nBANNER = "ROMANS"', 1),
    ('WEB_MEMBER = "73-JHNeng-web.usfm"\nWEB_MEMBER_SHA = "63b137c56182c894"  # first 16 hex, MEASURED 2026-11-04 at this staging',
     'WEB_MEMBER = "75-ROMeng-web.usfm"\nWEB_MEMBER_SHA = "871701dbefcf2937"  # first 16 hex, MEASURED 2026-12-09 at this staging', 1),
    ('RP_FILE = G / "byzantine_rp_PRIMARY" / "JOH.csv"\nSBL_FILE = G / "sblgnt_SECONDARY" / "John.txt"',
     'RP_FILE = G / "byzantine_rp_PRIMARY" / "ROM.csv"\nSBL_FILE = G / "sblgnt_SECONDARY" / "Rom.txt"', 1),
    ("knowingly rather than invisibly. In John this matters where a speech's end is disputed (3:16-21, 3:31-36): WEB's\n    quotation punctuation is carried, and it never decides a quotation's extent.\"\"\"",
     "knowingly rather than invisibly. In Romans this matters where an interlocutor's voice is disputed (3:1-8, 7:7-25):\n    WEB's quotation punctuation is carried, and it never decides a quotation's extent.\"\"\"", 1),
    ('"John_sbl.txt. They are apparatus', '"Rom_sbl.txt. They are apparatus', 1),
    ('(SP / "john_stage_report.json")', '(SP / "rom_stage_report.json")', 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:60], c, n)
    if n:
        s = s.replace(old, new)
for tok in ("John", "JOHN", "john", "JHN", "JOH"):
    hits = [ln for ln in s.splitlines() if tok in ln]
    print(tok, len(hits))
    for h in hits:
        print("   ", h.strip()[:140])
compile(s, str(OUT), "exec")
OUT.write_bytes(s.encode("utf-8"))
print("wrote", OUT, hashlib.sha256(s.encode("utf-8")).hexdigest())
