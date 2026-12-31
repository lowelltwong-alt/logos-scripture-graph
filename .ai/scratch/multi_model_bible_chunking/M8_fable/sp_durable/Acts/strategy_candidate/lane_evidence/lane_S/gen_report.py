"""gen_report: numbers audit, continuity record, final_message.md (first) and report.json (last, carrying the digest of
final_message.md). Usage: python -B gen_report.py CALLS. Writes only in OUT, LF only."""
import hashlib
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(OUT))
import gen_text as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
CALLS = int(sys.argv[1])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
PINS = {
 r"SP\John\book_strategy_John.md": "c56b8e60982ba7b2ce90cbdb6e9627ad09a3b0afd7411b88e62a8b8eabef5dbf",
 r"SP\..\BIBLE_CHUNKING_METHOD.v9.md": "470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19",
 r"SP\Acts\acts_start_readiness.v1.json": "53e07d34e0287001af8ac81c4c942fc7c28b4497ef1a14608e8434ef406dda41",
 r"SP\campaign\hardness_batch_02.json": "7d3220fea2c92e6ed1eb533bcc7fb365c2b1276e8ef22ace607d61544995c133",
 r"SP\Acts\_validate_strategy_acts.py": "874f3ee8b7104c7978ed8ecbf61a77b23413219565cb120e115abcf2749c9c5d",
 r"SP\Acts\acts_device_inventory.json": "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852",
 r"SP\Acts\Acts_rp.txt": "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82",
 r"SP\Acts\Acts_sbl.txt": "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528",
 r"SP\Acts\Acts_web_clean.txt": "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d",
 r"SP\Acts\pmarks_Acts.json": "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3",
 r"SP\Acts\web_greek_offset_map.json": "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57",
 r"SP\Acts\verse_inventory.json": "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440",
 r"SP\Acts\web_greek_verse_check.json": "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a",
 r"SP\Acts\tools\acts_lib.py": "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c",
 r"SP\..\greek_substrate\tools\greek_lib.py": "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd",
 r"SP\campaign\grader_models.v1.json": "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d",
 r"SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md": "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66",
 r"SP\..\ERROR_PATTERN_LEDGER.v1.md": "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4",
}
inputs = {}
for k, want in PINS.items():
    path = Path(str(SP) + k[2:]).resolve()
    got = sha(path.read_bytes())
    inputs[k] = {"sha256": got, "matches_pinned": got == want}
