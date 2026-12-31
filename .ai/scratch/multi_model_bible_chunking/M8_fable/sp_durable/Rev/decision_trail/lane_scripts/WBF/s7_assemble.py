import sys, re, json, os, hashlib
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
OUT = os.path.dirname(WORK)
def h(rel): return hashlib.sha256(open(os.path.join(SP, rel), "rb").read()).hexdigest()
items = []
for n in (1, 2, 3, 4): items += json.load(open(os.path.join(WORK, "items_p%d.json" % n), encoding="utf-8"))
acc = json.load(open(os.path.join(WORK, "account.json"), encoding="utf-8"))
meta = {m["id"]: m for m in acc["packet_meta"]}
assert [i["id"] for i in items] == ["C%02d" % k for k in range(1, 91)]
for i in items:
    assert i["verses"] == meta[i["id"]]["verses"], (i["id"], i["verses"], meta[i["id"]]["verses"])
    assert i["verdict"] in ("holds", "holds_with_a_remark", "refuted")
    if i["id"] in ("C44", "C52", "C59"):
        i["measured"] += " The T3B ruling's bindings (read by s6_rulings.py) order a denial of a sign to be written as 'no SBL sign', which is the form the new sentence uses."
with open(os.path.join(WORK, "items.jsonl"), "w", encoding="utf-8", newline="\n") as f:
    for i in items: f.write(json.dumps(dict(i, reviewer="rev_review_wbf_a1", execution="rev_review_wbf_a1#e1"), ensure_ascii=False) + "\n")
open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n").write(json.dumps({"next": "DONE", "saved": len(items)}) + "\n")
L = json.load(open(os.path.join(WORK, "label_only.v1.json"), encoding="utf-8"))
WHY = {4: "that the family 'turns from praise to charge' is the row's reading; the file fact keeps EXTRACTED",
 13: "third person is a grammatical label, INFERRED by the strategy's tier rule; the two slices keep EXTRACTED",
 22: "the inventory's silence at 6:17 is a file fact; what the seam rests on is the row's conclusion",
 31: "'ends the acclamation' is a conclusion; the slice from Rev_rp.txt is the file fact",
 40: "'ends the fourth sounding' is a conclusion; the quoted words are the file fact",
 49: "'close the command' is a conclusion; the slice is the file fact",
 58: "'a new event with new participants' is a conclusion drawn from the two slices",
 67: "'ends the presentation' is a conclusion; both witnesses' words at 13:4 are file facts",
 76: "'heads a new vision' is a conclusion; the two words are in Rev_rp.txt",
 85: "'ends the vintage' is a conclusion; the slice is the file fact",
 94: "'ends the sanctuary scene' is a conclusion; the slice is the file fact",
 103: "'ends bowl five' is a conclusion; the slice is the file fact",
 112: "'a first-person hearing' is a grammatical label; the family listing is the file fact",
 121: "'the description closes' is a conclusion; the slice is the file fact",
 130: "the record of the pilcrow is the file fact; 'informs and decides nothing' is the row's weighing, which the old sentence had under EXTRACTED",
 139: "'closes the judgment scene' is a conclusion; the slice is the file fact",
 148: "'the saying ends' is a conclusion; the slice is the file fact",
 157: "'first-person self-naming' is a grammatical label; the cal_no_onset listing is the file fact",
 166: "'third-person' and the absence of a speech form before it are the row's reading of the bytes; the slice is the file fact",
 175: "'ends the response' is a conclusion; the slice is the file fact"}
