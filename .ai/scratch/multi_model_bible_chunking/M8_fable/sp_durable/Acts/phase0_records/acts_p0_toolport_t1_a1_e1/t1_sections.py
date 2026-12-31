"""Lane T1: run a test file in-process (runpy, unmodified) and count its check() calls per section.

usage: python -B t1_sections.py TEST_PATH LABEL
A section is the span from one '# N. ' header line of the test file to the next; each check() call is placed by the
test file's module-level line that led to it. Writes OUT/runs/LABEL.sections.json (LF). The test's own stdout and
exit code pass through unchanged.
"""
import json
import os
import re
import runpy
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent


def main():
    test = os.path.normcase(os.path.abspath(sys.argv[1]))
    label = sys.argv[2]
    src = Path(test).read_text(encoding="utf-8").splitlines()
    heads = [(i + 1, l[2:40].strip()) for i, l in enumerate(src) if re.match(r"# \d+[a-z]?\. ", l)]
    stats = {}

    def section(ln):
        sec = "0. preamble"
        for hl, h in heads:
            if hl <= ln:
                sec = "%s @%d" % (h, hl)
        return sec

    def prof(frame, event, arg):
        if event != "call" or frame.f_code.co_name != "check":
            return
        if os.path.normcase(frame.f_code.co_filename) != test:
            return
        f = frame.f_back
        while f is not None and f.f_code.co_name != "<module>":
            f = f.f_back
        ln = f.f_lineno if f is not None else 0
        ok = bool(frame.f_locals.get(frame.f_code.co_varnames[1]))
        s = stats.setdefault(section(ln), {"checks": 0, "ok": 0, "failed": 0})
        s["checks"] += 1
        s["ok" if ok else "failed"] += 1

    code = 0
    sys.argv = [test]
    sys.setprofile(prof)
    try:
        runpy.run_path(test, run_name="__main__")
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        sys.setprofile(None)
    total = {k: sum(v[k] for v in stats.values()) for k in ("checks", "ok", "failed")}
    data = json.dumps({"test": sys.argv[0], "exit": code, "total": total, "sections": stats}, ensure_ascii=False, indent=1)
    (OUT / "runs" / ("%s.sections.json" % label)).write_bytes((data + "\n").encode("utf-8"))
    sys.exit(code)


if __name__ == "__main__":
    main()
