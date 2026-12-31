# How the hard boundary decisions of Romans were made

This record tells why the passages of Romans begin and end where they do, at every place where somebody doubted it. It changes
nothing and judges nothing. It was made from the files of the review by a model that took part in neither the writing nor the
reviewing of these passages, so that a later reader can see the best case on each side and where a better attempt could start.

## Who did what

- **The writer.** Nine writers (claude-opus-5-5) each divided one stretch of the letter into passages and wrote down the
  reasons, the best boundary they had rejected, and how sure they were.
- **The two reviewers.** "One reviewer" and "the other reviewer" are two separate readings of each stretch: a first lens
  (claude-opus-5-5) and an original-language lens (claude-fable-5-2). Neither saw the other's work.
- **The boss.** Every ruling was made by claude-fable-5-2: one for questions that touch the whole class of cases, one for each
  stretch, a second one for the three stretches that had to be repaired, and one for the book as a whole.
- **No second-level reviewer.** Romans had no separate second-level review between the reviewers and the boss. Where a
  record of that kind would stand in another book, it does not exist here.
- All of these models come from one provider. When they agree, that is one voice and not several independent witnesses.

## How to read an entry

- The order is hardest first: boundaries that the review changed, then places where the extent of a passage was disputed or
  its grade is low, then places the plan or a ruling names as disputed. Inside each group the order is this record's own
  judgment.
- “Curly marks” hold an exact quotation from a file, and the number in square brackets names that file in the entry's
  trail. "Straight marks" hold an English gloss or rendering of the biblical text, or a word that is being talked about. The
  glosses are this record's own plain renderings.
- Greek stands with its verse and its edition. **RP** is the Byzantine text of Robinson and Pierpont, the base text here.
  **SBLGNT** is the SBL Greek New Testament, the second edition. The small signs that SBLGNT prints around a word to mark a
  variant are left out. A grammar label after a Greek word, such as "verb, future active indicative", is copied from the
  parsing file of that edition, in plain words.
- Differences that only concern spelling, accents or the shortening of a word are passed over unless a reviewer raised them.
- **THIN** means that the files hold only a thin reason for the boundary, and the entry says what is missing. **UNAVAILABLE**
  means that a step was not recorded.
- In the trail, "dismissed" at a second ruling mostly means that the point had been repaired and was closed. The ruling file gives
  the reason in each case.
- The confidence grades are high, medium, fairly low (the files write `medium_low`) and low.
- How sure this record is of itself: quotations and Greek are copied out of the files (EXTRACTED) and were checked by
  `check_disputes.py`; the plain sentences around them are this lane's summary (INFERRED); grammar labels are repeated from the
  parsing files (REPORTED).

## Words that the quotations use

| word | meaning |
|---|---|
| strategy, plan | the written plan for dividing Romans, made before the writers began |
| row | one passage with its reasons |
| seam, edge | the boundary between two passages, written as two verses: 2:5/2:6 |
| parent, parent seam | a main section of the letter, and the boundary between two main sections |
| onset, close | the opening and the ending of a passage |
| near side, far side | the text before a boundary and the text after it |
| rival | the best other place for a boundary |
| witness | a Greek edition |
| bytes | the exact characters of a text |
| device, formula | a fixed phrase that often opens or closes a passage, such as "what then shall we say?" |
| device-onset verse | a verse that begins with such an opening phrase |
| stem | the part of a word that stays the same when its ending changes |
| gar, de, oun, ara oun, dio, dia touto, kai touto | Greek joining words: "for", "but" or "now", "then", "so then", "therefore", "for this reason", "and this" |
| me genoito | "may it not be!", Paul's sharp answer to his own question |
| nyni de | "but now" |
| hina | "in order that" |
| vocative | a word of direct address, such as "brothers" |
| inclusio | a frame made by the same word at the start and at the end |
| catena | a chain of quotations |
| doxology | words of praise to God, often ending in "amen" |
| frontier flag | the mark that a passage has an unsettled edge |
| pilcrow | a paragraph mark that an edition prints |
| fix-up, correction | a repair that the boss ordered or wrote |
| tier, EXTRACTED, MEASURED, INFERRED, REPORTED, ASSUMED | labels that say how a statement is known: copied, counted, concluded, told by a source, or supposed |


## Contents

29 full entries on 48 seams, 36 short entries, and 8 seams whose reason for the boundary nobody questioned.

1. Romans 4:13-22: one passage on the promise, or a new one at 4:16, 4:17, 4:18 or 4:22
2. Romans 16:17-24: is 16:20 a passage of its own, and what closes the letter at 16:24
3. Romans 16:3-16: may the holy kiss of 16:16 stand alone
4. Romans 4:1-8: may Paul's quotation be cut off from his explanation of it
5. Romans 2:1-11: does God's judgment of each person start a new passage at 2:6
6. Romans 12:9-21: where the short sayings divide, at 12:14 and at 12:17
7. Romans 11:11-24: the stumbling of Israel and the olive tree, with the weakest break at 11:22 (THIN)
8. Romans 7:7-8:1: the "I" and the law, and the verse 7:25 that faces both ways
9. Romans 5:12-21: Adam and Christ, and the sentence that 5:12 leaves unfinished
10. Romans 14:23-15:1: the hymn of praise that stands at 14:24-26, and its two edges
11. Romans 8:17-18: where the life in the Spirit ends and the hope in suffering begins
12. Romans 15:30-33: Paul's request for prayer, opened without a closing formula before it
13. Romans 9:30-10:4: does Paul's prayer for Israel at 10:1 open a main section
14. Romans 10:4-5: may a quotation from Moses open a passage
15. Romans 14:1-12: from food to days, and back to the one who judges
16. Romans 3:31: the last word on boasting, or the heading for Abraham
17. Romans 1:15-16: the theme of the letter, "I am not ashamed of the gospel" (THIN)
18. Romans 5:1 and 6:1: which verse is the great turning point of the letter
19. Romans 3:9-20: the charge against all, the chain of quotations, and what the law says
20. Romans 7:1-6: the married woman, and whether the lesson at 7:4 starts anew
21. Romans 15:7-13: the command that ends one thought and starts another, and where the passage closes
22. Romans 1:24-27: a blessing with an amen in the middle of an accusation
23. Romans 12:1-8: the living sacrifice, and the sober mind
24. Romans 2:16-17: "you call yourself a Jew", and the first word of 2:17
25. Romans 14:12-13: judging one another, and the command to stop (THIN)
26. Romans 15:21-22: a main section that opens on "therefore" (THIN)
27. Romans 9:5-6: the amen, and the blessing that may or may not be said of Christ
28. Romans 13:10-11: love as the fulfilment of the law, then "and this, knowing the time" (THIN)
29. Romans 9:19-29: the objector, the potter and the quotations, now one passage

## Find a verse

Every boundary in the order of the letter, with the place where it is told. The number is the full entry.

- **Chapter 1:** 1:7/1:8 short; 1:15/1:16 entry 17; 1:17/1:18 short; 1:23/1:24 short; 1:25/1:26 entry 22; 1:27/1:28 short; 1:32/2:1 short
- **Chapter 2:** 2:5/2:6 entry 5; 2:11/2:12 short; 2:16/2:17 entry 24; 2:24/2:25 short; 2:29/3:1 short
- **Chapter 3:** 3:4/3:5 short; 3:8/3:9 entry 19; 3:18/3:19 entry 19; 3:20/3:21 not questioned; 3:26/3:27 short; 3:31/4:1 entry 16
- **Chapter 4:** 4:3/4:4 entry 4; 4:8/4:9 not questioned; 4:12/4:13 not questioned; 4:15/4:16 entry 1; 4:16/4:17 entry 1; 4:17/4:18 entry 1; 4:21/4:22 entry 1; 4:22/4:23 short; 4:25/5:1 entry 18
- **Chapter 5:** 5:5/5:6 not questioned; 5:8/5:9 short; 5:11/5:12 entry 9; 5:14/5:15 entry 9; 5:17/5:18 entry 9; 5:21/6:1 entry 18
- **Chapter 6:** 6:4/6:5 short; 6:10/6:11 short; 6:14/6:15 short; 6:18/6:19 short; 6:23/7:1 entry 20
- **Chapter 7:** 7:6/7:7 entry 8; 7:12/7:13 entry 8; 7:20/7:21 entry 8; 7:25/8:1 entry 8
- **Chapter 8:** 8:8/8:9 short; 8:13/8:14 short; 8:17/8:18 entry 11; 8:25/8:26 short; 8:27/8:28 short; 8:30/8:31 short; 8:34/8:35 short; 8:39/9:1 short
- **Chapter 9:** 9:5/9:6 entry 27; 9:13/9:14 not questioned; 9:18/9:19 not questioned; 9:24/9:25 entry 29; 9:29/9:30 entry 13; 9:33/10:1 entry 13
- **Chapter 10:** 10:4/10:5 entry 14; 10:13/10:14 short; 10:17/10:18 short; 10:21/11:1 short
- **Chapter 11:** 11:4/11:5 short; 11:10/11:11 entry 7; 11:15/11:16 entry 7; 11:21/11:22 entry 7; 11:24/11:25 short; 11:27/11:28 short; 11:32/11:33 short; 11:36/12:1 short
- **Chapter 12:** 12:2/12:3 entry 23; 12:8/12:9 short; 12:13/12:14 entry 6; 12:16/12:17 entry 6; 12:21/13:1 short
- **Chapter 13:** 13:7/13:8 not questioned; 13:10/13:11 entry 28; 13:14/14:1 short
- **Chapter 14:** 14:4/14:5 entry 15; 14:9/14:10 entry 15; 14:12/14:13 entry 25; 14:19/14:20 short; 14:23/14:24 entry 10; 14:26/15:1 entry 10
- **Chapter 15:** 15:6/15:7 entry 21; 15:13/15:14 entry 21; 15:21/15:22 entry 26; 15:29/15:30 entry 12; 15:33/16:1 short
- **Chapter 16:** 16:2/16:3 not questioned; 16:15/16:16 entry 3; 16:16/16:17 entry 3; 16:19/16:20 entry 2; 16:20/16:21 entry 2

## Full entries

### Entry 1. Romans 4:13-22: one passage on the promise, or a new one at 4:16, 4:17, 4:18 or 4:22

Seams: 4:15/4:16, 4:16/4:17, 4:17/4:18, 4:21/4:22. Best rival as the record stands now: a break at 4:17/4:18, which the writer had made; before that, a break at 4:15/4:16.

#### The story

The writer ended a passage at 4:17, on Paul's quotation "a father of many nations", and opened a new one at 4:18 with the picture of Abraham hoping against hope. One reviewer noticed that 4:18 repeats three words of that very quotation, and that nothing in the two accounts said so. The boss went further than the objection: in Greek, 4:18 opens with "who", and the man it speaks of is named before the break, so the new passage would begin inside a sentence. The two passages became one, 4:13-22. The best case for the break was that Paul turns there from argument to portrait, and that two passages of five verses each would fit the expected size. At the end the boss looked at the whole book again and also refused breaks at 4:16, at 4:17 and at 4:22. Still open is whether the rule on size should say plainly that a long sentence may run past eight verses.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made two passages, 4:13-17 and 4:18-22, and marked both with fairly low confidence. The first was said to end on the quotation of 4:17 and its closing words about God. The second was said to open on Ὃς παρ’ ἐλπίδα (4:18, RP) ("who, against hope"), a turn “from the promise-and-law argument to a portrait of Abraham hoping against hope” [1]. The writer saw the weakness and wrote it down: “The relative pronoun is a syntactic link across the seam and counts against it” [1]. (A relative pronoun is a word like "who" that leans on a noun already named.) The best rejected boundary at that stage was a break at 4:15/4:16, on Διὰ τοῦτο (4:16, RP) ("for this reason"). It was refused because 4:15 does not close anything and 4:16 draws the conclusion of 4:13-15.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that Πατέρα πολλῶν ἐθνῶν (4:17, RP) ("a father of many nations") returns as πατέρα πολλῶν ἐθνῶν (4:18, RP). The evidence given was that these are “the same three words on the skeleton, differing only in the capital” [2], and that 4:18 “applies the 4:17 quotation to Abraham's hope” [2]. This reviewer asked for the link to be recorded, not for a merger.
- The other reviewer (claude-fable-5-2, original-language lens) raised nothing at these seams.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 4:15 the Robinson-Pierpont text (RP) has γὰρ (4:15, RP; conjunction) ("for") where the SBLGNT has δὲ (4:15, SBLGNT; conjunction) ("but"). At 4:22 RP opens with "therefore also", with καὶ (4:22, RP; conjunction), a word the SBLGNT does not print there. No boundary rests on either. The opening word of 4:18, Ὃς (4:18, RP; relative pronoun, nominative, singular masculine), is the same in both and is parsed as a relative pronoun by both: ὃς (4:18, SBLGNT; relative pronoun, nominative, singular masculine).

#### 4. How it went up

Every objection went from the two reviewers straight to the boss. Two questions were in play: the recorded one was whether the repeated words should be disclosed; the class-wide one was whether a passage may open on a verse that leans on the verse before it. At the end the whole-book question asked by name for “the inner seams of these two rows” [8], 4:13-22 among them.

#### 5. The ruling

The boss (claude-fable-5-2) first ruled for all such cases: “A row never opens on a verse whose head depends grammatically on the verse before it” [4]. The order for this passage gave the fact: “4:18 opens with a relative pronoun whose antecedent stands before the seam” [5] and also “repeats three words of the quotation that 4:17 cites” [5]. (The antecedent is the noun that the pronoun leans on.) The second ruling confirmed the repaired text. The whole-book ruling then answered each rival. On 4:16: “A device-onset verse inside the parent with no listed closure before it and no change of subject after it” [8]. On 4:17: “The citation formula of 4:17 stands inside the clause 4:16 leaves open” [8]. On 4:22: “The dio of 4:22 concludes 4:18-4:21” [8], and a passage of one verse there is refused by the class rule on size.

#### 6. What changed

Before: 4:13-17 and 4:18-22. After: 4:13-22. The outer edges at 4:12/4:13 and 4:22/4:23 did not move, and the confidence stayed fairly low. The account now records the repeated words, the refused break at 4:17/4:18 and the reason for holding ten verses together.

Copied from the seam index: 4:15/4:16 did not stand in the writer's version and does not stand now; 4:16/4:17 did not stand in the writer's version and does not stand now; 4:17/4:18 stood in the writer's version and does not stand now; 4:21/4:22 did not stand in the writer's version and does not stand now.

#### 7. What is still open

