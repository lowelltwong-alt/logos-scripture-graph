"""Port one Rom/phase0_lanes/BRIEF_<L>.template.md -> scratch tpl_<L>.md: the same token swaps as the builder port,
{{DOXOLOGY}} -> {{SPLIT}}, then count-asserted fact fixes read from fix_<L>.json (a list of [old, new, count],
applied to the SWAPPED text). Prints the residual Romans-fact lines; writes beside this script only.
usage: port_tpl.py <L> [--scan-only]"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
L = sys.argv[1]
SRC = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\phase0_lanes"
           ) / ("BRIEF_%s.template.md" % L)
b = SRC.read_bytes()
assert b"\r" not in b
s = b.decode("utf-8")
s = re.sub(r"(?<![A-Za-z])Romans(?![a-z'])", "Revelation", s)
s = re.sub(r"\bROMANS\b", "REVELATION", s)  # titles; added after C1/C2 were installed with "ROMANS PHASE 0"
s = s.replace("Rom/", "Rev/").replace("ROMLIB", "REVLIB")
s = re.sub(r"(?<![A-Za-z0-9])Rom(?![a-z])", "Rev", s)
s = re.sub(r"(?<![A-Za-z0-9])rom(?![a-z])", "rev", s)
s = re.sub(r"(?<![A-Za-z0-9])ROM(?![A-Z])", "REV", s)
s = s.replace("John's", "Romans'").replace("the John ", "the Romans ").replace("John/", "Rom/")
s = re.sub(r"(?<![A-Za-z0-9])John(?![a-z])", "Rom", s)
s = re.sub(r"(?<![A-Za-z0-9])john(?![a-z])", "rom", s)
s = s.replace("{{DOXOLOGY}}", "{{SPLIT}}")
fx = HERE / ("fix_%s.json" % L)
if fx.exists() and "--scan-only" not in sys.argv:
    for old, new, n in json.loads(fx.read_text(encoding="utf-8")):
        c = s.count(old)
        assert c == n, (old[:80], c, n)
        s = s.replace(old, new)
PAT = (r"John|1Cor|Paul|\b43[03]\b|\b16 chapters|14:2\d|16:2\d|15:3\d|oxolog|SBL_ABSENT|WEB_EMPTY|empty|absent|"
       r"identity|letter|epistle|Rom\b|rom_|Romans|diatrib|Israel|9-11|\b1:1-17|benediction|\(a[0-9]\)|7654")
for n, ln in enumerate(s.splitlines(), 1):
    for m in re.finditer(PAT, ln):
        a = max(0, m.start() - 70)
        print("%4d [%s] ...%s..." % (n, m.group(0), ln[a:m.end() + 70]))
out = HERE / ("tpl_%s.md" % L)
out.write_bytes(s.encode("utf-8"))
print("wrote", out.name, hashlib.sha256(s.encode("utf-8")).hexdigest()[:16], "lines", s.count("\n"))
