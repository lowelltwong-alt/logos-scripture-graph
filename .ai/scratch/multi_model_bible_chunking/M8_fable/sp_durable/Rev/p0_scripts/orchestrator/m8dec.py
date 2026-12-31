import json
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable")
for b in ("John", "Gen"):
    d = json.loads((M / ("receipts/%s_completion.json" % b)).read_text(encoding="utf-8")); print(b, {k: (v if isinstance(v, (str, int)) else type(v).__name__) for k, v in d.items()} if len(str(d)) < 4000 else list(d)[:40])
