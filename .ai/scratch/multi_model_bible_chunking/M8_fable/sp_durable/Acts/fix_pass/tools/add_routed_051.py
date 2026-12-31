"""Route M8-Acts-051's record disagreement as an end-review item (the coordinating session's answer, item B, 2026-12-22): both readers' views
say they drew a break at 10:16/10:17 and also listed it as unsure, while their divisions (my_reading_first) differ. Every quoted string is
copied by script from the record, never retyped. Writes a NEW routed file (so the digests other entries carry for the existing routed files
stay true) and a copy of the disputes record whose entry 051 carries the item in merge_finish_acts.py's form {item, words, file, sha256},
placed where that script's sorted-file order would place it.
usage (from sp_durable): add_routed_051.py DISPUTES_IN.json RF.json RS.json ROUTED_REL ROUTED_OUT.jsonl DISPUTES_OUT.json RECEIVED_UTC QFILE"""
import glob, hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8")
dp, rf, rs, rel, rop, dop, when, qf = sys.argv[1:9]
D = json.loads(open(dp, encoding="utf-8").read()); E = {e["decision_id"]: e for e in D["entries"]}; k = "M8-Acts-051"; e = E[k]
pos = {p["who"].split(" (")[0]: p for p in e["positions"]}
fv, sv = pos["the Fable reader"]["view"], pos["the Sonnet reader"]["view"]
phrase = "drew a break at 10:16/10:17 and also listed it as unsure"
assert phrase in fv and phrase in sv, "the phrase is not in both views"
div = {}
for nm, p in (("Fable", rf), ("Sonnet", rs)):
    div[nm] = [r for r in json.load(open(p, encoding="utf-8"))["rows"] if r["decision_id"] == k][0]["my_reading_first"]
assert div["Fable"] != div["Sonnet"], div
what = (f"Record disagreement, routed by the coordinating session's answer (received by {when}) to {qf}, item B. In {k}, both readers' views "
        f"say the reader {phrase}. The Fable reader's view, byte for byte: \"{fv}\" The Sonnet reader's view, byte for byte: \"{sv}\" "
        f"Their divisions before they saw the rows differ (review records decision_trail/readers/RF/review_fable.json and RS/review_sonnet.json, "
        f"field my_reading_first): the Fable reader's is \"{div['Fable']}\", which cuts at 10:16/10:17; the Sonnet reader's is \"{div['Sonnet']}\", "
        f"which does not. The question for the end review: which reading of a seam marked both as a break and as unsure the record should carry.")
item = {"id": "Acts-DISPUTES-I051", "book": "Acts", "kind": "record_disagreement", "decision_ids": [k], "verse": "10:16/10:17",
        "field": "positions (view) / readers' my_reading_first", "what": what}
line = (json.dumps(item, ensure_ascii=False) + "\n").encode("utf-8")
with open(rop, "xb") as fh: fh.write(line)
h = hashlib.sha256(line).hexdigest()
# consistency: the digests already carried match merge_finish's form (full sha256 of the routed file's bytes)
for x in e.get("end_review_items", []):
    if x.get("file", "").startswith("sp_durable/Acts/fable_end_review/routed_items"):
        f = x["file"][len("sp_durable/"):]; assert hashlib.sha256(open(f, "rb").read()).hexdigest() == x["sha256"], ("stale digest", f)
new = {"item": item["id"], "words": what, "file": "sp_durable/" + rel, "sha256": h}
L = e.setdefault("end_review_items", [])
assert all(x.get("item") != item["id"] for x in L), "already there"
fname = lambda x: x.get("file", "").rsplit("/", 1)[-1]
at = len([x for x in L if fname(x) <= rel.rsplit("/", 1)[-1]])          # after every item from a file that sorts before the new file
L.insert(at, new)
with open(dop, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"routed_sha256": h, "entry_items": [x["item"] for x in L], "inserted_at": at}))
