"""Build a small word index from the pinned extracts: work/idx.json = list of [witness, C, V, index, token, lemma, nums, contested, summary]."""
import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\words"
out = []; seen = set()
for n in range(1, 12):
    L = open(W + r"\P%02d_words.jsonl" % n, encoding="utf-8").read().split("\n")
    h = json.loads(L[0])
    for x in L[1:1 + h["counts"]["words"]]:
        r = json.loads(x); c, v = r["ref"].split(".")[1:]
        k = (r["witness"], int(c), int(v), r["index"])
        if k in seen: continue
        seen.add(k)
        nums = r.get("lexeme_keys") or r.get("contested_keys") or []
        p = r.get("parse_decoded") or {}
        out.append([r["witness"], int(c), int(v), r["index"], r["token"], (r.get("lemma") or {}).get("value"), nums, bool(r.get("contested_keys")), p.get("summary") or json.dumps(p.get("value"), ensure_ascii=False)])
    print(n, h.get("range"), h["counts"]["words"], len(out))
json.dump(out, open("idx.json", "w", encoding="utf-8"), ensure_ascii=False)
