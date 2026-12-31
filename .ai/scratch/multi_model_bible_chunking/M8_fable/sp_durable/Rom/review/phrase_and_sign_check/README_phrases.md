# Romans: phrase and count check (2026-12-21, about 17:15Z)

Asked for by the parent session. Nothing in M8 was changed. No model was run for this.

**Read:** `rows_v1_final.jsonl` e575a241384a (86 passages, every text field), `Rom_rp.txt` 4013bb8f1b08, `Rom_sbl.txt` 9c179cfd8467.
**Method:** accents, breathings and case removed; each word searched by stem, so all endings, augments and the forms with and without the article are counted; both editions. 106 tests in `claims.txt`, run by `chk.py`; about 25 smaller tests in `misc.py` and `hand.py`. Results: `out.txt`, `misc.txt`.

`chk.py` prints DIFF for 18 tests. They are not 18 errors; each was compared with the passage's exact words:
- 3 belong to the first three findings below (graft, righteousness, law in chapter 4);
- 3 belong to the lists in the second table (revealing noun, calling, righteousness noun);
- 3 came from my own search patterns (law to 2:16, Jew and Greek, righteousness of God) and passed when redone in `hand.py`;
- 9 are true statements that never claimed a full list.
The fourth finding and the other two lists came from reading the sentences beside the results.

## No false "only" or "nowhere else"
All of these hold in both editions within the range they state.

## Four statements are wrong or incomplete
| Passage | It says | The text has | Already on the final review's list? |
|---|---|---|---|
| W6-010 (11:22-24) | the graft stem stands in 11:23 and 11:24, "by this lane's sweep" (rationale and signal list) | also 11:17 and 11:19, both editions | yes, ROM-FE-LATE-06 |
| W3-001 (4:1-8) | the righteousness stem stands at 4:3, 4:5 and 4:6, from a sweep of 4:1-4:8 | also 4:2 (the verb "was justified"); true only of the noun | no |
| W3-003 (4:13-22) | the law stem stands at 4:13-4:16, from a sweep of chapter 4 | also 4:7 ("lawless deeds"), which this book counts as law vocabulary at 2:12; true only of the noun "law" | no |
| W6-008 (11:11-15) | the root and branch vocabulary "runs to 11:24" | root ends at 11:18, branch at 11:21; graft and olive run to 11:24 | no |

## Five lists give some places without stating the range searched
True as far as they go, but a reader could take them as full.
| Passage | List | Left out |
|---|---|---|
| W6-008 | jealousy stem 11:11, 11:14 | 10:19, the same verb |
| W5-009, W5-010 | calling stem 9:24-26 | 9:7, and 9:11 (Byzantine) or 9:12 (SBLGNT) |
| W6-001 | righteousness noun, seven places from 9:30 to 10:10 | 9:28, Byzantine only |
| W6-003 | "all/every" 10:11-13 | 10:4, 10:16, 10:18 (the last two are given at W6-004) |
| W1-003 | revealing verb 1:17, 1:18 only in part 1 | true of the verb; the noun stands at 2:5 |

## Effect on the divisions (my reading, not a ruling)
- None of these changes a boundary or a grade by itself.
- The graft stem matters most. Two of its four places come before the 11:21/11:22 seam, so it counts against that seam. W6-009 already says graft runs through 11:16-24, and ROM-FE-LATE-18 already asks whether 11:16-24 is one passage. W6-010, the low-grade passage, gives only half the evidence.

## Not covered
- Statements about grammar that can't be counted by spelling (subject, mood), and statements about the English text.
- Lists of device hits and paragraph marks, which other scripts check.
- The scholar record and the decision notes were only skimmed for the same claims. The decision notes repeat none of the four; at 4:1-8 they say "noun stem", which is right.
- I chose the stems and picked the sentences by a word search plus reading, so a claim worded in an unforeseen way could be missed.