md = (OUT / "book_strategy_Acts.md").read_text(encoding="utf-8")
plan = json.loads((OUT / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
runs = json.loads((OUT / "validator_runs.json").read_text(encoding="utf-8"))

# ---- numbers audit (E-65)
txt = re.sub(r"\d{4}-\d{2}-\d{2}", " ", md)
txt = re.sub(r"\[v\] \d+ \[fn\]", " ", txt)                      # quoted WEB marker lines carry verse numbers
txt = re.sub(r"\d+:\d+(?:-\d+(?::\d+)?)?(?:/\d+:\d+)?", " ", txt)
txt = re.sub(r"[A-Za-z§+_\-\.]\d+", " ", txt)
found = {}
for m in re.finditer(r"(?<![\w.])(\d{2,})(?![\w:])", txt):
    found.setdefault(int(m.group(1)), txt[max(0, m.start() - 45):m.end() + 25].replace("\n", " "))
vc = {e["verses"] for e in plan["parents"]} | {e["verses"] for e in plan["parts"]}
G = "gen_strategy.py over acts_lib.WEB_VERSES"
MAN = {
 10: "pmarks_Acts.json rp_paragraph_midverse (s03)", 11: "s03 notice sweeps (eleven notice verses)",
 12: "plan_def.py parts, counted by " + G, 16: "s03 seam_marks: parent onsets without an RP pilcrow",
 19: "acts_device_inventory.json paragraph_marks.rp_only", 22: "pmarks_Acts.json web_paragraph_midverse (s03)",
 23: "acts_device_inventory.json SPEECH_ADDRESS pairs", 24: "s03 seam_marks: parent onsets with an RP pilcrow",
 28: "acts_lib.WEB_VERSES chapters (s03)", 35: "s03 seam_marks: parent onsets with a WEB start",
 40: "s03 seam_marks: parent onsets after 1:1", 41: "plan_def.py parents, counted by " + G,
 42: "s03 facts sign_not_diff", 54: "s03 facts diff_not_sign", 60: "pmarks_Acts.json web_footnote_verses (s03)",
 63: "acts_device_inventory.json NARRATIVE_TRANSITION pairs", 81: "s03 facts rp_and_web_starts",
 84: "1004 WEB verses over 12 parts (" + G + ")", 85: "acts_device_inventory.json formulae count",
 100: "pmarks_Acts.json rp_paragraph_starts (s03)", 189: "acts_device_inventory.json paragraph_marks.web_only",
 270: "s03 facts web_starts_on_printed", 271: "pmarks_Acts.json web_paragraph_starts (s03)",
 677: "pmarks_Acts.json sbl_variant_sites (s03)", 689: "pmarks_Acts.json rp_sbl_differences (s03)",
 1002: "acts_lib.SBL_VERSES (s03)", 1004: "acts_lib.WEB_VERSES (s03)", 1005: "acts_lib.RP_VERSES (s03)",
 18: "s03/gen: the pinned inputs verified by sha256 (18 of 18)",
}
panels = {185, 138, 114, 126, 117, 324}
audit = []
REF_ABBREV = {29: "15:29, written '15:20, 29' inside the verbatim scrutiny target '15:1-35 (15:16-18; 15:20, 29; 15:34)'"}
excluded = [{"number": n, "why": w} for n, w in REF_ABBREV.items() if n in found]
for n, ctx in sorted(found.items()):
    if n in REF_ABBREV:
        continue
    if n in (230, 231, 232, 233, 234, 316):
        cls, src = "lineage", "line numbers of BIBLE_CHUNKING_METHOD.v9.md (the cross-generation method record)"
    elif n in MAN:
        cls, src = "acts_measured", MAN[n] + ((" ; also a parent or part verse count (%s)" % G) if n in vc else "")
    elif n in panels:
        cls, src = "acts_measured", "panel verse count, " + G
    elif n in vc:
        cls, src = "acts_measured", "parent or part verse count, " + G
    elif n == int(re.search(r"(\d+) slices were checked", md).group(1)):
        cls, src = "acts_measured", "gen_strategy.py quotation re-check count"
    else:
        cls, src = "neither", "UNCLASSIFIED"
    audit.append({"number": n, "class": cls, "source": src, "context": ctx.strip()})
neither = [a for a in audit if a["class"] == "neither"]

# ---- continuity record (contract: early write, accepted false)
ident = {"brief": "6e31f7d3ad8d35b6787abe80a593cbf0a5377e381c26ed97e38fa956b6690d0b",
         "contract": "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"}
cont = {"schema": "m8_review_delta.v1", "reviewer_id": "acts_strategy_a1", "execution_id": "acts_strategy_a1#e1",
        "input_identities": dict(ident, **{k: v["sha256"] for k, v in inputs.items()}), "previous": None,
        "completed_units": [
            {"id": "U1_inputs", "evidence": "18 of 18 pinned digests matched before use"},
            {"id": "U2_measure", "evidence": "s03_out.json, s04 digest, s05_out.json (sweeps, seams, zones, shifts)"},
            {"id": "U3_draft", "evidence": "book_strategy_Acts.md and strategy_plan_Acts.json generated by gen_strategy.py"},
            {"id": "U4_validate", "evidence": "validator runs %d, last verdict %s" % (len(runs), runs[-1]["verdict"])}],
        "next_cursor": "none: final deliverables written; next is the two blind check lanes (orchestrator)",
        "pending_checks": ["blind check lanes C1 and C2", "Fable end review (OW-28)"],
        "status": "ready_for_final_check", "accepted": False}
(OUT / "continuity_acts_strategy_a1.json").write_bytes((json.dumps(cont, ensure_ascii=False, indent=1) + "\n").encode())

# ---- final_message.md (first)
last = runs[-1]
seams = sum(len(x["internal_parent_seams"]) for x in plan["parts"])
fm = [
 "# Acts Phase 0 lane S (acts_strategy_a1#e1): final message",
 "",
 "- Model claude-opus-5-5, controlling agent, grader_fallback (OW-25), under OW-48. All 18 pinned digests matched. Lane S wrote only in OUT.",
 "- Adopted shape: a notice-panel frame over an episode spine. There are six panels. Five close on fixed formulas found in both witnesses: λόγος with ηὔξανεν at 6:7, 12:24 and 19:20, and the churches notice at 9:31 and 16:5. The book's end, 28:31, carries no growth formula (MEASURED).",
 "- Rivals tested:",
 "  - geographic (1:8): recorded as a programme; it agrees with the seam at 8:3/8:4;",
 "  - two protagonists: recorded as a grouping;",
 "  - journeys: partly adopted (18:22/18:23 left to the rows);",
 "  - speech-keyed: rejected for parents;",
 "  - first-person plural: disclosed as a feature, not a shape.",
 "- Plan: %d parents and %d parts tile %d WEB verses. The parts declare and disclose %d internal parent seams." % (len(plan["parents"]), len(plan["parts"]), sum(p["verses"] for p in plan["parts"]), seams),
 "- Lens: 3. Two blind floor lanes, plus CROSS_BOOK. The third lane counts as decorrelated only if its brief pins slices of Luke 24, Gal 1-2, Rom 15 and 1 Cor 16; otherwise it is one correlated voice.",
 "- For Fable: %d questions, among them the device-onset working rule (cal_no_onset), the panel frame, the place of 12:25, the speech-frame and quotation conventions, the verse-division shifts and the 24:6-8 composite. The 5 device-inventory items are dispositioned and carried unchanged." % len(plan["for_fable_end_review"]),
 "- Validator: %s, exit %d, after %d run(s)." % (last["verdict"], last["exit_code"], len(runs)),
 "- phase0_defects (4):",
 "  - SUMMARY_NOTICE family membership: 13:36 included, 2:47 omitted;",
 "  - 8 RP/SBLGNT verse-division shifts that no Phase 0 file records (13:32/13:33, where WEB follows SBLGNT; 5:39/5:40, at a speech's end);",
 "  - the RP pilcrow layer is silent on every chapter-first verse (0 of 28);",
 "  - ACT24.csv's own 24:6 and 24:8 are not staged for reading.",
 "- Could not do:",
 "  - no apparatus, Western, versional, Septuagint or Luke text is staged, so those claims are REPORTED or UNAVAILABLE;",
 "  - §5 content descriptions beyond the sliced words are INFERRED and need a writer's check.",
 "- E-19: I ran no listing and no glob. I did run three size checks on files I had just written in OUT, and two opens failed on a mistyped path. Both are disclosed in report.json as possible breaches.",
]
assert len(fm) <= 25
fmb = ("\n".join(fm) + "\n").encode("utf-8")
(OUT / "final_message.md").write_bytes(fmb)

# ---- report.json (last)
outs = {}
for n in ("book_strategy_Acts.md", "strategy_plan_Acts.json", "final_message.md", "continuity_acts_strategy_a1.json",
          "s03_out.json", "s05_out.json", "validator_runs.json", "plan_def.py", "gen_text.py", "gen_strategy.py",
          "strategy_template.md", "s03_measure.py", "s04_more.py", "s05_shifts.py", "run_validator.py", "gen_report.py"):
    b = (OUT / n).read_bytes()
    assert b"\r" not in b, n
    outs[n] = sha(b)
report = {
 "attempt_id": "acts_strategy_a1", "execution_id": "acts_strategy_a1#e1", "model": "claude-opus-5-5",
 "grader_role": "controlling agent, grader_fallback (OW-25)", "book": "Acts",
 "inputs_verified": inputs, "outputs": outs,
 "validator_runs": [{"command": r["command"], "exit_code": r["exit_code"], "verdict": r["verdict"]} for r in runs],
 "tested_shapes": T.TESTED,
 "phase0_defects": [
  {"id": "D1", "file": "acts_device_inventory.json", "defect": "SUMMARY_NOTICE membership: 13:36 is in the family (David 'was added to his fathers', a burial idiom inside Paul's speech) and 2:47 is not (a growth clause with προσετίθει).",
   "measurement": "s03 notice_sweep: stem προσετ- in RP at 2:41 2:47 5:14 10:48 11:24 13:36; family SUMMARY_NOTICE = 2:41 5:14 6:7 9:31 11:24 12:24 13:36 16:5 (EXTRACTED); s04 slices of 2:47 and 13:36.",
   "exact_change": "Lane D re-runs its builder with the SUMMARY_NOTICE pattern extended to the imperfect form (προσετίθει) and a constraint excluding the collocation with πρὸς τοὺς πατέρας, then re-pins the inventory; until then the membership question stands in for_fable_end_review."},
  {"id": "D2", "file": "web_greek_offset_map.json (and pmarks_Acts.json)", "defect": "RP and SBLGNT divide eight adjacent verse pairs differently (2:10/2:11, 2:47/3:1, 3:19/3:20, 5:39/5:40, 13:32/13:33, 13:38/13:39, 24:18/24:19; 25:7/25:8 a two-word variant). No Phase 0 file records them, though 'offset zero' holds for verse numbers only; at 13:32/13:33 the WEB divides with SBLGNT, not RP (INFERRED from the sliced English).",
   "measurement": "s05_shifts.py, multiset of skeleton words moved across each adjacent WEB pair, threshold 2; slices in s05_out.json.",
   "exact_change": "Add a top-level key verse_division_shifts to web_greek_offset_map.json (not a zone, so ZONE_KINDS and the strategy validator are unaffected), one entry per pair with the moved words per witness generated by s05's method; have the row suite read it for convention C9."},
  {"id": "D3", "file": "pmarks_Acts.json (staging)", "defect": "The RP pilcrow layer carries no mark at any chapter's first verse (0 of 28), while WEB carries 28 of 28; whether RP prints none there or the staging drops them is not established.",
   "measurement": "s04_more.py census of rp_paragraph_starts and web_paragraph_starts ending '.1'.",
   "exact_change": "Check _stage_phase0_acts.py against RP's source at chapter heads and state the finding in pmarks_Acts.json rp_paragraph_note; until then convention C14 bars the absence as evidence."},
  {"id": "D4", "file": "Acts_rp.txt merge of ACT24.csv", "defect": "The merged RP text joins main-file 24:6 and 24:8 with the separate file's 24:7; the separate file's own 24:6 and 24:8 (zone rp_alternate_file_differs) are not staged for reading, so whether the merged sequence is one any edition prints cannot be measured.",
   "measurement": "s03 zone slices of RP 24:6, 24:7, 24:8; pmarks rp_separate_file note (EXTRACTED).",
   "exact_change": "Stage ACT24.csv's 24:6-8 as a pinned read-only extract beside Acts_rp.txt so a row can disclose it by slicing."},
 ],
 "for_fable_end_review": plan["for_fable_end_review"],
 "numbers_audit": audit,
 "numbers_audit_neither": [a["number"] for a in neither],
 "numbers_excluded_as_verse_references": excluded,
 "conventions_needing_checks": [
  {"id": "C1", "pattern": "every row's onset evidence names a frame-change kind {time, place, cast, audience, travel}; no row's only onset ground is a device hit", "check": "row-form validator member failing on an onset field without a frame-change kind"},
  {"id": "C2", "pattern": "rows holding 2:41, 2:47, 4:4, 5:14, 11:21, 11:24 state notice scope (closes_preceding | opens_following | stands_alone) with both-side evidence; 6:7, 9:31, 12:24, 16:5, 19:20 are parent ends", "check": "field check keyed to the verse list"},
  {"id": "C3", "pattern": "4:1, 10:44, 22:22, 26:24 are each a row's first verse; the twelve speech-end and reaction pairs share a parent", "check": "row-level arm over the verse lists (parent arm MEASURED GREEN here)"},
  {"id": "C4", "pattern": "2:16-2:21, 2:25-2:28, 8:32-8:33, 13:33-13:35, 15:15-15:18, 28:25-28:27 each inside one row", "check": "span-containment arm"},
  {"id": "C5", "pattern": "retellings 11:4-17, 22:6-16, 26:12-18 are speech rows naming the told account (9:1-19 or 10:1-48) in a cross-reference field; differences disclosed, never seam grounds", "check": "field check plus reviewer reading"},
  {"id": "C6", "pattern": "15:23-15:29 and 23:26-23:30 each inside one row; the 23:30 farewell split disclosed", "check": "span-containment arm"},
  {"id": "C7", "pattern": "every sign verse in span listed bare; an RP quotation in a warrant, counterevidence, rival or quotation field at a difference verse discloses SBLGNT when on or across a sign or non-contiguous in SBLGNT", "check": "sign-listing and difference-disclosure arms keyed to pmarks_Acts.json"},
  {"id": "C8", "pattern": "token rules of §3; disclosures at 19:40-41, 24:6-8, 28:29; no row cites 8:37 or 15:34", "check": "validator token arm applied to rows"},
  {"id": "C9", "pattern": "a row whose first or last verse belongs to a shift pair discloses both witnesses' division by slicing", "check": "row arm keyed to the shift list once pinned (D2)"},
  {"id": "C10", "pattern": "one tier form '[TIER]' after the claim in evidence, counterevidence, rival and disclosure fields; negative claims MEASURED only with a named sweep; mark presence EXTRACTED; no language-zone claims; file names only in the provenance field", "check": "regex arm failing on a required field without a tier word"},
  {"id": "C11", "pattern": "no TBD, TODO, XXX, ???, angle-bracket or brace placeholder, or bare ellipsis for omitted evidence", "check": "regex arm"},
  {"id": "C12", "pattern": "no unquoted run of 4 Greek skeleton words or 6 normalized English words (both ASSUMED) in any prose field, compared with the row's span and cited verses", "check": "tool with a must-fail fixture per clause"},
  {"id": "C13", "pattern": "marks recorded at a paragraph's first verse: front seam = mark on first verse, end seam = mark on verse after last; disclose front, interior and end marks", "check": "disclosure arm with off-by-one signature and span-scoped absence arm"},
  {"id": "C14", "pattern": "no row cites the absence of an RP pilcrow at a chapter's first verse", "check": "regex arm on rows starting at verse 1"},
  {"id": "C15", "pattern": "no contested reading stated as the text's meaning without attribution", "check": "reviewer reading (not a form check)"},
 ],
 "method_change_candidates": [
  {"target_section": "8", "change": "Offset-zero numbering between two editions of one language can still hide verse-division shifts; Phase 0 measures, at every adjacent pair, the words one edition prints at a verse's end and the other at the next verse's head, and records them beside the offset map.", "evidence": "Acts: eight pairs by s05_shifts.py, including 13:32/13:33, where WEB divides with SBLGNT, and 5:39/5:40, at a speech's end.", "blast_radius": "every NT book with RP and SBLGNT", "cost": "one sweep script and one map key", "necessity_estimate": "USEFUL to NECESSARY: a row's quoted words can silently belong to the next verse in the secondary witness"},
  {"target_section": "6", "change": "Before a mark layer's absence is used as evidence anywhere, measure its coverage of chapter-first verses and state it.", "evidence": "Acts: RP pilcrows at 0 of 28 chapter-first verses (s04).", "blast_radius": "every book with an RP pilcrow layer", "cost": "one census line in the mark inventory", "necessity_estimate": "USEFUL"},
 ],
 "e19_selfreport": {
  "listed_globbed_or_searched_directories": False,
  "statement": "No listing, no glob and no directory search was run. Grep was used only on named files: the method record (headings), acts_lib.py, greek_lib.py, and this lane's own strategy file. Possible breaches, reported: (1) three PowerShell (Get-Item <named file>).Length calls on output files this lane had just written in OUT (s02_out.txt, s03_digest.txt, s04_digest.txt), used to size output before reading it; this is a stat of a named file, which may fall under the existence-check clause. (2) A Grep against a mistyped greek_lib.py path (missing the M8_fable segment) returned 'Path does not exist'; it was an open by exact path, not a probe.",
 },
 "tool_calls_used": CALLS,
 "what_i_did_not_check": [
  "the witnesses were read only through sliced heads, tails and sweeps; descriptions in §5 and §7 beyond those slices are INFERRED from general reading of the book",
  "John's strategy lines 88-227; method record lines 353-561 (outside the use line), 562-631 and 746-848 (in range, not needed); the ledger's OW-48 range (the grant is taken from the launch message, not re-read)",
  "the validator selftest and acts_lib selftest were not run (the brief bars the latter)",
  "lane D's builder re-run and digest were not reproduced",
  "the WEB division at 24:18/24:19 could not be determined from the slices",
  "the contents of WEB footnotes, the SBLGNT apparatus, ACT24.csv's own 24:6 and 24:8, Luke, the Septuagint and every Western or versional witness (not staged)",
  "the global workspace-lifecycle files were not read: this lane created no clone, branch or worktree and wrote only in the session scratchpad OUT named by the brief",
 ],
 "limit": "This record plans rows; it decides none, and its parent seams and conventions are working answers for two blind checks and for Fable (OW-28). A GREEN validator proves tiling, tokens, disclosures and coverage, not that any seam is right. Same-model authoring and checking (OW-25) means correlated blind spots remain.",
 "output_sha256": sha(fmb),
}
(OUT / "report.json").write_bytes((json.dumps(report, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("neither:", [(a["number"], a["context"]) for a in neither])
print("final_message lines:", len(fm), "sha", sha(fmb)[:16], "| report written; outputs:", len(outs))