Whether the size rule should yield in so many words to a long sentence (routed item ROM-FE-BB-05). The short type label of the merged passage still describes only its first movement (routed items ROM-FE-PB2-W3-05 and ROM-FE-BB-08). A reader who doubts the merger should start at 4:17/4:18 and show that 4:18 can stand without the noun before it.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W3_rows.jsonl` `9d05290fcd60`
- [2] `review/landed/lens_L1_W3.json` `c731c2888296`
- [3] `review/landed/lens_L2_W3.json` `cb6a7e893b1f`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W3.json` `ae39c6cd2795`
- [6] `review/landed/fixup_W3_changes.json` `9b897447db26`
- [7] `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- [8] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W3-004, W3-005; in the reviewed version none.
- Findings on the passages at these seams: `L1-W3-006` (CONCERN on W3-005, `boundary_rationale`; first ruling: fixup_order FX-W3-02; second ruling: dismissed).

### Entry 2. Romans 16:17-24: is 16:20 a passage of its own, and what closes the letter at 16:24

Seams: 16:19/16:20, 16:20/16:21. Best rival as the record stands now: no break at 16:19/16:20, one passage 16:17-20, as the writer had it.

#### The story

The writer kept the warning against troublemakers together with the blessing that follows it, 16:17-20. One reviewer answered that the plan for the book gives the warning as 16:17-19, and allows a blessing to be a passage by itself only where its verse holds nothing else; it was the writer who had noted that the plan also speaks of a 16:20 passage, and who had refused it. The writer's best case was strong: the first sentence of 16:20 is a promise, that God will soon crush Satan under the readers' feet, and a promise can finish a warning. The boss ruled that the plan's naming of the verse stands unless a measured fact shows the plan wrong, and a reading is not such a fact. So 16:20 became a one-verse blessing. Both new accounts say openly that the break follows the plan and not a proof from the words. Still open is whether the first sentence of 16:20 is really a blessing or a promise.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made one passage of 16:17-20 at medium confidence, closing on two formulas in one verse: Ὁ δὲ θεὸς τῆς εἰρήνης (16:20, RP) ("and the God of peace") and Ἡ χάρις (16:20, RP) ("the grace"). The best rejected boundary was 16:19/16:20. It was refused because “16:20 does not hold a benediction alone: its first clause is a future promise that the adversary will be crushed under the addressees' feet” [1], which the writer read as answering the warning. The writer gave a second reason, that a closing formula is tested as the end of a passage and never as an opening, and wrote down that the plan speaks of a 16:20 passage. The last passage, 16:21-24, was closed on Ἡ χάρις τοῦ κυρίου ἡμῶν (16:24, RP) ("the grace of our Lord") with its amen. A one-verse passage at 16:24 was weighed and refused, because the companions' greetings would then have no ending.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that “book_strategy_Rom.md section 6 gives the closing_appeal type as 'closing_appeal (16:17-19)'” [2], and that a blessing may be a passage by itself only where the verse holds nothing else. The same reviewer granted that the writer's reading “is defensible” [2], and left the choice to the boss.
- The other reviewer (claude-fable-5-2, original-language lens) did not dispute the span. This reviewer corrected the note on 16:17: the SBLGNT form there is a command, not a statement.
- At 16:21-24 the first reviewer also asked that two extents be stated for the scribe Tertius's voice, 16:22 alone or 16:22-23. No boundary depended on it.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 16:17 RP has ἐκκλίνατε (16:17, RP; verb, aorist active imperative, 2nd plural) and the SBLGNT ἐκκλίνετε (16:17, SBLGNT; verb, present active imperative, 2nd plural) ("turn away"). The writer glossed the second as a plain statement; both parsings call it a command, and the note was corrected. At 16:21 RP has the plural Ἀσπάζονται (16:21, RP; verb, present middle or passive deponent indicative, 3rd plural) ("they greet") and the SBLGNT the singular Ἀσπάζεται (16:21, SBLGNT; verb, present middle indicative, 3rd singular) ("he greets"). The order of words in 16:19 also differs. At 16:20 and 16:24 the two editions print the same words, although the SBLGNT puts marks of a disputed reading there. No boundary rests on any of these.

#### 4. How it went up

The reviewer's question went to the boss twice: once as a class question about places where the plan's own sentences pull against each other, and once as an order for this passage. The whole-book ruling later asked whether the disputed places, 16:20 and 16:24 among them, are disclosed alike.

#### 5. The ruling

The boss (claude-fable-5-2) ruled for the class: “a row departs from a span the strategy names only on a MEASURED byte fact that the strategy's premise is false” [4]. The writer's ground was judged to be a reading: it “holds 16:20 on a reading, not on a measured byte fact” [5]. The rival was not called false; it had to be written into the new account. On 16:24 the whole-book ruling found the disclosures compatible: “16:20 and 16:24 are sign sites and not difference verses” [8]. It found no disputed status used as a reason for a boundary.

#### 6. What changed

Before: 16:17-20. After: 16:17-19 and 16:20. The passage 16:21-24 kept its span, its close at 16:24 and its confidence. The boundary at 16:20/16:21 did not move; the text before it is now the one-verse blessing.

Copied from the seam index: 16:19/16:20 did not stand in the writer's version and stands now (confidence of the passage that opens there: medium); 16:20/16:21 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

What is open first is “whether the first sentence of 16:20 is a benediction or a promise” [4], which the class ruling leaves open as a rival (routed item ROM-FE-TB-03). Evidence that Paul's other letters close a warning with such a promise would bear on it, but no other letter was staged for this book. The plan also left open whether the staged SBLGNT shows its edition faithfully at 16:24, and a later check of the Greek files asked for the same (routed item ROM-FE-RCPT-LX1-01).

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W9_rows.jsonl` `cdd2d496c32e`
- [2] `review/landed/lens_L1_W9.json` `5035fa1ddbe3`
- [3] `review/landed/lens_L2_W9.json` `127b726fa609`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W9.json` `ff7d571de7ba`
- [6] `review/landed/fixup_W9_changes.json` `a476b35f10ec`
- [7] `review/landed/ruling_PB2_W9.json` `fbdce521335e`
- [8] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [9] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [10] `book_strategy_Rom.md` `abd1e8f4d10a`
- [11] `rows_v1_final.jsonl` `b41633ef4663`
- [12] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [13] `Rom_rp.txt` `4013bb8f1b08`
- [14] `Rom_sbl.txt` `9c179cfd8467`
- [15] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [16] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [17] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W9-006, W9-007; in the reviewed version W9-005, W9-006, W9-007.
- Findings on the passages at these seams: `L1-W9-009` (CONCERN on W9-006, `span`; first ruling: fixup_order FX-W9-03; second ruling: dismissed); `L2-W9-006` (CONCERN on W9-006, `device_notes`; first ruling: fixup_order FX-W9-03; second ruling: dismissed); `L1-W9-010` (CONCERN on W9-007, `boundary_rationale`; first ruling: fixup_order FX-W9-07; second ruling: dismissed).

### Entry 3. Romans 16:3-16: may the holy kiss of 16:16 stand alone

Seams: 16:15/16:16, 16:16/16:17. Best rival as the record stands now: a break at 16:15/16:16, with 16:16 alone, as the writer had it.

#### The story

After thirteen verses of greetings to named people, 16:16 tells the readers to greet one another with a holy kiss, and adds a greeting from the churches. The writer gave that verse a passage of its own, because the kind of greeting changes there. One reviewer replied that the plan allows a one-verse passage only for a hymn of praise, a blessing or the letter's theme sentence, and 16:16 is none of these. The other reviewer showed that the writer had quoted the plan for a softer rule that stands in a different file. The writer's best case was the plan itself, which names 16:16 as the place where the greetings change. The boss ruled that the limit on one-verse passages wins and that the change is to be noted inside the list. The greetings now run unbroken from 16:3 to 16:16, and the plan's two sentences still need to be made to agree.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed the named greetings at 16:15 and gave 16:16 a passage of its own at fairly low confidence. The reason was the new object in Ἀσπάσασθε ἀλλήλους (16:16, RP) ("greet one another") and then a new sender in Ἀσπάζονται ὑμᾶς αἱ ἐκκλησίαι (16:16, RP) ("the churches greet you"). The best rejected boundary was no break at all before 16:16, one passage 16:3-16. The writer called it “a strong rival” [1] and refused it only because of the change “that strategy section 6 names” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) raised two points: the plan's rule was misquoted, and “since 16:16/16:17 is a parent seam, a split at 16:16 can only make a one-verse row, so the strategy is in tension with itself here” [2]. The remedy proposed was to merge, or to have the boss license the verse.
- The other reviewer (claude-fable-5-2, original-language lens) found the source of the misquotation: “The words 'a review prompt, not a rule' stand in writer_lanes/BRIEF_W.template.md lines 123-124.” [3]

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 16:16 the SBLGNT adds πᾶσαι (16:16, SBLGNT; adjective, nominative, plural feminine) ("all" the churches), which RP does not print. The verb that opens the verse is the same command in both editions. The boundary does not rest on the added word.

#### 4. How it went up

The first reviewer sent the conflict inside the plan up to the boss; the other only gave the true source of the softer rule. The question was whether “section 6's 'as at 16:16' licenses this one-verse row” [2].

#### 5. The ruling

The boss (claude-fable-5-2) answered: “The one-verse limit governs: a one-verse row is for a doxology, a benediction or the thesis only. 'As at 16:16' names where the greeting changes kind; it does not license a one-verse row” [4]. The order for the passage gave the fact behind it: in RP the greeting word “stands in every verse of 16:3-16:16 except 16:4, and twice in 16:16” [5].

#### 6. What changed

Before: 16:3-15 and 16:16. After: 16:3-16 at medium confidence, where the one-verse passage had stood at fairly low. The boundary 16:16/16:17, where Παρακαλῶ δὲ ὑμᾶς (16:17, RP) ("now I urge you") opens the warning, is the plan's own and did not move.

Copied from the seam index: 16:15/16:16 stood in the writer's version and does not stand now; 16:16/16:17 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

The wording of the plan, “section 6's 'as at 16:16' against its own one-verse limit” [4], waits for its next version (routed item ROM-FE-TB-03).

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W9_rows.jsonl` `cdd2d496c32e`
- [2] `review/landed/lens_L1_W9.json` `5035fa1ddbe3`
- [3] `review/landed/lens_L2_W9.json` `127b726fa609`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W9.json` `ff7d571de7ba`
- [6] `review/landed/fixup_W9_changes.json` `a476b35f10ec`
- [7] `review/landed/ruling_PB2_W9.json` `fbdce521335e`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [14] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W9-004, W9-005, W9-006; in the reviewed version W9-004, W9-005.
- Findings on the passages at these seams: `L1-W9-006` (DEFECT on W9-004, `device_notes`; first ruling: fixup_order FX-W9-01; second ruling: dismissed); `L2-W9-005` (CONCERN on W9-004, `device_notes`; first ruling: fixup_order FX-W9-01; second ruling: dismissed); `L1-W9-007` (DEFECT on W9-005, `strongest_rejected_alternative`; first ruling: fixup_order FX-W9-01; second ruling: dismissed); `L1-W9-008` (CONCERN on W9-005, `span`; first ruling: fixup_order FX-W9-01; second ruling: dismissed); `L2-W9-008` (CONCERN on W9-005, `strongest_rejected_alternative`; first ruling: fixup_order FX-W9-01; second ruling: dismissed); `L1-W9-009` (CONCERN on W9-006, `span`; first ruling: fixup_order FX-W9-03; second ruling: dismissed); `L2-W9-006` (CONCERN on W9-006, `device_notes`; first ruling: fixup_order FX-W9-03; second ruling: dismissed).

### Entry 4. Romans 4:1-8: may Paul's quotation be cut off from his explanation of it

Seams: 4:3/4:4. Best rival as the record stands now: a break at 4:3/4:4, as the writer had it.

#### The story

Paul asks what Abraham found, and answers from Genesis: Abraham believed God, and it was reckoned to him as righteousness. The writer ended the first passage there, at 4:3, because a question with its answer looked complete. One reviewer objected that 4:4 and 4:5 do nothing but explain the words just quoted, so the explanation had been cut off from its text. The writer had already called this ending weak and had named 4:1-8 as the main alternative. The boss counted the repeated words and joined the two passages. The best case for the break was simple: the question of 4:1 and its answer from Scripture are complete at 4:3, and the plan asks for the smallest passage that has an opening and a close. Nothing at this place is left for later except a short label that no longer fits well.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer cut at 4:3/4:4 and gave both passages fairly low confidence. The reason in the writer's words: “the granularity rule asks for the smallest unit with an onset and a closure, and the question with its scriptural answer closes at 4:3” [1]. The best rejected boundary was no break here, one passage 4:1-8, “the main rival” [1]. Of the verse after the break the writer said that it is “a gloss on the quotation's reckoning verb rather than a new question” [1], and that “the close is weak” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that οὐ λογίζεται κατὰ χάριν (4:4, RP) ("is not reckoned as a favour") and λογίζεται ἡ πίστις αὐτοῦ εἰς δικαιοσύνην (4:5, RP) ("his faith is reckoned as righteousness") “expound the reckoning verb and the faith-to-righteousness wording of that quotation” [2]. The second passage was labelled an exposition of a text that stood outside it.
- The other reviewer (claude-fable-5-2, original-language lens) checked both passages and raised no objection to the break.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

No place was found. At 4:3 and 4:4 the two editions print the same words, and no reviewer disputed a parsing.

#### 4. How it went up

The reviewer asked the boss to choose: a merger at 4:1-5 or 4:1-8, or a ruling that the quotation answers the question of 4:1 and not the verses after it.

#### 5. The ruling

The boss (claude-fable-5-2) made a rule for every such place: “A seam straight after a citation is allowed only where the next verses do not expound that citation's wording; where they repeat its words (measured by shared stems), citation and exposition are one row.” [4] For this place the count was given: “the righteousness noun stem stands at 4:3, 4:5 and 4:6; the reckoning stem at 4:3 (augmented form), 4:4, 4:5, 4:6 and 4:8; the faith stem at 4:3 (augmented verb) and 4:5” [5]. The ruling did not discuss a cut at 4:5/4:6. It was the writer who had refused that one, because Καθάπερ καὶ (4:6, RP) ("just as also") ties David's words to the verses before.

#### 6. What changed

Before: 4:1-3 and 4:4-8. After: 4:1-8, labelled as an exposition of Scripture. The opening at 3:31/4:1, the close at 4:8/4:9 and the fairly low confidence did not change.

Copied from the seam index: 4:3/4:4 stood in the writer's version and does not stand now.

#### 7. What is still open

The label “diatribe question answered from Scripture” [9] was judged true but less exact after the merger (routed item ROM-FE-BB-08). To reopen the boundary, someone would have to show that 4:4-5 argues from something other than the quoted words.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W3_rows.jsonl` `9d05290fcd60`
- [2] `review/landed/lens_L1_W3.json` `c731c2888296`
- [3] `review/landed/lens_L2_W3.json` `cb6a7e893b1f`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W3.json` `ae39c6cd2795`
- [6] `review/landed/fixup_W3_changes.json` `9b897447db26`
- [7] `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- [8] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W3-001, W3-002; in the reviewed version none.
- Findings on the passages at these seams: `L1-W3-007` (CONCERN on W3-001, `boundary_rationale`; first ruling: fixup_order FX-W3-01; second ruling: dismissed).

### Entry 5. Romans 2:1-11: does God's judgment of each person start a new passage at 2:6

Seams: 2:5/2:6. Best rival as the record stands now: a break at 2:5/2:6, as the writer had it.

#### The story

In 2:1-5 Paul speaks to one person, "O man", and warns him about the day of judgment. From 2:6 he no longer says "you"; he states how God repays every person. The writer put a break there, and admitted in the same breath that it falls inside a sentence. One reviewer pressed that admission: in Greek 2:6 begins with "who", and the word it points back to is the last word of 2:5. The best case for the break is the change of address, which is real and can be counted. The boss ruled that a passage may not begin in the middle of a sentence, and the two became one passage, 2:1-11. The whole-book review asked the question again and gave the same answer; no doubt about this place was sent on.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 2:1-5 and 2:6-11, both at fairly low confidence. The reason for the break: “an 11-verse row would hide the change of addressee: the singular address ends at 2:5” [1]. The writer recorded the case against it too: “2:6 is a relative clause on the closing noun of 2:5, so the seam falls inside one sentence” [1]. The best rejected boundary was no break at 2:5/2:6, one passage 2:1-11, which “keeps the sentence of 2:5-2:8 whole” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that 2:5 ends on τοῦ θεοῦ (2:5, RP) ("of God") and 2:6 opens ὃς ἀποδώσει (2:6, RP) ("who will repay"), “the relative pronoun takes the last noun of 2:5, so the seam falls inside one sentence” [2]. The same reviewer noted that no opening formula stands at 2:6, and that the writer's phrase "change of addressee" should say only that the address ends.
- The other reviewer (claude-fable-5-2, original-language lens) objected to how surely the grammar of 2:1 and 2:6 was stated, not to the break.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 2:5 RP prints καὶ (2:5, RP; conjunction) ("and") between "revelation" and "righteous judgment", and the SBLGNT does not. At 2:6 the two editions print the same words. The boundary rests on the "who" of 2:6, which both print.

#### 4. How it went up

The reviewer wrote that the remedies “(merge 2:1-2:11, or keep the seam) move a span; that is a ruling for the BOSS” [2]. The whole-book question later asked by name whether 2:1-11, eleven verses where two to eight are expected, stands as one passage.

#### 5. The ruling

The boss (claude-fable-5-2) ordered the merger on this fact: “RP 2:5 ends on a comma and 2:6 opens with a relative pronoun whose antecedent is the last noun of 2:5, so a row opening at 2:6 opens inside a sentence” [5]. The whole-book ruling agreed and added why no other cut works: “2:4 is a question and cannot end a row, and 2:11 grounds 2:6-2:10 with gar” [8]. ("Gar" is the Greek word for "for".) One reviewer had objected that only an editor's question mark makes 2:4 a question, and the boss of this stretch had agreed that this is a reading and not a recorded fact.

#### 6. What changed

Before: 2:1-5 and 2:6-11. After: 2:1-11, still at fairly low confidence. The next passage, 2:12-16, kept its span. The end of the "you" after 2:5 is now recorded as a turn inside the passage.

Copied from the seam index: 2:5/2:6 stood in the writer's version and does not stand now.

#### 7. What is still open

Nothing on the boundary itself. Two notes on the writer's wording were closed when the passage was rewritten (routed items ROM-FE-PB-W1-04 and ROM-FE-PB-W1-05). The general question of long passages is routed item ROM-FE-BB-05.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W1_rows.jsonl` `35dd84fd1238`
- [2] `review/landed/lens_L1_W1.json` `c5a81613f69f`
- [3] `review/landed/lens_L2_W1.json` `d5e50debe8d9`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W1.json` `0309d3cc624e`
- [6] `review/landed/fixup_W1_changes.json` `fd43b5669e47`
- [7] `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- [8] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W1-008, W1-009; in the reviewed version none.
- Findings on the passages at these seams: `L1-W1-008` (CONCERN on W1-008, `strongest_rejected_alternative`; first ruling: fixup_order FX-W1-01; second ruling: dismissed); `L1-W1-009` (CONCERN on W1-008, `strongest_rejected_alternative`; first ruling: for_fable_end_review; second ruling: dismissed); `L1-W1-010` (CONCERN on W1-008, `boundary_rationale`; first ruling: for_fable_end_review; second ruling: dismissed); `L2-W1-008` (DEFECT on W1-008, `boundary_evidence_refs`; first ruling: fixup_order FX-W1-01; second ruling: dismissed); `L1-W1-011` (CONCERN on W1-009, `boundary_rationale`; first ruling: fixup_order FX-W1-01; second ruling: dismissed); `L2-W1-009` (DEFECT on W1-009, `boundary_evidence_refs`; first ruling: fixup_order FX-W1-01; second ruling: dismissed).

### Entry 6. Romans 12:9-21: where the short sayings divide, at 12:14 and at 12:17

Seams: 12:13/12:14, 12:16/12:17. Best rival as the record stands now: no break at 12:16/12:17, one passage 12:14-21.

#### The story

Romans 12:9-21 is a string of short sayings with almost no joining words, so any break inside it is hard to prove. The writer cut it at 12:14 and at 12:17 and called the middle piece, 12:14-16, the least certain in this stretch. One reviewer argued that the second cut should go: the theme of answering hostility starts at 12:14, "bless those who persecute you", and runs to the end at 12:21. The other reviewer found that the writer had said something untrue about the Greek verb forms, but did not attack the cuts. The boss corrected the false statement and kept both breaks. The reason was one word: "evil" stands in 12:17 and again in 12:21, and nowhere else in these thirteen verses, so it holds 12:17-21 together like a frame. The writer's own words remain true, that both readings are close.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 12:9-13, 12:14-16 (low confidence) and 12:17-21. For the first cut the reason was a change of form: 12:14 opens Εὐλογεῖτε τοὺς διώκοντας ὑμᾶς (12:14, RP) ("bless those who persecute you"), a direct command after a run of participles ("-ing" forms used as commands). Against it stood a catchword, the "pursue" of 12:13 that returns as "persecute" in 12:14. For the second cut the reason was the word "evil" in Μηδενὶ κακὸν ἀντὶ κακοῦ (12:17, RP) ("to no one evil for evil"). The best rejected boundary was no break at 12:16/12:17, one passage 12:14-21: “the hostility theme opens at 12:14 and returns at 12:17, and 12:15-16 interrupt it with in-group maxims” [1]. The writer's verdict was “Both readings are close” [1]. At the first cut the rival was no break at all, one passage 12:9-21 framed by the word "good" at both ends; it was refused because the change of form at 12:14 is a signal in the text.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that the second cut “rests on the kak- stem frame alone” [2], that is on the repeated word "evil" at 12:17 and 12:21, while the plan warns against splitting the sayings without a signal in the text. A separate objection was that the account of 12:17-21 never said what closes at 12:16.
- Both reviewers showed that the writer's claim about 12:14-15 was false. The claim was “12:14 and 12:15 carry no participle ending” [1]. The other reviewer (claude-fable-5-2, original-language lens) gave the forms: διώκοντας (12:14, RP; verb, present active participle, accusative, plural masculine) ("persecuting"), χαιρόντων (12:15, RP; verb, present active participle, genitive, plural masculine) ("rejoicing") and κλαιόντων (12:15, RP; verb, present active participle, genitive, plural masculine) ("weeping").

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 12:14 RP has "bless those who persecute you" with ὑμᾶς (12:14, RP; personal pronoun, accusative, 2nd plural) ("you"); the SBLGNT does not print that word. It shifts no boundary. The two reviewers and both parsings agree on the participles that the writer had missed. The break rests on κακὸν (12:17, RP) and κακόν (12:21, RP) ("evil"), which both editions print.

#### 4. How it went up

The first reviewer handed the second cut to the boss as a possible merger of 12:14-21. The boss had already been asked, for the whole book, what kind of signal can carry a break inside this chain of sayings.

#### 5. The ruling

The class ruling (claude-fable-5-2) was that “a seam inside 12:9-12:21 needs a text signal of section 8 rule 3 measured from the bytes” [4], and that a frame counts when both ends are measured and “the stem stands nowhere else in the parent” [4]. On that test the objection was dismissed: “the evil stem stands at 12:17 and 12:21 only within 12:9-12:21 in both witnesses” [5], so that the frame opens at the first verse of the passage and closes at its last. (An inclusio is a frame made by repeating a word at both ends.) The false claim was upheld as an error and rewritten.

#### 6. What changed

No boundary moved: 12:9-13, 12:14-16 and 12:17-21 stand, and so do their grades (12:14-16 low, the others fairly low). The text changed in two ways. The claim about participles now speaks only of the nominative plural forms. The account of 12:17 now says openly that “form does not mark the seam” [6].

Copied from the seam index: 12:13/12:14 stood in the writer's version and stands now (confidence of the passage that opens there: low); 12:16/12:17 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

