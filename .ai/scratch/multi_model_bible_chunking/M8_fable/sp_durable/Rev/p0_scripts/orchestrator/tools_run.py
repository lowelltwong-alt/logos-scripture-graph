import json, sys, hashlib
from pathlib import Path
# tools_run.py LENS: each tool_runs entry's tool and the path it names (point e)
d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
for t in d["tool_runs"]: print(str(t.get("tool"))[:110], "|", str(t.get("args"))[:170], "| rc", t.get("rc"))
