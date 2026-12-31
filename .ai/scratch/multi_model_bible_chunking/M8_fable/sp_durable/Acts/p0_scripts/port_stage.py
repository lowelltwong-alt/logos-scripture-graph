"""Port SP/Rom/_stage_phase0_rom.py -> SP/Acts/_stage_phase0_acts.py by exact, count-asserted replacements.
Writes the ported copy beside the output path given; the orchestrator installs it create-only after review.
Acts adds one thing Romans lacked: RP prints Acts 24:7 only in a separate file (ACT24.csv), which greek_lib merges
(RP_MERGED). The separate file is recorded in the stage report with its digest, and the merged and differing sets are
reported from greek_lib, so the layer is visible rather than silent.
usage: python -B port_stage.py <out_path>"""
import hashlib
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SRC = SP / "Rom" / "_stage_phase0_rom.py"
SRC_SHA = "37b270afbcaa588ee704bab489812a0ad628a98d3b9b16defec74bf4bcca9f27"
OUT = Path(sys.argv[1])

b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == SRC_SHA, hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")

R = [
    ('"""ROMANS PHASE 0 STAGING', '"""ACTS PHASE 0 STAGING', 1),
    ("Ported 2026-12-09 from John/_stage_phase0_john.py 744adf4f5b73 (itself ported from 1Cor/_stage_phase0_1cor.py). Only\n"
     "the book constants, the member pin, the output names and this book's notes changed; every earlier amendment is kept.",
     "Ported 2026-12-09 from Rom/_stage_phase0_rom.py 37b270afbcaa (itself ported from John/_stage_phase0_john.py). Only\n"
     "the book constants, the member pin, the output names, this book's notes and the RP separate-file record changed;\n"
     "every earlier amendment is kept.", 1),
    ("Romans is an NT book", "Acts is an NT book", 1),
    ("The WEB member digest was MEASURED at this staging from the member itself (2026-12-09), exactly as John's was.",
     "The WEB member digest was MEASURED at this staging from the member itself (2026-12-09), exactly as Romans' was.", 1),
    ("Produces, in SP/Rom/:", "Produces, in SP/Acts/:", 1),
    ("  Rom_web.usfm    ", "  Acts_web.usfm   ", 1),
    ("  Rom_web_clean.txt   ", "  Acts_web_clean.txt  ", 1),
    ("  Rom_rp.txt    ", "  Acts_rp.txt   ", 1),
    ("  Rom_sbl.txt   ", "  Acts_sbl.txt  ", 1),
    ("  rom_stage_report.json   ", "  acts_stage_report.json  ", 1),
    ('BOOK = "Rom"\nBANNER = "ROMANS"', 'BOOK = "Acts"\nBANNER = "ACTS"', 1),
    ('WEB_MEMBER = "75-ROMeng-web.usfm"\nWEB_MEMBER_SHA = "871701dbefcf2937"  # first 16 hex, MEASURED 2026-12-09 at this staging',
     'WEB_MEMBER = "74-ACTeng-web.usfm"\nWEB_MEMBER_SHA = "dd2c9cab2078ad80"  # first 16 hex, MEASURED 2026-12-09 at this staging', 1),
    ('RP_FILE = G / "byzantine_rp_PRIMARY" / "ROM.csv"\nSBL_FILE = G / "sblgnt_SECONDARY" / "Rom.txt"',
     'RP_FILE = G / "byzantine_rp_PRIMARY" / "ACT.csv"\n'
     '# Acts: RP prints 24:7 only in a separate file, which greek_lib merges where ACT.csv lacks the verse (RP_MERGED).\n'
     'RP_SEP_FILE = G / "byzantine_rp_PRIMARY" / greek_lib_separate_name\n'
     'SBL_FILE = G / "sblgnt_SECONDARY" / "Acts.txt"', 1),
    ("knowingly rather than invisibly. In Romans this matters where an interlocutor's voice is disputed (3:1-8, 7:7-25):\n"
     "    WEB's quotation punctuation is carried, and it never decides a quotation's extent.",
     "knowingly rather than invisibly. In Acts this matters where a speech or a letter is embedded in the narrative and\n"
     "    its end is disputed: WEB's quotation punctuation is carried, and it never decides a quotation's extent.", 1),
    ('"Rom_sbl.txt. They are apparatus', '"Acts_sbl.txt. They are apparatus', 1),
    ('(SP / "rom_stage_report.json")', '(SP / "acts_stage_report.json")', 1),
    # the separate-file record, beside the main RP csv
    ('                       "role": "primary comparison witness (OW-31)", "licence": "Unlicense (EXTRACTED)"},\n',
     '                       "role": "primary comparison witness (OW-31)", "licence": "Unlicense (EXTRACTED)"},\n'
     '            "rp_separate_csv": {"path": RP_SEP_FILE.relative_to(M8).as_posix(), "sha256": sha(RP_SEP_FILE.read_bytes()),\n'
     '                                "role": "RP separate file, merged by greek_lib only where the main file lacks the verse",\n'
     '                                "merged_MEASURED": sorted("%s.%d.%d" % k for k in greek_lib.RP_MERGED if k[0] == BOOK),\n'
     '                                "differs_MEASURED": sorted("%s.%d.%d" % k for k in greek_lib.RP_SEPARATE_DIFFERS\n'
     '                                                           if k[0] == BOOK)},\n', 1),
    # the separate file's name comes from greek_lib itself, never typed twice
    ("import greek_lib  # noqa: E402\n",
     "import greek_lib  # noqa: E402\n", 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:70], c, n)
    s = s.replace(old, new)
# greek_lib is imported after the constants block; RP_SEP_FILE needs its name, so the constant is resolved after import
s = s.replace('RP_SEP_FILE = G / "byzantine_rp_PRIMARY" / greek_lib_separate_name\n', "", 1)
anchor = "import greek_lib  # noqa: E402\n"
assert s.count(anchor) == 1
s = s.replace(anchor, anchor + 'RP_SEP_FILE = G / "byzantine_rp_PRIMARY" / greek_lib.RP_SEPARATE[BOOK]\n', 1)
for tok in ("Rom", "ROM", "rom_", "Romans"):
    hits = [ln for ln in s.splitlines() if tok in ln]
    print(tok, len(hits))
    for h in hits:
        print("   ", h.strip()[:150])
compile(s, str(OUT), "exec")
OUT.write_bytes(s.encode("utf-8"))
print("wrote", OUT, hashlib.sha256(s.encode("utf-8")).hexdigest())
