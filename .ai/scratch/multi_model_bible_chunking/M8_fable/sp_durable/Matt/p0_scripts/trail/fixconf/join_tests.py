"""Join test files (JSON lists) into one, create-only. usage: join_tests.py OUT IN..."""
import json, sys
from pathlib import Path
Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(json.dumps([t for p in sys.argv[2:] for t in json.load(open(p, encoding="utf-8"))], ensure_ascii=False, indent=1) + "\n")
