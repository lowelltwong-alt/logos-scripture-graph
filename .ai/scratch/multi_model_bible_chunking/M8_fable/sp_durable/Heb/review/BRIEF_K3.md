# Hebrews record check: lane K3 (execution 1)

LANE-MODEL: claude-sonnet-5-5

Hebrews was divided into 63 reading units. For every hard decision a record was kept: who argued what, what was decided and why, and a short plain story of it for a reader who was not
there. You check that record. You did not write the units, review them or write the stories. The owner's words for what is wanted: "make sure those reason are real and easy to find. not
thin check the box answers". A person who trusts a false story is worse off than one with no story, so look for what is wrong and say it plainly. Work to the highest standard you have.

**What reaches your screen is measured from this run's own record.** A decision counts as checked only if its whole packet was shown to you. Read each packet whole with the Read tool, one
file per call. Do not print packets through a script or in excerpts, and do not grade a decision from memory of another one.

## E-19: paths and folders

- Your OUT directory is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\out`. It exists. Write only there.
- Every path you may open is in the table under INPUTS. Open each by that exact path. No directory listing, no glob, no search of folders. The records name other files of this campaign:
  do not open those. State in your final message that you ran none.
- Never open a session or agent transcript, an `.output` file or a compaction summary, even your own. If your context is compacted, re-read this whole brief first, then go on with the first
  packet that has no saved `dec_PNN.json`.
- Run Python with `python -B`. Of the inputs you may run only `search.py`. Never run git, never write a receipt.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\out

## Who is who in the records

- The **writer** is the Opus model that divided the letter; W1 to W8 are its lanes.
- **RF** is a full reader, a Fable model, and **RS** a full reader, a Sonnet model. Each read the whole letter without sight of the other. Both had read the plan of the book first. RF wrote its own
  division before it opened any unit of ours. RS had each of our units on its screen before it wrote its own reading of it. The stories call these two "both reviewers".
- **C1**, **C2** and **C3** are three confirm readers, Sonnet models. C1 read every changed row after the first fix round, C2 the rows changed after that, and C3, on 2026-12-21, all of them again.
  C1 and C2 were shown little of the Bible text; C3 was shown all of it. OW-40 is the owner's rule that allows two fix rounds, so what C3 found was not changed in the rows.
- **B1**, "the bare-text reader", a Sonnet model, divided the letter on 2026-12-21 from the bare text alone, with no plan, no units of ours and no count. The stories call it "a later reader, given
  only the bare text". For each break of ours the record says `agreed` (B1 drew it), `unsure` (B1 weighed it and left it out) or `not drawn` (B1 made no mark there). No row was changed because of it.
- **ORCH**, "the orchestrating session", is the Opus session that ran the work. It wrote the stories.
- No one has ruled on a boundary above the two full readers. What is sent on goes to Fable's review at the end of the whole campaign.

## What you check: 58 decisions

56 of them are hard decisions with an entry and a story. `M8-Heb-003` and `M8-Heb-040` are two of the 7 units that were not hard decisions, drawn by a fixed rule: give them part A only.
The packets `P01.md` to `P36.md` hold them in the order of the letter. Take them in that order. For each packet: read it whole, judge its decisions, and save `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\out\dec_PNN.json` (NN is the
packet's number; a list of the decision objects described below) before you open the next one.

In each packet a decision has five parts: A the Bible text, B the row's own reasons, C what every reader wrote, D the filed entry, E the story. Form your own view on A and B before you go on to C, D and E.
Where the entry repeats a reader's words, the packet prints them once, in part C, and says so in part D; a script has checked that they are the same words.

**A. Are the reasons real?** Read the verses in RP, the primary witness, in SBLGNT and in the WEB. What happens at each break? Then grade the row's reasons against the text:
- **real**: they could only be about this passage. They name the words or the event at the actual break, name the rival boundary by verse, give the rival's best argument and say what defeats it.
  If the confidence is not high, they say what the doubt is.
- **thin**: nothing false, but one of those is missing or the reason could be pasted onto another passage. "No shared word" alone is thin.
- **false**: a statement the reason rests on is not true of the text.
Copy the words at the break that you judged by, exactly as they stand in the text, into `seam_words`.

**B. Is the entry true to the records?** Is each position given as its owner gave it? Is anything that bears on the decision left out: an objection, a rival, a question sent on, a change, a break that B1 did
not draw? Is the ruling's reason a reason, and did the named people decide it? Is the escalation true? `still_open` says in one line what is open and what would settle it, or "Nothing": does it name
everything the records leave open, and nothing that is settled? A fault in it is an entry fault.

**C. Is the story true to the records?** Take it one statement at a time. Who said it, where, and did they say that? "Called it close" and "called it very close" are different words in the records: check
which. Is the other side's case given at its real strength? Does it say what truly decided it? Is everything still open named, and nothing open that is settled? A story about where to divide the text
should say what was at stake, who argued what, the other side's best case, what decided it and what is still open. A story about wording only should say what was wrong and that the boundary was kept.
If something a later reader would need is missing, the verdict is `incomplete`.

**Absence needs a search.** When an entry or a story says or implies that only one reader said a thing, that nobody asked, that no question was sent on, or that there was no objection, run
`python -B C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\in\search.py REGEX` over all the records, on the verse in both its forms (as 13:17 and as 13.17) and on the words, before you accept it. Do the same before you write such a claim yourself.

Do not ask for a change of taste in the writing. Do not pass a statement you think is wrong because it is small.

After the last packet, once each:

**D. Is a hard decision missing?** By the owner's rule a decision is hard if its confidence is low or medium_low; if anyone objected to it; if a reader disagreed (read it differently at first, or called it very
close); if its boundary moved; or if a question about it was sent on. For this book three more things count: B1 did not draw one of its breaks; B1 drew a break inside it; its case rests on a word that two editions
read differently. Check all 63 units against that by a script of your own over the files in `records`. A unit that meets the rule and has no entry goes into `decisions_missing`. A reader's list of Greek
words that the two editions parse differently is not a question sent on. A correction of wording that no reader asked for (asked by ORCH) is not an objection.

**E. The words the two editions read differently.** `W1.md` holds 28 words, each with an answer on whether the boundary rests on it, the reason, and who said so. For each, look at the verses and at the row's
reasons and its rival. Is YES or NO right? Is the reason true of this passage? Is `rests_said_by` true to RF and RS in every field, and is anything either said about that word left out?

**F. The two readable files.** `D1.md` is `DISPUTES_Heb.md` without the parts that are made from one entry: the opening, section 1 on 13:10-13:17, and the last sections. `N1.md` is `NOTES.md`, whole. Check their
counts by script against the files in `records`, and their statements against the records. A statement about something that is not in your files (what a run cost, what was on another reader's screen, what
the owner said) you cannot check: list it once under `not_checked`, and do not call it a fault. What is wrong goes into `front_faults` or `notes_faults`.

**G. Three findings of C3.** On 10:32-10:39, 12:4-12:11 and 12:12-12:13 (`M8-Heb-041`, `M8-Heb-053`, `M8-Heb-054`) C3 found a fault and ORCH answered that C3 was mistaken. Look at both sides, at the text, at the
strategy (`records\book_strategy_Heb.md`) and at the row, and say for each who is right and why. For `M8-Heb-053` C3 has two findings: judge each.

`L1.md` holds every change of wording and the breaks that go to the end review; use it for parts D and F.

Known already, so not to be reported again: the label points in `records\label_corrections.v2.json` (a true statement with the wrong kind of label, left for the end review).

If you find a statement in a row itself that is false of the text, put it in `row_statements_false`. If the text itself shows a boundary to be wrong, and not only open to another reading, put it in
`boundary_wrong` with the verse that shows it. Neither is yours to settle: both go to the coordinating session first.

## INPUTS (verify each sha256 before use; a mismatch is a hard stop)

`IN` is `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\in`.

| path | sha256 |
|---|---|
| `IN\P01.md` | `689a10d34f5395c7931942de77f3ea2842103171b827def76ef902620d0c665b` |
| `IN\P02.md` | `b5b6de2455977d2713210eb2710bcdb521c82340cb1f90a62225f8ab6cd2fc14` |
| `IN\P03.md` | `8927455ec23366416097fd7a8a19d2d26fb5d4396075cb06124098c525f5c459` |
| `IN\P04.md` | `a11e119cc758bcd932da9bddcb560c88094f3a020c4d22b1a8f302c46cd2baf0` |
| `IN\P05.md` | `9c2882417284d69e2a75e5ee51ffdadc942e48eda7c1ce09c45061ea88b78b96` |
| `IN\P06.md` | `236533c1e907989a6f042db1082aeaa95671bdb7c49a792895c95fffd5d1c0fb` |
| `IN\P07.md` | `18995603a80e2992fd6e27198caec9904274a9d9f6eed9d1ff9adbc0194d69c7` |
| `IN\P08.md` | `c26ff8fc9a1a93bb27fbb3a2d9f594aeb1095de9dcffa29928a500d8ed6c71ee` |
| `IN\P09.md` | `581a1969f2c4903d29e5a899ed0260309bb3faf01a426f1f03f3a5966734465e` |
| `IN\P10.md` | `e61fa94d01603ba2a444fe9dab476be40f8da0af1e68807ab276b3b44587beb9` |
| `IN\P11.md` | `1d02df249edc274dac766c129fd0772785d0d1e2ac1e49a45b9b15f9d0e99b44` |
| `IN\P12.md` | `163b136a4344122fa98e457af5dddebb293931dfd48b6623127171f2e6150a0b` |
| `IN\P13.md` | `9f19c44bb5227ce7f59a201a68c1486767bbf4f7bc28565347421b0ee796709c` |
| `IN\P14.md` | `b6596b076a470e7fec98b63c38ba7820e5fa89dd0a8fa65039d1f10b2bd7c765` |
| `IN\P15.md` | `7dc0a0187d1bae512dccf6ac42a8411485bab7ef1ae7f6694ee235c3beee53d7` |
| `IN\P16.md` | `c6f20b8ae8f17afcb45274718cdaec0701f626288d72b5dbe794e3695c973c1a` |
| `IN\P17.md` | `e35824a985e11de711aea6f57dee517e317ac66f44a23941741c487b42e60b8d` |
| `IN\P18.md` | `7c75062c0bf7be0411c3b033e10f5f3235a2d76b258e1122a95e49826d9cfd17` |
| `IN\P19.md` | `95a64b8bc832cd6a9d66ce6e0d2c8cf0825668bcdc3581fe2bf6d73a3b2824ee` |
| `IN\P20.md` | `5c0771246dc77edec35811cc39c106bf9b90090e5eabed6e949f4a15ddca31b9` |
| `IN\P21.md` | `8a3664f55e552c4fa5a6fcc409947119a57feee79ecb2e2cfabe209fa9a7ea49` |
| `IN\P22.md` | `be6feebd77fe25e679415bcf422a31739a9e0cab5355d2158b938f7f5826865f` |
| `IN\P23.md` | `229da97e17568a1246462788df2bff8f15f8843e1ffdeb0da5bd909844760605` |
| `IN\P24.md` | `4a9f5ece22b020fb185cad0258399f4376f9542bc2622e8f862c174d1d24f0ac` |
| `IN\P25.md` | `5e12c004bc6d5412b498c7c5e4247aa436c086ec686faa6eb57f11717c4b3494` |
| `IN\P26.md` | `a0f3bf0a93b5e4a25389b7a369519bdb14178df5f38aae20cdd8806ecf7e3458` |
| `IN\P27.md` | `fbfaf61c26a794597ecb439146371362f60015af6e15f86723ba077c2da08b9d` |
| `IN\P28.md` | `92e6a24aba62c5fd34c77c83cbe0425ef0d2f41b7641c411c5d86fb2e43a6509` |
| `IN\P29.md` | `50de4eeb2a986c7f9d86f89fff17bdf5aa56acdc1ebe5cbcec92b44a62fd1f09` |
| `IN\P30.md` | `1da5ed7b9ddf5e117c0c0954dedef8ebf9b2cb7cecc28b6fef13c033734c3292` |
| `IN\P31.md` | `ec10c7539d975957fcb693a1bcc26c2bb5e53e406a89aa299197894f471a60dc` |
| `IN\P32.md` | `f84a1f2175f2f78a5435b6f2c68d10c557d16aa575174dfd45e141b0c8967188` |
| `IN\P33.md` | `c19561b7acd735a00b16ec0b05802bc6bff22a193be9aacf051afe18a8ad7589` |
| `IN\P34.md` | `c3dc68e1974480e42fc953c0ce748a3cd8f1b73436bbacd211cce6fb4ad55d7d` |
| `IN\P35.md` | `3f162ebd26a6b1e49f932fe88b6a881cde44891257b696a5bba5d7757e3c2d44` |
| `IN\P36.md` | `8fe5199d240e1ca5ffe44a61579f6a18ea9c53fd0ae63e864b40127848570def` |
| `IN\W1.md` | `a20d5d97b413603c68beff4efad7cd5af8f05f0a97b4c5c169d9060ed6df4b80` |
| `IN\D1.md` | `812eddfd07b1bdea5927e0ddefdde9c9868c060835269042cda8d47a4b796a7f` |
| `IN\N1.md` | `704263553e938ae9a00565ad74c104b8a60c05a0b91c8d461f25ab0ffa18ef31` |
| `IN\L1.md` | `de4944520251b0233e6296ca0a317eabfc35d6b3f377e242ae35b33251d46236` |
| `IN\search.py` | `3fb6dccd0af596e3ec938fe25da5cae84ddef72e8cf50d5e64087f7dc7ee5fa2` |
| `IN\records\Heb_rows.v3.jsonl` | `0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8` |
| `IN\records\review_RF.json` | `dd9c8a855cf1d6282be14c100c3af663e57b584c31b1b5b3e95d3584e90081ba` |
| `IN\records\review_RS.json` | `72fc4e395cc8fe70c9c878ea7cfaa448316a92e1d4a9a6a44e588d877a66c90a` |
| `IN\records\confirm_C1.json` | `ad5e6704d10f73227e4cc899df049b58b222e290dda380eec959df0835f660fd` |
| `IN\records\confirm_C2.json` | `5e3f1c06a1de15029b61b212e36edf8ff9939dcbb2330496032c633f5097ea30` |
| `IN\records\confirm_C3.json` | `e5a384c5be5d36150ab1492452f7c4668d1e55b67472487fd38f7b5c47d277f5` |
| `IN\records\marks_B1.v1.json` | `f46182a056eea650ed1fdcdddb5791f431d414a3d7260b37527346957f2e29ee` |
| `IN\records\request_origin.v3.json` | `83173d2d6d9d693cdea0cfc2311526d395e408173b093ba6f70c40a559eb0161` |
| `IN\records\disputes.json` | `29f1a6dff44ae436b6e0ca822c5fb1b7d136f8699f14f6b862df1c12d3d33706` |
| `IN\records\greek_disagreements.v6.json` | `30dd2b5bb0fa556ff753544fbfa96ea49f7b717ec0decc6ed1a002e679a32935` |
| `IN\records\book_strategy_Heb.md` | `55e387f234b94b2e02aff8f2c9caf777b728fc8b19858959e03bc7b8135f09f3` |
| `IN\records\label_corrections.v2.json` | `4f419fe05eaf64059a9717f241d8e7bed4edd2370f7357e37623d238ee5f1808` |
| `IN\records\breaks_from_the_bare_text.v1.json` | `7349def2a94a6b38bef63fa64295593c897b454a95064d05fc3c90999a527b2a` |
| `IN\records\NOTES.md` | `704263553e938ae9a00565ad74c104b8a60c05a0b91c8d461f25ab0ffa18ef31` |
| `IN\records\DISPUTES_Heb.md` | `b3eb706b75dac172ff1111af14c7f942b054be45b87296d30d6216989d40f564` |
| `IN\records\Heb_rows.v1.jsonl` | `d4022e5dbe1fb24764883a5b63ba37a2356222e17dd96d76e5cec20a24380cea` |
| `IN\records\Heb_rows.v2.jsonl` | `dcbf773589e6491b24de0b1814c64390c6484ba32c1277512eab19c2f1e496ba` |
| `IN\records\Heb_rp.txt` | `cb6f72f12f679352b26e883006f85c81b3716862abe7c79862642273e294e5de` |
| `IN\records\Heb_sbl.txt` | `ba30390e17c5cc6fabe15988fefcc51448dbaa5db1e4550ef666e4270edb9549` |
| `IN\records\Heb_web_clean.txt` | `17ab516dd5c533526ad698d0b4a188762bf53d027f13018dcb882ecceae29192` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |

`SP` stands for `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. The contract is the only file there that you may open.

