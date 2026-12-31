"""Read-only probe: which predecessor-only number does the installed TOOLKIT.md carry, and where (line + context)."""
import importlib.util
import json
import sys
from pathlib import Path

TOOLS = Path(sys.argv[1])
sys.path.insert(0, str(TOOLS))      # as when the selfcheck runs as a script (its own folder first)
spec = importlib.util.spec_from_file_location("tksc", TOOLS / "_toolkit_selfcheck.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)          # main() is guarded by __name__; nothing runs at import
want, read = m.e65_sources(lambda *a: None)
out = []
for i, ln in enumerate((TOOLS / "TOOLKIT.md").read_text(encoding="utf-8").splitlines(), 1):
    for mt in m.NUM.finditer(ln):
        t = mt.group(0)
        if int(t.replace(",", "")) in want:
            out.append({"line": i, "num": t, "ctx": ln[max(0, mt.start() - 80):mt.end() + 60]})
print(json.dumps({"want": len(want), "sources_read": len(read), "hits": out}, ensure_ascii=False, indent=1))
