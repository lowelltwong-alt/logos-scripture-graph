"""Correct entry M8-Acts-083 of the disputes record in record reader K35's words (ruling R288) and write the answers file. Nothing outside that one entry changes.
usage (from sp_durable): apply_k35.py WORDS.json ITEM.jsonl OUT_DISPUTES.json OUT_ANSWERS.json RULINGS.md"""
import copy, hashlib, json, re, sys
from pathlib import Path
wp, ip, od, oa, rp = map(Path, sys.argv[1:6]); U = "M8-Acts-083"; BASE = "a5d3d648ba1a45875b0e43380838a5b5d4f455fa80a57a61af848c728973e70c"
def need(c, w):
    if not c: sys.exit("REFUSED: " + w)
for p in (od, oa): need(not p.exists(), "%s exists" % p)
raw = Path("Acts/disputes.json").read_bytes(); need(hashlib.sha256(raw).hexdigest() == BASE, "the record is not version a5d3d648ba1a")
D = json.loads(raw.decode("utf-8")); need((json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8") == raw, "form of the record")
W = json.loads(wp.read_text(encoding="utf-8")); it = json.loads(ip.read_text(encoding="utf-8")); K = json.loads(Path("Acts/decision_trail/readers/K35/record_check_K35.json").read_text(encoding="utf-8"))
F = {f["id"]: f for f in K["findings"]}; need(list(F) == ["K35-01", "K35-02", "K35-03", "K35-04"] and K["disputes_sha256"] == BASE and all(f["decision_id"] == U for f in F.values()), "K35's findings")
sec = rp.read_text(encoding="utf-8").split("R288"); need(len(sec) > 1 and "So the corrected entry says in plain words which reasons for the break remain without it" in "R288".join(sec[1:]), "R288's words")
old = next(e for e in D["entries"] if e["decision_id"] == U); e = copy.deepcopy(old); E, C = [], []
def get(f): return e["ruling"][f.split("/")[1]] if "/" in f else e[f]
def put(f, v):
    if "/" in f: e["ruling"][f.split("/")[1]] = v
    else: e[f] = v
def edit(f, new, because, note=None):
    was = get(f); need(new != was, "no change in " + f); put(f, new); E.append(dict({"n": len(E) + 1, "id": U[8:], "field": f, "old": was, "new": new, "because": because}, **({"note": note} if note else {}))); return E[-1]["n"]
def ruled(f, new, ruling, note): was = copy.deepcopy(get(f)); need(new != was, "no change in " + f); put(f, new); C.append({"n": len(C) + 1, "id": U[8:], "field": f, "old": was, "new": new, "ruling": ruling, "note": note})
def swap(f, o, n): t = get(f); need(t.count(o) == 1, "not found once in %s: %s" % (f, o[:60])); return t.replace(o, n)
def fix(i): x = F[i]["fixes"]; need(len(x) == 1, i); return x[0].get("old") or "", x[0]["new"]
ans = {}
o, n = fix("K35-02"); ans["K35-02"] = [edit("ruling/reason", swap("ruling/reason", o, n), "K35-02")]
o, n = fix("K35-01"); need(o == "", "K35-01 old"); ans["K35-01"] = [edit("ruling/reason", e["ruling"]["reason"] + " " + n, "K35-01", "added at the end of the reason")]
ruled("ruling/reason", e["ruling"]["reason"] + W["remaining"], "R288 point 2", "the reasons that remain, taken only from the row and the readers' own reports")
o, n = fix("K35-03"); ans["K35-03"] = [edit("story", swap("story", o, n), "K35-03")]
o, n = fix("K35-04"); ans["K35-04"] = [edit("story", swap("story", o, n), "K35-04")]
t = e["story"]
for a, b in W["story_join"]:
    need(t.count(a) == 1 and a.replace(". The", "; the") == b, "joins"); t = t.replace(a, b)
ans["K35-03"].append(edit("story", t, "K35-03", "three neighbouring sentences joined by semicolons, because a story may have at most 8 sentences; no word changed"))
ruled("still_open", W["still_open"], "R288 points 1 and 3", "K35's result, and both readings of the second statement, not settled")
ruled("listed_because", [W["listed_because"]] + e["listed_because"], "R288 point 1", "as in entry 114")
ruled("ruling/reason_written_by", e["ruling"]["reason_written_by"] + W["written_by_tail"], "R288 point 1", "who wrote which words")
r = [x for x in e["end_review_items"] if x["item"] == it["id"]]; need(len(r) == 1 == len(e["end_review_items"]), "the end-review item")
ruled("end_review_items", [dict(r[0], words=it["what"], sha256=hashlib.sha256(ip.read_bytes()).hexdigest())], "R288 point 3", "the entry quotes the item as it now stands")
need(list(e) == list(old) and list(e["ruling"]) == list(old["ruling"]) and {k for k in e if e[k] != old[k]} == {"listed_because", "ruling", "still_open", "story", "end_review_items"}, "fields")
s = len(re.findall(r"[.!?](?:\s|$)", e["story"])); need(4 <= s <= 8, "story of %d sentences" % s)
for x in (e["story"], e["still_open"], e["ruling"]["reason"]): need("'" not in x.replace("PAUL'", ""), "straight quote mark in the entry's own words: " + str([x[max(0, i - 30):i + 20] for i in [m.start() for m in re.finditer("'", x)]]))
D["entries"][D["entries"].index(old)] = e; new = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
A, B = json.loads(raw.decode("utf-8")), json.loads(new.decode("utf-8")); need([x for x in A["entries"] if x["decision_id"] != U] == [x for x in B["entries"] if x["decision_id"] != U] and {k: v for k, v in A.items() if k != "entries"} == {k: v for k, v in B.items() if k != "entries"} and [x["decision_id"] for x in A["entries"]] == [x["decision_id"] for x in B["entries"]], "something else changed")
od.write_bytes(new); nd = hashlib.sha256(new).hexdigest()
fi = [{"id": i, "reader": "K35", "decision_id": U, "where": f["where"], "kind": f["kind"], "reader_said": {k: f.get(k) for k in ("text", "record", "why", "fixes")}, "answer": "followed", "how": "in its words", "edits": sorted(ans[i])} for i, f in F.items()]
like = json.loads(Path("Acts/decision_trail/record_answers.v2.json").read_text(encoding="utf-8")); 
O = {"schema": like["schema"], "book": "Acts", "disputes_read_sha256": BASE, "disputes_corrected_sha256": nd, "answered_by": like["answered_by"],
     "note": "Fourth answers file: the 4 findings of record reader K35 on entry M8-Acts-083, on version a5d3d648ba1a of the record. Every finding is followed in the reader's own words. The changes under ruled_changes are not in K35's words: the coordinating session's ruling R288 asks for them. The row and its break are untouched.",
     "findings": fi, "edits": E, "ruled_changes": C}
need(set(O) == set(like) and set(fi[0]) == set(like["findings"][0]), "form of the answers file: %s" % (set(O) ^ set(like)))
oa.write_bytes((json.dumps(O, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("record", nd); print("answers", hashlib.sha256(oa.read_bytes()).hexdigest(), "findings", len(fi), "edits", len(E), "ruled", len(C), "| story sentences", s)
print("REASON:", e["ruling"]["reason"]); print("STORY:", e["story"])
