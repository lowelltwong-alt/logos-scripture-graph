"""MEASURE the Acts adapter's residual load with an EMPTY spec over the fourteen Romans port candidates, in memory.

Nothing is staged or written: the adapter source is exec'd as a module with a fake, empty `_adapt_tools_acts_spec`
injected, and only its adapt() is called (pass 1 + residual scan). Prints per-tool counts, counts by kind, and whether
each adapted source compiles. usage: python -B measure_empty_spec.py
"""
import json
import re
import sys
import types
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
ADAPTER = SP / "Acts" / "tools" / "_adapt_tools_acts.py"
CANDIDATES = ["check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py",
              "check_register.py", "check_role_tokens.py", "check_tiling.py", "check_placeholders.py",
              "check_brief_vs_suite.py", "ngram7.py", "_punct_boundary_sweep.py", "check_atomic_isolation.py",
              "sweep.py", "_audit_book_token_transform.py"]
KINDS = [  # first match wins; the order is most specific first
    ("NO SUCH VERSE", re.compile(r": NO SUCH VERSE ")),
    ("NOT ON THE WEB FACE", re.compile(r": NOT ON THE WEB FACE ")),
    ("NOT ON THE SBLGNT FACE", re.compile(r": NOT ON THE SBLGNT FACE ")),
    ("a Romans token", re.compile(r"(?<![A-Za-z0-9])(?:Rom|ROM|rom)(?![a-zA-Z])|rom_lib|rom_p0|Romans|ROMANS")),
    ("a Romans fact", re.compile(r"\b43[03]\b|\b16 chapters|\b14:2[456]\b|\b16:2[05]\b|[Dd]oxolog")),
    ("a John token or fact", re.compile(r"(?<![A-Za-z0-9])(?:John|JOHN|john)(?![a-z])|john_lib|\bJHN\b|\bJOH\b"
                                        r"|\b87[89]\b|\b21 chapters|\b5:4\b|\b7:53\b|\b8:11\b|[Pp]ericope|\bPA\b"
                                        r"|PA\.csv|[⟦⟧]")),
    ("1Cor", re.compile(r"(?<![A-Za-z0-9])(?:1Cor|1COR|1cor)(?![a-z])|cor_lib|cor_p0|\b437\b")),
    ("a numbering claim", re.compile(r"[Ii]dentit|\bLAST_VERSE\b|\bVERSE_COUNT\b|\bTOTAL_VERSES\b")),
    ("Daniel/Ezekiel/Hebrew", re.compile(r"Daniel|DANIEL|[Dd]an(?![a-z])|DAN(?![A-Z])|[Ee]zek|EZEK|[Aa]ramaic|OSHB"
                                         r"|[Oo]shb|\bWLC\b|\bMT\b|[Qq]ere\b|[Kk]etiv|[Pp]aseq|[Pp]arashah|[֐-׿]")),
]
spec = types.ModuleType("_adapt_tools_acts_spec")
spec.TOOLS, spec.SUBS, spec.KEEP = list(CANDIDATES), {}, {}
sys.modules["_adapt_tools_acts_spec"] = spec
mod = types.ModuleType("acts_adapter_probe")
mod.__file__ = str(ADAPTER)
sys.dont_write_bytecode = True
exec(compile(ADAPTER.read_text(encoding="utf-8"), str(ADAPTER), "exec"), mod.__dict__)
per_tool, by_kind, compiles, total = {}, {}, {}, 0
for name in CANDIDATES:
    out, residual = mod.adapt(name)
    per_tool[name] = len(residual)
    total += len(residual)
    try:
        compile(out, name, "exec")
        compiles[name] = True
    except SyntaxError:
        compiles[name] = False
    for r in residual:
        kind = next((k for k, rx in KINDS if rx.search(r.split(": ", 1)[1] if ": " in r else r)), "other")
        by_kind[kind] = by_kind.get(kind, 0) + 1
print(json.dumps({"adapter": str(ADAPTER.name), "total": total, "per_tool": per_tool, "by_kind": by_kind,
                  "all_compile": all(compiles.values()), "not_compiling": [k for k, v in compiles.items() if not v]},
                 indent=0))
