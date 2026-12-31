"""Writes BRIEF_EDIT_E1.md and launch_message_EDIT_E1.txt from V4's filed ones, so the fixed parts keep their exact words. usage: mk_edit_brief.py PACKET_REL OUTDIR"""
import hashlib, re, sys
from pathlib import Path
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
rel, D = sys.argv[1], Path(sys.argv[2]); B = Path("Acts/review/BRIEF_PROSE_V4.md").read_text(encoding="utf-8"); M = Path("Acts/review/launch_message_PROSE_V4.txt").read_text(encoding="utf-8")
def cut(a, b):
    i = B.index(a); return B[i:B.index(b, i)]
sw = lambda s: s.replace("lane_PROSE_V4", "lane_EDIT_E1").replace("BRIEF_PROSE_V4", "BRIEF_EDIT_E1")  # noqa: E731
sp = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"; out = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w\lane_EDIT_E1"
pr = "SP\\" + rel.replace("/", "\\"); pins = [(pr, H(rel))] + [("SP\\" + q.replace("/", "\\"), H(q)) for q in ("campaign/grader_models.v1.json", "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "../ERROR_PATTERN_LEDGER.v1.md")]
b = """# EDIT CHECK BRIEF: do the corrected texts of the Acts record still read right? (M8_fable, lean process, OW-49)

LANE-MODEL: claude-sonnet-5-6

Acts was divided into passages, and a record says why each hard decision was made. Readers checked that record and gave corrections as old words and new words. A script put those words in, and in some stories it joined two neighbouring sentences with a semicolon. You check that the script did no damage. You wrote none of it.
Attempt `acts_edit_E1_a1`, execution `acts_edit_E1_a1#e1`. This is a check of wording only: you give no grade, and you don't judge whether a passage is divided well. This brief is binding.

""" + sw(cut("M8-EFFICIENCY-V1", "**If your context is compacted:**")) + """**If your context is compacted:** first re-read this brief whole by its exact path, then the packet whole, then go on. Say in your final message that it happened.

""" + sw(cut("## GOVERNANCE", "- Run Python with")) + """- Run no Python and no network command. The only command you need is `sha256sum` on the files named below.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

| File | sha256 |
|---|---|
""" + "\n".join("| `%s` | `%s` |" % p for p in pins) + """

How each pinned file is used:

- `%s`: READ whole, with the Read tool; the 61 changed texts. If the Read tool cuts it short, read the rest by line range before you answer. The shell cuts its output, so never print it there.
- `SP\\campaign\\grader_models.v1.json`: READ; the grader carrier: the OW-25 fallback model and its statement.
- `SP\\campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md`: READ whole; the continuation contract the efficiency block names.
- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines 4165-4224 only; the M8 ledger: OW-48, the owner's grant for this book.

## THE CHECK

About four replies are enough: the brief; all the inputs together in one reply; your answer file; your final message.

For each numbered text, read the whole text and ask four questions about the changed places:
1. Is the sentence whole and grammatical? Look for a word doubled, a word missing, a wrong capital letter, or a wrong space or stop.
2. Does each "it", "this", "both" or "he" near the change still point at the right thing?
3. Where two sentences are joined by a new semicolon, do the two belong together, and is the sentence still easy to follow?
4. Does the text now contradict itself, or say the same thing twice, because of the change?
Report only what is wrong. Do not ask for a change of taste or for more detail. A text may quote someone: leave a quotation as it is. Do not check statements about the Greek.

## THE FILE YOU WRITE

`%s\\edit_check_E1.json`, saved with the Write tool:

```
{"schema": "m8_acts_edit_check.v1", "attempt_id": "acts_edit_E1_a1", "reviewer_model": "claude-sonnet-5-6", "packet_sha256": "<the digest you measured>", "texts_read": 0,
 "faults": [{"n": 0, "decision_id": "<id>", "kind": "broken | points_wrong | bad_join | contradiction | repeat", "text": "<the exact words at fault>", "why": "...", "old": "<exact words as they stand>", "new": "<the words that should stand there>"}]}
```

Leave the marks `<<` and `>>` out of `text`, `old` and `new`. No fault found is a good answer; so is a long list. Budget: about 10 tool calls.

## YOUR FINAL MESSAGE

JSON only: `{"attempt_id": "acts_edit_E1_a1", "texts_read": 0, "faults": 0, "context_compacted": 0, "unresolved_uncertainty": [], "not_checked": [], "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named"}`.
""" % (pr, out)
(D / "BRIEF_EDIT_E1.md").write_text(b, encoding="utf-8", newline="\n"); d = H(D / "BRIEF_EDIT_E1.md")
m = sw(M); m, k = re.subn(r"(BRIEF_EDIT_E1\.md sha256 )[0-9a-f]{64}", lambda x: x[1] + d, m); assert k == 1
m2 = m.replace("reading the corrected wording of the saved record of why each candidate passage of the book was divided as it was", "checking the wording of 61 corrected texts in the saved record of why each candidate passage of the book was divided as it was"); assert m2 != m
(D / "launch_message_EDIT_E1.txt").write_text(m2, encoding="utf-8", newline="\n"); print("brief", d[:12], len(b), "message", H(D / "launch_message_EDIT_E1.txt")[:12]); assert "V4" not in b + m2, re.findall(r".{30}V4.{10}", b + m2)
