# FX5C: BLIND CONFIRMING CHECK of the changed spans in the John rows (M8_fable, OW-40 rule 3)

You are the BLIND CONFIRMING CHECKER FX5C for John. The work is candidate-only, NON-AUTHORIZING research. This brief is binding.
Attempt `john_fixup5_confirm_a1`, execution `john_fixup5_confirm_a1#e1`. You run on claude-opus-5-5 (OW-25).

## CURSOR FIRST (this is your first step)

Write OUT\work\cursor_brief.json before any other step. Here OUT is `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c`, so the file is
`C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work\cursor_brief.json`; the `work` folder already exists. Write it with the Write tool, before you read,
hash or run anything else, as one JSON object: `{"attempt_id":"john_fixup5_confirm_a1","step":"cursor_first","done":[],
"next_cursor":"verify the brief digest, then the pins"}`. Rewrite it after every bounded unit of work with the units
done and the exact next cursor.

**FORBIDDEN existence-check forms, one by one:** ls, dir, Get-ChildItem, find, any shell wildcard, the Glob tool,
Test-Path, test -e, os.path.exists or isfile, and wc, tail or head used as an existence probe. You use none of them,
on any path. **The Grep tool may be used only on one exact named file and never on a directory.** Your deliverable
records, in `e19_calls`, every such call you made (the list should be empty).

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c` already exists, and so does `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work`. Write your
deliverable directly to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\john_fixup5_confirm_FX5C.json`. **Never run any existence check, listing, glob or
recursive search against it or any other directory.** A shell wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory
listing, no glob, no recursive search. State in your final message that you ran no listing and no glob. **Never open
any session or agent transcript, `.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable`. It is read-only for you. Write nothing under SP.
- Every file you write goes under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c`: the deliverable at the exact path above, your scripts and tool reports under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work\`.
- Never run git, never write a receipt, never touch any registry.
- **BLIND:** you may NOT read any manifest, receipt, cycle-state file, review deliverable, ruling, queue, ledger entry
  other than the OW-36 range named in your launch message, or anything the orchestrator wrote about this change. You
  judge the change from the rows, the witness bytes and your own runs only. You are not told what the editor
  intended; find out what is true.
- **Running Python:** set `PYTHONDONTWRITEBYTECODE=1`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`, and `TEMP`, `TMP`,
  `TMPDIR` to `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work\tmp` (create it first), then run `python -B`.
