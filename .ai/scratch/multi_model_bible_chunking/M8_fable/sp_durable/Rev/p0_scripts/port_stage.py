"""Port SP/Rom/_stage_phase0_rom.py -> SP/Rev/_stage_phase0_rev.py by exact, count-asserted replacements.
Writes the staged copy to scratch only; the orchestrator installs it create-only after review."""
import hashlib
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SRC = SP / "Rom" / "_stage_phase0_rom.py"
SRC_SHA = sys.argv[1]
OUT = Path(__file__).resolve().parent / "_stage_phase0_rev.py"

b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == SRC_SHA, hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")

R = [
    ('"""ROMANS PHASE 0 STAGING - every input derived from source bytes, none carried from another book.\n\n'
     'Ported 2026-12-09 from John/_stage_phase0_john.py 744adf4f5b73 (itself ported from 1Cor/_stage_phase0_1cor.py). Only\n'
     'the book constants, the member pin, the output names and this book\'s notes changed; every earlier amendment is kept.',
     '"""REVELATION PHASE 0 STAGING - every input derived from source bytes, none carried from another book.\n\n'
     'Ported 2026-12-09 from Rom/_stage_phase0_rom.py ' + SRC_SHA[:12] + ' (itself ported from John/_stage_phase0_john.py).\n'
     'Only the book constants, the member pin, the output names and this book\'s notes changed; every earlier amendment is kept.', 1),
    ("Romans is an NT book", "Revelation is an NT book", 1),
    ("The WEB member digest was MEASURED at this staging from the member itself (2026-12-09), exactly as John's was.",
     "The WEB member digest was MEASURED at this staging from the member itself (2026-12-09), exactly as Romans' was.", 1),
    ("Produces, in SP/Rom/:", "Produces, in SP/Rev/:", 1),
    ("  Rom_web.usfm    ", "  Rev_web.usfm    ", 1),
    ("  Rom_web_clean.txt   ", "  Rev_web_clean.txt   ", 1),
    ("  Rom_rp.txt    ", "  Rev_rp.txt    ", 1),
    ("  Rom_sbl.txt   ", "  Rev_sbl.txt   ", 1),
    ("  rom_stage_report.json   ", "  rev_stage_report.json   ", 1),
    ('BOOK = "Rom"\nBANNER = "ROMANS"', 'BOOK = "Rev"\nBANNER = "REVELATION"', 1),
    ('WEB_MEMBER = "75-ROMeng-web.usfm"\nWEB_MEMBER_SHA = "871701dbefcf2937"  # first 16 hex, MEASURED 2026-12-09 at this staging',
     'WEB_MEMBER = "96-REVeng-web.usfm"\nWEB_MEMBER_SHA = "5611fc446010957b"  # first 16 hex, MEASURED 2026-12-09 at this staging', 1),
    ('RP_FILE = G / "byzantine_rp_PRIMARY" / "ROM.csv"\nSBL_FILE = G / "sblgnt_SECONDARY" / "Rom.txt"',
     'RP_FILE = G / "byzantine_rp_PRIMARY" / "REV.csv"\nSBL_FILE = G / "sblgnt_SECONDARY" / "Rev.txt"', 1),
    ("WEB_EMPTY_MARKERS = []\n",
     "# Revelation (2026-12-09): greek_lib.WEB_EMPTY holds no Revelation verse (MEASURED by probe); the machinery is kept\n"
     "# so that an empty marker, if one ever appeared, would fail the equality assert below instead of passing silently.\n"
     "WEB_EMPTY_MARKERS = []\n", 1),
    ("knowingly rather than invisibly. In Romans this matters where an interlocutor's voice is disputed (3:1-8, 7:7-25):\n"
     "    WEB's quotation punctuation is carried, and it never decides a quotation's extent.\"\"\"",
     "knowingly rather than invisibly. In Revelation this matters where a speaker or a speech's end is disputed (for\n"
     "    example 1:8 and 22:6-20): WEB's quotation punctuation is carried, and it never decides a quotation's extent.\"\"\"", 1),
    ('"Rom_sbl.txt. They are apparatus', '"Rev_sbl.txt. They are apparatus', 1),
    ('(SP / "rom_stage_report.json")', '(SP / "rev_stage_report.json")', 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:60], c, n)
    s = s.replace(old, new)
for tok in ("Rom", "ROM", "rom", "John"):
    hits = [ln for ln in s.splitlines() if tok in ln]
    print(tok, len(hits))
    for h in hits:
        print("   ", h.strip()[:140])
compile(s, str(OUT), "exec")
OUT.write_bytes(s.encode("utf-8"))
print("wrote", OUT.name, hashlib.sha256(s.encode("utf-8")).hexdigest())
