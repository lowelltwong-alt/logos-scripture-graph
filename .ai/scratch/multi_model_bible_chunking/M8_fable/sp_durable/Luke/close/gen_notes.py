"""Luke's NOTES.md: prose by hand (claude-opus-5-5), numbers and the table of changed rows by script.
usage, from SP: gen_notes.py --rows FINAL.jsonl --out NOTES.md --confirm-words FILE   (FILE: what the confirm pass did and found, in plain words; without it the notes are marked DRAFT)"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path
ap = argparse.ArgumentParser(); ap.add_argument("--rows", required=True); ap.add_argument("--out", required=True); ap.add_argument("--confirm-words"); ap.add_argument("--fix-log", default="Luke/review/r1/fix/FIX_LOG.v6.json"); ap.add_argument("--fix-list", default="Luke/review/r1/FIX_LIST.v6.json"); a = ap.parse_args()
L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]; J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
if Path(a.out).exists(): sys.exit("REFUSED: %s is there already" % a.out)
R, B0 = sorted(L(a.rows), key=lambda r: r["chunk_index_in_book"]), {r["decision_id"]: r for r in L("Luke/close/rows_final.v1.jsonl")}; sh = lambda s: s.replace("Luke.", "").replace(".", ":")  # noqa: E731
sha = hashlib.sha256(Path(a.rows).read_bytes()).hexdigest(); cf = collections.Counter(r["confidence"] for r in R); FL, FI = J(a.fix_log)["items"], {x["n"]: x for x in J(a.fix_list)["items"]}; Q = L("Luke/fable_end_review/routed_items.v1.jsonl"); OQN = len(re.findall(r"(?m)^\d+\. \*\*", Path("Luke/fable_end_review/open_questions.v1.md").read_text(encoding="utf-8"))) if Path("Luke/fable_end_review/open_questions.v1.md").exists() else 0; C = collections.Counter(re.match(r"[A-Z]+\d*", x["id"])[0] for x in Q)
W = {"orchestrator": "the orchestrator's own sweep", "review": "the readers or the judge"}; N1 = len(J("Luke/review/r1/FIX_LIST.v3.json")["items"]); N2 = len(J("Luke/review/r1/FIX_LIST.v4.json")["items"]) - N1; OQ = sum("owner question" in json.dumps(x) for x in R); T = []
for r in R:
    d = r["decision_id"]; old = B0.get(d) or B0["M8-Luke-123"]; ch = [f for f in r if f not in ("decision_id", "chunk_index_in_book", "span") and r.get(f) != old.get(f)]; it = [i["n"] for i in FL if (d in i["rows"] or d == "M8-Luke-149" and "M8-Luke-123" in i["rows"]) and FI[i["n"]]]
    if ch or r["span"] != old["span"]: T.append("| %s | %s | %s%s | %s | %s |" % (d[-3:], sh(r["span"]), "**new boundary at 21:34**; " if r["span"] != old["span"] else "", ", ".join(ch), "; ".join(sorted({W.get(FI[n].get("source"), str(FI[n].get("source"))) + (" (K2)" if "decision record" in str(FI[n].get("source")) else "") for n in it})) or "-", ", ".join(map(str, it)) or "-"))
cw = Path(a.confirm_words).read_text(encoding="utf-8").strip() if a.confirm_words else "**DRAFT: the confirm pass has not run.**"
o = f"""# Luke: lean process notes

Process LEAN_BOOK_PROCESS.v1 (OW-49). {len(R)} passages over 1,150 verses of the English WEB (17:36 is an empty number there), rows sha256 `{sha}`. Confidence: high {cf["high"]}, medium {cf["medium"]}, medium-low {cf["medium_low"]}, low {cf["low"]}. This is Luke's first division, chunking version 1; a later version may divide otherwise.

**The confirm pass, and what it does and does not show.** {cw}

| Step | Who | Result |
|---|---|---|
| 1 Texts, plan, word layer | claude-opus-5-5 | Byzantine text (RP) first, SBLGNT second, English WEB; the plan was checked and confirmed before anyone divided the book |
| 2 Writers | claude-opus-5-5, 11 parts | 148 passages |
| 3 Checks | scripts | every verse once and in order; the validator suite; the claims about the word layer |
| 4 Two blind readers of the whole book | claude-sonnet-5-5 (three sittings and a joining run) and claude-fable-5-2 (three sittings) | each divided the text before it was shown any row or the plan (measured: `decision_trail/readers/first_marks_order.v1.json`). Then Sonnet kept every boundary and asked for one wording correction, in 10:17-20, and Fable asked for one new boundary, at 21:34 |
| 5 A judge on two places in Luke 21 | claude-fable-5-2, a run of its own, with the owner's approval | boundaries at 21:20 (medium-low) and at 21:34 (medium). It is the judge, not the confirm pass |
| 6 Fix pass, first round | claude-opus-5-5, and the last items by the orchestrator | {N1} items; {len(B0)} passages became {len(R)} |
| 7 Confirm pass on it | claude-sonnet-5-5, three sittings | see above |
| 8 Fix pass, second and last round (OW-40 allows two) | the orchestrator, claude-opus-5-5 | {N2} items: every sentence that says which words carry a sign in SBLGNT |
| 9 Confirm pass on it | claude-sonnet-5-5, two sittings | see above |
| 10 Two late corrections of a false statement, each with the coordinating session's leave | the orchestrator, claude-opus-5-5 | M8-Luke-018 and M8-Luke-072, one item each, each then read whole by one fresh Sonnet reader |
| 11 Check of the decision record | claude-sonnet-5-5, fresh readers K1 to K6 | see above |