lor = [{"verses": L[k]["verses"], "field": L[k]["field"], "tier_right": True, "why": WHY[k]} for k in sorted(WHY)]
tr = json.load(open(os.path.join(WORK, "tools_res.json"), encoding="utf-8"))
grams = [l[4:].split(" || ")[0] for l in open(os.path.join(WORK, "ngram_after.txt"), encoding="utf-8").read().split("\n") if l.strip()]
newg = [l[4:].split(" || ")[0] for l in open(os.path.join(WORK, "ngram_after.txt"), encoding="utf-8").read().split("\n") if l.startswith("NEW ")]
suite_a = json.loads(open(os.path.join(WORK, "suite_out.txt"), encoding="utf-8").read().split("\n---STDERR---")[0])
suite_b = json.loads(open(os.path.join(WORK, "suite_before_out.txt"), encoding="utf-8").read().split("\n---STDERR---")[0])
tool_runs = [
 {"tool": "run_validator_suite.py", "args": "work/after.jsonl (private copy of AFTER)", "rc": tr["suite_rc"], "result": "hard_status %s; per_check %s; triage_flags %d. The only RED member is ngram7; it names %d repeated strings, all file names, tier words and stock disclosure wording, listed here: %s. One of them is new against BEFORE: %s." % (suite_a["hard_status"], json.dumps(suite_a["per_check"]), suite_a["triage_flags"], len(grams), "; ".join("'%s'" % g for g in grams), "; ".join("'%s'" % g for g in newg))},
 {"tool": "run_validator_suite.py", "args": "work/before.jsonl (private copy of BEFORE, run for comparison only)", "rc": 1, "result": "hard_status %s; per_check %s; triage_flags %d. ngram7 is RED in BEFORE too, with 43 strings, 41 of which are among the 42 named for AFTER." % (suite_b["hard_status"], json.dumps(suite_b["per_check"]), suite_b["triage_flags"])}]
for p in ["W%d" % n for n in range(1, 11)]:
    s = tr["parts"][p]["summary"]
    tool_runs.append({"tool": "_validate_writer_part_rev.py", "args": "work/part_%s.jsonl --part %s (chunk_index_in_book reset to 1..%d)" % (p, p, tr["parts"][p]["rows"]), "rc": tr["parts"][p]["rc"], "result": "verdict %s; tiling %s; check_tiling %s; covered %s of %s verses; problems %s; warnings %s" % (s["verdict"], s["tiling"], s["check_tiling"], s["covered_verses"], s["assigned_verses"], s["problems"], s["warnings"])})
nh = sum(1 for i in items if i["verdict"] == "holds"); nr = sum(1 for i in items if i["verdict"] == "holds_with_a_remark"); nx = sum(1 for i in items if i["verdict"] == "refuted")
fer = [
 {"row_id": "W6-005", "verses": "13:1-13:4", "what": "In boundary_rationale the sentence 'Both verb forms are singular' now follows the new sentence that quotes two verbs from 13:2 and 13:4, one of them plural, and no longer follows the sentences about the standing verb of 13:1 that it describes.", "why": "As the row stands in AFTER the sentence reads as a false statement about 13:2 and 13:4. Reordering, or naming the standing verb of 13:1 in it, would restore the meaning. This is the one refuted change (C33)."},
 {"row_id": "W4-005", "verses": "6:9-6:11", "what": "In boundary_rationale the first sentence says the fourth rider's grant 'ends 6:8' and quotes four words that stand in the middle of the last sentence of 6:8; in Rev_rp.txt that sentence goes on after them with the means of killing. The wording is unchanged from BEFORE apart from the side word, and it stands under EXTRACTED.", "why": "The quoted words are not where the verse or the grant ends, so 'ends' is not a file fact as written. It is outside the changed words and I correct nothing; it bears on no edge, since the onset at 6:9 rests on the seal formula."},
 {"row_id": "W8-010", "verses": "19:1-19:4", "what": "strongest_rejected_alternative now reports what TBESG's entries, following Abbott-Smith, say about a Hebrew phrase and about two Hebrew verbs, while the row's strong_or_hebrew_tags_used is an empty list in AFTER as in BEFORE. No lexicon file is pinned to this lane.", "why": "Whether lexical evidence from outside the two Greek witnesses may be offered for a rival, whether the lexicon says what is reported, and whether the tags field should record it, are for the boss; I measured only where the two Greek words stand. Nothing here selects a reading."},
 {"row_id": "W8-011", "verses": "19:5-19:8", "what": "The same two sentences on TBESG and Abbott-Smith stand in this row's strongest_rejected_alternative, with strong_or_hebrew_tags_used empty.", "why": "As for 19:1-19:4; also the second sentence is word for word the same in both rows."},
 {"row_id": "W4-001", "verses": "6:1-6:2", "what": "In boundary_rationale the first sentence ends 'closing the throne scene (INFERRED) before it (EXTRACTED)'.", "why": "The tier word splits 'the throne scene before it'; setting it after 'before it' would read cleanly (C01)."},
 {"row_id": "W10-005", "verses": "22:6-22:7", "what": "boundary_rationale says the mark at 22:8 gives the self-naming 'an RP paragraph of its own'.", "why": "pmarks_Rev.json has the next RP pilcrow at 22:10, so that paragraph is 22:8-22:9 and holds more than the self-naming (C74)."},
 {"row_id": "W7-009", "verses": "16:2-16:2", "what": "boundary_rationale concludes that RP gives the bowl 'a paragraph to itself' one sentence before it discloses the mark at 16:3 on which that conclusion also depends.", "why": "Order of sentences only; the statement is true (C43)."}]
