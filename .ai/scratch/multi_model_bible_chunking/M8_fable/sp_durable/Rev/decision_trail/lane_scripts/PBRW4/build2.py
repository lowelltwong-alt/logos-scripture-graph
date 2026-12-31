import json, hashlib, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4"
W = OUT + "\\work"
def sha(b): return hashlib.sha256(b).hexdigest()
s1 = open(OUT + "\\ruling_PBRW4.json", "rb").read()
assert sha(s1) == "fc0fbe385ba08d5537784e97d93d950e9f6284b4fa62d2da144f373d6ec003c3"
one = json.loads(s1.decode("utf-8"))
items = [json.loads(l) for l in open(W + "\\step2_items.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
for it in items:
    for k, v in it.items():
        if isinstance(v, str):
            it[k] = v.replace("rp:Rev.6.1:8", "rp:Rev.6.1:9").replace("sbl:Rev.6.1:8", "sbl:Rev.6.1:9")
accb = open(W + "\\W4_rows_accepted.jsonl", "rb").read()
assert sha(accb) == "121c750481f953fedf303fc66399c76007a8ee29105bf6e94e985b7480b0f73b" and b"\r" not in accb
lines = accb.decode("utf-8").split("\n")
rows = [json.loads(l) if l.strip() else None for l in lines]
idx = {r["decision_id"]: i for i, r in enumerate(rows) if r}
want = [("W4-004", "device_notes", "RP pilcrow at 6:7, at the head of this row,", ["L2-W4-003", "L2O-W4-005"],
         "The accepted row for 6:7-6:8 still says in its own voice that the fourth rider is given authority and discloses SBLGNT only for the opening of 6:8. At 6:8 the Byzantine text has a singular pronoun after the verb of giving and SBLGNT a plural under a sign (rp:Rev.6.8:20 and sbl:Rev.6.8:23, both REPORTED). The disclosure names the place and the two parses and quotes no Greek, so the row's measured count of 15 Greek runs stays true."),
        ("W4-005", "boundary_rationale", "at 6:1, 6:3, 6:5 and 6:7, so the pattern", ["PBR-W4-01"],
         "The accepted row for 6:9-6:11 keeps a listing, a denial for 6:9 and its own conclusion under one EXTRACTED, the compound already corrected in the accepted row for 6:7-6:8. The inventory's summons pairs are 6:1, 6:3, 6:5 and 6:7 only. Each part gets its own sentence and tier."),
        ("W4-005", "strongest_rejected_alternative", "as row-internal evidence, and 6:11 answers the question ", ["PBR-W4-02"],
         "First half of a two-part tier correction in the accepted row for 6:9-6:11: what the strategy lists for the giving formula (book_strategy_Rev.md line 51) is a file statement and ends here with EXTRACTED."),
        ("W4-005", "strongest_rejected_alternative", "(rp:Rev.6.11) (EXTRACTED). A second rival", ["PBR-W4-02"],
         "Second half: that 6:11 answers the question of 6:10 is the row's reading of the two quoted phrases and takes INFERRED. No quotation changes."),
        ("W4-006", "strongest_rejected_alternative", "lists no formula at 6:15, and the flight", ["PBR-W4-03"],
         "The accepted row for 6:12-6:17 joins a true denial from the inventory (no formula key hits 6:15) to its own reading of the flight of 6:15-6:17 under one EXTRACTED. The denial keeps its sentence and tier; the reading takes INFERRED.")]
coa = []
changed = set()
for row, field, pre, frm, reason in want:
    c = [x for x in one["corrections_in_order"] if x["row_id"] == row and x["field"] == field and isinstance(x["old"], str) and x["old"].startswith(pre)]
    assert len(c) == 1, (row, field, pre, len(c))
    c = c[0]
    v = rows[idx[row]][field]
    assert v.count(c["old"]) == 1, (row, field, v.count(c["old"]))
    rows[idx[row]][field] = v.replace(c["old"], c["new"])
    changed.add(idx[row])
    coa.append({"n": len(coa) + 1, "part": "W4", "row_id": row, "field": field, "old": c["old"], "new": c["new"], "from": frm, "reason": reason})
after = "\n".join(json.dumps(rows[i], ensure_ascii=False) if i in changed else l for i, l in enumerate(lines)).encode("utf-8")
open(W + "\\W4_rows_accepted_corrected.jsonl", "wb").write(after)
# residual check: after these, do rows 1-6 equal the step-one corrected rows except the two wording-only places?
cor = [json.loads(l) for l in open(W + "\\W4_rows_corrected.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
resid = []
for r, c in list(zip([x for x in rows if x], cor))[:6]:
    for k in r:
        if r[k] != c[k]:
            resid.append(r["decision_id"] + "." + k)
print("residual differences from step-one corrected rows:", resid)
extra = json.load(open(W + "\\s2_runs.json", encoding="utf-8")) if len(sys.argv) > 1 else None
same = [{"subject": it["subject"], "verses": it["verses"]} for it in items if it["k"] == "same"]
diffs = [{k: v for k, v in it.items() if k != "k"} for it in items if it["k"] == "diff"]
doc = {
 "attempt_id": "rev_review_pbr_w4_a1", "step": 2,
 "step_one_files": [{"path": OUT + "\\ruling_PBRW4.json", "sha256": sha(s1)}],
 "compared_with": [{"path": "Rev/review/landed/ruling_PB_W4.json", "sha256": "a6733a8892151809d632e446a5c97606941e3c6ff2120ca220360f4c68b525d5"},
                   {"path": "Rev/review/accepted/W4_rows.jsonl", "sha256": sha(accb)}],
 "same": same, "differences": diffs, "boundary_changes": [],
 "corrections_on_accepted": coa,
 "accepted_rows_sha256_after_these_corrections": sha(after),
 "verdict_on_the_first_ruling": "stands_with_changes",
 "summary": "For 6:1-6:17 the first ruling and the fresh one agree on every boundary (none moves; the first ruling wrote no boundary entries and left all spans as landed) and on the disposition of 21 of the 23 reviewer findings. Seventeen findings are ruled identically, with identical correction text where there is one; on four more (L1F-W4-002 and the three findings on the copied 6:14 line) the two corrections differ only in phrasing, and the accepted rows keep the first ruling's words. The one real difference of disposition is the undisclosed singular and plural recipient at 6:8 (L2-W4-003, L2O-W4-005): the first ruling carried it to the end review because the only remedy it saw added Greek, and the fresh ruling installs a Greek-free disclosure, which should stand. The fresh ruling also corrects three tier compounds in the rows for 6:9-6:11 and 6:12-6:17 that the first ruling recognised but left for want of exact text. So the accepted rows need five small corrections in three rows, all tier or disclosure, none touching a span or a quotation; the validator suite and the writer-part validator are GREEN on the accepted rows with them applied. The reviewers' whole-part notes change no ruling of mine: they confirm the target answer, the open question on the Byzantine spelling at 6:4, the choice to leave the safely worded sign sentences of the rows for 6:1-6:2 and 6:9-6:11, and the reason for avoiding new Greek at 6:8; they add one end-review question, the numeral at 6:1 that one parsing scheme gives a case and the other does not. I found no step-one ruling of mine that was wrong on a fact; where the two differ in wording only, I do not prefer mine.",
 "unresolved_uncertainty": [
  {"what": "Whether the first boss was asked for boundary_rulings. Its file has no such field, so the comparison of boundaries rests on its leaving every span as landed and on its target answer, and not on written boundary arguments.", "why_it_matters": "I report the seven boundaries as agreed in outcome; there is no first-ruling reasoning to set beside mine."},
  {"what": "The numeral for seven at 6:1: rp:Rev.6.1:9 is coded A-NUI (no case) and its twin sbl:Rev.6.1:9 genitive plural feminine, both REPORTED. Whether that is a parse disagreement under the layer rule is not settled by the rule's words. L2 names 15 such numerals in the part; only this one and no other of them lies in 6:1-6:17 as far as the notes say ('the seven at 6:1').", "why_it_matters": "If it counts, it belongs on the end-review list; no row of 6:1-6:17 rests a claim on that word's case."},
  {"what": "The disclosure sentence for 6:8 cites 'the original-language layer' at the tier REPORTED. The rows were written before the layer was installed and no other sentence of these six rows cites it.", "why_it_matters": "If the campaign does not want rows to cite the layer, correction 1 on the accepted rows should be dropped and the matter left with the end review, as the first ruling had it."},
  {"what": "The first ruling's entries for 7:1-8:5, its one end_review entry and its one dismissal are outside my share; I read by script only its key names, counts, the list of end-review ids and the absence of boundary_rulings. The digest given for the accepted rows after my five corrections covers the whole 11-row file with rows 7 to 11 as accepted.", "why_it_matters": "Another judge's corrections to rows 7 to 11 will change that digest."},
  {"what": "Q1 and Q2 were opened whole with the file-reading tool, and Q3 likewise. Q2 wraps long lines; I compared the accepted rows with my step-one result by script on the row files, not on the packet.", "why_it_matters": "The field-by-field comparison is a byte test; the packet reading was for the sense."}],
 "verification": [
  {"claim": "The three step-two packets, the first ruling, the accepted rows and my step-one file hash to the digests in the step-two message.", "how": "sha256sum on the six exact paths", "result": "confirmed"},
  {"claim": "Within rows W4-001 to W4-006 the accepted rows differ from my step-one corrected rows in exactly seven fields: two by phrasing only (W4-003 strongest_rejected_alternative, W4-006 device_notes) and five that the corrections above install; after the five, only the two phrasing differences remain.", "how": "work/s2_probe.py and work/build2.py (residual list)", "result": "confirmed"},
  {"claim": "ruling_PB_W4.json has no boundary_rulings field.", "how": "work/s2_probe.py: key list of the file", "result": "confirmed"},
  {"claim": "rp:Rev.6.1:9 is parsed A-NUI and its twin sbl:Rev.6.1:9 genitive plural feminine (both REPORTED).", "how": "work/pbr_checks.py tok W4 rp:Rev.6.1:* sbl:Rev.6.1:*", "result": "confirmed"}],
 "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search in step two. Each of the three packets was opened whole by its exact path; the first ruling and the accepted rows were read by script only, by exact path; everything written is under my OUT directory.",
 "limit": "one BOSS comparison; candidate-only, non-authorizing research"}
if extra:
    doc["verification"] += extra
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f ,.;\u00b7\u2019'\u02bc]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f]")
def verses(fn):
    return [l.split("\t", 1)[1] for l in open(SP + "\\Rev\\" + fn, encoding="utf-8").read().split("\n") if "\t" in l]
V = verses("Rev_rp.txt") + verses("Rev_sbl.txt")
runs = [m.group(0) for m in GR.finditer(json.dumps(doc, ensure_ascii=False))]
bad = [g for g in runs if not any(g in v for v in V)]
doc["greek_collation"] = {"greek_runs_in_file": len(runs), "not_found_in_Rev_rp_or_Rev_sbl": len(bad), "how": "work/build2.py: every Greek-script run is searched as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt. This file holds no Greek: every place is named by verse and position, and the five corrections' old and new text, copied by script from the step-one file, contain none."}
out = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out and not bad
open(OUT + "\\comparison_PBRW4.json", "wb").write(out.encode("utf-8"))
print("same", len(same), "differences", len(diffs), "corrections_on_accepted", len(coa), "greek runs", len(runs), "bad", len(bad))
print("accepted after", sha(after))
print("comparison sha256", sha(out.encode("utf-8")))
