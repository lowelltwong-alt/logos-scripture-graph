"""Print the shape of a JSON file: top keys, list lengths, and the first entry of each list cut short. usage: peek_json.py FILE [CHARS]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
for k, v in (d.items() if isinstance(d, dict) else [("(list)", d)]):
    print(k, type(v).__name__, len(v) if hasattr(v, "__len__") else v)
    if isinstance(v, list) and v: print("   ", json.dumps(v[0], ensure_ascii=False)[:n])