## What a reader of this division should know

- **How weak "no change" is as evidence.** Zero changes is weaker evidence than it sounds. Before it saw our divisions, the Sonnet reader marked 124 of our 147 boundaries, called 16 a toss-up and left out 7. It listed 30 of our boundaries as unsure, 14 of them among those it had marked. It accepted ours after reading our reasons, some of them narrowly.
- **20 boundaries that neither reader drew at first.** Both kept them after reading our reasons, which may have swayed both. Each has a full entry in `disputes.json` and is an open question for the end review (NR-01 to NR-20).
- **8 boundaries that a reader drew at first and we lack.** Both readers drew 21:12, 21:25, 23:6, 23:33 and 24:1; one drew 1:80, 2:39 and 9:49. All were kept as they are after reading, and all are open questions for the end review (BR-01 to BR-08).
- **The judge and one reader are the same model.** The Fable reader asked for the boundary at 21:34 and a run of the same model ruled for it. That is one voice twice. The judge's instructions had also named both places before it divided the text itself, so its own first cut at 21:34 is not independent evidence. The Sonnet reader was unsure at 21:34 and would have kept the passage whole.
- **The numbers do not follow the text at one place.** 21:34-36 is M8-Luke-149 and stands between M8-Luke-123 and M8-Luke-124. No other number changed (`decision_trail/crosswalk.first_to_final.v1.json`). `chunk_index_in_book` gives the order of the text.
- **Bracketed and marked verses.** By the rows' own account no boundary depends on words that SBLGNT puts in square brackets (22:19-20, 24:40, 24:51-52), or on the long stretches it puts inside a pair of signs (22:43-44, the prayer of 23:34, and 24:12). The reasons for the break after 24:12 do quote that verse, and the row's note says why the break does not hang on it. How to grade a passage that holds words SBLGNT brackets, signs or does not print was a question for the owner, Lowell. On 2026-12-21 Lowell chose this answer, in the words of the choice: “judge passages holding words that our second Greek edition brackets, doubts or omits by the evidence for their breaks, with a note, as you decided for Mark 16:9-20.” So no grade is lowered for such words. The notes of {OQ} passages speak of the owner's question, some of them as still open, because they were written before the answer (`fable_end_review/OWNER_ANSWERS.v1.json`).
- **Disputed readings.** Where a note touches a reading that Christians dispute, it says that it is disputed and takes no side. It names no church, teacher or tradition.
- **Some first marks were not independent.** The blind readers divided the text before they saw the plan or any row of ours, but they had been shown some places. Their text came in packets that began at breaks of ours, marked "(context)" at each edge, and their instructions used real verses as examples. So 11 of our 147 breaks had been shown to the Sonnet reader (10 packet edges, and 8:22 in an example) and 13 to the Fable reader (12 and 8:22). Each drew every break it had been shown. The Sonnet reader's short sitting on the joins had been shown four more (8:26, 9:10, 18:15 and 19:1); its sittings on the packets had not been shown those four, and drew all of them. Of the others the Sonnet reader drew 113 of 136 (83%) and the Fable reader 109 of 134 (81%). Both drew 119 of the 147 breaks with those places counted, and 106 of 134 without them. None of the 20 breaks that neither drew had been shown. The examples also named 7:31, 8:10, 8:14 and 8:18, which are not breaks of ours: both readers were unsure at 7:31, inside M8-Luke-042, so that shared doubt is not independent, and neither marked the other three. The packet list also told each reader how many passages a packet held. Each entry that is touched says so under `first_marks_limit`, and the counts are in `decision_trail/readers/shown_before.v1.json`.
- **One more limit applies to every reader and to our writers.** SBLGNT, one of the two Greek texts they read, prints a capital letter at the start of 242 verses, and 145 of our 149 passages begin at one of these. We take most of these capitals to be that edition's own paragraph openings, since it starts 532 of the 747 verses that follow a full stop with a small letter. So nobody worked without that hint. The readers did not simply follow it: of the 97 capitals where we have no break, the Sonnet reader drew 6 and the Fable reader 3. (25 of the 97 are only a name, 5, or follow a raised dot, 20, mostly where speech, a song or a quotation begins.) But they drew almost nothing where there was no capital: two places each (23:33 and 24:1), and none of our 4 breaks there (9:43, 21:10, 23:8 and 23:55). So we cannot tell how far it guided them. The WEB, too, repeats its opening quotation mark where it starts a new paragraph inside a speech; 8 of our passages begin at such a mark. Acts' readers get the Greek in small letters, and the comparison goes to the end review.
- **The confirm readers were asked with the plan in mind.** Their text files carry no "(context)" marks (0 in 15). But they had read the book plan first, and 69 of the 105 breaks they were asked about had been shown to them already: 68 stand in the plan as an edge or a cut, and 4:42 was the edge of a text they were given. There they answered yes 61 times and close 8 times. At the 36 breaks nothing had shown them, they answered yes 17 times, close 19 times and never no. At the 106 other places on their lists that the plan does not name, they answered yes twice, close 46 times and no 58 times.

