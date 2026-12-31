import json, re
from pathlib import Path
V = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
for i in range(1, 11):
    a = V / ("review/accepted/W%d_rows.jsonl" % i); p = a if a.exists() else V / ("writer_landed/W%d/W%d_rows.jsonl" % (i, i)); n = s = 0; ex = ""
    for r in (json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()):
        t = " ".join(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False) for v in r.values()); hit = [q for q in re.split(r"(?<=[.;])\s+", t) if re.search(r"pilcrow", q) and "Rev_rp.txt" in q and "pmarks" not in q]
        s += len(hit); n += bool(hit); ex = ex or (hit[0][:150] if hit else "")
    print("W%d %s rows with the wording %d, sentences %d %s" % (i, "accepted" if a.exists() else "landed", n, s, ex))
