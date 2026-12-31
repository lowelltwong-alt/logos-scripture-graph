"""routed_items.addendum_5.jsonl for Matthew: the confirm lane FC's verdicts that go to the end review under the orchestrating session's course C ruling of 2026-12-22, by script.
 FCTHIN-01..08: FC sitting 1 judged false, for eight thin passages, the claim that the entry carries the live rival and its answer. It judged against the witness our packet gave it, the story's
   still_open sentence alone, not the entry's positions. Each item gives the reader's words byte for byte, the positions' rival sentences byte for byte, and whether the Matthew session checked them
   before the ruling or after it. Each stays linked to its THIN item of addendum_4, which stays open.
 FCROW-01: FC sitting 1 found one clause of row 065's strongest_rejected_alternative contradicted by the text (item R002); routed to the end review, row unchanged (the orchestrating session, 2026-12-22).
v4: the record they quote is named by path only (it pins this file's digest among its inputs). v3: the id guard leaves out this addendum's own filed copy and .pre_ copies, so it can be re-run to re-pin the record's digest.
usage: gen_addendum_5.py SP_MATT OUT.jsonl   (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
B = Path(sys.argv[1]); H = lambda p: hashlib.sha256((B / p).read_bytes()).hexdigest(); J = lambda p: json.loads((B / p).read_text(encoding="utf-8"))
DIS, ROWS, ITEMS, FC1, A4 = "disputes.json", "review/r1/rows_fixed.b8.jsonl", "decision_trail/readers/fixconf/packets.v1/items.json", "decision_trail/readers/FC/s1/fc_verdicts_FC_s1.json", "fable_end_review/routed_items.addendum_4.jsonl"
E = {e["decision_id"][-3:]: e for e in J(DIS)["entries"]}; IT = {x["id"]: x for x in J(ITEMS)}; D1 = J(FC1); V = {v["id"]: v for v in (D1.get("verdicts") or D1.get("items") or D1)}
T4 = {x["id"]: x for x in map(json.loads, (B / A4).read_text(encoding="utf-8").splitlines())}
USED = {json.loads(l)["id"] for f in sorted((B / "fable_end_review").glob("routed_items*.jsonl")) if f.name != "routed_items.addendum_5.jsonl" and ".pre_" not in f.name for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}
def get(o, path):
    for m in re.finditer(r"([a-z_]+)|\[(\d+)\]", path): o = o[m.group(1)] if m.group(1) else o[int(m.group(2))]
    return o
def quote(d, f, s, e):
    t = get(E[d], f); assert t.count(s) == 1, (d, f, s); i = t.index(s); j = t.index(e, i) + len(e); return {"field": "M8-Matt-%s/%s" % (d, f), "text": t[i:j]}
Q = {"076": [("positions[1].evidence", "Strongest rival: Fold 12:31-12:32", "address to the vipers."), ("positions[2].evidence", "Strongest rival: No seam at 12:32/12:33", "under M8-Matt-075.")],
     "141": [("positions[1].evidence", "Strongest rival: Join 21:45-21:46", "so the reaction looks back."), ("positions[2].evidence", "Strongest rival: 21:33-21:46 (see M8-Matt-140)", "looks back."), ("story", "On the near seam the Fable reader had first read 21:33-21:46 as one", "another image, the stone.")],
     "142": [("positions[1].evidence", "Strongest rival: Read 22:1-22:14", "argues from the refusal."), ("positions[2].evidence", "Strongest rival: 22:1-22:14 as one parable", "not plainly a new unit.")],
     "145": [("positions[1].evidence", "Strongest rival: 22:28/22:29", "begins the new one."), ("positions[2].evidence", "Strongest rival: 22:28/22:29", "exchange as finished.")],
     "157": [("positions[1].evidence", "Strongest rival: 24:12/24:13 cut", "a new sign-and-command."), ("positions[2].evidence", "Strongest rival: No seam at 24:8/24:9", "suffering at 24:9.")],
     "158": [("positions[1].evidence", "Strongest rival: 24:15-24:28 as one unit", "inside the flight instruction."), ("positions[2].evidence", "Strongest rival: No seam at 24:22/24:23", "did not cut it.")],
     "167": [("positions[1].evidence", "Strongest rival: 25:15/25:16", "are text-marked."), ("positions[2].evidence", "Strongest rival: The parable whole, 25:14-30", "the reckoning begins there.")],
     "171": [("ruling.reason", "Against a break at 25:40/25:41 stand the judge", "to other hearers."), ("positions[4].evidence", "25:41: 25:41 Τότε ἐρεῖ", "matches the text.")]}
PRE = {"076", "141", "142", "145"}
EXTRA = {"171": " Here the entry names the rival (no break at 25:40/25:41, the judge's objection) and the one ground on the other side (the turn at 25:41 to new hearers); whether that ground answers the judge is the open question of THIN-15, so this item does not say the rival is answered."}
base = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "ruling": "route_to_fable", "status": "open"}; RB = "the orchestrating session's course C ruling of 2026-12-22, by script gen_addendum_5.py"; out = []
for n, a in enumerate(["A011", "A017", "A018", "A019", "A020", "A021", "A022", "A025"], 1):
    x, v = IT[a], V[a]; d = x["decision"]; th = x["where"]; assert v["verdict"] == "false" and th in T4 and T4[th]["decision_ids"] == ["M8-Matt-" + d], (a, th)
    chk = ("Checked before the ruling by the Matthew session: rival_answer.py (p0_scripts/trail/fixconf/rival_answer.py) printed each position of the entry that names a rival, and the session read them." if d in PRE else
           "Not checked before the ruling. Checked after it, on 2026-12-22, by the Matthew session in the same way (rival_answer.py, then reading the sentences quoted here).") + EXTRA.get(d, "")
    out.append({**base, "id": "FCTHIN-%02d" % n, "from": "the confirm lane FC, sitting 1 (matt_fixconf_FC_a1#e1), its verdict on item %s" % a,
                "decision": "The passage stands as it is, and %s (addendum_4) stays open. The confirm reader judged false the claim that the entry carries the live rival and its answer, but it judged against the witness our packet gave it, the story's still_open sentence alone (packets.v1), not the entry's positions, where the readers' rivals are; that was a fault of our packet. The positions name rivals and what each loses on, in the readers' own words (quoted below byte for byte); whether they answer the live rival the record reader named is %s's own question. Under the course C ruling this goes to the end review, not to a further sitting." % (th, th),
                "order": "The confirm reader wrote: \"%s\"" % v["why"], "positions_quoted": [quote(d, *q) for q in Q[d]], "checked": chk,
                "source": {"path": FC1, "sha256": H(FC1), "at": "verdict on item %s" % a, "packet_items": {"path": ITEMS, "sha256": H(ITEMS)}, "entries": {"path": DIS, "note": "the quoted fields are in this record, which pins this file's digest among its inputs; so this file names the record by path only"}}, "decision_ids": ["M8-Matt-" + d], "linked_item": th, "routed_by": RB})
R = {json.loads(l)["decision_id"]: json.loads(l) for l in (B / ROWS).read_text(encoding="utf-8").splitlines() if l}; s65 = "The doubt about that edge is whether the call to hear could be a doorway to 11:16, which at 13:9 and 13:43 it is not (INFERRED)."
assert R["M8-Matt-065"]["strongest_rejected_alternative"].count(s65) == 1 and IT["R002"]["decision"] == "065" and V["R002"]["verdict"] == "false"
out.append({**base, "id": "FCROW-01", "from": "the confirm lane FC, sitting 1 (matt_fixconf_FC_a1#e1), its verdict on item R002", "decision": "The passage stands as it is and the row is not changed. The confirm reader found one clause of the row's strongest_rejected_alternative contradicted by the text; it was found after the last row fix round, and the orchestrating session ruled on 2026-12-22 that it goes to the end review.",
            "order": "The row says: \"%s\" The confirm reader wrote: \"%s\"" % (s65, V["R002"]["why"]), "source": {"path": ROWS, "sha256": H(ROWS), "field": "strongest_rejected_alternative", "at": "M8-Matt-065", "verdict": {"path": FC1, "sha256": H(FC1), "at": "verdict on item R002"}}, "decision_ids": ["M8-Matt-065"], "routed_by": RB})
assert not ({o["id"] for o in out} & USED), {o["id"] for o in out} & USED
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out))
print(len(out), "items:", ", ".join("%s (%s)" % (o["id"], o["decision_ids"][0][-3:]) for o in out))