No numbered item was sent on for this boundary. The low grade is the mark of the doubt: a reader who finds the hostility theme a stronger signal than the "evil" frame would join 12:14-21.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W7_rows.jsonl` `cce5ce5150bb`
- [2] `review/landed/lens_L1_W7.json` `26352ea9ec19`
- [3] `review/landed/lens_L2_W7.json` `caee13e93fa9`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- [6] `rows_v1_final.jsonl` `b41633ef4663`
- [7] `Rom_rp.txt` `4013bb8f1b08`
- [8] `Rom_sbl.txt` `9c179cfd8467`
- [9] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [10] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W7-004, W7-005, W7-006; in the reviewed version W7-004, W7-005, W7-006.
- Findings on the passages at these seams: `L1-W7-001` (DEFECT on W7-004, `boundary_rationale`; first ruling: correction 1); `L2-W7-001` (DEFECT on W7-004, `boundary_rationale`; first ruling: correction 1); `L2-W7-003` (CONCERN on W7-004, `boundary_rationale`; first ruling: correction 2); `L1-W7-002` (DEFECT on W7-005, `observed_substrate_signals`; first ruling: correction 3); `L1-W7-009` (CONCERN on W7-005, `span`; first ruling: dismissed); `L2-W7-002` (DEFECT on W7-005, `observed_substrate_signals`; first ruling: correction 3); `L1-W7-003` (DEFECT on W7-006, `boundary_rationale`; first ruling: correction 4); `L1-W7-004` (DEFECT on W7-006, `strongest_rejected_alternative`; first ruling: correction 8); `L1-W7-005` (CONCERN on W7-006, `boundary_rationale`; first ruling: correction 5); `L2-W7-006` (CONCERN on W7-006, `boundary_rationale`; first ruling: correction 4).

### Entry 7. Romans 11:11-24: the stumbling of Israel and the olive tree, with the weakest break at 11:22

Seams: 11:10/11:11, 11:15/11:16, 11:21/11:22. Best rival as the record stands now: no break at 11:21/11:22, one passage 11:16-24.

**THIN:** the only stated reasons for the break at 11:21/11:22 are the writer's; no reviewer argued the boundary and no ruling gives a reason for it.

#### The story

The writer divided the argument about Israel's stumbling and the olive tree into 11:11-15, 11:16-21 and 11:22-24. The last cut got the lowest grade on the scale, because 11:22, "see then the goodness and severity of God", sums up the verses before it as much as it begins anything. No reviewer asked for it to be removed. One pointed out that the last piece ends on a question, which the plan says should never end a passage; the other corrected small claims about the two editions and about who is being addressed. The boss left all three breaks standing. The best case against the cut at 11:22 is the writer's own: the olive tree, its branches and the single "you" run on without a stop to 11:24. No ruling ever gave a reason for this cut as such, so it stands on the writer's account alone.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

At 11:11 the writer opened on Λέγω οὖν (11:11, RP) ("I say then") with the answer "may it not be!" in the same verse. At 11:16 the new picture begins: Εἰ δὲ ἡ ἀπαρχὴ ἁγία (11:16, RP) ("if the first piece is holy"). At 11:22, Ἴδε οὖν χρηστότητα καὶ ἀποτομίαν θεοῦ (11:22, RP) ("see then God's goodness and severity") names two terms that the next verses apply in turn, while 11:17-21 already hold the whole warning against boasting with its objection and answer. The best rejected boundary was no break at 11:21/11:22, one passage 11:16-24, of which the writer said: “It is the nearest rival and not much weaker” [1]. A second rival, which the plan itself records, was a break at 11:12/11:13, where Paul turns to the Gentiles; it was refused “because 11:15 restates the frame of 11:12” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that 11:24 ends on a question and that “the binding ruling goes unaddressed” [2]. This reviewer noted, without objecting, that 11:22 also concludes 11:17-21.
- The other reviewer (claude-fable-5-2, original-language lens) objected to the refusal of the break at 11:13: “The conjunction on which the second ground of the rejection rests is RP's alone” [3]. A second point was that the change from one addressee to many at 11:25 had been stated too firmly.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 11:13 RP has γὰρ (11:13, RP; conjunction) ("for") and the SBLGNT δὲ (11:13, SBLGNT; conjunction) ("now"); the writer had used RP's word as a second reason against a break there. At 11:21 RP has μήπως (11:21, RP; conjunction) ("perhaps"), a word the SBLGNT leaves out. In the second half of 11:22 RP puts both nouns in the accusative, ἀποτομίαν (11:22, RP; noun, accusative, singular feminine) ("severity") and χρηστότητα (11:22, RP; noun, accusative, singular feminine) ("goodness"), where the SBLGNT has nominatives, ἀποτομία (11:22, SBLGNT; noun, nominative, singular feminine) and χρηστότης (11:22, SBLGNT; noun, nominative, singular feminine). The verb of the condition also differs: ἐπιμείνῃς (11:22, RP; verb, aorist active subjunctive, 3rd singular) against ἐπιμένῃς (11:22, SBLGNT; verb, present active subjunctive, 2nd singular) ("you continue"). Here the two parsing files also disagree about the person, third against second; no reviewer raised it, and a ruling on it is UNAVAILABLE. The break at 11:21/11:22 does not rest on these; the refusal of 11:12/11:13 rested on its first reason, the repeated frame, which both editions show.

#### 4. How it went up

Each objection went to the boss as a point of wording. Nobody asked the boss to rule on 11:21/11:22, and the whole-book questions do not name it.

#### 5. The ruling

The boss (claude-fable-5-2) recorded the grades without moving anything, fairly low for the first two passages and low for the third, and noted that “none is above the expected medium_low” [4]. On the question at 11:24 the answer was that “The row's close at 11:24 is fixed by the plan's parent seam 11:24/11:25 (grade A)” [4]. The point about 11:13 was upheld in part: the two kinds of claim were separated, and the difference was already disclosed. A ruling on the cut at 11:22 itself is UNAVAILABLE, because none was asked for.

#### 6. What changed

No verse boundary changed. The passages 11:11-15 and 11:16-21 stay at fairly low confidence and 11:22-24 at low. The sentence that refuses the break at 11:13 and the sentence about the addressee at 11:25 were split so that the reading is marked as a reading.

Copied from the seam index: 11:10/11:11 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 11:15/11:16 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 11:21/11:22 stood in the writer's version and does not stand now.

#### 7. What is still open

How the passage should describe ending on the question of 11:24 (routed item ROM-FE-PB-W6-03). The cut at 11:22 has no routed item, although it has the lowest grade; that is the gap a later attempt should close first. A test would be whether any signal other than "see then" separates 11:22 from 11:17-21.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W6_rows.jsonl` `401912f5f78e`
- [2] `review/landed/lens_L1_W6.json` `28c070df9d42`
- [3] `review/landed/lens_L2_W6.json` `3565de49cd9d`
- [4] `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- [5] `book_strategy_Rom.md` `abd1e8f4d10a`
- [6] `rows_v1_final.jsonl` `b41633ef4663`
- [7] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [8] `Rom_rp.txt` `4013bb8f1b08`
- [9] `Rom_sbl.txt` `9c179cfd8467`
- [10] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [11] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W6-007, W6-008, W6-009, W6-010; in the reviewed version W6-007, W6-008, W6-009.
- Findings on the passages at these seams: `L1-W6-006` (CONCERN on W6-007, `strongest_rejected_alternative`; first ruling: correction 7); `L2-W6-004` (CONCERN on W6-008, `strongest_rejected_alternative`; first ruling: correction 10); `L1-W6-007` (CONCERN on W6-010, `boundary_rationale`; first ruling: for_fable_end_review); `L2-W6-005` (CONCERN on W6-010, `boundary_rationale`; first ruling: correction 12).

### Entry 8. Romans 7:7-8:1: the "I" and the law, and the verse 7:25 that faces both ways

Seams: 7:6/7:7, 7:12/7:13, 7:20/7:21, 7:25/8:1. Best rival as the record stands now: a break at 7:24/7:25; also one at 7:13/7:14 in place of 7:12/7:13.

#### The story

In 7:7-25 Paul speaks as "I", and readers have never agreed who that "I" is. The writer divided the stretch at 7:13 and 7:21 and ended it at 7:25, and refused to let any view of the "I" decide a break. Verse 7:25 is the hard one: it thanks God, as if the struggle were over, and then says "so then, I myself serve two laws", as if it were not. The best rival is a break before the thanks, at 7:24/7:25; the writer refused it because the cry "who will rescue me?" would lose its answer. Neither reviewer attacked a boundary; both corrected what was said at the edges, such as a link between 7:18 and 7:21 that only one of the two Greek editions has. The boss left every break alone and had the accounts say that the holders of each view are not named, because no source for them was on hand. Where the second half of 7:25 belongs is still open, since a verse cannot be cut in two here.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 7:7-12, 7:13-20 and 7:21-25. Each of the first two opens on a question answered at once by "may it not be!": Ὁ νόμος ἁμαρτία (7:7, RP) ("is the law sin?") and Τὸ οὖν ἀγαθὸν ἐμοὶ γέγονεν θάνατος (7:13, RP) ("did the good become death to me?"). The third opens on Εὑρίσκω ἄρα τὸν νόμον (7:21, RP) ("so I find the law"). The best rejected boundaries were three: 7:13/7:14, “on the turn from past to present tense” [1]; no break at 7:20/7:21, refused because the phrases about two laws frame 7:21-25 alone; and 7:24/7:25, refused “because the question of 7:24 would be cut from the thanksgiving that answers it” [1]. The first passage was graded medium, the other two fairly low.

#### 2. What the reviewers objected

- Both reviewers (claude-opus-5-5, first lens; claude-fable-5-2, original-language lens) objected that the link the writer counted against the break at 7:20/7:21, the verb "I find" in 7:18 and again in 7:21, is in RP only.
- The first reviewer also objected three times that the accounts said each view of the "I" was “attributed to the traditions that hold it” [1] and named no one. The other reviewer noted the same silence but still judged the plan followed; the two gave opposite answers on that point.
- The other reviewer asked that 7:25 record a second formula: the SBLGNT opens the verse with "thanks be to God", which the list of formulas holds as a different item.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 7:25 RP opens with a verb, Εὐχαριστῶ (7:25, RP; verb, present active indicative, 1st singular) ("I thank"), and the SBLGNT with a noun, χάρις (7:25, SBLGNT; noun, nominative, singular feminine) ("thanks"). At 7:18 RP ends "I do not find", εὑρίσκω (7:18, RP; verb, present active indicative, 1st singular), where the SBLGNT ends on οὔ (7:18, SBLGNT; adverb) ("not"), so "I find" in 7:21 echoes an earlier verse only in RP. At 7:13 the verbs differ in tense, γέγονεν (7:13, RP; verb, 2nd perfect active indicative, 3rd singular) ("has become") against ἐγένετο (7:13, SBLGNT; verb, aorist middle indicative, 3rd singular) ("became"). At 8:1 RP has a longer verse: "who walk not according to the flesh but according to the Spirit", ending πνεῦμα (8:1, RP; noun, accusative, singular neuter), words the SBLGNT omits. No boundary rests on any of them; the link in 7:18 counted against a break and is now marked as one edition's.

#### 4. How it went up

The corrections went to the boss as points of fact. The question of the unnamed views was settled for the whole book by a class ruling. The plan itself sends the place of 7:25b to the final review.

#### 5. The ruling

The boss (claude-fable-5-2) confirmed the link as one-sided: “the word link against the close 7:20/7:21 is RP's alone” [5]. On the "I": “The 'I' is held as a form of the text (INFERRED) and its referent decided nowhere; no row uses it as a seam reason.” [5] Of the plan's two candidates at 7:13 and 7:14, the ruling states only “the seam stands at 7:12/7:13 and the rival 7:13/7:14 is recorded” [5]. Why 7:13 beats 7:14 is given by the writer, not by the boss: the "for" of 7:14 gives the ground of the answer in 7:13, so a break at 7:14 would cut the question off from the ground of its answer.

#### 6. What changed

No verse boundary changed and no grade changed. The accounts now mark the link of 7:18 as RP's alone, name 7:8 where they had cited 7:13 by mistake, and state that no source for the views of the "I" was on hand.

Copied from the seam index: 7:6/7:7 stood in the writer's version and stands now (confidence of the passage that opens there: medium); 7:12/7:13 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 7:20/7:21 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 7:25/8:1 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

“Where does 7:25b belong, given that the verse face cannot split 7:25?” [6] stands in the plan's own list for the final review, without a routed number. The second formula at 7:25 is routed item ROM-FE-PB-W4-02. A numbering that allowed half verses would let the rivals at 7:25 be tested.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W4_rows.jsonl` `3f8a602b2238`
- [2] `review/landed/lens_L1_W4.json` `08aa7afc9298`
- [3] `review/landed/lens_L2_W4.json` `ee702c4e1460`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- [6] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [7] `book_strategy_Rom.md` `abd1e8f4d10a`
- [8] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W4-003, W4-004, W4-005, W4-006, W4-007; in the reviewed version W4-003, W4-004, W4-005, W4-006, W4-007.
- Findings on the passages at these seams: `L1-W4-003` (CONCERN on W4-003, `boundary_rationale`; first ruling: correction 3); `L2-W4-001` (CONCERN on W4-003, `device_notes`; first ruling: correction 5); `L1-W4-004` (CONCERN on W4-004, `boundary_rationale`; first ruling: correction 7); `L1-W4-005` (CONCERN on W4-004, `boundary_rationale`; first ruling: correction 8); `L1-W4-006` (DEFECT on W4-004, `device_notes`; first ruling: correction 10); `L2-W4-002` (CONCERN on W4-004, `boundary_rationale`; first ruling: correction 7); `L1-W4-007` (DEFECT on W4-005, `device_notes`; first ruling: correction 11); `L1-W4-008` (CONCERN on W4-005, `boundary_rationale`; first ruling: correction 12); `L1-W4-009` (CONCERN on W4-005, `boundary_evidence_refs`; first ruling: correction 13); `L2-W4-003` (CONCERN on W4-005, `boundary_rationale`; first ruling: correction 12); `L1-W4-010` (DEFECT on W4-006, `device_notes`; first ruling: correction 14); `L1-W4-011` (CONCERN on W4-006, `boundary_rationale`; first ruling: correction 15); `L2-W4-004` (CONCERN on W4-006, `observed_substrate_signals`; first ruling: for_fable_end_review); `L2-W4-005` (DEFECT on W4-007, `observed_substrate_signals`; first ruling: correction 17).

### Entry 9. Romans 5:12-21: Adam and Christ, and the sentence that 5:12 leaves unfinished

Seams: 5:11/5:12, 5:14/5:15, 5:17/5:18. Best rival as the record stands now: no break at 5:14/5:15, one passage 5:12-17.

#### The story

At 5:12 Paul begins a comparison, "just as through one man", and does not finish it; he comes back to it at 5:18. So the question is how far the interruption runs, to 5:14 or to 5:17. The writer cut after 5:14 and again after 5:17, and said that both lengths remain possible. One reviewer objected that the third piece, 5:18-21, claimed support from the plan that the plan does not give; the other found no test of whether "for this reason" in 5:12 simply finishes 5:1-11, and caught a wrong count. The boss struck out the false claim but kept the break at 5:18. The reasons given were that the sentence before it is complete and that the comparison "as ... so also" returns there. Where the interruption ends was left undecided on purpose. The best rival is one passage 5:12-17, which would let the interruption run to 5:17.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 5:12-14, 5:15-17 and 5:18-21, all at fairly low confidence. The first opens on Διὰ τοῦτο, ὥσπερ δι’ ἑνὸς ἀνθρώπου (5:12, RP) ("for this reason, just as through one man") and closes on ὅς ἐστιν τύπος τοῦ μέλλοντος (5:14, RP) ("who is a type of the one to come"). The second opens on Ἀλλ’ οὐχ ὡς τὸ παράπτωμα (5:15, RP) ("but not as the trespass"). The third resumes with Ἄρα οὖν ὡς δι’ ἑνὸς παραπτώματος (5:18, RP) ("so then, as through one trespass"). The best rejected boundary was no break at 5:14/5:15, one passage 5:12-17. The writer's verdict: “the 5:13-5:14 and 5:13-5:17 extents are both live and the choice is not measurable here” [1]. The rival was refused on balance, because 5:14 closes by calling Adam a type of the one to come and 5:15 opens a run of contrasts that is a small unit of its own.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that 5:18 opens on a conclusion formula with nothing listed as closing 5:17, and that the writer had leaned on the plan for a break the plan does not draw. The remedy was a choice for the boss: “either 5:15-5:21 (or 5:12-5:21) becomes one row so that 5:18 opens none” [2], or the plan's own sentence licenses the break. This reviewer also objected that the account of 5:14 “takes the shorter extent as fact” [2].
- The other reviewer (claude-fable-5-2, original-language lens) objected that the account names "for this reason" but states “no test of the 5:12 inferential as a conclusion of 5:1-5:11” [3]. This reviewer also showed that "how much more" stands twice in 5:15-17, not three times.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

None bears on a boundary. At 5:12 and 5:18 the editions differ only in how a shortened word is written. The disputed phrase of 5:12, ἐφ’ ᾧ (5:12, RP) ("because" or "in whom"), has the same words in both; its meaning is divided among readers, and no account chose a side or used it for a break.

#### 4. How it went up

The reviewers sent two things up: whether a break may stand at 5:18 without a closing formula before it, and whether the opening at 5:12 had been tested from both sides.

#### 5. The ruling

The boss (claude-fable-5-2) ruled for the class that such a verse may open a passage only on grounds that do not depend on the formula. At 5:18 those grounds were found: “the comparison pair of 5:12 returns at 5:18, 5:19 and 5:21; section 7's disposition says the comparison resumes at 5:18” [5]. The claim of support from the plan was struck out: “5:18 is no plan parent start” [5]. At 5:12 the break is the plan's own, and the test was ordered to be written in. On the length of the interruption: “The lens's wording is installed; no extent is adjudicated.” [5]

#### 6. What changed

The three verse ranges did not change, nor did their fairly low grades. The text did. The account of 5:18 now says that “the device carries nothing here” [9]. The account of 5:12 now weighs both directions, and that of 5:14 says the longer extent stays possible. The wrong count was corrected.

Copied from the seam index: 5:11/5:12 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 5:14/5:15 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 5:17/5:18 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

How far the interruption runs. The short form "closes the parenthesis" still stands in some notes (routed item ROM-FE-PB2-W3-04), and one ordinal is ambiguous (ROM-FE-PB2-W3-02). Whether the plan may call 5:12 a strong boundary with no closing formula before it is routed item ROM-FE-TB-01. A grammatical study of where the second half of the comparison stands would settle the length.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W3_rows.jsonl` `9d05290fcd60`
- [2] `review/landed/lens_L1_W3.json` `c731c2888296`
- [3] `review/landed/lens_L2_W3.json` `cb6a7e893b1f`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W3.json` `ae39c6cd2795`
- [6] `review/landed/fixup_W3_changes.json` `9b897447db26`
- [7] `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- [8] `book_strategy_Rom.md` `abd1e8f4d10a`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W3-009, W3-010, W3-011, W3-012; in the reviewed version W3-007, W3-008, W3-009, W3-010.
- Findings on the passages at these seams: `L2-W3-007` (CONCERN on W3-009, `boundary_rationale`; first ruling: fixup_order FX-W3-08; second ruling: dismissed); `L1-W3-008` (CONCERN on W3-010, `boundary_rationale`; first ruling: fixup_order FX-W3-04; second ruling: dismissed); `L1-W3-009` (CONCERN on W3-010, `device_notes`; first ruling: fixup_order FX-W3-04; second ruling: dismissed); `L1-W3-010` (CONCERN on W3-010, `boundary_rationale`; first ruling: fixup_order FX-W3-10; second ruling: dismissed); `L2-W3-001` (CONCERN on W3-010, `boundary_rationale`; first ruling: fixup_order FX-W3-04; second ruling: dismissed); `L2-W3-004` (CONCERN on W3-010, `boundary_evidence_refs`; first ruling: fixup_order FX-W3-04; second ruling: dismissed); `L2-W3-003` (CONCERN on W3-011, `boundary_rationale`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L1-W3-001` (DEFECT on W3-012, `boundary_rationale`; first ruling: fixup_order FX-W3-03; second ruling: dismissed); `L2-W3-002` (CONCERN on W3-012, `boundary_rationale`; first ruling: fixup_order FX-W3-03; second ruling: correction).

### Entry 10. Romans 14:23-15:1: the hymn of praise that stands at 14:24-26, and its two edges

Seams: 14:23/14:24, 14:26/15:1. Best rival as the record stands now: no break at 14:23/14:24, with 14:24-26 joined to the end of chapter 14.

#### The story

Our base text prints a hymn of praise, "now to him who is able to establish you", after 14:23; the second Greek edition, in the file used here, does not print it there or anywhere else. The writer set the three verses apart, from their opening words to the amen, and graded them high. The rival was to join them to the end of chapter 14, since 15:1 takes up the same subject, the strong and the weak. The reviewers did not attack the edges, but both attacked the proof: the writer had called the hymn's opening words part of a fixed family of formulas, and the records do not list it there. The boss corrected that name wherever it stood and kept the boundaries. The disputed place of the verses was deliberately never used as a reason, for or against. The boss found one silence: the passage that begins at 15:1 leans on the amen of 14:26 and never says that the second edition lacks it.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer opened at Τῷ δὲ δυναμένῳ ὑμᾶς στηρίξαι (14:24, RP) ("now to him who is able to establish you") and closed at ᾧ ἡ δόξα εἰς τοὺς αἰῶνας. Ἀμήν (14:26, RP) ("to whom be the glory for ever, amen"). The three verses were read as one sentence, “held by the dative participle of 14:24 until its relative doxology and amen” [1]. The best rejected boundary was no break at 14:23/14:24, “since 15:1 resumes the subject of chapter 14 and the doxology stands between two halves of one subject” [1]. It was refused because the hymn and its amen were judged a unit of their own, and because the question of where the verses belong “is metadata that moves no edge” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that the opening words are “a measured doxology formula outside every sweep family” [2], so the label in six places was wrong. The same reviewer said that a closed unit is a reading, not a recorded fact.
- The other reviewer (claude-fable-5-2, original-language lens) made the same two objections and weighed the second: “This is the only ground given for rejecting the rival in a row graded high, so the tier word carries weight here.” [3]

#### 3. The Greek: where the editions, the parsings or the reviewers differ

The difference here is larger than a word. RP prints 14:24, 14:25 and 14:26, and the SBLGNT file used here has no such verses, nor the same hymn at the end of the letter. So every word of the hymn rests on RP, for example the opening participle δυναμένῳ (14:24, RP; verb, present middle or passive deponent participle, dative, singular masculine) ("being able"). On the two sides of the hymn the editions agree: 14:23 and 15:1 have the same words in both. The boundaries 14:23/14:24 and 14:26/15:1 therefore exist only where the hymn is printed here.

#### 4. How it went up

The reviewers sent the wrong label to the boss as an error of fact. The whole-book question then asked whether all passages near the hymn disclose the same facts and “keep the disputed status out of every reason for a seam” [5].

#### 5. The ruling

The boss (claude-fable-5-2) upheld the label error on the plan's words: “section 5 names to_de_dynameno at 14:24 as measured outside every family. The six places that call it a DOXOLOGY family member are corrected” [4]. The claim that the hymn is a closed unit was marked as a reading. One small objection was dismissed, that a footnote about the place of the verses carried too weak a label: “The footnote content is tiered REPORTED with its reporter named.” [4] The whole-book ruling found the disclosures compatible and noted that the rival “is refused on the doxology's own formula and amen” [5].

