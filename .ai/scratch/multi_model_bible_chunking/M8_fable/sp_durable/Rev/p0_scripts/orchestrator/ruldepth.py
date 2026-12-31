import json, re, statistics as st
from pathlib import Path
L = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev/review/landed"); wd = lambda s: len(re.findall(r"\w+", str(s)))
for p in sorted(L.glob("ruling_*.json")):
    j = json.loads(p.read_text(encoding="utf-8")); r = j.get("rulings") or []; d = j.get("dismissed") or []
    w = [wd(x.get("reason")) for x in r]; short = [(x.get("finding_id"), x.get("disposition"), str(x.get("reason"))[:110]) for x in r if wd(x.get("reason")) < 8]
    print(p.name, "rulings", len(r), "reason words median", st.median(w) if w else None, "min", min(w) if w else None, "| under 8 words", len(short), short[:3])