The files in `records` are for scripts and for `search.py`: do not print them whole.

## YOUR DELIVERABLE: `C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb_k3\K3\out\record_check_K3.json`

Build it by script from your `dec_PNN.json` files and your answers to parts D to G. UTF-8, LF line ends, one JSON object:

```
{"schema": "m8_record_check.v2", "book": "Heb", "lane": "K3", "reviewer_model": "claude-sonnet-5-5",
 "disputes_sha256": "29f1a6dff44ae436b6e0ca822c5fb1b7d136f8699f14f6b862df1c12d3d33706",
 "rows_sha256": "0802c0936c8821d4b8924785a934a42a41b9ce283ce18638f53fef9bda5b08a8",
 "verdict": "pass|fail",
 "decisions": [{"decision_id": "...", "seam_words": ["<exact words from RP, SBLGNT or the WEB>"], "grade": "real|thin|false", "grade_why": "<what makes it so, with the verse>",
    "entry": "true|false|incomplete", "entry_faults": [], "story": "true|false|incomplete", "story_faults": [], "statements_checked": 0, "note": "..."}],
 "words": [{"n": 1, "verse": "Heb.C.V", "word": "<RP word as printed>", "verdict": "true|false", "why": "<what shows it>"}],
 "front_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}],
 "notes_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}],
 "decisions_missing": [{"decision_id": "...", "why": "<which part of the rule it meets>", "record": "<RF|RS|C1|C2|C3|B1|requests, and the words>"}],
 "c3_findings": [{"decision_id": "...", "finding": "<C3's words>", "right": "C3|ORCH|neither", "why": "<what shows it, with the place>"}],
 "row_statements_false": [{"decision_id": "...", "field": "...", "text": "<exact words>", "why": "...", "verse": "C:V"}],
 "boundary_wrong": [{"decision_id": "...", "verse": "C:V", "why": "...", "proposed": ["Heb.C.V-Heb.C.V"]}],
 "not_checked": ["..."],
 "note": "<anything a later reader should know>"}
```