#### 6. What changed

No boundary moved. The passage 14:24-26 stands between 14:20-23 and 15:1-6, still at high confidence. Six labels and one statement of certainty were rewritten.

Copied from the seam index: 14:23/14:24 stood in the writer's version and stands now (confidence of the passage that opens there: high); 14:26/15:1 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

The account of 15:1-6 “cites the amen of 14:26 as the close before its opening seam without saying SBLGNT prints no such verse” [5] (routed item ROM-FE-BB-06). Whether the last words of 14:26 belong to the formula family is routed item ROM-FE-PB-W8-01, and the grade of the disclosure is ROM-FE-DINV-02. Whether that file shows the printed SBLGNT faithfully at the end of the letter has still to be checked (ROM-FE-RCPT-LX1-01); if it does not, the statements about the second edition must be written again. The place of the hymn in the manuscripts is UNAVAILABLE here, because no source for it was on hand.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W8_rows.jsonl` `adaf6773babd`
- [2] `review/landed/lens_L1_W8.json` `c3bc27dbb462`
- [3] `review/landed/lens_L2_W8.json` `6f60890e99e1`
- [4] `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- [5] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [6] `book_strategy_Rom.md` `abd1e8f4d10a`
- [7] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [10] `Rom_sbl.txt` `9c179cfd8467`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W8-005, W8-006, W8-007; in the reviewed version W8-005, W8-006, W8-007.
- Findings on the passages at these seams: `L1-W8-007` (DEFECT on W8-005, `boundary_rationale`; first ruling: correction 12); `L1-W8-008` (DEFECT on W8-005, `boundary_evidence_refs`; first ruling: correction 12); `L1-W8-009` (DEFECT on W8-005, `observed_substrate_signals`; first ruling: correction 12); `L2-W8-009` (DEFECT on W8-005, `boundary_rationale`; first ruling: correction 22); `L2-W8-010` (CONCERN on W8-005, `boundary_rationale`; first ruling: correction 12); `L1-W8-010` (DEFECT on W8-006, `boundary_rationale`; first ruling: correction 12); `L1-W8-011` (CONCERN on W8-006, `boundary_rationale`; first ruling: for_fable_end_review); `L1-W8-012` (DEFECT on W8-006, `boundary_evidence_refs`; first ruling: correction 12); `L1-W8-013` (DEFECT on W8-006, `observed_substrate_signals`; first ruling: correction 12); `L1-W8-014` (CONCERN on W8-006, `boundary_rationale`; first ruling: correction 18); `L1-W8-015` (CONCERN on W8-006, `boundary_rationale`; first ruling: for_fable_end_review); `L1-W8-016` (CONCERN on W8-006, `strongest_rejected_alternative`; first ruling: correction 19); `L1-W8-017` (CONCERN on W8-006, `device_notes`; first ruling: dismissed); `L2-W8-011` (CONCERN on W8-006, `boundary_rationale`; first ruling: correction 12); `L2-W8-012` (DEFECT on W8-006, `strongest_rejected_alternative`; first ruling: correction 19); `L1-W8-018` (CONCERN on W8-007, `boundary_rationale`; first ruling: correction 20); `L2-W8-013` (DEFECT on W8-007, `boundary_rationale`; first ruling: correction 21); `L2-W8-014` (CONCERN on W8-007, `boundary_rationale`; first ruling: correction 20).

### Entry 11. Romans 8:17-18: where the life in the Spirit ends and the hope in suffering begins

Seams: 8:17/8:18. Best rival as the record stands now: a break at 8:16/8:17 in place of 8:17/8:18.

#### The story

Two different writers met at this place, one ending a passage at 8:17 and one opening a passage at 8:18. Verse 8:17 says "if we suffer with him, so that we may also be glorified with him", and 8:18 goes straight on about sufferings and glory. Of all the links across a break in his stretch, the first writer called this one the strongest. One reviewer found that the second writer had counted only the joining word "for" and had passed over that link. The boss had it written in, and corrected the claim behind it: "glory" does come back as the same word, but "sufferings" does not. The best rival is a break one verse earlier, at 8:16/8:17; it was refused because 8:17 begins with a condition about the "children" of 8:16. The plan grades this break as one with a rival of similar strength, and whether it should divide two main sections at all is still an open question.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The first writer closed 8:14-17 on εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν (8:17, RP) ("if indeed we suffer with him, so that we may also be glorified with him"). The second opened 8:18-25 on Λογίζομαι γὰρ ὅτι (8:18, RP) ("for I consider that"), a judgment in Paul's own voice. Both gave fairly low confidence. Against the break the first writer recorded “the strongest link across any seam of this part” [1]. The best rejected boundary was 8:16/8:17; the plan also records keeping 8:1-30 together. The refusal: “8:17 opens with a condition on the children of 8:16, so it cannot open a row” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected to the second account: “the suffering and glory word link across this C-graded seam is not weighed as evidence against it” [5]. In the first account the same reviewer showed that the words for suffering in the two verses have “no shared skeleton string” [3].
- The other reviewer (claude-fable-5-2, original-language lens) did not object at this boundary; the notes were about how firmly grammar was stated and about a miswritten name of an edition.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

There is none. At 8:17 and 8:18 the two editions print the same words, and both parsings read the opening verb alike: Λογίζομαι (8:18, RP; verb, present middle or passive deponent indicative, 1st singular) and Λογίζομαι (8:18, SBLGNT; verb, present middle indicative, 1st singular) ("I consider").

#### 4. How it went up

The reviewer's two points went to the bosses of the two stretches separately. The whole-book question then compared the accounts of both sides, because different writers had made them.

#### 5. The ruling

The boss (claude-fable-5-2) wrote the measured fact into the account: “the glory noun of 8:18 and the second compound verb of 8:17 share a stem string; the sufferings noun of 8:18 and the first compound verb share none” [8]. The break stayed because the plan sets it, and the grade stayed under the ceiling that the plan's doubtful grade puts on it. An objection to the line that names the editions was dismissed only because “the attribution line is repaired by one sweep” [8] for the whole book. The whole-book ruling found the two accounts in agreement: “both rows give the same pair at the end of 8:17, the same first-person judgment with gar at 8:18, the same stem link against the seam, the same two rivals” [9].

#### 6. What changed

The boundary did not move, and neither did the passages 8:14-17 and 8:18-25 or their grades. The second account now lists the glory link as evidence against its own opening; the first no longer says that the word for suffering is repeated.

Copied from the seam index: 8:17/8:18 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

“Is 8:17/8:18 a parent seam, or are 8:1-8:30 one parent?” [10] The plan's own list for the final review holds this, with the answer “A parent seam graded C, rival recorded.” [10] It has no routed number. To settle it, the case for 8:16/8:17 would have to show that a condition can open a passage here.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W4_rows.jsonl` `3f8a602b2238`
- [2] `writer/W5_rows.jsonl` `feb7693ba8f2`
- [3] `review/landed/lens_L1_W4.json` `08aa7afc9298`
- [4] `review/landed/lens_L2_W4.json` `ee702c4e1460`
- [5] `review/landed/lens_L1_W5.json` `3793bfd8f055`
- [6] `review/landed/lens_L2_W5.json` `481e94de8f82`
- [7] `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- [8] `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- [9] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [10] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [11] `book_strategy_Rom.md` `abd1e8f4d10a`
- [12] `rows_v1_final.jsonl` `b41633ef4663`
- [13] `Rom_rp.txt` `4013bb8f1b08`
- [14] `Rom_sbl.txt` `9c179cfd8467`
- [15] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [16] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W4-009, W5-001; in the reviewed version W4-009, W5-001.
- Findings on the passages at these seams: `L1-W4-016` (CONCERN on W4-009, `boundary_rationale`; first ruling: correction 21); `L1-W4-017` (CONCERN on W4-009, `boundary_rationale`; first ruling: correction 22); `L1-W4-018` (CONCERN on W4-009, `boundary_evidence_refs`; first ruling: correction 23); `L2-W4-007` (CONCERN on W4-009, `boundary_rationale`; first ruling: correction 21); `L2-W4-009` (CONCERN on W4-009, `boundary_evidence_refs`; first ruling: correction 23); `L1-W5-001` (CONCERN on W5-001, `boundary_rationale`; first ruling: correction 1); `L1-W5-002` (DEFECT on W5-001, `device_notes`; first ruling: for_fable_end_review); `L1-W5-014` (CONCERN on W5-001, `device_notes`; first ruling: dismissed); `L2-W5-008` (CONCERN on W5-001, `boundary_evidence_refs`; first ruling: correction 18); `L2-W5-009` (DEFECT on W5-001, `device_notes`; first ruling: for_fable_end_review).

### Entry 12. Romans 15:30-33: Paul's request for prayer, opened without a closing formula before it

Seams: 15:29/15:30. Best rival as the record stands now: no break at 15:29/15:30, one passage 15:22-33.

#### The story

After telling his travel plans Paul turns to the Romans at 15:30: "I beg you, brothers", pray with me. The plan says that such an appeal may open a passage only after something has clearly closed, and 15:29 closes on no formula at all. The writer saw this, cut there anyway because the plan also names 15:30 as a candidate, and sent the matter up. One reviewer said that the plan contradicted itself and offered two ways out, a ruling or one passage of twelve verses, 15:22-33. Both reviewers added that the prayer is full of the same journey: Jerusalem, and coming to Rome. The boss kept the break, but made the account stand on the text and not on the plan. It now says that nothing on the list closes before 15:30, and it lists the repeated words as evidence against itself.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed the travel plans on the last word of 15:29, ἐλεύσομαι (15:29, RP) ("I will come"), and opened on Παρακαλῶ δὲ ὑμᾶς, ἀδελφοί (15:30, RP) ("now I beg you, brothers"). The account admits that the end of an itinerary is not one of the closing signs the plan accepts, so that the break “rests on the strategy's naming of 15:30 as a row candidate” [1]. The best rejected boundary was no break at all here, one passage 15:22-33, refused “because the appeal formula at 15:30 is a stronger onset signal than any inside 15:22-29” [1]. Confidence was medium.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that “the strategy is internally in tension here, and the row discloses it and sets the frontier flag” [2]. The remedy named was “either a ruling that the strategy's row-candidate naming of 15:30 satisfies” [2] the rule on closings, or a merger of the two passages “into one 12-verse row” [2].
- The same reviewer, and the other one (claude-fable-5-2, original-language lens), objected that the repeated words were not weighed. The second put it this way: “So the prayer of 15:30-32 is about the journeys of 15:22-29.” [3] The evidence was "coming to you" at 15:29 and 15:32, and Jerusalem at 15:25 and 15:31.
- The second reviewer also corrected a count: RP has three clauses of purpose in 15:31-32, not two.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 15:32 RP has a subjunctive, ἔλθω (15:32, RP; verb, 2nd aorist active subjunctive, 1st singular) ("that I may come"), and the SBLGNT a participle, ἐλθὼν (15:32, SBLGNT; verb, aorist active participle, nominative, singular masculine) ("having come"). At 15:24 RP completes the sentence with "I will come to you", ἐλεύσομαι (15:24, RP; verb, future middle deponent indicative, 1st singular), which the SBLGNT lacks. In 15:29 RP speaks of the blessing "of the gospel" of Christ, τοῦ εὐαγγελίου τοῦ (15:29, RP), words that the SBLGNT omits. The link "to come" crosses the break in both editions, so the difference does not decide anything.

#### 4. How it went up

The writer had already marked this break as one for the boss. The reviewer's two remedies left a plain choice, and said that both were for the boss and not for an edit of the text.

#### 5. The ruling

The boss (claude-fable-5-2) took neither remedy as offered. Under the class rule for such verses the decision was: “15:30 is a device-onset verse inside a parent with no listed closure before it; the row must say so and rest the seam on device-independent warrant” [5]. The warrant ordered was that the itinerary is complete at 15:29 and that Paul turns from report to request. The repeated words were upheld as evidence: they “belong in the row as evidence against” [5]. The second ruling found all of it done.

#### 6. What changed

The passages 15:22-29 and 15:30-33 kept their verses and their medium grades. Before, the account leaned on the plan; after, it says that the appeal formula proves nothing here, and it names the repeated words against the break. The count of purpose clauses is now given for each edition.

Copied from the seam index: 15:29/15:30 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

Nothing was routed for this boundary itself. The general question, “The device-onset rule (cal_no_onset): may a diatribe question, appeal or disclosure formula, vocative or inferential transition open a unit, and on what condition?” [8], is on the plan's list for the final review. A merged passage 15:22-33 would need only the judgment that the prayer is part of the travel plan.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W9_rows.jsonl` `cdd2d496c32e`
- [2] `review/landed/lens_L1_W9.json` `5035fa1ddbe3`
- [3] `review/landed/lens_L2_W9.json` `127b726fa609`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W9.json` `ff7d571de7ba`
- [6] `review/landed/fixup_W9_changes.json` `a476b35f10ec`
- [7] `review/landed/ruling_PB2_W9.json` `fbdce521335e`
- [8] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [9] `book_strategy_Rom.md` `abd1e8f4d10a`
- [10] `rows_v1_final.jsonl` `b41633ef4663`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W9-001, W9-002; in the reviewed version W9-001, W9-002.
- Findings on the passages at these seams: `L1-W9-001` (CONCERN on W9-001, `boundary_rationale`; first ruling: fixup_order FX-W9-05; second ruling: dismissed); `L2-W9-001` (DEFECT on W9-001, `device_notes`; first ruling: fixup_order FX-W9-05; second ruling: dismissed); `L2-W9-007` (CONCERN on W9-001, `device_notes`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L1-W9-002` (CONCERN on W9-002, `boundary_rationale`; first ruling: fixup_order FX-W9-04; second ruling: dismissed); `L1-W9-003` (CONCERN on W9-002, `boundary_rationale`; first ruling: fixup_order FX-W9-04; second ruling: dismissed); `L1-W9-004` (CONCERN on W9-002, `boundary_rationale`; first ruling: fixup_order FX-W9-04; second ruling: dismissed); `L2-W9-002` (CONCERN on W9-002, `boundary_rationale`; first ruling: fixup_order FX-W9-04; second ruling: dismissed); `L2-W9-003` (CONCERN on W9-002, `boundary_rationale`; first ruling: fixup_order FX-W9-04; second ruling: dismissed).

### Entry 13. Romans 9:30-10:4: does Paul's prayer for Israel at 10:1 open a main section

Seams: 9:29/9:30, 9:33/10:1. Best rival as the record stands now: a main break at 9:33/10:1 in place of 9:29/9:30.

#### The story

The plan opens a main section at 9:30, "what shall we say then?", and runs it to 10:21. It admits a rival of similar strength: the section could open at 10:1, where Paul turns to his "brothers" and prays for Israel. The writer followed the plan and made 10:1 only the start of a smaller passage. But the writer described the rival wrongly, as if the plan had thought of running the passage on from 9:30 to 10:4. One reviewer caught this: the true rival makes the break at 10:1 stronger, while the writer's version removes it. The boss agreed and gave the exact new words. No boundary moved, and which of the two verses truly opens the section is left for the final review.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writers closed the quotations at 9:29 and opened at Τί οὖν ἐροῦμεν (9:30, RP) ("what then shall we say?"), then closed at 9:33 on another quotation and opened at Ἀδελφοί (10:1, RP) ("brothers"). Every passage here has fairly low confidence. For 9:33/10:1 as a small break the reason was that “9:33 completes a citation and 10:1 brings a vocative with a move from argued third person to first-person prayer” [2]. (A vocative is a word of direct address.) The best rejected boundary, as the writer put it, was no break there, one passage 9:30-10:4, because 10:2 and 10:3 open with "for" and the word "righteousness" goes on.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that the plan was misreported: “The recorded rival is a PARENT seam at 9:33/10:1” [3], so that the main section would open at 10:1 and leave 9:30-33 before it. The writer's version “runs opposite to the recorded rival” [3]. The same reviewer asked whether 10:1-4, part prayer and part argument, has the right label.
- The other reviewer (claude-fable-5-2, original-language lens) raised nothing about these two boundaries.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 10:1 RP names Israel, Ἰσραήλ (10:1, RP; indeclinable proper noun), where the SBLGNT has αὐτῶν (10:1, SBLGNT; personal pronoun, genitive, plural masculine) ("them"). At 9:33 RP has πᾶς (9:33, RP; adjective, nominative, singular masculine) ("every one"), which the SBLGNT leaves out. Neither word carries a boundary; the address "brothers" stands in both.

#### 4. How it went up

The misreport went to the boss as an error in what the plan says. The whole-book question also compared the two accounts of 9:29/9:30, written by different writers.

#### 5. The ruling

The boss (claude-fable-5-2) ruled: the plan “records 9:33/10:1 as a rival parent seam, and the row gave it as a row merge” [5]. The whole-book ruling found no conflict at 9:29/9:30: “both rows end the catena at 9:29 on its formula and open 9:30 on the question formula” [6]. (A catena is a chain of quotations.) Why 9:30 is preferred to 10:1 is the plan's own answer: an address “alone opens no parent under the device-onset rule” [7].

#### 6. What changed

The passages 9:25-29, 9:30-33 and 10:1-4 kept their verses and grades. One account now gives the rival as the plan states it, a main break at 9:33/10:1, and keeps the writer's own alternative as the writer's own.

Copied from the seam index: 9:29/9:30 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 9:33/10:1 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

