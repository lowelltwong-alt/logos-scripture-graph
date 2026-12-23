import collections, json
for i in range(1, 12):
    d = json.load(open("Mark/review/r1/reader_F/R%02d.json" % i, encoding="utf-8")); c = [r["checked"] for r in d["rows"]]
    f = collections.Counter(tuple(sorted(e)) if isinstance(e, dict) else type(e).__name__ for x in c for e in x); n = [len(x) for x in c]
    w = [len(" ".join(str(v) for v in e.values()).split()) for x in c for e in x if isinstance(e, dict)]
    print(i, "rows", len(c), "entries/row %.1f min %d" % (sum(n) / len(n), min(n)), "words/entry %.0f" % (sum(w) / len(w)), dict(f), "cosmetic", len(d["cosmetic"]), "open", len(d["open_end_rulings"]))
