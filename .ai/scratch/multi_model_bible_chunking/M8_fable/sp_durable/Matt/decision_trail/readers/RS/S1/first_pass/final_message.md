```json
{
  "attempt_id": "matt_reader_S1_a1",
  "execution_id": "matt_reader_S1_a1#e1",
  "packets_read": [1, 2, 3, 4, 91],
  "rows_judged": 76,
  "keep": 71,
  "change_boundary": 5,
  "change_fact": 0,
  "very_close": 15,
  "boundary_changes": [
    {"rows": ["M8-Matt-001", "M8-Matt-002", "M8-Matt-003"], "proposed": ["Matt.1.1-Matt.1.17"], "why": "Merge the genealogy into one unit. 1:7 has no onset marker. 1:6 holds both the close and the restart of the groups, and RP prints its one mid-verse pilcrow there. 1:17 is a tally of all the generations. 1:11/1:12 is the only inner seam with text on both faces. Very close."},
    {"rows": ["M8-Matt-060", "M8-Matt-061"], "proposed": ["Matt.10.24-Matt.10.33"], "why": "Merge 10:24-31 and 10:32-33. 10:31 'μὴ οὖν φοβεῖσθε' and 10:32 'Πᾶς οὖν' share the connective and the fear-of-men argument. RP and WEB print no break at 10:32. The edge at 10:33/10:34 (Μὴ νομίσητε) is kept. Very close, because 10:32 turns from 'you' to 'whoever' and brings the new verbs confess and deny."}
  ],
  "fact_changes": [],
  "closest_calls": [
    "Rows 001-003: genealogy as one unit versus three groups (very close).",
    "Rows 060-061: whether 10:32-33 stands apart from 10:24-31 (very close; I proposed a merge). My own blind seam at 10:25/10:26 is dropped, because 10:26 carries οὖν and αὐτούς pointing back to 10:25.",
    "Row 035: 7:1-6 versus a cut at 7:5/7:6 (very close). RP has pilcrows at both 7:6 and 7:7, and I kept the row.",
    "Rows 054-055: 9:35 on its own versus 9:35 opening the mission with 9:36 (very close, kept).",
    "Rows 031, 025, 068-069 and 073, all very close and all kept. They are: the 6:7-15 prayer block and its 6:9 and 6:14 rivals; the short-form 5:31-32 antithesis; the 11:27/11:28 seam; and the 12:22-24 / 12:25-30 charge and reply.",
    "Rows 013-015: the three temptations versus 4:1-11 as one episode (very close, kept)."
  ],
  "seams_marked_before_rows": "yes. S01, S02, S03, S04 and S91 were all written before any rows file or strategy file was opened for a later packet, and none was changed afterwards. In S01 I did not list 4:4/4:5 as unsure even though I read 4:1-11 as one episode. The S files were frozen, so I disclosed it in the notes on rows 013-015.",
  "review_sha256": {
    "part_review.json": "bbbd889d4145243a2f345095b134eb03a9381bdf4434e4bd2804f71ea671eaa7",
    "join_review.json": "66ba380f37a14e066a1d2100dd0fb78774919f12b6c167ec98f19857a15e00ff"
  },
  "word_lookups": 2,
  "strategy_findings": [
    "D1 holds. 7:28-29 stays with 7:24-27 in row 040 and 11:1 stays with 10:40-42 in row 063, so neither discourse ending opens a unit.",
    "Antitheses: only 5:21 and 5:33 carry the long formula, and 5:33 opens with Πάλιν, so two triads 5:21-32 and 5:33-48 are a live grouping. The rows keep six antitheses, and 5:31-32 stays apart with its own full reply (very close).",
    "5:48 does double duty as the close of the love argument and a possible summary of all six contrasts. I disclosed this and did not split it.",
    "Row 019 (5:1-2) open-sentence ruling: accept. 5:2 ends in the participle λέγων, which introduces the sermon, and 5:3 opens the next series.",
    "RP and SBL parse these differently, with no edge resting on either: 2:11, 3:5 Ἱεροσόλυμα, 5:25, 5:37, 5:39 τῷ πονηρῷ, 6:13 τοῦ πονηροῦ, 6:29, 8:26, 9:16, 10:26, 11:9, 11:16, 11:17 and 12:2."
  ],
  "unresolved_uncertainty": [
    "Whether 10:32-33 stands apart or merges, and whether 10:5-15 splits at 10:10/10:11. I kept that split, but my blind marking had joined it.",
    "Whether 9:35 is a closing summary or the opener of the mission.",
    "Whether 11:25-27 and 11:28-30 are one speech act (very close, rows kept).",
    "Whether the genealogy is one unit or three groups."
  ],
  "not_checked": [
    "Measured counts quoted in the rows, such as '20 of 23 words shared' between 4:23 and 9:35 and the lexical_layer figures generally. I hand-checked G1080, G1074, G1180 and G402 only.",
    "Row claims about RP and WEB paragraph marks in packets 03, 04 and 91 were taken from the row text. I scripted-checked the pmarks only for chapters 1-5 and for the seams I marked myself.",
    "The Mark, Luke and other-book parallels named in the row notes.",
    "The Greek words in my 'checked' entries were validated by the assembler against the verses. The rest of each claim is my own reading."
  ],
  "e19_selfreport": "I ran no existence check, listing, glob or recursive search anywhere. I opened only paths named in the brief or built from those exact paths. I opened no transcript, no .output file and no compaction summary. I ran no git command, wrote no receipt and touched no registry. I wrote only under OUT. The only tools I ran were assemble_review.py and word_lookup.py.",
  "limit": "Blind full read by one reader (claude-sonnet-5-5) of rows 001-072 and the packet 91 rows 071-074. Verdicts rest on the verse text, the row rationales and my own seams. They are not measured past the checks listed above."
}
```
