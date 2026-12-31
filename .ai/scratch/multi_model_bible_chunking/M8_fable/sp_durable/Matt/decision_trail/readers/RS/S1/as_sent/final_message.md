```json
{
  "attempt_id": "matt_reader_S1_a1",
  "execution_id": "matt_reader_S1_a1#e1",
  "packets_read": ["P01", "P02", "P03", "P04", "P91"],
  "rows_judged": 76,
  "keep": 73,
  "change_boundary": 3,
  "change_fact": 0,
  "very_close": 15,
  "boundary_changes": [
    {"rows": ["M8-Matt-001", "M8-Matt-002", "M8-Matt-003"], "proposed": ["Matt.1.1-Matt.1.17"], "closeness": "very close", "note": "The genealogy is cut into three rows. I merged them into one unit (R01 stands)."}
  ],
  "fact_changes": [],
  "closest_calls": ["001-003 (change)", "035 (7:6 has its own RP and WEB paragraph marks)", "054/055 (9:35 alone or heading the mission)", "031", "025", "061 (10:32-33)", "068/069 (11:25-27 and 11:28-30)", "073 (12:25-30)", "013-015"],
  "seams_marked_before_rows": "yes: S01-S04 and S91 were written before any rows file was opened and are unchanged. In the blind marking I had joined 10:10/10:11 and 10:31/10:32, and I had a seam at 10:25/10:26. I dropped the 10:25/10:26 seam after reading row 059/060. I did not list 4:4/4:5 as an unsure seam in S01. The files are frozen, so I disclose it here.",
  "review_sha256": {
    "part_review.json": "f48b1feaa19184a8f766e7426455c1bc5637dfb6df9b5c63210150162a252700",
    "join_review.json": "59d484a348072e9707ae5870309ef8c7b1786f245c6612f91741a015da0f5912"
  },
  "assembler_counts": {
    "part_review": {"keep": 69, "change_boundary": 3, "change_fact": 0, "open_ends": 1, "end_review": 9, "clear": 13, "close": 45, "very_close": 14, "own_seams": {"row_seams": 71, "marked": 62, "agree": 58}},
    "join_review": {"keep": 4, "change_boundary": 0, "change_fact": 0, "clear": 0, "close": 3, "very_close": 1, "own_seams": {"row_seams": 4, "marked": 4, "agree": 4}}
  },
  "word_lookups": 2,
  "strategy_findings": [
    "Rule D1 holds: 7:28 and 11:1 close their discourse and do not open a unit (rows 040 and 063).",
    "'Πᾶς οὖν ὅστις' begins a unit at 7:24 and again at 10:32. Both occurrences are in verses I searched. I used this to keep rows 060 and 061 apart.",
    "'τοῖς ἀρχαίοις' occurs at 5:21 and 5:33 only. 'Ἐρρέθη δὲ' occurs at 5:31 only. The reply formula 'ἐγὼ δὲ λέγω ὑμῖν' occurs six times, once for each citation.",
    "RP and SBL differ at 10:26 and 10:31. RP has φοβηθῆτε in both; my earlier check word was the SBL form and I replaced it.",
    "Paragraph marks were treated as information only. RP and WEB marks disagree at 6:1, 9:10, 9:35 and 11:28; the cuts there rest on wording."
  ],
  "unresolved_uncertainty": [
    "Whether 7:6 stands alone or joins 7:1-5 (row 035, very close).",
    "Whether 9:35 closes the deeds after the sermon or opens the mission (rows 054/055).",
    "Whether 11:25-27 and 11:28-30 are one speech act (rows 068/069).",
    "Row 073: no word for blind or mute occurs in 12:25-12:33. 12:34-12:37 are not in my text packets, so that part of the claim is untested."
  ],
  "not_checked": [
    "The measured counts in the rows' lexical_layer figures. I got 21 shared forms between 4:23 and 9:35 where the row says 20, and I put that difference in the row's note.",
    "The 21:43 occurrence of 'Διὰ τοῦτο λέγω ὑμῖν' (row 074); only 6:25 and 12:31 are in my text.",
    "12:34-12:37.",
    "No word-data file was opened. I did not open reviewed_rows.jsonl, any receipt, CYCLE_STATE, decision_trail, another reader's folder, other books or the web."
  ],
  "rows_files_read_whole": {"P01": "yes", "P02": "yes", "P03": "yes", "P04": "yes", "P91": "yes"},
  "reading_disclosure": "My first delivery judged rows 019-072 and 071-074 partly from filtered copies (my own filt.py and sl2.py), which left out the Evidence lists of P02 and the reasons, evidence, signals and notes of most P03, P04 and P91 rows. On this pass I read P02_rows.md (lines 1-803), P03_rows.md (1-485), P04_rows.md (1-666) and P91_rows.md (1-149) whole with the Read tool, with no filter. R02, R03, R04 and R91 were then rewritten from scratch, with each checked claim written for the row it tests. The first-delivery R files and the earlier assembler output were replaced. The packet text files were also read whole. P01_rows.md was read whole in the earlier context and R01 was not changed.",
  "verdicts_changed_on_second_read": [
    {"decision_id": "M8-Matt-060", "from": "change/boundary (merge into 10:24-10:33)", "to": "keep (very close)", "why": "'Πᾶς οὖν ὅστις' occurs only at 7:24 and 10:32, and it opens a unit at 7:24. The 10:32-33 pair is a complete promise and warning, with no second-person form. 10:31 closes the third fear refrain, and neither RP nor WEB marks 10:25-10:33."},
    {"decision_id": "M8-Matt-061", "from": "change/boundary (merge into 10:24-10:33)", "to": "keep (very close)", "why": "Same reason as 060. I now believe the merge was not supported by evidence on both faces."}
  ],
  "e19_selfreport": "No existence check, listing, glob or recursive search was run anywhere. Every path opened was one named in the brief. I opened no transcript or output file and ran no git. I wrote no receipt and touched no registry.",
  "limit": "Row 073 is not tested past 12:33. The checks are scripted against the packet text and pmarks_Matt.json only, and the word-lookup tool was run twice in total."
}
```