## Lapses and limits on record

- The Fable reader's sittings 1 and 2 did not read their instructions again after their context had been shortened, as the instructions order. They said so. A check of their files found no thinner work afterwards (`decision_trail/readers/RF/lane_lapse_check.v1.json`).
- One Sonnet sitting judged M8-Luke-049 on a partial view. The joining run read it whole, and its verdict is the one that counts; the first stays beside it, marked partial.
- The fix pass made its first edits before reading its instructions again after such a shortening. It then read them whole and checked every item. The orchestrator ran all checks again.
- Our first draft called 21:19 a promise. In both Greek editions it is a command. The judge found it, it was corrected, in this passage and the next, and a script looked for the same slip in every other passage and found none.
- Some notes speak in the first person, and 16 early passages share stock openings in notes that carry no reason. Both were left as they are.
- Eight corrections to our tools from their confirm reader, and points in the plan that the work showed to be unclear, are with the end review.

## Where the rest is

Hard decisions with a short story each: `disputes.json`. Open questions for the end review: `fable_end_review/routed_items.v1.jsonl` ({len(Q)} items), and {OQN} that name{'s' if OQN == 1 else ''} no single passage in `fable_end_review/open_questions.v1.md`. Every model run with its instructions: the newest `decision_trail/worker_runs.v*.jsonl`. Words that the two parsed Greek texts read differently: the newest `decision_trail/greek_disagreements.v*.json`.

## Which scripts run from the repository

Tested on 2026-12-23 in a copy of main plus the files listed in `CARRY_LIST.v1.json`, with Python set to UTF-8 (`PYTHONUTF8=1`).

- These pass: `luke_lib.py`, both tool tests (`_test_tools_luke.py`, `_test_marks_tools_luke.py`), `citation_sweep.py` (12 warnings about footnotes), `check_marks.py`, `check_web_quotes.py` and `run_validator_suite.py`. The WEB, RP and SBLGNT text files of Luke are here so that they can run.
- Two scripts list wording for a person to look at, and stop with an error code whenever the list isn't empty. `check_register.py` lists 3 places, `check_universals.py` 517 of 636 claims.
- Four scripts don't run from the repository alone. `_stage_phase0_luke.py`, which made the text files, names a folder on one computer. `tools/_test_ngram7_mask_luke.py` names one too, and it needs an earlier copy of the search tool, as `tools/_test_ngram7_tags_luke.py` does. `tools/_toolkit_selfcheck.py` needs files of other books. In the working folder, where those files are, the last three pass.
- In all, 27 of the 206 scripts here name a folder on one computer. Besides the two above they are `tools/gen_toolkit_luke.py`, five in `review/` that built or checked the readers' instructions, and 19 small one-off scripts kept as a record of the work.
- 45 files were written with Windows line endings and are published with plain ones. `CARRY_LIST.v1.json` gives both digests for each. `luke_review_attempt_receipts.jsonl` quotes the digests of six of them, all named `lane_sent_and_model.v1.json`, as they stand in the working folder, so those six digests don't match the published files. Only the line endings differ.
- Not in this folder: the word files built from the lexicons, and the reading packets, which hold nearly the whole of both Greek texts. `CARRY_LIST.v1.json` names what was left out and why.

## Credit

The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged.

## Every changed row, for the review at the end of the campaign

"The orchestrator's own sweep" means that no reader asked: the orchestrator found the fault or the same kind of fault elsewhere. Those changes need the closest look. The item numbers are those of `review/r1/FIX_LIST.v6.json`.

| Row | Verses | What changed | Asked by | Items |
|---|---|---|---|---|
""" + "\n".join(T) + "\n"
Path(a.out).write_bytes(o.encode("utf-8")); print(len(T), "changed rows;", len(o.encode("utf-8")), "bytes;", dict(C), "sources", collections.Counter(str(x.get("source")) for x in FI.values()))
