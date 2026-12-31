"""Route the wording item on M8-Acts-051 still_open (the coordinating session's answer, option 2, 2026-12-22): the sentence relays both the
readers' views and the Sonnet reader's division record, which disagree. No field of the entry changes; only end_review_items. The item is
appended as line 2 of fable_end_review/routed_items.disputes_after_confirm.v1.jsonl (line 1, Acts-DISPUTES-I051, stays byte for byte);
entry 051's I051 digest moves to the file's new digest and the new item is placed right after it, in merge_finish_acts.py's form.
Quoted words are copied by script from the entry's still_open and asserted present. Create-only outputs.
usage (from sp_durable): add_routed_051w.py DISPUTES_IN.json ROUTED_IN.jsonl ROUTED_REL ROUTED_OUT.jsonl DISPUTES_OUT.json RECEIVED_UTC QFILE"""
import hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8")
dp, rip, rel, rop, dop, when, qf = sys.argv[1:8]
old = open(rip, "rb").read(); lines = [l for l in old.decode("utf-8").split("\n") if l.strip()]
assert len(lines) == 1 and json.loads(lines[0])["id"] == "Acts-DISPUTES-I051", "routed file is not as expected"
D = json.loads(open(dp, encoding="utf-8").read()); e = [x for x in D["entries"] if x["decision_id"] == "M8-Acts-051"][0]
so = e["still_open"]
a = "which each drew as a break and also listed as unsure in its own division"; b = "the Sonnet reader’s own reading was 10:9-23"
assert a in so and b in so, "the quoted words are not in 051 still_open"
what = (f"Wording item, routed by the coordinating session's answer (received by {when}) to {qf}, option 2: M8-Acts-051 still_open relays "
        f"both the readers' views (\"{a}\") and the Sonnet reader's division record (\"{b}\"), which disagree; see Acts-DISPUTES-I051. "
        f"The confirm reader CD6 (acts_confirm_CD6_a1#e1) flagged that the sentence states the Sonnet reading as settled. By that ruling no "
        f"field was changed after its confirm.")
item = {"id": "Acts-DISPUTES-I051W", "book": "Acts", "kind": "wording", "decision_ids": ["M8-Acts-051"], "verse": "10:16/10:17", "field": "still_open", "what": what}
new = old + (json.dumps(item, ensure_ascii=False) + "\n").encode("utf-8")
assert old.endswith(b"\n")
h0, h1 = hashlib.sha256(old).hexdigest(), hashlib.sha256(new).hexdigest()
L = e["end_review_items"]; i = [k for k, x in enumerate(L) if x["item"] == "Acts-DISPUTES-I051"]
assert len(i) == 1 and L[i[0]]["sha256"] == h0 and L[i[0]]["file"] == "sp_durable/" + rel, "I051 is not carried at the file's digest"
assert all(x["item"] != item["id"] for x in L)
L[i[0]]["sha256"] = h1
L.insert(i[0] + 1, {"item": item["id"], "words": what, "file": "sp_durable/" + rel, "sha256": h1})
other = [x for x in D["entries"] for y in x.get("end_review_items", []) if x["decision_id"] != "M8-Acts-051" and y.get("file") == "sp_durable/" + rel]
assert not other, "another entry carries this routed file"
with open(rop, "xb") as fh: fh.write(new)
with open(dop, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"routed_before": h0[:12], "routed_after": h1[:12], "entry_items": [x["item"] for x in L]}))
