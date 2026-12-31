"""Independent check of D3's EXTRACTED quotations: each 'EXTRACTED: <path>, <place>: '<words>'' must have <words> in <path>'s text (JSON files also searched with their escapes decoded)."""
import json, re, sys
from pathlib import Path
M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable")
L = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
n = miss = 0; bad = []
for p in L:
    for s in p["evidence_from_this_book"]:
        if not (isinstance(s, str) and s.startswith("EXTRACTED")): continue
        m = re.match(r"EXTRACTED: (\S+?),? .*?: '(.+)'\s*$", s, re.S)
        if not m: bad.append((p["proposal_id"], "unparsed", s[:120])); continue
        n += 1; f = M8 / m.group(1); w = m.group(2)
        if not f.is_file(): miss += 1; bad.append((p["proposal_id"], "no file", m.group(1))); continue
        t = f.read_text(encoding="utf-8"); hay = [t]
        if f.suffix in (".json", ".jsonl"):
            try: hay.append(json.dumps([json.loads(x) for x in t.splitlines() if x.strip()] if f.suffix == ".jsonl" else json.loads(t), ensure_ascii=False))
            except ValueError: pass
        norm = lambda x: re.sub(r"\s+", " ", x)
        if not any(w in h or norm(w) in norm(h) for h in hay): miss += 1; bad.append((p["proposal_id"], m.group(1), w[:100]))
print(json.dumps({"extracted_parsed": n, "missing": miss, "problems": bad}, ensure_ascii=False, indent=1))
