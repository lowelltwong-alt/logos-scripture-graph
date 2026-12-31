"""The record of the sign-label check: every sentence about SBLGNT's signs, the words that carry a sign in the verses it names, and what was found."""
import hashlib, json, sys
h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest(); a, b = json.load(open("signs.json", encoding="utf-8")), json.load(open("signs3.json", encoding="utf-8")); old = {x["s"] for x in a["sentences"]}; new = {x["s"] for x in b["sentences"]}
from b3_edits import E
was = {}
for i, x, y in E: was[a["sentences"][i]["s"].replace(x, y)] = a["sentences"][i]["s"]
out = [dict({"row": "M8-Matt-" + x["row"], "field": x["field"], "sentence": x["s"], "words_that_carry_a_sign": {v: b["signed"][v] for v in x["refs"] if v in b["signed"]}}, **({"result": "corrected in batch 3", "before": was[x["s"]]} if x["s"] in was else {"result": "stands"})) for x in b["sentences"]]
assert sum(x["result"] != "stands" for x in out) == len(E) and all(x["sentence"] in old or x["result"] != "stands" for x in out)
json.dump({"schema": "matt_sign_labels.v1", "asked": "Does each word that a row says an SBLGNT sign stands on carry a sign, and does the row say so when a verse has more signs than it names? Labels that only name the scene of a verse stand.", "judged_by": "the orchestrating session, sentence by sentence, against the signed words read from Matt_sbl.txt by script", "rows_before_sha256": h("../land2/rows_fixed.jsonl"), "rows_after_sha256": h("../land3/rows_fixed.jsonl"), "verses_with_a_sign": len(b["signed"]), "sentences": out}, open(sys.argv[1], "x", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(len(out), sum(x["result"] != "stands" for x in out))
