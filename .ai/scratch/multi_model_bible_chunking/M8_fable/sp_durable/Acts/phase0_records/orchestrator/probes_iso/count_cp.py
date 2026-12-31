"""Count code points in a file: argv[1] = path, argv[2:] = hex code points (e.g. 2019 0027)."""
import json
import sys
from pathlib import Path

t = Path(sys.argv[1]).read_text(encoding="utf-8")
print(json.dumps({"U+%04X" % int(h, 16): t.count(chr(int(h, 16))) for h in sys.argv[2:]}))
