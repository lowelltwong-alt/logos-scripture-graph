"""Measure what the adapter's residual scan would flag if its numbering-claim pattern also saw an underscore prefix
(MT_LAST_VERSE and the like). Imports the INSTALLED adapter read-only, swaps only its FACT pattern in memory, and
stages into a scratch directory. Writes nothing in the toolkit.
usage: probe_fact_widen.py STAGE_DIR [EXTRA_SPEC]"""
import importlib.util
import io
import json
import re
import sys
from contextlib import redirect_stdout
from pathlib import Path

ADAPTER = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\tools"
               r"\_adapt_tools_acts.py")
OLD = r"|[Ii]dentit|\bLAST_VERSE\b|\bVERSE_COUNT\b|\bTOTAL_VERSES\b"
NEW = r"|[Ii]dentit|(?:\b|(?<=_))(?:LAST_VERSE|VERSE_COUNT|TOTAL_VERSES)\b"

spec = importlib.util.spec_from_file_location("adapt_probe", ADAPTER)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
pat = mod.FACT.pattern
assert pat.count(OLD) == 1, "the numbering-claim alternative is not where expected"
mod.FACT = re.compile(pat.replace(OLD, NEW))
assert mod.FACT.search("x = MT_LAST_VERSE") and mod.FACT.search("LAST_VERSE = 1") and not mod.FACT.search("LAST_VERSES")
sys.argv = ["_adapt_tools_acts.py", "--stage", sys.argv[1]] + (["--extra-spec", sys.argv[2]] if len(sys.argv) > 2 else [])
raw = io.BytesIO()
buf = io.TextIOWrapper(raw, encoding="utf-8")
with redirect_stdout(buf):
    mod.main()
buf.flush()
rep = json.loads(raw.getvalue().decode("utf-8"))
print(json.dumps({"tools": len(rep["tools"]), "residual_count": rep["residual_count"], "residual": rep["residual"]},
                 ensure_ascii=False, indent=1))
