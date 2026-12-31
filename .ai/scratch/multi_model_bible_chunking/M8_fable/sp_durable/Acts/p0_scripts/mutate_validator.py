"""Mutation run for the ported Acts strategy validator: each mutant reverts one Acts logic change; its selftest must
go RED. Mutants run from a temp copy; the given file is only read. usage: python -B mutate_validator.py FILE"""
import subprocess
import sys
import tempfile
from pathlib import Path

src = Path(sys.argv[1]).read_text(encoding="utf-8")
MUTANTS = [
    ("order from counts (Romans' rule)", '    order = sorted(ctx["web_verses"])',
     '    order = [(c, v) for c in sorted(ch) for v in range(1, ch[c] + 1)]'),
    ("chapter-count check removed", "    if per != ch:\n", "    if False:\n"),
    ("rp token checked on the WEB face", '"rp": ctx["rp_verses"]', '"rp": ctx["web_verses"]'),
    ("sbl token checked on the RP face", '"sbl": ctx["sbl_verses"]', '"sbl": ctx["rp_verses"]'),
    ("zone kinds back to Romans' two",
     'ZONE_KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs",\n'
     '              "sbl_renumbered")', 'ZONE_KINDS = ("absent_in_sbl", "web_empty_marker")'),
    ("foreign zone ref accepted", r'ZONE_REF = re.compile(r"^Acts\.(\d+)\.(\d+)$")',
     r'ZONE_REF = re.compile(r"^\w+\.(\d+)\.(\d+)$")'),
]
killed = 0
MUTANTS.insert(0, ("CONTROL (unmutated; must stay GREEN)", "def selftest():", "def selftest():"))
for name, old, new in MUTANTS:
    assert src.count(old) == 1, (name, src.count(old))
    if name.startswith("CONTROL"):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "_validate_strategy_acts.py"
            p.write_text(src, encoding="utf-8")
            r = subprocess.run([sys.executable, "-B", str(p), "--selftest"], capture_output=True, text=True,
                               encoding="utf-8", env={"PYTHONUTF8": "1", "SYSTEMROOT": __import__("os").environ.get("SYSTEMROOT", "")})
        print("CONTROL", "GREEN" if r.returncode == 0 else "RED (harness broken)")
        if r.returncode != 0:
            sys.exit(2)
        continue
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "_validate_strategy_acts.py"
        p.write_text(src.replace(old, new, 1), encoding="utf-8")
        r = subprocess.run([sys.executable, "-B", str(p), "--selftest"], capture_output=True, text=True,
                           encoding="utf-8", env={"PYTHONUTF8": "1", "SYSTEMROOT": __import__("os").environ.get("SYSTEMROOT", "")})
    dead = r.returncode != 0
    killed += dead
    print("KILLED" if dead else "SURVIVED", name)
print("%d/%d killed" % (killed, len(MUTANTS) - 1))
sys.exit(0 if killed == len(MUTANTS) - 1 else 1)
