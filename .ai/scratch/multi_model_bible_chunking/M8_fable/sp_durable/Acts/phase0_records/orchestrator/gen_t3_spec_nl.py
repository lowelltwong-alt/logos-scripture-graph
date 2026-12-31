"""Candidate t3 spec after Romans fixed the two CRLF writes upstream: drop the orchestrator's two newline SUBS (their
anchors no longer exist in the source) and say why. Then stage t3 through the INSTALLED adapter with the candidate spec
and report, per tool, whether the staged bytes equal the installed tool.
usage: gen_t3_spec_nl.py OUTDIR"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
T = SP / "Acts" / "tools"
SPEC = T / "_adapt_tools_acts_spec_t3.py"
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
b = SPEC.read_bytes()
assert hashlib.sha256(b).hexdigest() == "1a6ad19205d60807bd2d160f6b0ff8f30424eefed2a1c062b50e8de63ef9136e"
s = b.decode("utf-8")
START = "# Orchestrator amendment 2026-12-09 (after T3F): two text-mode writes emitted CRLF on Windows"
END = "     '        newline=\"\\\\n\")',\n     1),\n]\n"
assert s.count(START) == 1 and s.count(END) == 1, (s.count(START), s.count(END))
i, j = s.index(START), s.index(END) + len(END)
assert i < j and s[j:].strip() == "", "something follows the amendment block"
NEW = ("# Orchestrator amendment 2026-12-09 (after T3F), withdrawn the same day: Romans fixed both CRLF writes upstream\n"
       "# (Rom/tools/run_validator_suite.py 9c3f207fdda4..., Rom/tools/_test_marks_tools_rom.py 5c0cf932a0f8...), so the\n"
       "# two newline SUBS no longer have anchors and the source's own newline=\"\\n\" carries through (E-73).\n")
cand = s[:i] + NEW
(OUT / "_adapt_tools_acts_spec_t3.py").write_text(cand, encoding="utf-8", newline="\n")
compile(cand, "spec_t3", "exec")
stage = OUT / "stage_t3"
r = subprocess.run([sys.executable, "-B", str(T / "_adapt_tools_acts.py"), "--stage", str(stage), "--extra-spec",
                    str(OUT / "_adapt_tools_acts_spec_t3.py")], cwd=str(SP), capture_output=True, text=True,
                   encoding="utf-8")
assert r.returncode == 0, r.stderr[-400:]
rep = json.loads(r.stdout)
same = {n: (stage / n).read_bytes() == (T / n).read_bytes() for n in rep["tools"]}
print(json.dumps({"spec_candidate": hashlib.sha256((OUT / "_adapt_tools_acts_spec_t3.py").read_bytes()).hexdigest(),
                  "residual_count": rep["residual_count"], "residual": rep["residual"], "byte_equal_installed": same,
                  "staged_sha256": {n: rep["tools"][n]["sha256"] for n in rep["tools"]}}, indent=1))