“Is 9:33/10:1 a parent seam (vocative with a prayer)?” [7] is in the plan's list for the final review. The label of 10:1-4 is routed item ROM-FE-PB-W6-01. Comparing the turn at 10:1 with the address at 11:25, where the plan does open a section, would test the rule.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W5_rows.jsonl` `feb7693ba8f2`
- [2] `writer/W6_rows.jsonl` `401912f5f78e`
- [3] `review/landed/lens_L1_W6.json` `28c070df9d42`
- [4] `review/landed/lens_L2_W6.json` `3565de49cd9d`
- [5] `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- [6] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [7] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [8] `book_strategy_Rom.md` `abd1e8f4d10a`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- [16] `review/landed/lens_L1_W5.json` `3793bfd8f055`
- [17] `review/landed/lens_L2_W5.json` `481e94de8f82`
- Rows with an edge at these seams: in the writer's version W5-010, W6-001, W6-002; in the reviewed version W5-010, W6-001, W6-002.
- Findings on the passages at these seams: `L1-W5-013` (CONCERN on W5-010, `boundary_rationale`; first ruling: correction 17); `L2-W5-004` (CONCERN on W5-010, `boundary_rationale`; first ruling: correction 17); `L1-W6-001` (DEFECT on W6-001, `strongest_rejected_alternative`; first ruling: correction 1); `L1-W6-002` (CONCERN on W6-002, `unit_type`; first ruling: for_fable_end_review).

### Entry 14. Romans 10:4-5: may a quotation from Moses open a passage

Seams: 10:4/10:5. Best rival as the record stands now: a break at 10:3/10:4 in place of 10:4/10:5.

#### The story

The writer ended a passage on 10:4, "Christ is the end of the law", and opened the next on 10:5, "for Moses writes". One reviewer pointed to an inconsistency: the plan says that a quotation formula never opens a passage, and the writer used that very rule to refuse a break at 10:11. This reviewer added that "for" ties 10:5 to 10:4 just as it ties 10:3 and 10:4 to what stands before them. The other reviewer checked the same place and found the plan followed. The boss agreed that the argument is inconsistent but changed nothing, because the plan also asks that 10:5 stay together with its explanation in 10:6-8, and it does. The main rival would open one verse earlier and make 10:4 the heading of the quotations. The inconsistency itself has been left for the final review.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 10:1-4 on Τέλος γὰρ νόμου χριστὸς (10:4, RP) ("for Christ is the end of the law") and opened 10:5-13 on Μωϋσῆς γὰρ γράφει (10:5, RP) ("for Moses writes"), “the first written text after 9:33” [1]. The doubt is in the account: “Because 10:2, 10:3, 10:4 and 10:5 all open with gar, the close is a judgment rather than a measured break” [1]. The best rejected boundary was 10:3/10:4, reading 10:4 as the heading of what follows, since its "everyone who believes" returns in 10:11. It was refused because 10:4 gives the ground of 10:3.

#### 2. What the reviewers objected

- One reviewer (claude-fable-5-2, original-language lens) objected that “The Greek at this onset tells against the seam 10:4/10:5.” [3] The evidence was the second word of 10:5, the same joining word in both editions, and the plan's rule that “'a citation formula opens no row'” [3]. The choice offered: find other support for the break, or join 10:1-13.
- The other reviewer (claude-opus-5-5, first lens) took the opposite view of the same verses, reporting that the passage “holds 10:5 with its expositions” [2] as the plan asks.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 10:5 RP reads "does them ... will live by them", with αὐτὰ (10:5, RP; personal pronoun, accusative, plural neuter) and αὐτοῖς (10:5, RP; personal pronoun, dative, plural neuter), where the SBLGNT has no first "them" and ends αὐτῇ (10:5, SBLGNT; personal pronoun, dative, singular feminine) ("by it"). The word for "that" also stands at a different point. The boundary does not rest on this; the opening words "for Moses writes" are the same, Μωϋσῆς γὰρ γράφει (10:5, SBLGNT).

#### 4. How it went up

The reviewer said openly that neither remedy could be proved from the words, and left the choice to the boss.

#### 5. The ruling

The boss (claude-fable-5-2) kept the break and named the fault: “That is an inconsistency of argument, not a byte error, and the strategy's target asks for 10:5 to be held with its expositions, which the row does.” [4]

#### 6. What changed

Nothing changed at this boundary: 10:1-4 and 10:5-13 stand, both at fairly low confidence, and the wording of the opening was left as it was. A different sentence, about 10:14, was cut back to the words both editions share.

Copied from the seam index: 10:4/10:5 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

The passage “opens at a citation formula with gar (10:5) and rejects a rival because a citation formula opens no row” [8] (routed item ROM-FE-PB-W6-04). What would settle it is support for the break that does not depend on the formula, or a ruling that the first quotation of a chain is an exception.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W6_rows.jsonl` `401912f5f78e`
- [2] `review/landed/lens_L1_W6.json` `28c070df9d42`
- [3] `review/landed/lens_L2_W6.json` `3565de49cd9d`
- [4] `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- [5] `book_strategy_Rom.md` `abd1e8f4d10a`
- [6] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [7] `rows_v1_final.jsonl` `b41633ef4663`
- [8] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [9] `Rom_rp.txt` `4013bb8f1b08`
- [10] `Rom_sbl.txt` `9c179cfd8467`
- [11] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [12] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W6-002, W6-003; in the reviewed version W6-002, W6-003.
- Findings on the passages at these seams: `L1-W6-002` (CONCERN on W6-002, `unit_type`; first ruling: for_fable_end_review); `L2-W6-001` (CONCERN on W6-003, `boundary_rationale`; first ruling: for_fable_end_review); `L2-W6-002` (CONCERN on W6-003, `boundary_rationale`; first ruling: correction 3).

### Entry 15. Romans 14:1-12: from food to days, and back to the one who judges

Seams: 14:4/14:5, 14:9/14:10. Best rival as the record stands now: no break at 14:4/14:5, one passage 14:1-9.

#### The story

Romans 14 opens with people who differ about food, and at 14:5 the subject becomes days. The writer cut there, but graded the passage before the cut higher than the passage after it, though both depend on the same break. One reviewer saw the mismatch; the other showed that the verb "judge" runs straight across the cut, at 14:3, 14:4 and twice in 14:5. The boss agreed with both, lowered the grade of 14:1-4 and added the repeated verb. This is the one hard boundary in the chapter where the review changed a grade. A second cut, at 14:10, where Paul says "you there, why do you judge your brother?", met no objection of substance. The best rival was one passage 14:1-9, since 14:6 goes back to eating.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 14:1-4 (medium), 14:5-9 and 14:10-12 (both fairly low). At 14:5 the reason was that Ὃς μὲν κρίνει ἡμέραν (14:5, RP) ("one man judges one day") restarts the pattern of 14:2 on a new subject. The best rejected boundary was no break at 14:4/14:5, “One row for 14:1-14:9” [1]. At 14:10 the reason was the turn to a single person: Σὺ δὲ τί κρίνεις τὸν ἀδελφόν σου (14:10, RP) ("but you, why do you judge your brother"). The rival there was an earlier break, 14:6/14:7, refused because "for" in 14:7 gives the ground of 14:6.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected to the grade of 14:1-4, because the neighbouring account called the change of subject at 14:5 “partial, since 14:6 takes up eating again beside days (INFERRED), which is why the row is held below medium” [2].
- The other reviewer (claude-fable-5-2, original-language lens) objected that “the word link across the candidate edge is not weighed in any field” [3]. This reviewer also found that "we" forms stand in 14:7-8 only, not in 14:7-9, and that the second account had not disclosed another wording of 14:4.
- Two more objections from the second reviewer were that facts about the edition's signs had been marked as weaker than they are, at 14:4 and at 14:9-10.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 14:4 RP ends "for God is able", δυνατὸς (14:4, RP; adjective, nominative, singular masculine) and θεὸς (14:4, RP; noun, nominative, singular masculine), where the SBLGNT has a verb and another noun, δυνατεῖ (14:4, SBLGNT; verb, present active indicative, 3rd singular) and κύριος (14:4, SBLGNT; noun, nominative, singular masculine) ("the Lord is able"). At 14:10 RP ends on the judgment seat "of Christ", χριστοῦ (14:10, RP; noun, genitive, singular masculine), and the SBLGNT "of God", θεοῦ (14:10, SBLGNT; noun, genitive, singular masculine). Neither word carries a break: the verb κρίνει (14:5, RP) ("judges") stands in both.

#### 4. How it went up

The mismatch of grades and the unweighed verb were both put to the boss, who was asked whether the link should lower the grade.

#### 5. The ruling

The boss (claude-fable-5-2) upheld the first: “the two rows on either side of 14:4/14:5 graded the one seam differently, and a measured word link crosses it” [4]. The second too: the stem “stands at 14:3, 14:4 and 14:5 (twice) in both witnesses, a link across the seam the row did not record” [4]. The two objections about weak labels were dismissed, because “a fact tiered below its evidence is not a defect” [4].

#### 6. What changed

No verse moved. The confidence of 14:1-4 went from medium to fairly low, so that the three passages now share one grade. The verb "judge" now stands in the account as evidence for the rival, and the "we" forms are given as 14:7-8.

Copied from the seam index: 14:4/14:5 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 14:9/14:10 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

Nothing was routed for these two boundaries. Whether a short entry may carry one label for several facts is a question for the whole book (routed item ROM-FE-PB-W8-05).

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W8_rows.jsonl` `adaf6773babd`
- [2] `review/landed/lens_L1_W8.json` `c3bc27dbb462`
- [3] `review/landed/lens_L2_W8.json` `6f60890e99e1`
- [4] `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- [5] `rows_v1_final.jsonl` `b41633ef4663`
- [6] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [7] `Rom_rp.txt` `4013bb8f1b08`
- [8] `Rom_sbl.txt` `9c179cfd8467`
- [9] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [10] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W8-001, W8-002, W8-003; in the reviewed version W8-001, W8-002, W8-003.
- Findings on the passages at these seams: `L1-W8-001` (CONCERN on W8-001, `confidence`; first ruling: correction 1); `L1-W8-002` (CONCERN on W8-001, `observed_substrate_signals`; first ruling: correction 4); `L2-W8-001` (CONCERN on W8-001, `strongest_rejected_alternative`; first ruling: correction 3); `L2-W8-002` (CONCERN on W8-001, `observed_substrate_signals`; first ruling: correction 4); `L2-W8-017` (CONCERN on W8-001, `boundary_evidence_refs`; first ruling: for_fable_end_review); `L1-W8-003` (CONCERN on W8-002, `device_notes`; first ruling: correction 8); `L2-W8-003` (DEFECT on W8-002, `boundary_rationale`; first ruling: correction 5); `L2-W8-004` (DEFECT on W8-002, `boundary_evidence_refs`; first ruling: dismissed); `L2-W8-005` (DEFECT on W8-002, `observed_substrate_signals`; first ruling: correction 6); `L2-W8-006` (DEFECT on W8-003, `boundary_evidence_refs`; first ruling: dismissed).

### Entry 16. Romans 3:31: the last word on boasting, or the heading for Abraham

Seams: 3:31/4:1. Best rival as the record stands now: a break at 3:30/3:31 in place of 3:31/4:1.

#### The story

Paul ends chapter 3 with a question: do we then make the law void through faith? No, "we establish the law". Then comes Abraham. If that last claim is the heading of the Abraham chapter, the break belongs before 3:31 and not after it. The writer held that a question and its answer close what they belong to, kept the break at 4:1, and recorded the rival openly. One reviewer asked only for more careful labels, and the other asked for a missing point at 3:27. The boss granted both. Later, when the two writers' accounts were laid side by side, they agreed; what had been missed was that one of them quotes four words of 4:1 in an order which the second edition does not have.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The first writer closed 3:27-31 on Μὴ γένοιτο (3:31, RP) ("may it not be") and the claim that follows; the second opened at Τί οὖν ἐροῦμεν (4:1, RP) ("what then shall we say"). The best rejected boundary was 3:30/3:31, “taking 3:31 as the opening of what follows” [1]. It was refused “because 3:31 is a question answered within the same verse, and no row may cross the parent seam at 3:31/4:1, so the rival is carried for review” [1]. Confidence was fairly low.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected to the labels of two statements: that the answer in 3:31 closes the exchange, and that 4:1 names a new subject. Both are readings, “that it closes the exchange is a reading of the row's structure, which no pinned file records” [3].
- The other reviewer (claude-fable-5-2, original-language lens) objected that the account of 3:27 gave no evidence against itself, although its second word, "then", draws the question from what precedes.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 4:1 the same verb stands in two places: RP has εὑρηκέναι (4:1, RP; verb, perfect active infinitive) ("to have found") near the end, the SBLGNT right after "shall we say". RP calls Abraham πατέρα (4:1, RP; noun, accusative, singular masculine) ("father"), the SBLGNT προπάτορα (4:1, SBLGNT; noun, accusative, singular masculine) ("forefather"). At 3:31 the verb "we establish" has two forms, ἱστῶμεν (3:31, RP; verb, present active indicative, 1st plural) and ἱστάνομεν (3:31, SBLGNT; verb, present active indicative, 1st plural). The break rests on the question formula, which both print.

#### 4. How it went up

The labels went to the boss of that stretch. Because two writers share this break, the whole-book question compared them. A checking program had also raised the closing words of 3:31 as a warning.

#### 5. The ruling

The boss (claude-fable-5-2) installed the careful labels. On the comparison the whole-book ruling was: the first account “closes on the question of 3:31 with its me genoito and names the rival 3:30/3:31” [6], and the second “opens after that me genoito, names the plan seam with its grade and the same rival” [6]. No ruling chose between 3:30/3:31 and 3:31/4:1 on the merits; the plan's main break decided it.

#### 6. What changed

The closing passage 3:27-31 is unchanged. The one that opens at 4:1 grew from 4:1-3 to 4:1-8, for another reason that has its own entry here. The first account now lists the "then" of 3:27 against itself.

Copied from the seam index: 3:31/4:1 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

The missing note on the word order of 4:1 (routed item ROM-FE-BB-01) and the program's warning at 3:31 (ROM-FE-VAL-C2-01). The rival 3:30/3:31 has been carried but not judged; what could settle it is whether the Abraham chapter ever argues that the law is upheld.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W2_rows.jsonl` `4ef3c55caf79`
- [2] `writer/W3_rows.jsonl` `9d05290fcd60`
- [3] `review/landed/lens_L1_W2.json` `f1805207f6bb`
- [4] `review/landed/lens_L2_W2.json` `8d77407f79dd`
- [5] `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- [6] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [7] `book_strategy_Rom.md` `abd1e8f4d10a`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [14] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- [15] `review/landed/ruling_PB_W3.json` `ae39c6cd2795`
- [16] `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- [17] `review/landed/lens_L1_W3.json` `c731c2888296`
- Rows with an edge at these seams: in the writer's version W2-008, W3-001; in the reviewed version W2-008, W3-001.
- Findings on the passages at these seams: `L1-W2-011` (DEFECT on W2-008, `boundary_rationale`; first ruling: correction 11); `L1-W2-012` (CONCERN on W2-008, `boundary_rationale`; first ruling: correction 12); `L1-W2-013` (CONCERN on W2-008, `device_notes`; first ruling: correction 14); `L2-W2-008` (CONCERN on W2-008, `device_notes`; first ruling: correction 14); `L2-W2-009` (CONCERN on W2-008, `boundary_rationale`; first ruling: correction 13); `L1-W3-007` (CONCERN on W3-001, `boundary_rationale`; first ruling: fixup_order FX-W3-01; second ruling: dismissed).

### Entry 17. Romans 1:15-16: the theme of the letter, "I am not ashamed of the gospel"

Seams: 1:15/1:16. Best rival as the record stands now: no break at 1:15/1:16, one passage 1:8-17; or the opposite, a main section opening at 1:16.

**THIN:** no ruling argues the boundary itself; the reasons for it are the writer's and the plan's.

#### The story

Many readers take 1:16-17, "I am not ashamed of the gospel", as the theme of the whole letter. The question was how strongly to divide it from the thanksgiving that stands before it. The plan allows only a small break there and keeps the two verses inside the opening section; the writer followed it at a fairly low grade. One reviewer found a one-sided argument: the account said that the first-person pronouns stop at 1:16, but left out that the first verb of 1:16 is itself "I am not ashamed". The boss had that added, so the account now gives the evidence against its own opening. Whether the theme should open a main section of the letter was never ruled; the plan had reserved it for the final review.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer opened 1:16-17 on Οὐ γὰρ ἐπαισχύνομαι τὸ εὐαγγέλιον (1:16, RP) ("for I am not ashamed of the gospel") and closed it on the quotation from Habakkuk at 1:17. In its favour: the subject turns from Paul's visit to the power of the gospel. Against it, in the writer's words: “gar links 1:16 to 1:15 and the gospel stem recurs across the seam, so the row can be read as the ground of 1:15 rather than a new unit” [1]. (γὰρ (1:16, RP), "for", joins a reason to what precedes.) The best rejected boundary was no small break at 1:15/1:16, one passage 1:8-17 “that keeps the gar link intact” [1]. It was refused because the plan names 1:16-17 as the passage of the letter's theme, and because the change of subject and the closing quotation mark its two edges. The stronger rival, a main section opening here, was recorded only.

#### 2. What the reviewers objected

- One reviewer (claude-fable-5-2, original-language lens) objected: “The first-person voice therefore continues across the seam in the verb; the census as stated counts pronouns only.” [3] The neighbouring account, of 1:8-15, had already said so.
- The other reviewer (claude-opus-5-5, first lens) raised no objection to the boundary. The points made were that divided readings of 1:16-17 were left to unnamed groups, and that one phrase named a stretch of the work instead of verses.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 1:16 RP reads "the gospel of Christ", with χριστοῦ (1:16, RP; noun, genitive, singular masculine), and the SBLGNT leaves those two words out. The first verb is the same in both and is parsed as first person singular in both, ἐπαισχύνομαι (1:16, RP; verb, present middle or passive deponent indicative, 1st singular) and ἐπαισχύνομαι (1:16, SBLGNT; verb, present middle indicative, 1st singular). The break rests on the change of subject, not on the missing words.

#### 4. How it went up

The missing evidence went to the boss as a point about fairness to both sides. The larger question, a main section at 1:16, was not put to this boss; it went from the plan directly to the final review.

#### 5. The ruling

The boss (claude-fable-5-2) upheld the point: “A both-sides statement of the onset needs it; the fix-up adds the clause at INFERRED” [4], that is, as a reading and not as a recorded fact. After the repair the second ruling checked the two parsings again and closed the objection. No ruling says why the small break is right; the standing reasons are the writer's and the plan's.

#### 6. What changed

Verses and grades did not move: 1:8-15 and 1:16-17, both fairly low. The account now adds that “the verb that opens 1:16 is itself first person singular” [9]. The notes say that no source for the divided readings was on hand.

Copied from the seam index: 1:15/1:16 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

