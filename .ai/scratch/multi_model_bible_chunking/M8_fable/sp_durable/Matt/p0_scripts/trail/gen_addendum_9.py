"""Two open end-review items ordered by R279 point 3 (after the comparison of R272 point 5): a remark on row 162 and the word 'garden' in rows 180, 181 and 183.
Every quotation is taken from its file by this script; the places are found by search in all fields of all 202 rows, not typed. No row, entry or break changes.
usage from SP/Matt: gen_addendum_9.py OUT.jsonl   (create-only)"""
import hashlib, json, re, sys
rd = lambda p: json.load(open(p, encoding="utf-8")); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
ROWS = "review/r1/rows_fixed.b9.jsonl"; K4 = "decision_trail/readers/K4/record_check_K4.json"; FC = "decision_trail/readers/FC/s1/fc_verdicts_FC_s1.json"; REC = "disputes.json"
rows = [json.loads(l) for l in open(ROWS, encoding="utf-8") if l.strip()]; assert len(rows) == 202
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
    elif isinstance(o, str): yield p, o
def hits(rx): return [(r["decision_id"], p, m.group(0)) for r in rows for p, t in walk(r) for m in re.finditer(rx, t)]
one = lambda t, rx: [m.group(0) for m in [re.search(rx, t)]][0]
row = {r["decision_id"]: r for r in rows}
# 1. the remark on row 162
s = hits(r"the command to watch closes the parable of the virgins in the same words at 25:13"); assert [x[:2] for x in s] == [("M8-Matt-162", "/strongest_rejected_alternative")]
s2 = hits(r"the command of 24:42 sounds like an ending, as the same words are at 25:13"); assert [x[:2] for x in s2] == [("M8-Matt-162", "/boundary_rationale")]
wide = [x for x in hits(r"same words[^.]{0,40}25:13|25:13[^.]{0,40}same words")]; assert len(wide) == 2
k = rd(K4); at4 = [p for p, t in walk(k) if "Only the opening words match" in t]; assert at4 == ["/decisions/4/story_faults/0/why"]
w4 = one(k["decisions"][4]["story_faults"][0]["why"], r"25:13 reads .*?Only the opening words match")
r01 = [json.loads(l) for l in open("fable_end_review/routed_items.addendum_4.jsonl", encoding="utf-8")] + [json.loads(l) for f in ("addendum_1", "addendum_2", "addendum_5", "addendum_8", "v1") for l in open("fable_end_review/routed_items.%s.jsonl" % f, encoding="utf-8")]
r01 = [x for x in r01 if x["id"] == "RECORD-01"]; assert len(r01) == 1 and r01[0]["status"] == "open" and r01[0]["decision_ids"] == ["M8-Matt-162"]
# 2. the word 'garden'
g = hits(r"(?i)[^.;(]*\bgarden\b[^.;(]*"); places = {}
for i, p, t in g: places.setdefault((i, p), []).append(t)
assert {k2: len(v) for k2, v in places.items()} == {("M8-Matt-180", "/observed_substrate_signals/1"): 1, ("M8-Matt-181", "/device_notes"): 3, ("M8-Matt-183", "/boundary_evidence_refs/0"): 1}, places
f = [v for v in rd(FC)["items"] if v["id"] == "R010"][0]; assert f["verdict"] == "false"; wf = one(f["why"], r"Matthew 26:36 does not call .*?'Garden' is not in the witness")
E = rd(REC); assert E["rows_sha256"] == sha(ROWS); inrec = [(e["decision_id"], p) for e in E["entries"] for p, t in walk(e) if re.search(r"(?i)\bgarden\b", t)]
assert inrec == [("M8-Matt-181", "/positions/0/evidence"), ("M8-Matt-181", "/before_after/fix_list_items/1/what_was_wrong")], inrec
q = lambda t: '"' + t + '"'
NEED = {"M8-Matt-180": ["26:36 at the garden"], "M8-Matt-181": ["SBLGNT spells the garden", "Garden sign verses: 26:36 on go-and-pray", "G4336 stands in the garden at 26:36, 26:39, 26:41, 26:42, 26:44"], "M8-Matt-183": ["(rp:Matt.26.46) ends the garden speech"]}
for (i, p), v in places.items():
    whole = dict(walk(row[i]))[p]; assert len(NEED[i]) == len(v) and all(whole.count(n) == 1 and len(re.findall(r"(?i)\bgarden\b", n)) == 1 for n in NEED[i]), (i, p)
n180, n181, n183 = NEED["M8-Matt-180"], NEED["M8-Matt-181"], NEED["M8-Matt-183"]
ex = row["M8-Matt-162"]["boundary_evidence_refs"][8]; own = "the same opening words close the virgins parable"; assert "rp:Matt.25.13" in ex and own in ex
base = lambda i, frm: {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "rows_sha256": sha(ROWS), "status": "open", "id": i, "from": frm}
by = "R279 point 3 of the coordinating session, found by the comparison ordered in R272 point 5, by script gen_addendum_9.py"
A = {**base("RECORD-06", "record reader K4 (claude-sonnet-5-5), in its check of the decision record"),
     "decision": "The passage stands as it is and the row is not changed. This is a remark on wording, not a statement a reader called false. It was found after the last correction of the rows, so under OW-40 it goes to the end review.",
     "order": f"The row's strongest_rejected_alternative says, as the best case for the rival: {q(s[0][2])}. Record reader K4 wrote of the same claim in our account of this passage: {q(w4)}. That sentence of our account was put right; this sentence of the row was not. The row's own list of references has it exactly: {q(own)}. The row's boundary_rationale makes the same comparison ({q(s2[0][2])}); that place is already carried by RECORD-01. A search of every field of the 202 rows for 'same words' near 25:13 found these two places. The passage stands as one, 24:36-24:44, and the sentence is the best case for the rival that lost.",
     "source": {"path": ROWS, "sha256": sha(ROWS), "field": "strongest_rejected_alternative", "at": "M8-Matt-162", "verdict": {"path": K4, "sha256": sha(K4), "at": at4[0]}}, "decision_ids": ["M8-Matt-162"], "routed_by": by}
B = {**base("FCROW-02", "the confirm lane FC, sitting 1 (matt_fixconf_FC_a1#e1), its verdict on item R010"),
     "decision": "The passages stand as they are and the rows are not changed. The confirm reader called the word false in the one field it had been given (row 181, observed_substrate_signals), and that field was corrected. The same word stands in five more places, which this confirm reader was not given. They were found by search after the last correction of the rows, so under OW-40 they go to the end review.",
     "order": f"Three rows call Gethsemane a garden. The confirm reader wrote: {q(wf)}. The five places: row 180, observed_substrate_signals: {q(n180[0])}. Row 181, device_notes, three times: {'; '.join(q(x) for x in n181)}. Row 183, boundary_evidence_refs: {q(n183[0])}. The decision record prints row 181's notes again, as the writer's evidence (disputes.json, entry 181, positions/0/evidence). What the text gives is a place. No break is argued from the word 'garden' in these five places.",
     "source": {"path": ROWS, "sha256": sha(ROWS), "at": [a + b for a, b in places], "verdict": {"path": FC, "sha256": sha(FC), "at": "verdict on item R010"}}, "decision_ids": ["M8-Matt-180", "M8-Matt-181", "M8-Matt-183"], "routed_by": by}
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as o:
    for d in (A, B): o.write(json.dumps(d, ensure_ascii=False) + "\n"); print(json.dumps(d, ensure_ascii=False, indent=1), "\n")
