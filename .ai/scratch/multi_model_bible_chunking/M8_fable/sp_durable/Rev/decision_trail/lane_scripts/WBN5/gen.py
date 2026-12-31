import json, re, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN5"
items = [json.loads(l) for l in open(OUT + r"\work\items.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
by = {i["unit"]: i for i in items}
assert len(items) == 34 and len(by) == 34, len(items)
# re-hash every pin against the brief
brief = open(SP + r"\Rev\phase0_lanes\BRIEF_WBN5.md", encoding="utf-8").read()
pins = re.findall(r"^\| `(SP\\[^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M)
bad = [p for p, d in pins if hashlib.sha256(open(SP + p[2:], "rb").read()).hexdigest() != d]
assert not bad, bad
pind = dict(pins)
order = ["W3_001", "W3_002", "W3_003", "W3_004"] + ["W5_%03d" % n for n in range(1, 14)]
for k in order:
    for suf in ("_1_row_and_notes", "_2_first_ruling"):
        assert by[k + suf]["sha256"] == pind["SP\\Rev\\review\\coverage\\WBN5\\" + k + suf + ".md"], k + suf
OVR = {
 ("W5_011", 4): {"handled_by": None, "outcome": "nothing_changes", "why": "The seam 11:2/11:3 opens the accepted row on 11:3-11:6, and no finding was filed on it. For a row that runs on from 11:1: 11:3 opens on a connective and a first-person future with no speech verb in both witnesses, it is in no formula family, RP has no pilcrow there, and the strategy (line 269) records that the text gives no mark of where the speech of 11:1-11:3 stops. For the seam: the commands laid on the seer end with 11:2, where both witnesses print a full stop, the speech turns at 11:3 to the two witnesses, and the strategy's unit_type table (line 223) gives 11:1-11:2 as an example of a prophetic_act unit. The seam stands; the accepted row calls its opening edge weak, holds medium_low and leaves the end of the speech to the end review. A strategy ruling that a row may not begin inside a speech would change this."},
}
SUB = [("(REPORTED from L1F's reading of line 229, which my Grep could not print)", "(line 229, printed by ctx.py: the candidates the record expects are 8:1, 11:14, 11:19, 15:1 and 22:21)")]
def clean(s):
    for a, b in SUB: s = s.replace(a, b)
    return s
passages = []; settled = []; nprob = 0; nnull = 0
for k in order:
    s1 = by[k + "_1_row_and_notes"]; s2 = by[k + "_2_first_ruling"]
    probs = []
    h = s2.get("problems_handled", [])
    for n, p in enumerate(s1.get("problems", [])):
        q = h[n] if n < len(h) else {}
        o = OVR.get((k, n), {})
        why = o.get("why") or clean((p.get("why", "") + " " + q.get("why", q.get("note", ""))).strip())
        hb = o["handled_by"] if "handled_by" in o else (q["handled_by"] if "handled_by" in q else p.get("handled_by"))
        oc = o.get("outcome") or q.get("outcome") or p.get("outcome") or p.get("prelim_outcome")
        assert oc in ("nothing_changes", "correction", "for_end_review", "boundary"), (k, n, oc)
        probs.append({"note": p["note"], "what": p["what"], "true_on_the_bytes": p["true_on_the_bytes"],
                      "still_true_of_the_accepted_text": p.get("still_true_of_the_accepted_text", p.get("still_true")),
                      "handled_by": hb, "outcome": oc, "why": why})
        nprob += 1; nnull += hb is None
    bd = [re.sub(r" \(weighed under [^)]*\)", "", b) for b in s1.get("boundaries_in_doubt_before_the_ruling", [])]
    passages.append({"packet_row": s1["packet_row"], "verses": s1["verses"], "accepted_rows": s1.get("accepted_rows", [s1.get("accepted_row")]),
                     "problems": probs, "boundaries_in_doubt_before_the_ruling": bd, "conclusion": s2["conclusion"]})
    for sp in s2.get("settled_points", []):
        settled.append({"point": sp["point"], "row_id": sp["row_id"], "after_reading_the_notes": sp["after"], "why": sp["why"]})
fer = [
 {"row_id": "W5-011", "verses": "11:1-11:2", "what": "The WEB supplies a subject, 'Someone said', at 11:1 where RP and SBLGNT have a bare participle of saying with no named speaker; rev_web_departures.v1.json has no entry at 11:1.", "why": "Measured: Rev_web_clean.txt line 286 holds the two words; both Greek verse lines have the participle alone; the departures list holds nine verses and not 11:1. The reviewer recorded it as an open point and filed no finding, and no ruling touched it. The accepted row on 11:1-11:2 argues from the Greek and says the speaker is not named, so no sentence of it is false. Whether a supplied indefinite subject counts as a departure in speaker that the pinned list should carry is a question about the list for the whole book, not a correction of this row.", "from": ["L2O, step 6"]},
 {"row_id": "W5-013", "verses": "11:7-11:13", "what": "The boundary_evidence_refs entry at web:Rev.11.12 still glosses the WEB's words as 'following RP's person' under the entry's one tier word EXTRACTED.", "why": "L2O-W5-018 named this entry beside the device_notes sentence; the fix-up corrected the two prose fields and left the entry. On the like entry at 11:3 (L2O-W5-011) the first judge ruled that a reading under a refs entry's one tier word is a question of the entry grammar for the whole part and campaign and sent it to the end review. This entry belongs to that same open question; the row's prose already gives the person labels as INFERRED. At 11:12 RP's hearing verb is a first-person form and SBLGNT prints a signed longer form; the item does not rest on which is read.", "from": ["L2O, step 7"]},
]
d = {"attempt_id": "rev_review_wbn5_a1", "execution_id": "rev_review_wbn5_a1#e1", "book": "Rev", "lane": "WBN5", "parts": ["W3", "W5"],
 "rows_files": [{"path": "Rev/review/accepted/W3_rows.jsonl", "sha256": hashlib.sha256(open(SP + r"\Rev\review\accepted\W3_rows.jsonl", "rb").read()).hexdigest()},
                {"path": "Rev/review/accepted/W5_rows.jsonl", "sha256": hashlib.sha256(open(SP + r"\Rev\review\accepted\W5_rows.jsonl", "rb").read()).hexdigest()}],
 "passages": passages, "settled_points": settled, "corrections_on_accepted": [], "boundary_changes": [], "for_end_review": fer,
 "accepted_rows_sha256_after": {},
 "summary": "All 34 reading packets of parts 3 and 5 (17 passages, 4:1-5:14 and 8:6-11:14) were opened whole, one at a time, the row-and-notes packet before the first-ruling packet. In part 3 the unseen notes are bare token addresses and lexicon field names, with one text (the undecoded parse code of the amen at 5:14) that touches no claim of the row. In part 5 the unseen notes are one reviewer's eight step notes per passage; they report %d problems in all, and every one that was a row defect had been filed as a finding and either corrected in the accepted text or sent to the end review. Six seams were put in doubt by a note (8:5/8:6, 8:6/8:7, 9:11/9:12, 10:7/10:8, 10:11/11:1, 11:2/11:3) and one interior cut (11:10/11:11); each was weighed on the witness bytes and the binding strategy and each stands, with the rival and the end-review question already carried by the accepted rows. No correction and no boundary change is ordered; no settled point changes. Two items go to the end review: the WEB's supplied speaker at 11:1, which the departures list does not carry, and one refs entry at 11:12 left out of a class question already open." % nprob,
 "unresolved_uncertainty": [
  {"what": "The 34 packets were read whole with the file-reading tool. Not read: TOOLKIT.md, the T1B, T3B and FXB rulings, the two word-study extracts, greek_lib.py, rev_lib.py, the offset map and the verse inventory (their digests were matched; they were not opened because no correction was made). Of the strategy, sections 8, 10 and 11 were read as copied in the brief, and lines 54-57, 86, 88, 175, 176, 201, 223, 227, 243 and parts of lines 229, 254 and 269 by Grep and ctx.py; the rest was not read.", "why_it_matters": "A rule in an unread part of the strategy or the toolkit could bear on one of the seams weighed here."},
  {"what": "The parse codes that the first rulings and the reviewers quote from the word-study extract were not re-measured; they stay REPORTED to this ruling. No decision here rests on one of them alone.", "why_it_matters": "If a quoted parse code were wrong, the first ruling that used it could be affected, though not the witness-byte facts measured here."},
  {"what": "In part 3 the unseen notes are pointers into layer_recheck records. Only one such record was opened (the amen of 5:14, in lens_L2_W3.json); the claims and verdicts behind the other pointers were not opened, since a pointer states nothing.", "why_it_matters": "If the first judge had also not seen the verdicts of those records, a CONFLICTS or UNAVAILABLE verdict could stand unread; the first ruling reports none filed in part 3 (L2 57 HOLDS and 1 UNAVAILABLE, L2O 37 HOLDS and 5 UNAVAILABLE), which is REPORTED here."},
  {"what": "For part 5 the packets show unseen step notes of L2O only. Whether the first judge saw L2O's own unresolved_uncertainty entry on the WEB wording at 11:1 is not known to this ruling.", "why_it_matters": "If it was seen and left without comment, the end-review item on 11:1 repeats a matter already passed over on purpose."},
  {"what": "The validators were not run, as the brief orders when there is no correction. The quotation check here (m.py rowq) covers Greek runs that carry an rp: or sbl: token in three prose fields, 53+44+21 in part 3 and 155 in part 5, all exact; Greek in boundary_evidence_refs entries was not collated by it.", "why_it_matters": "A mis-sliced quotation inside a refs entry would not be caught by this ruling."}],
 "e19_selfreport": "No listing, no glob and no existence check was run. Every Read, Grep and script opened one exact file path named in the brief or a file of this lane under OUT. Grep was called twice, each time on the one exact path of book_strategy_Rev.md, and grep once on the exact path of Rev_web_clean.txt. Nothing was written outside OUT. No git, no receipt, no registry, no transcript.",
 "limit": "one BOSS reading of notes; candidate-only, non-authorizing research"}
s = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
gr = re.findall(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]+", s)
d["greek_collation"] = {"greek_script_runs_in_deliverable": len(gr), "method": "gen.py regex over the finished JSON text (Greek, Greek Extended and the critical-sign block); every variant site is named by verse and position and no Greek string is written, so there is nothing to collate"}
assert not gr, gr[:5]
s = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
b = s.encode("utf-8"); assert b"\r" not in b
open(OUT + r"\notes_WBN5.json", "wb").write(b)
json.loads(open(OUT + r"\notes_WBN5.json", encoding="utf-8").read())
open(OUT + r"\work\cursor.json", "wb").write(b'{"next": "DONE", "saved": 34}\n')
print("sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b))
print("pins rechecked", len(pins), "mismatch", bad)
print("passages", len(passages), "problems", nprob, "handled_by_null", nnull, "settled", len(settled), "changes", sum(x["after_reading_the_notes"] != "stands" for x in settled), "end_review", len(fer))
for p in passages: print(p["packet_row"], p["verses"], [(x["outcome"], x["handled_by"] is None) for x in p["problems"]], len(p["boundaries_in_doubt_before_the_ruling"]))
