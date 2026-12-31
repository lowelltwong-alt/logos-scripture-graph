import json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
ext = SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl"
want = set(sys.argv[1:])
kinds = {}
shown = 0
with open(ext, encoding="utf-8") as f:
    for i, line in enumerate(f):
        o = json.loads(line)
        if i == 0:
            print("HEADER keys", list(o.keys())[:20])
            continue
        k = tuple(sorted(o.keys()))
        if k not in kinds:
            kinds[k] = 0
            if shown < 4:
                shown += 1
                print("SHAPE", {kk: (str(v)[:60]) for kk, v in o.items()})
        kinds[k] += 1
        s = json.dumps(o, ensure_ascii=False)
        for w in want:
            if ('"' + w + '"') in s[:400]:
                print("TOK", w, {kk: str(v)[:80] for kk, v in o.items() if kk not in ("lexicon", "entries")})
print("shapes", len(kinds), sorted(kinds.values()))