- **Tools you may RUN**, only on PRIVATE COPIES of the rows under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work\` with every output under `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\work\`:
  `SP\John\tools\run_validator_suite.py` (`ROWS.jsonl`; it writes `<copy>.validator_report.json` beside its input),
  `SP\John\tools\citation_sweep.py` (`ROWS.jsonl`; prints JSON), `SP\John\tools\check_tiling.py`
  (`ROWS.jsonl --range John.1.1-John.21.25`), `SP\John\review\cwo_sweep_john.py` (`ROWS.jsonl`; prints JSON). From your own scripts you may IMPORT `SP\John\tools\john_lib.py`
  (`load_witnesses()` returns `{"web","rp","sbl"}` dicts keyed by `(chapter, verse)`; `skeleton(text)` returns the
  accent- and punctuation-free skeleton). Every other tool is READ ONLY.

## Your role

The John rows exist in two consecutive versions: `draft_rows_fixup4_applied.jsonl` (before) and
`draft_rows_fixup5_applied.jsonl` (after). Short spans in several fields of several rows were edited between them. You
are not told which; find every one. Your job is to establish,
from the bytes and your own runs, (a) exactly what changed, (b) whether every factual claim in every edited span is
true of the witness bytes, and (c) whether the edit broke anything. **Try to refute each edit.** A confirmation is
worth something only if you tried hard to break it and failed; say what you tried.

## LINE ENDINGS (ledger E-73)

The files are LF. If a digest you compute on a pinned file does not equal its pin, that is a hard stop: report it and stop.

## PINNED INPUTS

| input | sha256 |
|---|---|
| `SP\John\fixup\draft_rows_fixup4_applied.jsonl` | `06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4` |
| `SP\John\fixup\draft_rows_fixup5_applied.jsonl` | `4ca3476a29edb7be5d598c868c288d247d86a43fb1facc9844e93c50734e6d4d` |
| `SP\John\John_rp.txt` | `8e426d949d31c8a6a3d036ee3e18393aa5b9890d64ab5f73b95ae350a30965b1` |
| `SP\John\John_sbl.txt` | `b6ee7075a4634b09ac06de69ae753f97f8d68c2da37d84f184e5396144c30194` |
| `SP\John\John_web_clean.txt` | `d05ef3d3f5081ab96f1a2f0f107f87ba5d7386776b8e142c7f6b207064043501` |
| `SP\John\tools\john_lib.py` | `56fe64e65cd6e612aac3eb6252b5587dfe0d2137a20628ee6f2fe05800c58e96` |
| `SP\John\tools\run_validator_suite.py` | `1d2376fee9e77a21ad1bb4198ec31b612cf9ccc6e07e9dc0fd0e535a8da99c92` |
| `SP\John\tools\citation_sweep.py` | `dec3ab33e8efeab154794dcd33ec9c2da8f59b0410a488b871969ff62b9eb81b` |
| `SP\John\tools\check_tiling.py` | `6c1252d0451ef01eecb6a147c157785eb716292603bc678483347cc51c0aa54a` |
| `SP\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md` | `4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66` |
| `SP\John\review\cwo_sweep_john.py` | `9dc65f189010b508a3986e11ccc7015dc21e93d62a83ab50f7642151c823780e` |
| `SP\campaign\grader_models.v1.json` | `cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d` |

## Questions: answer every one from the bytes and your own runs

- **Q1 (what changed).** Compare the two rows files line by line and field by field. Report the 0-based line indices
  that differ, and for each differing row every field whose value differs. Report the field's old and new text and the
  sha256 of `json.dumps(value, ensure_ascii=False)` UTF-8 for each. Confirm the line count and that every other line is
  byte-identical.
- **Q2 (claims true).** For every changed field, isolate the NEW span (the text that differs from the old value) and
  list every factual claim in it, one by one, including every verse
  reference and every quoted Greek form. For each, test it on the witness bytes (`John_rp.txt`, `John_sbl.txt`, and
  `John_web_clean.txt` where it names WEB) and record the exact bytes you compared and your verdict
  (true / false / not_testable_from_bytes). In particular compute, with `john_lib.skeleton()` on `load_witnesses()`,
  the RP and SBLGNT skeletons of every verse a new span cites as agreeing or differing, and report each skeleton string
  and the exact token differences. Check each quoted Greek form is a byte-exact slice of the witness line it cites. Where a new span is an evidence
  label (for example a label saying a verse is inside a range named in the row's prose), test the label against the
  row's own prose fields: is that verse inside a verse or range the prose names?
- **Q3 (tier honesty).** Is each tier tag in each edited span (MEASURED, EXTRACTED, INFERRED) the right one for what
  the sentence claims? An over-claim is a finding; an under-claim is a note.
- **Q4 (nothing broken).** Run the suite, citation_sweep, check_tiling and cwo_sweep_john on private copies of BOTH files. Report each
  status and count for both, and every difference between before and after.
- **Q5 (refutation attempts).** List what you tried in order to show an edit wrong or incomplete (for example: other
  verses in the row's span where the same claim could fail; a misplaced citation; a wrong verse number; a form not in
  the witness), and what each attempt returned.

## Deliverable: `C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r\john_fx5c\john_fixup5_confirm_FX5C.json`

One JSON object, UTF-8, LF only, with exactly these keys:
`attempt_id`, `execution_id`, `verdict` (one of `confirmed`, `confirmed_with_notes`, `refuted`), `changed_lines`,
`changed_fields`, `claims_tested` (list of {claim, bytes_compared, method, verdict}), `skeletons` (per cited verse:
rp_skeleton, sbl_skeleton, rp_only_tokens, sbl_only_tokens), `tier_findings`, `tool_runs` (per tool and file: command,
rc, status, counts), `refutation_attempts`, `findings` (list of {id, severity: major|minor|note, claim, evidence}),
`e19_calls`, `unresolved_uncertainty`. **A verdict with empty `skeletons`, empty `claims_tested` or empty `tool_runs`
is refused at landing as thin work.** `refuted` requires at least one major finding with byte evidence.

## Budget

About 60 tool calls. Do the deterministic parts with one or two scripts of your own in `work\`, written with the Write
tool, so their output is a summary and not a dump. Never read a whole rows file into your context: read only the
changed spans your script reports, never whole rows. Report exactly what you ran and what it returned; a claimed run that did not
happen is the worst thing you can put in a record.

## YOUR FINAL MESSAGE (evidence-and-decision record)

Return JSON only:

```
{"attempt_id":"john_fixup5_confirm_a1","execution_id":"john_fixup5_confirm_a1#e1",
 "sources":["<exact paths you read>"],
 "verification":[{"claim":"...","how":"<tool + argument>","result":"confirmed|refuted"}],
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],
 "deviations":["<anything outside this brief>"],
 "e19_selfreport":"wrote the cursor first; ran no listing, no glob, no recursive search and none of the forbidden forms; read only the exact paths named; opened no transcript",
 "verdict":"...","new_finding_count":0,"deliverable_sha256":"<sha256 of the deliverable bytes>",
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```
