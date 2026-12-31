"""split_table.py: sorts table_final.v2.json into label-only changes (the words are the same once tier parentheses are taken out) and the rest."""
import collections, json, re
from pathlib import Path
H = Path(__file__).resolve().parent; T = json.loads((H / "table_final.v2.json").read_text(encoding="utf-8")); W = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
def bare(L): return re.sub(r"\s+", " ", re.sub(r"\s*\((?:%s)\)" % W, "", " ".join(L))).strip()
A = [x for x in T if x["old"] and bare(x["old"]) == bare(x["new"])]; B = [x for x in T if x not in A]
for x in A: assert re.sub(r"\((?:%s)\)|\s" % W, "", " ".join(x["old"])) == re.sub(r"\((?:%s)\)|\s" % W, "", " ".join(x["new"]))
if __name__ == "__main__":
    print(len(T), "=", len(A), "label only +", len(B), "others; label-only kinds", collections.Counter(tuple(sorted((collections.Counter(re.findall(W, " ".join(x["new"]))) - collections.Counter(re.findall(W, " ".join(x["old"])))).elements())) + ("| removed",) + tuple(sorted((collections.Counter(re.findall(W, " ".join(x["old"]))) - collections.Counter(re.findall(W, " ".join(x["new"])))).elements())) for x in A).most_common(8))
    print("others by why", collections.Counter(",".join(x["codes"]) for x in B).most_common(40))
    for x in B:
        c = set(x["codes"])
        if not c & {"P", "N", "R"} and not any(y[0] == "C" and len(y) > 1 for y in c): print("  ", x["verses"], x["field"][:12], x["codes"], "OLD", " ".join(x["old"])[:200], "NEW", " ".join(x["new"])[:230])
