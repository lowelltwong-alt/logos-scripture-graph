import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
pat = re.compile(r"New Testament|\bNT\b|elsewhere in (the )?(Greek|canon|Bible)|hapax|only (here|place|occurrence)|rare word|nowhere else", re.I); n = 0
for p in sorted((SP / "Rev/writer_landed").glob("W*/W*_rows.jsonl")):
    for l in p.read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        for f, v in r.items():
            s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
            for m in pat.finditer(s): n += 1; print(r["decision_id"], f, "|", s[max(0, m.start() - 70):m.end() + 70]) if n <= 12 else None
print("total", n)
