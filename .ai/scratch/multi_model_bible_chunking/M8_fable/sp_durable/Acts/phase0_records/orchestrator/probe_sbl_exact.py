"""Measure what the adapter's residual scan flags if its SBLGNT-face arm, like the other two face arms, is exempted only
by a KEEP naming the exact ref. Runs the INSTALLED adapter's source with that one line changed, in memory, staging into
scratch. Writes nothing in the toolkit.
usage: probe_sbl_exact.py STAGE_ROOT"""
import io
import json
import sys
from pathlib import Path

AD = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts\tools"
          r"\_adapt_tools_acts.py")
OLD = '            elif face == "sbl" and not sbl_prints(c, v) and not kept:\n'
NEW = '            elif face == "sbl" and not sbl_prints(c, v) and not exact:\n'
src = AD.read_text(encoding="utf-8")
assert src.count(OLD) == 1
src = src.replace(OLD, NEW)
T = AD.parent
res = {}
for label, extra in (("base", None), ("t1", T / "_adapt_tools_acts_spec_t1.py"), ("t3", T / "_adapt_tools_acts_spec_t3.py")):
    ns = {"__file__": str(AD), "__name__": "probe_" + label}
    sys.argv = ["_adapt_tools_acts.py", "--stage", str(Path(sys.argv[1]) / label)] + (
        ["--extra-spec", str(extra)] if extra else [])
    keep_argv = list(sys.argv)
    for m in [k for k in sys.modules if k.startswith("_adapt_tools_acts_spec")]:
        del sys.modules[m]
    exec(compile(src, str(AD), "exec"), ns)
    sys.argv = keep_argv
    raw = io.BytesIO()
    buf = io.TextIOWrapper(raw, encoding="utf-8")
    real, sys.stdout = sys.stdout, buf
    try:
        ns["main"]()
    finally:
        buf.flush()
        sys.stdout = real
    rep = json.loads(raw.getvalue().decode("utf-8"))
    res[label] = {"tools": len(rep["tools"]), "residual_count": rep["residual_count"], "residual": rep["residual"]}
    sys.argv = [sys.argv[0], str(Path(keep_argv[2]).parent)]
print(json.dumps(res, ensure_ascii=False, indent=1))
