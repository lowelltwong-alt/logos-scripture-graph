"""Residual load per lane with an empty spec, read-only: the installed adapter's adapt() is run in memory with a fake
spec module; JOHN_TOOLS is the real John/tools (read only); nothing is staged or installed."""
import collections, hashlib, json, sys, types
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
AD = SP / "Rom" / "tools" / "_adapt_tools_rom.py"
LANES = {
    "T2": ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
           "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
           "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py"],
    "T1": ["citation_sweep.py", "_test_tools_rom.py"],
    "T3": ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_rom.py"],
}
RENAME = {"_test_tools_rom.py": "_test_tools_john.py", "_test_marks_tools_rom.py": "_test_marks_tools_john.py"}
sys.stdout.reconfigure(encoding="utf-8")
before = hashlib.sha256(b"".join(p.read_bytes() for p in sorted((SP / "Rom" / "tools").glob("*")) if p.is_file())).hexdigest()
out = {}
for lane, tools in LANES.items():
    spec = types.ModuleType("_adapt_tools_rom_spec")
    spec.TOOLS, spec.SUBS, spec.KEEP = tools, {}, {}
    sys.modules["_adapt_tools_rom_spec"] = spec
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
                              ("identity", "dentit"), ("John", "John"), ("1Cor", "Cor"), ("Hebrew/Dan/Ezek", None)):
                if pat and pat in line:
                    kinds[kind] += 1
                    break
            else:
                kinds["other"] += 1
    out[lane] = {"total": sum(per.values()), "per_tool": per, "kinds": dict(kinds)}
after = hashlib.sha256(b"".join(p.read_bytes() for p in sorted((SP / "Rom" / "tools").glob("*")) if p.is_file())).hexdigest()
print(json.dumps({"lanes": out, "rom_tools_unchanged": before == after}, indent=1))
