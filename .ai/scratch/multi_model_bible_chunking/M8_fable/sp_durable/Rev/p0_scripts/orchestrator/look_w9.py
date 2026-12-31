import json, sys
ex = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
for r in ex:
    t = json.dumps(r, ensure_ascii=False)
    if '"G4561"' in t or '"G3732"' in t:
        bo = r.get("book_occurrences") or r.get("layers", {}).get("book_occurrences")
        print(r.get("key") or r.get("strongs") or r.get("lexeme_key"), "| row", r.get("row_id"), "| kind", r.get("kind") or r.get("type"), "| book_occurrences", json.dumps(bo, ensure_ascii=False)[:420])
