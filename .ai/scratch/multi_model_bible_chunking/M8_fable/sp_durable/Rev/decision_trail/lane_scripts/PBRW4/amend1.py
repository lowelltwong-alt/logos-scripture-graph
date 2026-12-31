import json, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4"
W = OUT + "\\work"
def sha(b): return hashlib.sha256(b).hexdigest()
cb = open(OUT + "\\comparison_PBRW4.json", "rb").read()
assert sha(cb) == "69e225ede1b9900b441da838811a2da279319c6000cb0b8318bfc0d40d61acc9"
coa = json.loads(cb.decode("utf-8"))["corrections_on_accepted"]
assert len(coa) == 5 and coa[0]["row_id"] == "W4-004" and coa[0]["field"] == "device_notes"
OLD_SENT = "The original-language layer parses the RP form as singular and the SBLGNT form as plural (REPORTED)."
NEW_SENT = "The RP form is singular and the SBLGNT form plural, which is my reading of the bytes (INFERRED)."
assert coa[0]["new"].count(OLD_SENT) == 1
coa[0]["new"] = coa[0]["new"].replace(OLD_SENT, NEW_SENT)
coa[0]["reason"] = ("The accepted row for 6:7-6:8 still says in its own voice that the fourth rider is given authority and discloses SBLGNT only for the opening of 6:8. "
    "At 6:8 the Byzantine text has one form of the pronoun after the verb of giving and SBLGNT another under a sign. The disclosure names the place, quotes no Greek, "
    "so the row's measured count of 15 Greek runs stays true, and gives the number of the two forms as the row's own reading at the tier INFERRED, as section 8 rule 3 of the strategy requires of a grammatical label. It does not name the original-language layer.")
accb = open(W + "\\W4_rows_accepted.jsonl", "rb").read()
assert sha(accb) == "121c750481f953fedf303fc66399c76007a8ee29105bf6e94e985b7480b0f73b"
lines = accb.decode("utf-8").split("\n")
rows = [json.loads(l) if l.strip() else None for l in lines]
idx = {r["decision_id"]: i for i, r in enumerate(rows) if r}
ch = set(); counts = []
for c in coa:
    v = rows[idx[c["row_id"]]][c["field"]]
    n = v.count(c["old"]); counts.append(n)
    assert n == 1
    rows[idx[c["row_id"]]][c["field"]] = v.replace(c["old"], c["new"]); ch.add(idx[c["row_id"]])
after = "\n".join(json.dumps(rows[i], ensure_ascii=False) if i in ch else l for i, l in enumerate(lines)).encode("utf-8")
open(W + "\\W4_rows_accepted_amended.jsonl", "wb").write(after)
layer_words = [c["n"] for c in coa if "layer" in c["new"] or "REPORTED" in c["new"]]
doc = {"attempt_id": "rev_review_pbr_w4_a1", "step": 2, "amends": "69e225ede1b9900b441da838811a2da279319c6000cb0b8318bfc0d40d61acc9",
 "correction": 1, "decision": "restate",
 "reason": "Correction 1 adds to the notes of the row for 6:7-6:8 a disclosure of the differing pronoun at 6:8. Its second sentence named the original-language layer and gave the number of the two forms the tier REPORTED. Section 8 rule 3 of the strategy, which binds the rows, says a grammatical label is the writer's reading of the bytes and is INFERRED, and no accepted row names the layer; my sentence broke that rule and I was wrong to word it so. What I decided is unchanged: the difference is disclosed by description, with no new Greek, and no seam rests on it. Only the second sentence is restated: it now gives singular and plural as the row's own reading at INFERRED and names no layer. The first sentence (the two files print different forms, the SBLGNT form at a sign) is a file statement and keeps EXTRACTED. None of the other four corrections states a grammatical label or names the layer, so none is restated; their text is repeated unchanged.",
 "corrections_on_accepted": coa, "accepted_rows_sha256_after": sha(after),
 "tests": {"old_occurrences_in_order": counts, "corrections_naming_the_layer_or_REPORTED_after_restating": layer_words},
 "unresolved_uncertainty": [],
 "e19_selfreport": "I ran no listing and no glob and read nothing new: the script opened my own comparison file and my private copy of the accepted rows by exact path, and the two pinned validators ran on a private copy under my OUT directory."}
out = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
open(OUT + "\\comparison_PBRW4_amendment1.json", "wb").write(out.encode("utf-8"))
print("counts", counts, "layer/REPORTED in", layer_words, "after", sha(after), "amendment sha", sha(out.encode("utf-8")))
print(coa[0]["new"])