D = {"attempt_id": "rev_review_wbf_a1", "execution_id": "rev_review_wbf_a1#e1", "book": "Rev", "lane": "WBF",
 "rows_files": [{"path": "Rev/review/coverage/WBF/" + n, "sha256": h("Rev\\review\\coverage\\WBF\\" + n)} for n in ("before.jsonl", "after.jsonl", "label_only.v1.json")],
 "verdict": "CONFIRMED" if nx == 0 else "NOT_CONFIRMED",
 "diff": {"fields_changed": acc["fields_changed"], "rows_changed": acc["rows_changed"], "index_changes": acc["index_changes"], "unlisted": acc["unlisted"], "missing": acc["missing"], "label_only_unequal": acc["label_only_unequal"]},
 "label_only_read": lor, "per_change": items, "tool_runs": tool_runs, "for_end_review": fer,
 "greek_collation": None,
 "summary": "Of the 90 changed statements %d hold, %d hold with a remark and %d is refuted, so the verdict is NOT_CONFIRMED on that one change alone. The refuted change is the new sentence in the row 13:1-13:4: what it says is true of 13:2 and 13:4 in both witnesses, but it was inserted before 'Both verb forms are singular', which now reads as a false statement about the two verbs it quotes. Every near and far side word now names the right side, every mark, family listing, stem count and strategy citation I re-measured stands where the new sentences say, and the added tier words fit. The five remarks are small, and two of them are the same remark in two rows: a tier word set inside a phrase at 6:1-6:2, a conclusion one sentence ahead of its evidence at 16:2, a lexicon report I could not check with one clause of it under the wrong tier at 19:1-19:4 and 19:5-19:8, and 'a paragraph of its own' at 22:6-22:7 where the RP paragraph is two verses long. The diff is 155 fields in 79 rows plus 88 index changes, and every one of them is one of the 90 or one of the 180 label-only changes, with nothing unlisted, missing or unequal; the twenty label-only changes I read carry the right tier word. The ten part validators are GREEN with no problem, and the suite is RED only in its ngram7 member, in BEFORE as in AFTER, on file names and stock disclosure wording." % (nh, nr, nx),
 "unresolved_uncertainty": [
  {"what": "What TBESG and Abbott-Smith say about the acclamation word and the verb of 19:5 was not read: no lexicon file is pinned to this lane.", "why_it_matters": "The two changes at 19:1-19:4 and 19:5-19:8 hold only as reports; if the lexicon says otherwise they fall."},
  {"what": "The measuring scripts the rows name (m_w8.py, measure_w9.py, s4_measure.py, s07_lists.py, w10_measure.py) are not pinned and were not seen. I re-measured each count with my own accent-stripped sweeps of Rev_rp.txt.", "why_it_matters": "The counts are confirmed; that those scripts exist and return them is not."},
  {"what": "The four packets were each opened whole with the file-reading tool, one call each, and each came back in one result with no truncation notice (254, 351, 305 and 116 numbered lines). A script of mine also parsed the packets, only to match their OLD and NEW text against the row files.", "why_it_matters": "The reading is measured by the orchestrator; this is what was displayed."},
  {"what": "Not read whole: book_strategy_Rev.md outside the three sections copied in the brief (searched by pattern for the lines cited); TOOLKIT.md (hashed only); the three rulings beyond the one key each, which was printed shortened to 330 characters an entry; greek_lib.py, web_greek_offset_map.json, verse_inventory.json and rev_web_departures.v1.json (hashed, not otherwise used); the validators' own reports beyond the ngram7 member and the status lines.", "why_it_matters": "A rule in an unread part could bear on a changed sentence; the FLAGS members of the suite (web_quotes, refs_mirror, universals, register) were not triaged, and their flag count rose from 3679 in BEFORE to 3700 in AFTER."},
  {"what": "Every grammatical label in my reasons (singular, plural, first person) is my own reading of the bytes and is INFERRED; no morphology layer is staged.", "why_it_matters": "The one refutation rests on reading the worshipping verb of 13:4 as plural."},
  {"what": "Whether a tool wrote anything outside OUT was not checked, since a listing is barred. The suite's own output names its report file inside work, and the part validator's header says it writes no file.", "why_it_matters": "The hard stop on writes outside OUT is reported on the tools' own statements, not on an inspection."},
  {"what": "The budget of roughly 24 tool calls was exceeded; about 35 were made, several of them re-runs because command output was too long for the harness.", "why_it_matters": "Cost only; no check was skipped."}],
 "e19_selfreport": "I ran no listing, no glob, no existence check and no recursive search. Every file was opened by its exact path, from the brief or one I wrote myself under OUT\\work. No transcript, .output file or compaction summary was opened; three command outputs were diverted by the harness to its own tool-results files, which I did not open and re-ran instead. I ran no git, wrote no receipt and touched no registry. Everything I wrote is under OUT: the deliverable, and scripts, copies, saved units and tool reports under OUT\\work.",
 "limit": "one blind confirmation of late changes to the reasons; candidate-only, non-authorizing research"}
