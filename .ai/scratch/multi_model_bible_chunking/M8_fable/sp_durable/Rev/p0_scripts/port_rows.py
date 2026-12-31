"""Port one Rom/phase0_lanes recorder file -> Rev: the same token swaps as port_build_launch.py (current book
Rom -> Rev first, then predecessor John -> Rom), then count-asserted per-file fact fixes. Writes beside this script.
usage: port_rows.py <file name> <expected sha256 of the Romans file>"""
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = sys.argv[1]
SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\phase0_lanes") / NAME
b = SRC.read_bytes()
assert hashlib.sha256(b).hexdigest() == sys.argv[2], hashlib.sha256(b).hexdigest()
s = b.decode("utf-8")

PRE = {  # applied before the swaps, on the Romans text
    "append_launch_row.py": [
        ("Ported 2026-12-09 from John/phase0_lanes/append_launch_row.py (itself from 1Cor's); only the book constants, "
         "the lane descriptions and the\nscratch path changed.",
         "Ported 2026-12-09 from Rom/phase0_lanes/append_launch_row.py (itself from John's and 1Cor's); only the book "
         "constants, the lane\ndescriptions and the scratch path changed.", 1),
        ("--lane D|T2|T1|T3|S|C1|C2|K1|K2 ", "--lane D|T2|T1|T3|S|C1|C2|T4|W0|K1|K2 ", 1),
        ("(zero ref offset but not identity: 14:24-26 absent in SBLGNT, \"\n          \"the empty WEB marker 16:25; ",
         "(zero ref offset but not identity: SBLGNT prints 12:18 as its own \"\n          \"verse and opens 13:1 with "
         "the remainder of WEB/RP 13:1; ", 1),
        ("(resolving every identity line for Romans' non-identity numbering)",
         "(resolving every identity line for Revelation's non-identity numbering)", 1),
        ("fourteen John tools", "fourteen Romans tools", 1),
        ("the 14:24-26 and \"\n           \"16:25 zones honoured", "the 12:18 and \"\n           \"13:1 zones honoured", 1),
        ("with 14:24-26 absent from SBLGNT;", "with SBLGNT's extra verse 12:18 and its split 13:1;", 1),
        ("the part validator with the Romans §10 arms C1-C10 and its must-fail",
         "the part validator with the Revelation §10 arms and its must-fail", 1),
        ("765481833964\\scratchpad\\rom_p0", "436798171448\\scratchpad\\rev_p0", 1),
    ],
    "append_landing_row.py": [
        ("Ported 2026-12-09 from John/phase0_lanes/append_landing_row.py (itself from 1Cor's and Daniel's); only the\n"
         "book constants changed.",
         "Ported 2026-12-09 from Rom/phase0_lanes/append_landing_row.py (itself from John's, 1Cor's and Daniel's);\n"
         "only the book constants changed.", 1),
    ],
    "_test_append_launch_row_entries.py": [
        ("Ported 2026-12-09 from John/phase0_lanes/; only the producer anchor's book name changed.",
         "Ported 2026-12-09 from Rom/phase0_lanes/ (itself from John's); only the producer anchor's book name changed.",
         1),
    ],
}
for old, new, n in PRE[NAME]:
    c = s.count(old)
    assert c == n, (old[:70], c, n)
    s = s.replace(old, new)
# Protect the two predecessor names written above from the swaps.
s = s.replace("from Rom/phase0_lanes/", "@@PRED@@")

s = re.sub(r"(?<![A-Za-z])Romans(?![a-z'])", "Revelation", s)
s = s.replace("Rom/", "Rev/").replace("ROMLIB", "REVLIB")
s = re.sub(r"(?<![A-Za-z0-9])Rom(?![a-z])", "Rev", s)
s = re.sub(r"(?<![A-Za-z0-9])rom(?![a-z])", "rev", s)
s = re.sub(r"(?<![A-Za-z0-9])ROM(?![A-Z])", "REV", s)
s = s.replace("John's", "Romans'").replace("the John ", "the Romans ").replace("John/", "Rom/")
s = re.sub(r"(?<![A-Za-z0-9])John(?![a-z])", "Rom", s)
s = re.sub(r"(?<![A-Za-z0-9])john(?![a-z])", "rom", s)
s = s.replace("@@PRED@@", "from Rom/phase0_lanes/")
# The predecessor-of-predecessor named in the provenance line was "John's" (now swapped to "Romans'"): restore it.
s = s.replace("(itself from Romans' and 1Cor's)", "(itself from John's and 1Cor's)")
s = s.replace("(itself from Romans', 1Cor's and Daniel's)", "(itself from John's, 1Cor's and Daniel's)")
s = s.replace("(itself from Romans'); only the producer", "(itself from John's); only the producer")

compile(s, NAME, "exec")
for pat in ("John", "1Cor", r"\b43[03]\b", r"14:2\d", r"16:2\d", "oxolog", "Rom", "rom_", "7654"):
    hits = [(n, ln.strip()[:140]) for n, ln in enumerate(s.splitlines(), 1) if re.search(pat, ln)]
    if hits:
        print("%-10s %d" % (pat, len(hits)))
        for n, h in hits[:8]:
            print("    %4d %s" % (n, h))
out = HERE / NAME
out.write_bytes(s.encode("utf-8"))
print("wrote", NAME, hashlib.sha256(s.encode("utf-8")).hexdigest(), "CR", s.count("\r"))
