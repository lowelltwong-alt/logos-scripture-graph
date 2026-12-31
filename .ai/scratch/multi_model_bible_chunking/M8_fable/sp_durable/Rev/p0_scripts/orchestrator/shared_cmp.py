import json, sys, hashlib
from pathlib import Path
sp = Path(sys.argv[1]); d = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
def find(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield v
            yield from find(v, key)
    elif isinstance(o, list):
        for v in o: yield from find(v, key)
sh = next(find(d, "shared_files_in_my_run")); print(json.dumps(sh)[:700])
for p in ("Rev/phase0_lanes/build_launch.py", "campaign/_launch_message_check.py"):
    print(p, hashlib.sha256((sp / p).read_bytes()).hexdigest())