“Is 1:15/1:16 a parent seam (the rhetorical propositio)” [7], or are 1:16-17 one passage inside the opening section? (A propositio is the statement of a speech's theme.) This stands on the plan's list; the working answer is the second, and “the rival parent seam is recorded” [7]. It has no routed number. A study of how the theme words of 1:16-17 return at later openings would bear on it.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W1_rows.jsonl` `35dd84fd1238`
- [2] `review/landed/lens_L1_W1.json` `c5a81613f69f`
- [3] `review/landed/lens_L2_W1.json` `d5e50debe8d9`
- [4] `review/landed/ruling_PB_W1.json` `0309d3cc624e`
- [5] `review/landed/fixup_W1_changes.json` `fd43b5669e47`
- [6] `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- [7] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [8] `book_strategy_Rom.md` `abd1e8f4d10a`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [14] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W1-002, W1-003; in the reviewed version W1-002, W1-003.
- Findings on the passages at these seams: `L1-W1-001` (CONCERN on W1-002, `boundary_rationale`; first ruling: fixup_order FX-W1-03; second ruling: dismissed); `L2-W1-002` (CONCERN on W1-002, `boundary_evidence_refs`; first ruling: fixup_order FX-W1-03; second ruling: dismissed); `L1-W1-002` (CONCERN on W1-003, `device_notes`; first ruling: fixup_order FX-W1-04; second ruling: dismissed); `L1-W1-003` (CONCERN on W1-003, `boundary_rationale`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L2-W1-003` (CONCERN on W1-003, `boundary_rationale`; first ruling: fixup_order FX-W1-04; second ruling: dismissed); `L2-W1-004` (CONCERN on W1-003, `boundary_evidence_refs`; first ruling: fixup_order FX-W1-04; second ruling: dismissed).

### Entry 18. Romans 5:1 and 6:1: which verse is the great turning point of the letter

Seams: 4:25/5:1, 5:21/6:1. Best rival as the record stands now: for the great turn of the letter, 5:11/5:12 in place of 4:25/5:1 or 5:21/6:1.

#### The story

Scholars place the main turn of the first half of Romans at 5:1, at 5:12 or at 6:1. The plan refused to choose: it draws a break at each of them and says none is greater than the others. The writer therefore opened passages at 5:1 and at 6:1 because the plan does, and passed the larger question on. The evidence is uneven. At 5:1 no opening formula stands, and "being justified" picks up the last word of 4:25, which speaks against a break; at 6:1 there is a question, "what shall we say then?", answered by "may it not be!". The reviewers did not dispute either break; they found a wrong label for the two sides of a break and a piece of evidence taken from the English instead of the Greek. The boss had both repaired and left the greater question to the final review.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 4:23-25 on a confession about Christ's death and rising and opened 5:1-5 on Δικαιωθέντες οὖν ἐκ πίστεως (5:1, RP) ("being therefore justified by faith"). At 6:1 the opening is Τί οὖν ἐροῦμεν (6:1, RP) ("what then shall we say?"). All the passages here are at medium confidence except 5:18-21, which is fairly low. The best rejected boundary at 5:1 was no break at all, carrying 4:23-25 on into 5:1-2 “on the word link of the justification stem” [1]; it was refused because the plan fixes the break. The writer left the larger choice alone: “which of 5:1, 5:12 or 6:1 is the macro hinge is a class question for Fable, not this row's” [1].

#### 2. What the reviewers objected

- One reviewer (claude-fable-5-2, original-language lens) objected that the break at 5:1 was supported in the notes by the English version, although “The warrant is Greek: the rationale argues it from the RP verse” [3].
- The other reviewer (claude-opus-5-5, first lens) objected that the account of 6:1 used "near side" for both sides of the same break, so that a reader could not tell which verse was meant.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 5:1 both editions print "we have peace", and both parse it as a statement: ἔχομεν (5:1, RP; verb, present active indicative, 1st plural) and ἔχομεν (5:1, SBLGNT; verb, present active indicative, 1st plural). The other reading, "let us have peace", is in neither text; the SBLGNT only puts a mark there. At 6:1 the verbs differ: RP Ἐπιμένομεν (6:1, RP; verb, present active indicative, 1st plural) ("do we continue") and SBLGNT ἐπιμένωμεν (6:1, SBLGNT; verb, present active subjunctive, 1st plural) ("are we to continue"). Both breaks stand on words that the editions share.

#### 4. How it went up

The confusion of "near" and "far" went up as a question for the whole book, because many accounts had it. The turning point itself was never put to a reviewer; the plan sent it directly to the final review.

#### 5. The ruling

The boss (claude-fable-5-2) fixed the words: “the near side of a seam is the text before it and the far side is the text after it, whichever row is speaking” [4]. For 5:1 the notes were ordered to cite the Greek verse, and the target answer records that “the hinge at 5:1 is left to Fable” [5]. A ruling on which of the verses is the main turn is UNAVAILABLE: none was given.

#### 6. What changed

The verses did not change: 4:23-25, 5:1-5, 5:18-21 and 6:1-4 stand with their grades. The evidence at 5:1 is now the Greek, and the two sides are named alike everywhere.

Copied from the seam index: 4:25/5:1 stood in the writer's version and stands now (confidence of the passage that opens there: medium); 5:21/6:1 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

“Which of 5:1, 5:12 and 6:1 (and of 7:7, 7:25 and 8:1) is the letter's macro seam?” [7] The plan's working answer is “Not decided: the spine has one level, so all six are parent seams and none is promoted (section 1).” [7] It has no routed number; a plan with two levels of division would be needed to answer it.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W3_rows.jsonl` `9d05290fcd60`
- [2] `review/landed/lens_L1_W3.json` `c731c2888296`
- [3] `review/landed/lens_L2_W3.json` `cb6a7e893b1f`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W3.json` `ae39c6cd2795`
- [6] `review/landed/fixup_W3_changes.json` `9b897447db26`
- [7] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [8] `book_strategy_Rom.md` `abd1e8f4d10a`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [14] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- [15] `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- Rows with an edge at these seams: in the writer's version W3-006, W3-007, W3-012, W3-013; in the reviewed version W3-004, W3-005, W3-010, W3-011.
- Findings on the passages at these seams: `L2-W3-008` (CONCERN on W3-006, `boundary_evidence_refs`; first ruling: fixup_order FX-W3-09; second ruling: dismissed); `L1-W3-001` (DEFECT on W3-012, `boundary_rationale`; first ruling: fixup_order FX-W3-03; second ruling: dismissed); `L2-W3-002` (CONCERN on W3-012, `boundary_rationale`; first ruling: fixup_order FX-W3-03; second ruling: correction); `L1-W3-011` (CONCERN on W3-013, `boundary_rationale`; first ruling: fixup_order FX-W3-10; second ruling: dismissed).

### Entry 19. Romans 3:9-20: the charge against all, the chain of quotations, and what the law says

Seams: 3:8/3:9, 3:18/3:19. Best rival as the record stands now: no main break at 3:8/3:9, one section 3:1-20.

#### The story

At 3:9 Paul asks "what then? are we better off?" and charges Jews and Greeks alike; then come ten verses of quotations; then, at 3:19, "we know that whatever the law says". The plan opens a main section at 3:9 but doubts it, since 3:1-20 could be one section. The writer said that the answer "may it not be!" in 3:6 had closed the passage before. One reviewer showed that this cannot be, because Paul takes the same objection up again in 3:7-8. The boss agreed and had the account say that the verse before the break ends on a plain verdict, not on a listed closing sign. The break stayed. At 3:19 no one objected to the place; only the name of a formula was questioned.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer opened 3:9-18 on Τί οὖν (3:9, RP) ("what then") and 3:19-20 on Οἴδαμεν δὲ ὅτι ὅσα ὁ νόμος λέγει (3:19, RP) ("now we know that whatever the law says"), all at fairly low confidence. The quotations were kept in one piece. The best rejected boundary at 3:9 is the plan's: no break, “a single parent from the advantage question” [1], 3:1-20. At 3:19 the rival was to join 3:19-20 to the quotations, because “3:19 refers back to what the law says, so the conclusion leans on the quotations” [1]; it was refused because Paul's own voice returns there.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that the closing sign claimed for 3:8 lies two verses earlier, inside the passage before, and that the plan asks for a true closure before 3:9. Evidence: “no family formula lists Rom.3.7 or Rom.3.8” [2]. The same reviewer doubted the name given to the words "the law says" at 3:19.
- Both reviewers (the other is claude-fable-5-2, original-language lens) objected to one sentence on 3:4, where the end of a quotation was stated as a recorded fact although it is a reading.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

There is none that matters: at 3:9 the editions differ only in how one short word is shortened, and 3:19 was not cited for a difference. One caution is in the plan: whether "what then" is a question by itself depends on the punctuation that editors put in, and “RP and SBLGNT punctuate differently” [6].

#### 4. How it went up

The reviewer offered a new sentence for the first point, and the boss had to say whether a true closure is needed at a place where the plan itself sets the break.

#### 5. The ruling

The boss (claude-fable-5-2) ruled that “the row before takes the objection up again at 3:7-8” [5] and that therefore “the answer of 3:6 is not the closure nearest the seam” [5]. The rule meant is that only a closing sign in the last verse before a break counts. The break was kept as the plan's own. The doubt about the formula's name was not decided: “its fact cannot be re-measured here” [5].

#### 6. What changed

The passages 3:5-8, 3:9-18 and 3:19-20 did not move, and their grades did not change. The account of 3:9 no longer claims the answer in 3:6 as its support.

Copied from the seam index: 3:8/3:9 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 3:18/3:19 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

What to call the formula at 3:19 (routed item ROM-FE-PB-W2-01). The rival section 3:1-20 is recorded and was not ruled. The whole-book list also asks whether the plan's strong grades may stand where no listed sign closes the verse before (ROM-FE-TB-01); 3:9 is among the places it names.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W2_rows.jsonl` `4ef3c55caf79`
- [2] `review/landed/lens_L1_W2.json` `f1805207f6bb`
- [3] `review/landed/lens_L2_W2.json` `8d77407f79dd`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- [6] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [7] `book_strategy_Rom.md` `abd1e8f4d10a`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W2-004, W2-005, W2-006; in the reviewed version W2-004, W2-005, W2-006.
- Findings on the passages at these seams: `L1-W2-005` (DEFECT on W2-004, `boundary_rationale`; first ruling: correction 5); `L2-W2-005` (CONCERN on W2-004, `boundary_rationale`; first ruling: correction 5); `L1-W2-006` (CONCERN on W2-005, `boundary_rationale`; first ruling: correction 6); `L1-W2-007` (CONCERN on W2-005, `boundary_rationale`; first ruling: for_fable_end_review).

### Entry 20. Romans 7:1-6: the married woman, and whether the lesson at 7:4 starts anew

Seams: 6:23/7:1. Best rival as the record stands now: a break at 7:3/7:4.

#### The story

Paul tells of a wife bound to her husband while he lives, 7:1-3, and then applies it: "so, my brothers, you also died to the law", 7:4-6. The writer kept the picture and its lesson together. The rival is a break at 7:4, which has an address to "my brothers" and a change from "she" to "you". The plan's own rules pulled two ways here, and the boss settled them for the whole book: an address that follows no closing formula proves nothing by itself, and a break there would need other support. No such support was claimed, so the verses stayed one passage. The reviewers did not dispute this; they corrected a sentence that called 7:1 an inner verse, though the passage begins there. The writer said that the rival is real and kept the grade at medium for that reason.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer opened 7:1-6 on Ἢ ἀγνοεῖτε, ἀδελφοί (7:1, RP) ("or do you not know, brothers"), at the place the plan sets, and said plainly that nothing on the list of closing formulas stands in 6:23. The best rejected boundary was 7:3/7:4, “giving the case (7:1-7:3) and its application (7:4-7:6) two rows” [1]. It was refused because 7:3 has no closing formula, because the "brothers" of 7:4 are the hearers already addressed at 7:1, and because the first word of 7:4, Ὥστε (7:4, RP) ("so that"), ties the lesson to the case.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected only that "no change of addressee at 6:23" is a reading and cannot be read off a list of formulas.
- The other reviewer (claude-fable-5-2, original-language lens) objected to a note that each of 7:1, 7:3, 7:4 and 7:6 lies inside the passage: “for 7:1 the statement contradicts the row's own onset; for 7:3, 7:4 and 7:6 it holds” [3].

#### 3. The Greek: where the editions, the parsings or the reviewers differ

No difference was found at 6:23, 7:3 or 7:4: the editions print the same words there. At 7:1 they differ only in the mark that shortens one small word.

#### 4. How it went up

The place at 7:3/7:4 was one of six conflicts inside the plan that were put to the boss for the whole book.

#### 5. The ruling

The class ruling (claude-fable-5-2) was: “A change of subject is section 6's far-side test and is not one of section 2's closures, so with no listed closure before it the device at 7:4 carries nothing and a seam there stands only on device-independent warrant from the bytes, never at confidence high.” [4] It did not say that the break is impossible. The boss of this stretch upheld both corrections.

#### 6. What changed

The passage 7:1-6, its opening at 6:23/7:1 and its medium grade did not change. The note now says that 7:1 is where the plan's break falls and that the other three verses lie inside.

Copied from the seam index: 6:23/7:1 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

Whether the plan may grade 6:23/7:1 as strong although no listed formula closes 6:23 (routed item ROM-FE-TB-01). The break at 7:3/7:4 would need a signal other than the address, for example a count showing that the words of the picture stop at 7:3.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W4_rows.jsonl` `3f8a602b2238`
- [2] `review/landed/lens_L1_W4.json` `08aa7afc9298`
- [3] `review/landed/lens_L2_W4.json` `ee702c4e1460`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- [6] `rows_v1_final.jsonl` `b41633ef4663`
- [7] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [8] `Rom_rp.txt` `4013bb8f1b08`
- [9] `Rom_sbl.txt` `9c179cfd8467`
- [10] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [11] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W4-002, W4-003; in the reviewed version W4-002, W4-003.
- Findings on the passages at these seams: `L1-W4-003` (CONCERN on W4-003, `boundary_rationale`; first ruling: correction 3); `L2-W4-001` (CONCERN on W4-003, `device_notes`; first ruling: correction 5).

### Entry 21. Romans 15:7-13: the command that ends one thought and starts another, and where the passage closes

Seams: 15:6/15:7, 15:13/15:14. Best rival as the record stands now: a break at 15:7/15:8 in place of 15:6/15:7.

#### The story

Romans 15:7 says "therefore accept one another, as Christ also accepted you". It repeats the command of 14:1 and so could close the whole discussion; it could equally introduce the next verses, on Christ and the nations. The writer let it open 15:7-13. The closest rival puts the break one verse later, at 15:7/15:8, so that the command ends the older passage. Both reviewers attacked the way that rival was refused: the first reason given was a word that only the second Greek edition has, while the argument is supposed to stand on the base text. The boss agreed, turned the reasons round, and kept the break. A wrong description of the prayer in 15:5-6 was corrected as well, since it speaks about God and not to him.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 15:1-6 on the wish that they may glorify God and opened on Διὸ προσλαμβάνεσθε ἀλλήλους (15:7, RP) ("therefore accept one another"), both passages at fairly low confidence. The double nature of the verse is stated: it “also concludes the whole discussion from 14:1 by repeating its imperative, an inclusio” [1]. The best rejected boundary, 15:7/15:8, was “rejected because SBLGNT reads gar there” [1], and only then because 15:8 explains what 15:7 says of Christ. The account of 15:1-6 had refused the same rival without that word: the wish of 15:5-6 already closes a passage, and 15:7 repeats the command of 14:1 as the head of a last step. The far end, 15:13/15:14, is a main break of the plan: the passage closes on the wish of 15:13, and the next opens on Πέπεισμαι δέ, ἀδελφοί μου (15:14, RP) ("I am persuaded, my brothers"). Here the writer weighed only a passage of one verse for 15:13 and refused it, because “15:13 is tied to the catena by the hope word link” [1].

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected that the other edition may only be reported and never argued from, and that the account itself holds “the row keeps 15:7 and 15:8 together in both readings” [2]. This reviewer also asked whether 15:7-13 is rightly labelled a chain of quotations.
- The other reviewer (claude-fable-5-2, original-language lens) objected in the same sense: “The first ground is a word the primary witness does not print” [3]. On 15:5-6 the objection was that “nothing in 15:5-6 addresses God” [3].
- That reviewer also called it an error that a fact about the signs at 15:11 carried too weak a label. Neither reviewer disputed the far end at 15:13/15:14.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 15:8 RP reads Λέγω δέ (15:8, RP) ("now I say") and the SBLGNT λέγω γὰρ (15:8, SBLGNT) ("for I say"). With "now" the verse can be a fresh step; with "for" it explains 15:7. The refusal of the rival rested first on this word; after the review it rests on the sense of 15:8 in RP. At 15:14, after the opening words, RP has ἄλλους (15:14, RP; adjective, accusative, plural masculine) ("others") and the SBLGNT ἀλλήλους (15:14, SBLGNT; personal pronoun, accusative, plural masculine) ("one another"); no account uses that word for the far end. At 15:5 both parsings read the verb δῴη (15:5, RP; verb, 2nd aorist active optative, 3rd singular) ("may he give") as a wish in the third person.

#### 4. How it went up

Both reviewers asked the boss to judge the stated ground, not the place of the break.

#### 5. The ruling

The boss (claude-fable-5-2) upheld them: “an SBLGNT reading stood as the first ground for rejecting a seam” [4]. On the wish: “God is the subject of the wish verb of 15:5 (staged parsing line 6347: optative, third singular), not its addressee” [4]. The label complaint at 15:11 was dismissed, because a fact marked too cautiously does no harm.

#### 6. What changed

The boundaries 15:6/15:7 and 15:13/15:14, the passages 15:1-6, 15:7-13 and 15:14-21, and their grades are unchanged. The reason against the rival is now the meaning of 15:8, with the other edition's word only reported. The wish is described as having God for its subject.

Copied from the seam index: 15:6/15:7 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low); 15:13/15:14 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

What kind of passage 15:7-13 is, an argument that holds a chain of quotations or the chain itself (routed item ROM-FE-PB-W8-03). That is a label; no one has the place of the break under review. The plan itself added this verse to the places where it expected a low grade.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W8_rows.jsonl` `adaf6773babd`
- [2] `review/landed/lens_L1_W8.json` `c3bc27dbb462`
- [3] `review/landed/lens_L2_W8.json` `6f60890e99e1`
- [4] `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- [5] `rows_v1_final.jsonl` `b41633ef4663`
- [6] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [7] `book_strategy_Rom.md` `abd1e8f4d10a`
- [8] `Rom_rp.txt` `4013bb8f1b08`
- [9] `Rom_sbl.txt` `9c179cfd8467`
- [10] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [11] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W8-007, W8-008, W8-009; in the reviewed version W8-007, W8-008, W8-009.
- Findings on the passages at these seams: `L1-W8-018` (CONCERN on W8-007, `boundary_rationale`; first ruling: correction 20); `L2-W8-013` (DEFECT on W8-007, `boundary_rationale`; first ruling: correction 21); `L2-W8-014` (CONCERN on W8-007, `boundary_rationale`; first ruling: correction 20); `L1-W8-019` (CONCERN on W8-008, `strongest_rejected_alternative`; first ruling: correction 23); `L1-W8-020` (CONCERN on W8-008, `unit_type`; first ruling: for_fable_end_review); `L2-W8-015` (CONCERN on W8-008, `strongest_rejected_alternative`; first ruling: correction 23); `L2-W8-016` (DEFECT on W8-008, `boundary_evidence_refs`; first ruling: dismissed); `L1-W8-021` (CONCERN on W8-009, `boundary_rationale`; first ruling: for_fable_end_review).

### Entry 22. Romans 1:24-27: a blessing with an amen in the middle of an accusation

Seams: 1:25/1:26. Best rival as the record stands now: no break at 1:25/1:26, one passage 1:24-27.

#### The story

In the middle of his charge against the nations Paul breaks off to bless the Creator: "who is blessed for ever, amen". The plan said two things about this. In one place it treated the blessing as something inside a passage; in another it told the writer to begin a new passage at the very next verse. The writer chose the second and said openly that the two statements do not fit. A reviewer asked the boss to settle the plan's wording and not the writer's work. The boss decided for the whole book that the second statement governs: an amen may close a small passage even when it closes no main section. The merged passage 1:24-27 therefore stays a recorded rival.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 1:24-25 on ὅς ἐστιν εὐλογητὸς εἰς τοὺς αἰῶνας. Ἀμήν (1:25, RP) ("who is blessed for ever, amen") and opened 1:26-27 on Διὰ τοῦτο παρέδωκεν αὐτοὺς ὁ θεὸς (1:26, RP) ("for this reason God gave them up"), the second of three such sentences. Both are at medium confidence. The best rejected boundary was no break here, one passage 1:24-27 “that keeps the 1:25 doxology inside it” [1]. It was refused “on the text's own signals” [1]: the blessing ends the clause about exchanging the truth, and the repeated sentence heads 1:26.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) did not call the break wrong but pointed to its source: “The binding strategy is internally in tension” [2], and “the remedy is a ruling on the strategy wording, not a byte edit to this row” [2].
- The other reviewer (claude-fable-5-2, original-language lens) had nothing against the break; the remark made was about how a spelling difference in 1:27 was described.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 1:25 and 1:26 the two editions print the same words. At 1:27 they spell one word differently, ἄρρενες (1:27, RP) against ἄρσενες (1:27, SBLGNT) ("males"); it is one word in two spellings, and nothing turns on it.

#### 4. How it went up

The conflict between the two sections of the plan was sent up as the first of six such conflicts for the whole book.

#### 5. The ruling

The boss (claude-fable-5-2) applied the class decision here: “section 7 governs, so a row may end on the 1:25 doxology and the 1:25/1:26 seam stands; no span changes” [5]. One plain sentence was ordered into the notes, that the blessing closes a small passage and no main section. The second ruling confirmed that it stands there.

#### 6. What changed

The two passages and their grades are as the writer left them. The notes gained the ordered sentence; before, they only said how the writer read the plan.

Copied from the seam index: 1:25/1:26 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

The plan's wording itself has still to be repaired in its next version (routed item ROM-FE-TB-03). The boundary is not open in any ruling.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W1_rows.jsonl` `35dd84fd1238`
- [2] `review/landed/lens_L1_W1.json` `c5a81613f69f`
- [3] `review/landed/lens_L2_W1.json` `d5e50debe8d9`
- [4] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [5] `review/landed/ruling_PB_W1.json` `0309d3cc624e`
- [6] `review/landed/fixup_W1_changes.json` `fd43b5669e47`
- [7] `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- [8] `book_strategy_Rom.md` `abd1e8f4d10a`
- [9] `rows_v1_final.jsonl` `b41633ef4663`
- [10] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [11] `Rom_rp.txt` `4013bb8f1b08`
- [12] `Rom_sbl.txt` `9c179cfd8467`
- [13] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [14] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [15] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W1-005, W1-006; in the reviewed version W1-005, W1-006.
- Findings on the passages at these seams: `L1-W1-004` (CONCERN on W1-005, `device_notes`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L1-W1-005` (CONCERN on W1-005, `strongest_rejected_alternative`; first ruling: fixup_order FX-W1-06; second ruling: dismissed); `L1-W1-006` (CONCERN on W1-006, `device_notes`; first ruling: fixup_order FX-W1-07; second ruling: dismissed); `L1-W1-007` (CONCERN on W1-006, `boundary_rationale`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L2-W1-006` (CONCERN on W1-006, `device_notes`; first ruling: for_fable_end_review; second ruling: for_fable_end_review).

### Entry 23. Romans 12:1-8: the living sacrifice, and the sober mind

Seams: 12:2/12:3. Best rival as the record stands now: no break at 12:2/12:3, one passage 12:1-8.

#### The story

Romans 12 begins with an appeal to offer the body as a living sacrifice, 12:1-2, and goes on at 12:3 with "for I say" and a lesson about gifts in one body. The word "for" makes the second part the reason for the first, which speaks for keeping the eight verses together. The writer cut at 12:3 all the same, at a fairly low grade, and said that this was better than forcing a stronger one. One reviewer did not attack the cut, but showed that a neighbouring rival at 12:6 had been refused for a reason that would also rule out an opening the writer accepts at 12:9. The boss called that a question of weighing and wording, left the passages alone and passed the point on. The plan sees 12:3 as a smaller break only and has put the larger question on its list for the final review.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer opened 12:1-2 on Παρακαλῶ οὖν ὑμᾶς, ἀδελφοί (12:1, RP) ("I appeal to you therefore, brothers") and 12:3-8 on Λέγω γάρ (12:3, RP) ("for I say"). The best rejected boundary was no break at 12:2/12:3, “one row 12:1-12:8, the whole parent” [1]. Its support was stated: "for" grounds the appeal, and the word "body" of 12:1 returns in 12:4-5. It was refused because 12:3 “turns to a first-person statement about measured thinking and gifts” [1]. A second rival, 12:5/12:6, was refused because 12:6 has no finite verb and “cannot open a unit” [1].

#### 2. What the reviewers objected

- One reviewer (claude-fable-5-2, original-language lens) objected to that second refusal: “'cannot open a unit' is stronger than the Greek allows” [3]. The proof was 12:9, where a passage opens though no finite verb stands in 12:9-13.
- The other reviewer (claude-opus-5-5, first lens) objected to two labels, one on the claim that readers are divided about the sacrifice language of 12:1 and one on the end of the list of gifts.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 12:2 RP has two infinitives that depend on the appeal of 12:1, συσχηματίζεσθαι (12:2, RP; verb, present middle infinitive) and μεταμορφοῦσθαι (12:2, RP; verb, present passive infinitive) ("to be conformed", "to be transformed"), and the SBLGNT two commands, συσχηματίζεσθε (12:2, SBLGNT; verb, present middle imperative, 2nd plural) and μεταμορφοῦσθε (12:2, SBLGNT; verb, present passive imperative, 2nd plural). That ties 12:2 more closely to 12:1 in RP. It does not touch 12:3, whose opening words are the same in both.

#### 4. How it went up

The reviewer said that the remedy was a new weighing and not a correction, and handed it to the boss.

#### 5. The ruling

The boss (claude-fable-5-2) granted the criticism and changed nothing: the ground “does not discriminate between the candidates, but the seam 12:2/12:3 is the strategy's own rival seam and is held at medium_low with the frontier flag” [4]. So the break at 12:3 stands on the writer's reasons and the plan's permission.

#### 6. What changed

The passages 12:1-2 and 12:3-8 stand with the same verses and grades. Only the two labels were corrected; the weak reason against 12:5/12:6 is still in the text.

Copied from the seam index: 12:2/12:3 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

A better ground for refusing 12:5/12:6, or a decision to accept it (routed item ROM-FE-PB-W7-02). On the plan's list: “Is 12:2/12:3 a parent seam?” [5] with the working answer that it is not.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W7_rows.jsonl` `cce5ce5150bb`
- [2] `review/landed/lens_L1_W7.json` `26352ea9ec19`
- [3] `review/landed/lens_L2_W7.json` `caee13e93fa9`
- [4] `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- [5] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [6] `book_strategy_Rom.md` `abd1e8f4d10a`
- [7] `rows_v1_final.jsonl` `b41633ef4663`
- [8] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [9] `Rom_rp.txt` `4013bb8f1b08`
- [10] `Rom_sbl.txt` `9c179cfd8467`
- [11] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [12] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W7-002, W7-003; in the reviewed version W7-002, W7-003.
- Findings on the passages at these seams: `L1-W7-007` (CONCERN on W7-002, `device_notes`; first ruling: correction 10); `L1-W7-010` (CONCERN on W7-003, `boundary_rationale`; first ruling: correction 12); `L2-W7-007` (CONCERN on W7-003, `strongest_rejected_alternative`; first ruling: for_fable_end_review).

### Entry 24. Romans 2:16-17: "you call yourself a Jew", and the first word of 2:17

Seams: 2:16/2:17. Best rival as the record stands now: none at this place; inside the second passage, a break at 2:20/2:21.

#### The story

At 2:17 Paul turns and names the person he speaks to: "you call yourself a Jew". The break there is the plan's, and no one wanted it gone; the worry was the first word of the verse. The base text reads "behold", the second Greek edition "but if", which makes one long unfinished condition down to 2:20. Both writers said so and rested the break on the name "Jew" instead, which stands in both. The reviewers found that the verse before also differs, in the order of "Jesus Christ" and in one accent, and that this had been left out or described wrongly. The boss had both put right. No one proposed another place for this break; the closest rivals on record lie inside the passages on either side.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

One writer closed 2:12-16 on the day of judgment; the other opened 2:17-24 on Ἴδε σὺ Ἰουδαῖος ἐπονομάζῃ (2:17, RP) ("behold, you bear the name of a Jew"). Their grades agree, fairly low. The best rejected boundaries were not at this place: 2:13/2:14 on the near side, and 2:20/2:21 on the far side, “rowing the list of claims apart from the accusing questions and the citation” [2]. The second writer called that rival “witness-sensitive” [2], since under the other reading the list in 2:17-20 is a condition that hangs in the air.

#### 2. What the reviewers objected

- Both reviewers (claude-opus-5-5, first lens; claude-fable-5-2, original-language lens) objected that the second account quotes the end of 2:16 without saying that the SBLGNT has the two names in the other order.
- Both also showed that the first account placed the sign at the verb of 2:16 wrongly; in the second reviewer's words, “The bytes contradict it.” [4]
- The second reviewer added that the accent changes the tense, and that “the disclosure understates what differs” [4]; a label on the address in 2:17 was also too strong.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 2:17 RP has Ἴδε (2:17, RP; verb, 2nd aorist active imperative, 2nd singular) ("behold"), a verb in form, and the SBLGNT Εἰ (2:17, SBLGNT; conjunction) with δὲ (2:17, SBLGNT; conjunction) ("but if"). At 2:16 the same letters carry two accents: κρινεῖ (2:16, RP; verb, future active indicative, 3rd singular) ("will judge") and κρίνει (2:16, SBLGNT; verb, present active indicative, 3rd singular) ("judges"). The break rests on neither; it rests on the address to a Jew, σὺ Ἰουδαῖος (2:17, RP) and σὺ Ἰουδαῖος (2:17, SBLGNT), which is in both.

#### 4. How it went up

The tense of the verb in 2:16 was left to the boss by the reviewer who raised it. The plan had already asked whether a difference in the first word of a passage should lower its grade.

#### 5. The ruling

The boss (claude-fable-5-2) confirmed the wrong description of the sign: “'Inside a sign span' is false.” [7] On the tense the decision was to leave the account as it stood, because what the accent means “rests on two unharmonised parsing schemes (lexical rule 5), each REPORTED, and no seam rests on it” [7]. The order of the names was written in. The plan's working answer on the first word is that the break rests on “what both witnesses print (the named addressee at 2:17); the difference is disclosed” [12].

#### 6. What changed

Neither the boundary nor the passages 2:12-16 and 2:17-24 nor their grades changed. The notes on 2:16 were corrected, and the second account now gives both orders of the names.

Copied from the seam index: 2:16/2:17 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

Whether the account should say that the verb of 2:16 is future in one edition and present in the other (routed item ROM-FE-PB2-W1-05). The question about the first word stands on the plan's list without a number.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W1_rows.jsonl` `35dd84fd1238`
- [2] `writer/W2_rows.jsonl` `4ef3c55caf79`
- [3] `review/landed/lens_L1_W1.json` `c5a81613f69f`
- [4] `review/landed/lens_L2_W1.json` `d5e50debe8d9`
- [5] `review/landed/lens_L1_W2.json` `f1805207f6bb`
- [6] `review/landed/lens_L2_W2.json` `8d77407f79dd`
- [7] `review/landed/ruling_PB_W1.json` `0309d3cc624e`
- [8] `review/landed/fixup_W1_changes.json` `fd43b5669e47`
- [9] `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- [10] `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- [11] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [12] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [13] `rows_v1_final.jsonl` `b41633ef4663`
- [14] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [15] `Rom_rp.txt` `4013bb8f1b08`
- [16] `Rom_sbl.txt` `9c179cfd8467`
- [17] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [18] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [19] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- Rows with an edge at these seams: in the writer's version W1-010, W2-001; in the reviewed version W1-009, W2-001.
- Findings on the passages at these seams: `L1-W1-012` (DEFECT on W1-010, `device_notes`; first ruling: fixup_order FX-W1-02; second ruling: dismissed); `L2-W1-010` (DEFECT on W1-010, `device_notes`; first ruling: fixup_order FX-W1-02; second ruling: dismissed); `L2-W1-011` (CONCERN on W1-010, `device_notes`; first ruling: for_fable_end_review; second ruling: for_fable_end_review); `L2-W1-012` (DEFECT on W1-010, `boundary_evidence_refs`; first ruling: fixup_order FX-W1-02; second ruling: dismissed); `L1-W2-001` (CONCERN on W2-001, `boundary_rationale`; first ruling: correction 1); `L2-W2-001` (DEFECT on W2-001, `device_notes`; first ruling: correction 1).

### Entry 25. Romans 14:12-13: judging one another, and the command to stop

Seams: 14:12/14:13. Best rival as the record stands now: no main break at 14:12/14:13, one section 14:1-23.

**THIN:** no reviewer argued the seam and no ruling gives a reason for it; the reasons on record are the writer's and the plan's working answer.

#### The story

Chapter 14 warns the strong and the weak not to judge each other. At 14:13 Paul says "let us then no longer judge one another", and it is hard to say whether he is finishing that thought or starting the next one, about not making a brother stumble. The plan draws a main break here, and records the rival of keeping the whole chapter in one section. The writer kept the break at a fairly low grade and wrote that the word "then" ties the verse to what precedes. The reviewers checked this and disputed only details, such as two claims run together in one sentence. The boss repaired the details and said nothing on the boundary as such. So the record has a reason from the writer and a working answer from the plan, but no argued ruling.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 14:10-12 on the sentence "so then each of us will give account" and opened 14:13-19 on Μηκέτι οὖν ἀλλήλους κρίνωμεν (14:13, RP) ("so let us no longer judge one another"). The reason was that 14:12 already closes on a conclusion drawn from the quotation, and that 14:13 “turns the judging verb to a new object, the stumbling block” [1]. The link backwards was recorded as “evidence against the edge” [1]. The best rejected boundary was no break at 14:12/14:13: 14:13 would be “the conclusion of the judgment argument” [1], or chapter 14 one section to 14:23.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) objected to a run-on sentence about 14:18 and to a misplaced label; on the boundary this reviewer reported that the evidence against it stands in the account as the plan asks.
- The other reviewer (claude-fable-5-2, original-language lens) made the same two objections and a third, that a recorded fact about the edition's signs at 14:9 and 14:10 carried too weak a label.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 14:12 RP reads "so then", with οὖν (14:12, RP; conjunction) ("then"), and ends "to God", θεῷ (14:12, RP; noun, dative, singular masculine); the SBLGNT has neither the second connecting word nor the last two words. The opening of 14:13 has the same words in both editions, so the break does not depend on the difference.

#### 4. How it went up

Nothing about the boundary was sent up by a reviewer. The plan itself had already passed the question to the final review, after its own second checker called the break arguable.

#### 5. The ruling

The boss (claude-fable-5-2) corrected the sentence and the label. The complaint about the weak label was dismissed: “an unsplit evidence entry carried at the lowest tier any part needs; not a defect” [4]. (This means that a statement marked more cautiously than its evidence allows is not an error.) A ruling on the break itself is UNAVAILABLE.

#### 6. What changed

The passages 14:10-12 and 14:13-19 and their fairly low grades stand. Two sentences in the second account were cleaned up.

Copied from the seam index: 14:12/14:13 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

Whether 14:13-23 is a main section of its own, “or 14:1-14:23 as one parent?” [5] The plan's working answer is to keep the break and record the rival. The question has no routed number. What might settle it is whether 14:13 can be read without 14:10-12.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W8_rows.jsonl` `adaf6773babd`
- [2] `review/landed/lens_L1_W8.json` `c3bc27dbb462`
- [3] `review/landed/lens_L2_W8.json` `6f60890e99e1`
- [4] `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- [5] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [6] `book_strategy_Rom.md` `abd1e8f4d10a`
- [7] `rows_v1_final.jsonl` `b41633ef4663`
- [8] `Rom_rp.txt` `4013bb8f1b08`
- [9] `Rom_sbl.txt` `9c179cfd8467`
- [10] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [11] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W8-003, W8-004; in the reviewed version W8-003, W8-004.
- Findings on the passages at these seams: `L2-W8-006` (DEFECT on W8-003, `boundary_evidence_refs`; first ruling: dismissed); `L1-W8-004` (DEFECT on W8-004, `strongest_rejected_alternative`; first ruling: correction 10); `L1-W8-005` (CONCERN on W8-004, `boundary_rationale`; first ruling: correction 11); `L1-W8-006` (CONCERN on W8-004, `device_notes`; first ruling: correction 9); `L2-W8-007` (CONCERN on W8-004, `boundary_rationale`; first ruling: correction 11); `L2-W8-008` (CONCERN on W8-004, `strongest_rejected_alternative`; first ruling: correction 10).

### Entry 26. Romans 15:21-22: a main section that opens on "therefore"

Seams: 15:21/15:22. Best rival as the record stands now: none argued at this place; inside the second passage, a break at 15:24/15:25.

**THIN:** no rival at this exact seam was argued by a writer or a reviewer, and no ruling gives a reason for the seam.

#### The story

Paul explains that he preaches where Christ has not been named, 15:20-21, and goes on: "therefore I was often hindered from coming to you", 15:22. The plan opens a main section on that "therefore", although the word looks back. Two writers met here, and each wrote down the word as evidence against the break. Neither reviewer disputed the boundary. What they corrected lay nearby: a list of verses where the two Greek editions differ, and a claim that the sentence of 15:23-24 is unfinished in both, when it is unfinished in only one. The boss compared the two accounts at the end and found no conflict. The alternative, no break here at all, has only the writers' and the plan's answer on record.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The first writer closed 15:14-21 on the quotation of 15:21; the second opened 15:22-29 on Διὸ καὶ ἐνεκοπτόμην (15:22, RP) ("therefore also I was hindered"). Each gave medium confidence. The reason for the break is the end of a quotation, then the turn to travel. The reason against it: “the dio ties the hindrance to the preaching ambition of 15:20-21 across the seam” [2]. (Διὸ (15:22, RP) means "therefore".) Neither writer named a rival at this exact place; the best rejected boundaries they did name were 15:16/15:17 on one side and “A row seam at 15:24/15:25” [2] on the other.

#### 2. What the reviewers objected

- One reviewer (claude-opus-5-5, first lens) read the break from both sides and found the plan followed. The objections were to a sentence without a verb in the first account and to a list that left out 15:27.
- The other reviewer (claude-fable-5-2, original-language lens) objected that the second account contradicted itself about 15:23-24: in RP “a finite first-person verb closes the clause that the participles of 15:23 open, so the RP sentence is complete” [5].

#### 3. The Greek: where the editions, the parsings or the reviewers differ

On both sides of this break, in 15:21 and 15:22, the two editions print the same words. Inside the second passage the difference is real: RP has ἐλεύσομαι (15:24, RP; verb, future middle deponent indicative, 1st singular) ("I will come") in 15:24, and the SBLGNT has no such verb there, so its sentence breaks off. The boundary does not rest on that verse.

#### 4. How it went up

No reviewer sent the boundary up. The whole-book question took it as one of eight places where one writer's work ends and another's begins.

#### 5. The ruling

The boss (claude-fable-5-2) stated the comparison: “both rows end the citation at 15:21, open on dio kai with the travel statement, record the dio as evidence against the seam” [9]. Why a "therefore" may open a main section is answered only in the plan, as a working answer given by a model of the writers' kind and not by the boss: the rule about opening words is limited to the listed families, and "therefore" alone is not in them.

#### 6. What changed

Nothing moved at this boundary. The list of differing verses in the second account is now complete, and the note about 15:23-24 now says which edition leaves the sentence unfinished.

Copied from the seam index: 15:21/15:22 stood in the writer's version and stands now (confidence of the passage that opens there: medium).

#### 7. What is still open

Whether the plan's list of opening phrases should “extend to inferential openings outside the families (dio, a hortatory oun, hoste)” [10], that is, to words such as "therefore". If the final review extends the list, this break would have to meet the plan's condition for such openings, a closed passage before it and a change of subject after it. The account already names both, the end of a quotation at 15:21 and the turn to travel at 15:22. The question is on the plan's list and has no routed number.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W8_rows.jsonl` `adaf6773babd`
- [2] `writer/W9_rows.jsonl` `cdd2d496c32e`
- [3] `review/landed/lens_L1_W8.json` `c3bc27dbb462`
- [4] `review/landed/lens_L1_W9.json` `5035fa1ddbe3`
- [5] `review/landed/lens_L2_W9.json` `127b726fa609`
- [6] `review/landed/ruling_PB_W9.json` `ff7d571de7ba`
- [7] `review/landed/fixup_W9_changes.json` `a476b35f10ec`
- [8] `review/landed/ruling_PB2_W9.json` `fbdce521335e`
- [9] `review/landed/ruling_BB_BOOK.json` `11da51276559`
- [10] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [11] `book_strategy_Rom.md` `abd1e8f4d10a`
- [12] `rows_v1_final.jsonl` `b41633ef4663`
- [13] `Rom_rp.txt` `4013bb8f1b08`
- [14] `Rom_sbl.txt` `9c179cfd8467`
- [15] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [16] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [17] `close/row_id_crosswalk.v1.json` `02615c29a1a1`
- [18] `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- Rows with an edge at these seams: in the writer's version W8-009, W9-001; in the reviewed version W8-009, W9-001.
- Findings on the passages at these seams: `L1-W8-021` (CONCERN on W8-009, `boundary_rationale`; first ruling: for_fable_end_review); `L1-W9-001` (CONCERN on W9-001, `boundary_rationale`; first ruling: fixup_order FX-W9-05; second ruling: dismissed); `L2-W9-001` (DEFECT on W9-001, `device_notes`; first ruling: fixup_order FX-W9-05; second ruling: dismissed); `L2-W9-007` (CONCERN on W9-001, `device_notes`; first ruling: for_fable_end_review; second ruling: for_fable_end_review).

### Entry 27. Romans 9:5-6: the amen, and the blessing that may or may not be said of Christ

Seams: 9:5/9:6. Best rival as the record stands now: none at this place; inside the first passage, a break at 9:3/9:4.

#### The story

Romans 9:5 ends "who is over all, God, blessed for ever, amen". Whether those words call Christ God or turn to bless God the Father is an old dispute, and it hangs on where one puts a comma or a full stop. The writer did not decide it. The break after 9:5 was rested on the amen, which closes the verse on either reading, and the new claim in 9:6 that the word of God has not failed. Both reviewers looked at this place and agreed with that handling; neither objected to the boundary. The boss only took out the names of groups said to hold each reading, since no source for them was on hand. The closest rival lies inside the passage, at 9:3/9:4, and fails because 9:4 begins with "who".

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer made 9:1-5 one passage at high confidence and closed it on εὐλογητὸς εἰς τοὺς αἰῶνας. Ἀμήν (9:5, RP) ("blessed for ever, amen"). The next opens on Οὐχ οἷον δὲ ὅτι ἐκπέπτωκεν ὁ λόγος τοῦ θεοῦ (9:6, RP) ("but it is not as though the word of God has failed"). The best rejected boundary was 9:3/9:4, between Paul's oath and the list of Israel's privileges, refused “because 9:4 opens on a relative pronoun whose antecedent is the kin of 9:3” [1]. Running on past 9:5 was said to be “barred by the amen and by the plan's parent seam” [1].

#### 2. What the reviewers objected

Neither reviewer objected. The first (claude-opus-5-5) answered the plan's question on this verse “rests the 9:5/9:6 seam on the amen in either reading: followed” [2]. The other (claude-fable-5-2, original-language lens) confirmed that the passage “decides neither, and rests the 9:5/9:6 seam on the amen, which both witnesses print” [3].

#### 3. The Greek: where the editions, the parsings or the reviewers differ

The words are the same in both editions; only the punctuation before the amen differs. RP prints αἰῶνας. Ἀμήν (9:5, RP) and the SBLGNT αἰῶνας· ἀμήν (9:5, SBLGNT). Both parse θεὸς (9:5, RP; noun, nominative, singular masculine) as a nominative noun ("God"), as θεὸς (9:5, SBLGNT; noun, nominative, singular masculine) shows. Whether that noun describes Christ is not in a parsing. The boundary does not depend on it.

#### 4. How it went up

There was no objection to send up. The boss still had to answer the plan's question about 9:5, and did so in the ruling on this stretch.

#### 5. The ruling

The boss (claude-fable-5-2) stated: the account “reports the two readings, adopts neither and rests 9:5/9:6 on the amen in either reading” [4], and a correction “removes the named traditions and the unequal weighting” [4].

#### 6. What changed

The boundary, the passage 9:1-5 and its high grade stayed. Only the note on the two readings was rewritten, so that each gets equal weight and no group is named.

Copied from the seam index: 9:5/9:6 stood in the writer's version and stands now (confidence of the passage that opens there: high).

#### 7. What is still open

Who the blessing is for. Nothing on hand can decide it, and no item was sent on for the boundary. Whether a book may leave such readings without naming who holds them is routed item ROM-FE-TB-02.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W5_rows.jsonl` `feb7693ba8f2`
- [2] `review/landed/lens_L1_W5.json` `3793bfd8f055`
- [3] `review/landed/lens_L2_W5.json` `481e94de8f82`
- [4] `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- [5] `review/landed/ruling_TB_BOOK.json` `f204142fba4e`
- [6] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [7] `book_strategy_Rom.md` `abd1e8f4d10a`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `fable_end_review/routed_items.v1.jsonl` `1915e88d0f23`
- [10] `Rom_rp.txt` `4013bb8f1b08`
- [11] `Rom_sbl.txt` `9c179cfd8467`
- [12] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [13] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W5-006, W5-007; in the reviewed version W5-006, W5-007.
- Findings on the passages at these seams: `L1-W5-011` (CONCERN on W5-007, `device_notes`; first ruling: correction 12).

### Entry 28. Romans 13:10-11: love as the fulfilment of the law, then "and this, knowing the time"

Seams: 13:10/13:11. Best rival as the record stands now: no break at 13:10/13:11, one passage 13:8-14.

**THIN:** nobody but the writer argued the seam, and the ruling checks the grade without giving a reason for the break.

#### The story

Paul ends his words on love at 13:10, "love therefore is the fulfilment of the law", and continues "and this, knowing the time". The odd "and this" has no verb of its own and points back, so 13:8-14 might be one passage. The writer still opened a new one at 13:11, because the subject becomes the hour, night and day, and clothing oneself with light. Neither reviewer disputed the place; each corrected one label on a verb in 13:12. The boss noted that the low grade is what the plan expected. This is the least disputed of the full entries: its only opponent is the writer's own second thought.

Summary written 2026-12-14 by claude-opus-5-5 from the records named below.

#### 1. What the writer decided, and why

The writer closed 13:8-10 on πλήρωμα οὖν νόμου ἡ ἀγάπη (13:10, RP) ("love therefore is the fulfilment of the law"), which answers the same words in 13:8, and opened 13:11-14 on Καὶ τοῦτο, εἰδότες τὸν καιρόν (13:11, RP) ("and this, knowing the time"). The best rejected boundary was no break at 13:10/13:11, “reading kai touto at 13:11 as a continuation of the love command” [1]. The reason against it: “13:11-14 changes subject to the time, with its own night-and-day frame” [1]. The writer had counted this: the word for day stands in 13:12 and 13:13, and the word for clothing in 13:12 and 13:14. Both passages have fairly low confidence.

#### 2. What the reviewers objected

Both reviewers (claude-opus-5-5, first lens; claude-fable-5-2, original-language lens) objected only that the grammatical name of the verb in 13:12 was marked as a recorded fact. The second confirmed that “The label is right on both witnesses; only its tier is other than its evidence.” [3]

#### 3. The Greek: where the editions, the parsings or the reviewers differ

At 13:12 the editions use two different verbs: RP ἀποθώμεθα (13:12, RP; verb, 2nd aorist middle subjunctive, 1st plural) ("let us put off") and the SBLGNT ἀποβαλώμεθα (13:12, SBLGNT; verb, aorist middle subjunctive, 1st plural) ("let us throw off"), both first person plural. At 13:11 RP has ἡμᾶς (13:11, RP; personal pronoun, accusative, 1st plural) ("us") and the SBLGNT ὑμᾶς (13:11, SBLGNT; personal pronoun, accusative, plural) ("you"), after the opening words, which are the same in both. The verse 13:12 lies inside the passage and carries no boundary.

#### 4. How it went up

No reviewer sent the break up. The plan had put the question on its own list for the final review before the writers began.

#### 5. The ruling

The boss (claude-fable-5-2) corrected the label and said of the grades: the two passages “are both medium_low with the frontier flag true, as expected for the rival seam” [4]. That is a check of the grade, not an argument for the break.

#### 6. What changed

Nothing moved: 13:8-10 and 13:11-14 keep their verses and grades. One label in the second account was changed.

Copied from the seam index: 13:10/13:11 stood in the writer's version and stands now (confidence of the passage that opens there: fairly low).

#### 7. What is still open

“Is 13:10/13:11 a parent seam?” [5] The plan's working answer is no. It has no routed number. A count of the words that the two passages share, set against those that begin only at 13:11, would test the writer's reason.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W7_rows.jsonl` `cce5ce5150bb`
- [2] `review/landed/lens_L1_W7.json` `26352ea9ec19`
- [3] `review/landed/lens_L2_W7.json` `caee13e93fa9`
- [4] `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- [5] `strategy_plan_Rom.json` `0b0a9b6c25a4`
- [6] `book_strategy_Rom.md` `abd1e8f4d10a`
- [7] `rows_v1_final.jsonl` `b41633ef4663`
- [8] `Rom_rp.txt` `4013bb8f1b08`
- [9] `Rom_sbl.txt` `9c179cfd8467`
- [10] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [11] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- Rows with an edge at these seams: in the writer's version W7-008, W7-009; in the reviewed version W7-008, W7-009.
- Findings on the passages at these seams: `L1-W7-008` (CONCERN on W7-009, `boundary_rationale`; first ruling: correction 11); `L2-W7-005` (CONCERN on W7-009, `boundary_rationale`; first ruling: correction 11).

### Entry 29. Romans 9:19-29: the objector, the potter and the quotations, now one passage

Seams: 9:24/9:25. Best rival as the record stands now: a break at 9:24/9:25, two passages 9:19-24 and 9:25-29.

#### The story

The writer ended one passage at 9:24 and began the next at 9:25, where Paul turns from his own question to words quoted from Hosea and Isaiah. The plan had named 9:25 as a place where a passage may begin. Both reviewers pointed out that 9:25 opens with "as" and so leans on 9:24, but they asked only that the passage say so, and the first ruling added a sentence and let the break stand. A second judge of this part later found that the break falls inside a sentence that never reaches its main clause, and proposed a break at 9:21/9:22 instead. The judge of the whole book agreed that the break at 9:24/9:25 should go, but ruled for one passage, because a break after 9:21 would part the word "vessel" from its use in the next two verses. On 2026-12-22 Lowell, who owns this work, chose the one passage, 9:19-29. The best case against that choice is that the quotations with their opening words are a block of their own, which the plan allows to open a passage.

Summary written 2026-12-22 by claude-opus-5-6 from the records named below.

#### 1. What the writer decided, and why

The writer closed 9:19-24 on the question that ends 9:24 and opened 9:25-29 on Ὡς καὶ ἐν τῷ Ὡσηὲ λέγει (9:25, RP) ("as he says also in Hosea"), so that the quotations from Hosea and Isaiah stood together with their opening words. One passage 9:19-29 was the rival the writer wrote down; it was refused because “the catena with its formula is a separable unit the strategy names as a row candidate at 9:25” [1]. The writer recorded, against the break at 9:24/9:25, that the word "call" crosses it, and gave the passage a fairly low grade.

#### 2. What the reviewers objected

- The first reviewer (claude-opus-5-5) wrote that “neither row weighs the comparative connective itself” [2], and asked for the link to be put into the reasons. No change of verses was asked for.
- The second reviewer (claude-fable-5-2, original-language) made the same point from both editions: “On either label it is a particle of comparison that attaches the citation to the statement of 9:24.” [3]. This reviewer also objected that the unfinished sentence of 9:22-24 had been labelled as copied from the text, when it is a reading of the syntax.

#### 3. The Greek: where the editions, the parsings or the reviewers differ

The first word of 9:25 is the same in both editions, Ὡς (9:25, RP; adverb) and ὡς (9:25, SBLGNT; conjunction): the two parsing files name it differently, and on either name it compares what follows with what went before. RP prints a question mark at the end of 9:24; SBLGNT prints a question mark and a dash and goes on in lower case. The verb "call" stands on both sides of the old break: ἐκάλεσεν (9:24, RP) ("he called"), Καλέσω (9:25, RP) ("I will call") and κληθήσονται (9:26, RP) ("they will be called"). Whether 9:22-24 is truly without a main clause is a reading, and nobody has offered a parse that finds one.

#### 4. How it went up

Both objections first went to the boss as points of wording. In the second reading of the finished book a new judge of this part divided the text before seeing the passages, and then compared; the judge of the whole book was asked the same question with the like cases beside it. Both proposed taking the break out, on different terms, and the choice was put to Lowell.

#### 5. The ruling

The first ruling (claude-fable-5-2) kept the break because the plan names 9:25: “so the row stands and the link is recorded against the seam” [4].

The second judge of this part (claude-fable-5-2) wanted 9:19-21 and 9:22-29, and said of it: “I keep mine, as the better of two near-equal forms.” [5] The other form was one passage. The judge of the whole book (claude-fable-5-2) decided between the two forms: “I rule for ONE passage 9:19-9:29, not 9:19-21 with 9:22-29.” [6] Of the plan's naming of 9:25 the same judge said that “that permits the break and does not make it the better division” [6].

Lowell decided for one passage on 2026-12-22, by accepting the recommendation as it was put, and gave no reason of Lowell's own [7].

#### 6. What changed

First only a sentence was added, saying that the opening "as" ties the quotation back to 9:24 and counts against the break. On 2026-12-22 the two passages 9:19-24 and 9:25-29 became one, 9:19-29. Its grade is fairly low, and it is marked as an exchange with an objector.

Copied from the seam index: 9:24/9:25 stood in the writer's version and does not stand now.

#### 7. What is still open

The grade and the kind of the joined passage were chosen by the model that wrote it (claude-opus-5-6) and had not been checked by a second reader when this entry was written. Reading 9:22-24 as a finished sentence would weaken the case for the join. The break at 9:21/9:22 remains the near-equal form that the second judge of this part preferred.

#### 8. The trail

Paths run from the book folder `Rom`; the numbers are the ones used above.

- [1] `writer/W5_rows.jsonl` `feb7693ba8f2`
- [2] `review/landed/lens_L1_W5.json` `3793bfd8f055`
- [3] `review/landed/lens_L2_W5.json` `481e94de8f82`
- [4] `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- [5] `review/rejudge/landed/J2_W5/ruling.json` `f3778a0f4725`
- [6] `review/rejudge/landed/BB2/ruling.json` `bcb7df9dba99`
- [7] `decision_trail/owner_decisions.v1.json` `ed575cec1629`
- [8] `rows_v1_final.jsonl` `b41633ef4663`
- [9] `Rom_rp.txt` `4013bb8f1b08`
- [10] `Rom_sbl.txt` `9c179cfd8467`
- [11] `../../lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl` `f2319b23dd72`
- [12] `review/boundary_trail_index.v1.json` `00b44e90a6dd`
- [13] `book_strategy_Rom.md` `abd1e8f4d10a`
- Rows with an edge at these seams: in the writer's version W5-009, W5-010; in the reviewed version none.
- Findings on the passages at these seams: `L2-W5-006` (DEFECT on W5-009, `boundary_evidence_refs`; first ruling: correction 16); `L1-W5-013` (CONCERN on W5-010, `boundary_rationale`; first ruling: correction 17); `L2-W5-004` (CONCERN on W5-010, `boundary_rationale`; first ruling: correction 17).

## Short entries

At these seams a reviewer questioned a reason, a label or a fact, and nobody asked for the boundary to move. A point that concerns a passage with two edges is counted at both, so some answers speak of the neighbouring edge.

- **1:7/1:8** (fairly low). Questioned: whether the plan section cited against crossing the break was the right one, and two labels in the account of 1:8-15. Answer: the pointer and the labels were corrected; the break stayed. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **1:17/1:18** (fairly low). Questioned: unnamed holders of divided readings, and a change of subject at 1:18 stated as a recorded fact. Answer: the notes now say that no source was on hand, and the change of subject is marked as a reading. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **1:23/1:24** (medium). Questioned: the same label on the change of subject at 1:18, and how the plan speaks of the blessing at 1:25. Answer: the label was corrected and one sentence on the blessing was added. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **1:27/1:28** (medium). Questioned: the note on how readers divide over 1:26-27, and whether a spelling difference in 1:27 was described clearly. Answer: the note was rewritten without taking a side; the wording point was left for the final review. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **1:32/2:1** (fairly low). Questioned: a grammatical label on the address at 2:1, and a statement that rested on a question mark. Answer: the label was dropped and the punctuation is now named as the only ground. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **2:11/2:12** (fairly low). Questioned: the passage 2:6-11 that used to end here, and the sign at the verb of 2:16. Answer: that passage was joined to 2:1-5 and the description of the sign was corrected; this break stayed. Ruling: `review/landed/ruling_PB_W1.json` `0309d3cc624e`, `review/landed/ruling_PB2_W1.json` `37f0611fa139`
- **2:24/2:25** (medium). Questioned: the medium grade of 2:25-29, since "for" in 2:25 looks back. Answer: dismissed: no rule caps the grade, and a quotation ends at 2:24. Ruling: `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- **2:29/3:1** (medium). Questioned: a change of addressee claimed at 3:1. Answer: upheld: the change stands earlier, after 2:27, so the break now rests on the plan and says so. Ruling: `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- **3:4/3:5** (fairly low). Questioned: whether the end of the quotation at 3:4 is a fact or a reading. Answer: it is now marked as a reading. Ruling: `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- **3:26/3:27** (fairly low). Questioned: that "then" in 3:27 draws on the sentence before it and this was not said. Answer: the evidence against the break was added; the break stayed. Ruling: `review/landed/ruling_PB_W2.json` `5f8b3277e4d9`
- **4:22/4:23** (medium). Questioned: a passage next door that opened inside a sentence, and an English verse cited for a Greek argument at 5:1. Answer: the neighbouring passages were joined up to 4:22 and the Greek verse is now cited. Ruling: `review/landed/ruling_PB_W3.json` `ae39c6cd2795`, `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- **5:8/5:9** (medium). Questioned: whether a word repeated at 5:6 and 5:8 proves a frame or only a repetition. Answer: the repetition is kept as measured and the frame is marked as a reading. Ruling: `review/landed/ruling_PB_W3.json` `ae39c6cd2795`, `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- **6:4/6:5** (medium). Questioned: a claim that "you" first appears at 6:11, and the use of "near" and "far" for the two sides of a break. Answer: both were corrected: a "you" verb already stands in 6:3. Ruling: `review/landed/ruling_PB_W3.json` `ae39c6cd2795`, `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- **6:10/6:11** (fairly low). Questioned: the same claim about "you", used against a rival. Answer: it now speaks of the pronoun only, which does begin at 6:11. Ruling: `review/landed/ruling_PB_W3.json` `ae39c6cd2795`, `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`
- **6:14/6:15** (fairly low). Questioned: a closing sign claimed from inside 6:15, and the repeated words "not under law but under grace" on both sides. Answer: no closing sign is claimed any more, and the repetition is recorded against the break. Ruling: `review/landed/ruling_PB_W3.json` `ae39c6cd2795`, `review/landed/ruling_PB2_W3.json` `c9367d29c2dc`, `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- **6:18/6:19** (medium). Questioned: only statements in the account of 6:15-18 about where it opens. Answer: those were corrected; nothing about 6:19 changed. Ruling: `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- **8:8/8:9** (fairly low). Questioned: the sentence that "son" words are absent in 8:4-13, which passes over 8:3. Answer: 8:3 is now named. Ruling: `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- **8:13/8:14** (fairly low). Questioned: the same count of "son" words, here the main reason for the break. Answer: the count was completed and the break stayed at its fairly low grade. Ruling: `review/landed/ruling_PB_W4.json` `13eacbdd8dc3`
- **8:25/8:26** (fairly low). Questioned: a statement that a verb of 8:26 returns in 8:27. Answer: corrected: 8:27 has the simple verb and 8:26 a compound of it. Ruling: `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- **8:27/8:28** (medium). Questioned: that "know" stands on both sides of the break, and the medium grade of 8:28-30. Answer: the repeated verb was added as evidence against; the grade was left for the final review. Ruling: `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- **8:30/8:31** (fairly low). Questioned: a break at "what then shall we say" with no closing sign before it, and a count of verbs in 8:30. Answer: the account now says that the plan sets the break, and the count was corrected. Ruling: `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- **8:34/8:35** (fairly low). Questioned: the list of verses with the word "love", and the label of 8:35-39. Answer: the list was limited to the verses it truly covers; the label waits for the final review. Ruling: `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- **8:39/9:1** (high). Questioned: the same list of "love" words on the near side. Answer: the list was limited as above, and the break keeps its high grade. Ruling: `review/landed/ruling_PB_W5.json` `3fe8f4dc20ac`
- **10:13/10:14** (fairly low). Questioned: a claim that the word "all" stops at 10:13, and a quotation of 10:14 that only one edition has. Answer: both were corrected: "all" goes on to 10:18, and the quotation is cut to the shared words. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **10:17/10:18** (medium). Questioned: the medium grade of 10:14-17 once its counted support had failed. Answer: the grade was lowered to fairly low; the break stayed. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **10:21/11:1** (fairly low). Questioned: only how the account of 10:18-21 names the question form at 10:18 and 10:19. Answer: left for the final review, since the list of forms was not at hand. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **11:4/11:5** (fairly low). Questioned: a statement in the account of 11:5-10 that the "election" of 11:5 is answered in 11:7, marked as measured. Answer: the statement was split: the word is counted in both verses, the link between them is a reading. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **11:24/11:25** (medium). Questioned: a passage that ends on a question, and links across the break that were not weighed. Answer: the plan fixes this break; one label and one note were corrected, and the other points were left without a change. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **11:27/11:28** (medium). Questioned: the unnamed holders of readings of "all Israel" in 11:26. Answer: the notes now say that the readings are listed by the plan and that no source names their holders. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`
- **11:32/11:33** (high). Questioned: what kind of closing formula stands at 11:36, at the other end of the hymn. Answer: the passage rests on its amen and on the plan, and not on that name; the name was passed to the whole-book ruling. Ruling: `review/landed/ruling_PB_W6.json` `eda5232b59d0`, `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- **11:36/12:1** (fairly low). Questioned: the name of the closing formula of 11:36, and a claim that readers divide over the sacrifice words of 12:1. Answer: the claim was marked as unsupported; the name does not carry the break, the amen does. Ruling: `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- **12:8/12:9** (fairly low). Questioned: a false statement about verb forms in 12:14-15, and the case of a clause in 12:13. Answer: both were corrected in the account of 12:9-13. Ruling: `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- **12:21/13:1** (medium). Questioned: the description of 12:20, and the note on how readers take 13:1-7. Answer: the description was rewritten and the note now only repeats what the plan lists. Ruling: `review/landed/ruling_PB_W7.json` `6e9ff0230caf`
- **13:14/14:1** (fairly low). Questioned: the grade of 14:1-4, and a label on a verb in 13:12. Answer: the grade was lowered because of the break at the other end of that passage; this break was not disputed. Ruling: `review/landed/ruling_PB_W7.json` `6e9ff0230caf`, `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- **14:19/14:20** (fairly low). Questioned: a claim that 14:22 turns to a single "you". Answer: corrected: single "you" forms already stand at 14:15, 14:20 and 14:21. Ruling: `review/landed/ruling_PB_W8.json` `e8380c0a9e32`
- **15:33/16:1** (high). Questioned: only the neighbouring break at 15:30, and the note on Phoebe's role in 16:1. Answer: the note now gives the plan's listing and says that no source was on hand; the high grade stayed. Ruling: `review/landed/ruling_PB_W9.json` `ff7d571de7ba`, `review/landed/ruling_PB2_W9.json` `fbdce521335e`

## Seams whose reason for the boundary nobody questioned

3:20/3:21, 4:8/4:9, 4:12/4:13, 5:5/5:6, 9:13/9:14, 9:18/9:19, 13:7/13:8, 16:2/16:3. Source: `review/boundary_trail_index.v1.json` `00b44e90a6dd`.

At six of these a reviewer did question a note or a label in one of the two accounts: 3:20/3:21, 5:5/5:6, 9:13/9:14, 9:18/9:19, 13:7/13:8 and 16:2/16:3. At 9:18/9:19 one reviewer showed that the two editions order the first words of 9:19 differently and that this had not been said; the boss had it added, and the break stands on the verb, which both print. The trail index, which counts only questions about a boundary, also marks 4:25/5:1 and 9:5/9:6 as not questioned by a reviewer. They stand in full entries because the plan sends the first to the final review and names the second as a disputed verse.

## Sources of the biblical text

- Greek, RP: *The New Testament in the Original Greek: Byzantine Textform*, ed. Maurice A. Robinson and William G. Pierpont.
  Released by its editors to the public domain (Unlicense).
- Greek, SBLGNT: *The Greek New Testament: SBL Edition*, ed. Michael W. Holmes. Copyright Society of Biblical Literature and
  Logos Bible Software. Licensed under CC BY 4.0.
- English glosses are this record's own. Where the files quote an English version it is the World English Bible (public domain).

**Added 2026-12-22.** This file describes the book as it was closed on 2026-12-14, with 86 passages. On 2026-12-22 Lowell, who owns this work, joined 9:19-24 with 9:25-29 and 11:16-21 with 11:22-24. The book now has 84 passages, and the boundaries 9:24/9:25 and 11:21/11:22 are gone from it. Entry 29, for 9:24/9:25, was written that day in place of a short entry. Entry 7 tells the story of 11:21/11:22 as it was on 2026-12-14; only the line it copies from the seam index is of 2026-12-22. The decisions, their reasons and what they answered are in `decision_trail/owner_decisions.v1.json`; the current account of every hard decision is in `disputes.json`.
