"""Residual load per lane with an empty spec, read-only: the installed adapter's adapt() is run in memory with a fake
spec module; ROM_TOOLS is the real Rom/tools (read only); nothing is staged or installed.
Ported 2026-12-09 from Rom/p0_scripts/size_residuals.py (Romans' kinds re-aimed at Revelation's residual classes)."""
import collections
import hashlib
import json
import sys
import types
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
AD = SP / "Rev" / "tools" / "_adapt_tools_rev.py"
LANES = {
    "T2": ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
           "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
           "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py"],
    "T1": ["citation_sweep.py", "_test_tools_rev.py"],
    "T3": ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_rev.py"],
}
RENAME = {"_test_tools_rev.py": "_test_tools_rom.py", "_test_marks_tools_rev.py": "_test_marks_tools_rom.py"}
sys.stdout.reconfigure(encoding="utf-8")


def tree():
    return hashlib.sha256(b"".join(p.read_bytes() for t in ("Rev", "Rom")
                                   for p in sorted((SP / t / "tools").glob("*")) if p.is_file())).hexdigest()


before = tree()
out = {}
for lane, tools in LANES.items():
    spec = types.ModuleType("_adapt_tools_rev_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = tools, {}, {}
    sys.modules["_adapt_tools_rev_spec"] = spec
    mod = types.ModuleType("ad")
    mod.__file__ = str(AD)
    exec(compile(AD.read_text(encoding="utf-8"), str(AD), "exec"), mod.__dict__)
    mod.RENAME = {k: v for k, v in RENAME.items() if k in tools}
    per, kinds = {}, collections.Counter()
    for t in tools:
        src, res = mod.adapt(t)
        compile(src, t, "exec")
        per[t] = len(res)
        for r in res:
            line = r.split(": ", 1)[1] if ": " in r else r
            for kind, pat in (("NO SUCH VERSE", "NO SUCH VERSE"), ("SBL FACE", "NOT ON THE SBLGNT"),
                              ("identity", "dentit"), ("Romans token", "Rom"), ("doxology/14:2x/16:2x", None),
                              ("John", "John"), ("1Cor", "Cor")):
                if pat and pat in line:
                    kinds[kind] += 1
                    break
                if pat is None and any(x in line for x in ("oxolog", "14:2", "16:2", "SBL_ABSENT", "WEB_EMPTY")):
                    kinds[kind] += 1
                    break
            else:
                kinds["other"] += 1
    out[lane] = {"total": sum(per.values()), "per_tool": per, "kinds": dict(kinds)}
after = tree()
print(json.dumps({"lanes": out, "rev_and_rom_tools_unchanged": before == after}, indent=1))