- A fault in `entry_faults` or `story_faults` is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>",
  "record": "<RF|RS|C1|C2|C3|B1|requests|rows|text, and the place>", "why": "<what the record says, quoted>", "fix": "<the words you would put there>"}`. The verdict is `true` only if its list of faults is empty.
- `words` has all 28 words in the order printed. For a `false`, `why` says which part is wrong, the record that shows it, and the words you would put there.
- `statements_checked` counts the separate statements of the entry and story that you checked against a record. For the two units without a story, `entry` and `story` are null and `statements_checked` is 0.
- One entry in `decisions` per decision, 58 in all, in the order of the letter.
- `verdict` is `pass` only if no grade is false, every entry, story and word is true, and `front_faults`, `notes_faults`, `decisions_missing`, `row_statements_false` and `boundary_wrong` are empty. Thin grades are
  reported and do not fail the check. Otherwise it is `fail`. A fail is a useful answer: do not soften it.
- Write a verse as chapter, colon, verse; write a span as `Heb.C.V-Heb.C.V`.
- Before you finish, check by script that the ids are the packets' ids in order, that every one of your `seam_words` stands in the verses of its unit or the verse beside it, and that every text you quote stands in the place you name.

## YOUR FINAL MESSAGE

JSON only: `{"lane": "K3", "deliverable_sha256": "...", "verdict": "pass|fail", "grades": {"real": 0, "thin": 0, "false": 0}, "stories_false": ["..."], "stories_incomplete": ["..."],
"entries_false": ["..."], "entries_incomplete": ["..."], "words_false": ["..."], "front_faults": 0, "notes_faults": 0, "decisions_missing": ["..."], "c3_findings": ["..."], "row_statements_false": ["..."],
"boundary_wrong": ["..."], "not_checked": ["..."], "e19_selfreport": "..."}`.
Say plainly what you did not check.
