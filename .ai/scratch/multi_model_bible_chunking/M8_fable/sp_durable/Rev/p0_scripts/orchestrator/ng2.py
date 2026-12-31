import json, sys
g = json.load(open(sys.argv[1], encoding="utf-8"))["ngram7"]["offending_7grams"]
print("grams", len(g), "rows min/max", min(x["rows"] for x in g), max(x["rows"] for x in g)); print([(x["gram"], x["rows"]) for x in g])