def greek_runs(s): return re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019 ,.·;]*", s)
body = json.dumps(D, ensure_ascii=False)
runs = greek_runs(body)
bad = [r for r in runs if not any(r.strip(" ,.·;") in t for t in list(RP.values()) + list(SBL.values()))]
D["greek_collation"] = {"strings_checked": len(runs), "all_found": len(bad) == 0, "method": "s7_assemble.py scans the finished deliverable for every run of Greek-script characters and tests each as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt. I wrote no Greek in this deliverable on purpose: places are named by verse and position, so the scan finds %d runs." % len(runs)}
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
fp = os.path.join(OUT, "confirm_WBF.json")
with open(fp, "wb") as f: f.write(out.encode("utf-8"))
chk = json.loads(open(fp, encoding="utf-8").read())
print("written", fp, "bytes", len(out.encode("utf-8")), "sha256", hashlib.sha256(open(fp, "rb").read()).hexdigest(), "CR bytes", open(fp, "rb").read().count(b"\r"))
print("verdict", chk["verdict"], "holds", nh, "remark", nr, "refuted", nx, "per_change", len(chk["per_change"]), "label_only_read", len(chk["label_only_read"]), "greek runs", len(runs), "bad", len(bad), "tool_runs", len(chk["tool_runs"]))
print("remarks:", [i["id"] for i in items if i["verdict"] == "holds_with_a_remark"], "refuted:", [(i["id"], i["verses"]) for i in items if i["verdict"] == "refuted"])
print("warnings by part:", {p: tr["parts"][p]["summary"]["warnings"] for p in tr["parts"]})
