import json, re, sys, collections
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
ext = [json.loads(l) for l in (SP / "Rev/review/extracts/W2_word_study.v1.jsonl").read_text(encoding="utf-8").splitlines()]
W = {r["id"]: r for r in ext if "parse_decoded" in r}; c = collections.Counter(); odd = []
for rr in json.load(open(sys.argv[1], encoding="utf-8"))["rows_checked"]:
    for x in rr["layer_recheck"]:
        for l in x["layer_rows"]:
            r = W.get(l["row"])
            if not r: odd.append((rr["row_id"], x["verdict"], json.dumps(l, ensure_ascii=False)[:260], x["claim"]["text"][:90])); continue
            m = re.fullmatch(r"parse_code = (.+?); parse_decoded = (.+)", l["field"])
            if not m: c["other form: " + l["field"][:30]] += 1; continue
            code_ok = r["parse_code"]["value"] == m.group(1)
            dec = {str(v).lower() for v in (r["parse_decoded"].get("value") or {}).values() if v}; said = {s.strip().lower() for s in m.group(2).split("/")}
            c[("code ok" if code_ok else "CODE DIFFERS", "decoded ok" if said <= dec else "DECODED DIFFERS %s %s" % (said - dec, l["row"]), "src is the decode table" if l["src"] == r["parse_decoded"].get("src") and l["tier"] == r["parse_decoded"].get("tier") else "SRC?")] += 1
for k, v in c.items(): print(v, k)
for o in odd: print(o)
