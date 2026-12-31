"""Readers' fixes sometimes ask for a fact instead of giving it, e.g. '(the entry should name that record ...)'.
Entries a reader read are kept in the readers' words, so such asks survive the merge. Where the builder now
supplies the fact, put the builder's words in place of the ask, and print every change for review.
usage: fill_asks.py MERGED BUILD OUT"""
import json, re, sys
M, B, OUT = sys.argv[1:4]
D = json.load(open(M, encoding="utf-8")); T = {e["decision_id"]: e for e in json.load(open(B, encoding="utf-8"))["entries"]}
ASK = re.compile(r"\((?:the entry should|this entry does not|the ruling that ordered)[^()]*\)")
FACT = {"listed_because": "could not place with certainty", "outcome": "by "}
n = 0
for e in D["entries"]:
    b = T[e["decision_id"]]
    for f in ("listed_because", "outcome"):
        v = e[f]
        if isinstance(v, list):
            for i, x in enumerate(v):
                if ASK.search(x):
                    got = [y for y in b[f] if FACT[f] in y and not ASK.search(y)]
                    assert len(got) == 1, (e["decision_id"], f, got)
                    print("%s %s[%d]\n  was: %s\n  now: %s" % (e["decision_id"], f, i, x[:200], got[0][:300])); v[i] = got[0]; n += 1
        elif ASK.search(v):
            head = v[:v.index("The later judges'")]
            assert b[f].startswith(head) and not ASK.search(b[f]) and "does not name" not in b[f], (e["decision_id"], f)
            keep = " The one later ruling filed with this decision says 'No row is corrected.'" if "says 'No row is corrected.'" in v else ""   # a true observation of readers 1 and 4: kept
            print("%s %s\n  was: %s\n  now: %s" % (e["decision_id"], f, v[len(head):][:300], (b[f] + keep)[len(head):][:400])); e[f] = b[f] + keep; n += 1
left = [e["decision_id"] for e in D["entries"] if ASK.search(json.dumps(e, ensure_ascii=False))]
assert not left, left
json.dump(D, open(OUT, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("asks filled:", n)
