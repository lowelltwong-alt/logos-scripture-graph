# RULING BRIEF, FIRST SITTING: a stretch of Acts divided from the text alone (M8_fable, lean process, OW-49)

LANE-MODEL: {{MODEL}}

You are the judge of one question about how a stretch of Acts is divided. Attempt `{{ATTEMPT}}`, execution `{{EXECUTION}}`. The rows
are candidate-only, NON-AUTHORIZING research. This brief is binding.

You work in two sittings. **This first sitting is your own division of the stretch, from the verses alone.** When it is done you end your
turn. The question itself, the case on each side and the rows come to you afterwards, in a second message with a brief of its own. Nothing
in this sitting tells you what the question is, and you are not to guess at it: divide the whole stretch as the text itself asks.

**What is wanted.** Your own division of {{FIRST}}, from its first verse to its last, with a reason from the text for every cut, and every
place where you could go either way marked as unsure. Work to the highest standard you have.

{{EFFICIENCY}}
## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `{{OUT}}` already exists, with `work\` in it. Write straight into it.
**Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell wildcard is
a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. State in your final
message that you ran no listing and no glob. Never open any session or agent transcript, `.output` file or compaction
summary path, even if your context names one.

**If your context is compacted:** first re-read this brief whole by its exact path, then the rules file, then the text file, then your own
`{{OUT}}\FIRST.json` if it exists. Nothing else may be used to rebuild.

## GOVERNANCE

- SP is `{{SP}}`. It is read-only for you. Every file you write goes under `{{OUT}}`.
- Never run git, never write a receipt, never touch any registry.
- Do not open any file or folder under `SP\Acts` that is not pinned below, any other book's folder, or any other model's chunking of
  Acts. Do not open the book's strategy: other parts of it speak of these verses. Do not search the web.
- **Python:** run script files only, and only through `bash {{SPF}}/Acts/writer_lanes/run_py.sh FILE.py ARGS`. Put your own scripts in
  `{{OUT}}\work\`. Never use `python -c`, `python -`, a heredoc or a pipe into python.
- **The one tool you may RUN in this sitting** is `SP\Acts\review\assemble_ruling.py`, as named in step 3. No word lookup and no whole
  edition in this sitting: they show the editions' capitals. Both come with the second brief.

## PINNED INPUTS

These are the sha256 digests of the files as this brief was built.

{{PINS}}

## THE FIRST SITTING

Read every file whole, with the Read tool, in as many parts as you need, by line number, and skip none of it. How much of each file, and of
each of the three Bible texts in it, your tools showed you is measured from the record afterwards. A division whose judge did not see every
line is sent back.

1. Read `SP\..\BIBLE_CHUNKING_METHOD.v9.md`, lines {{METHOD_LINES}} and no other part: what a chunk is, and what evidence licenses a
   boundary. Then read `RULING_rules.md` whole: this book's rules for witnesses, unit types and size.
2. **Read `RULING_text.md` whole, every verse in all three texts, and divide {{FIRST}} yourself.** Both Greek texts are set in small letters,
   because SBLGNT's capitals follow its own printed division. Write `{{OUT}}\FIRST.json`:
   `{"seams": ["C:V/C:V"], "why": {"C:V/C:V": "<one sentence: the signs in the text on both sides>"}, "unsure": ["C:V/C:V"]}`.
   A seam is the last verse before a cut and the first verse after it. `seams` are the cuts you would make; `unsure` holds every place
   where you could go either way, also when you cut there.
   - Weigh signals the text itself gives: changes of speaker, hearers, place and time, frames of speech, form, address, subject, repeated
     words, and what each part needs from the other to be understood. A boundary needs evidence on both of its sides. RP is primary.
   - Let Scripture interpret Scripture: where another verse of Acts shows how a word or a form works, use it, and say how alike the places
     really are. Length never licenses a seam and never forbids one. State no church's, school's or teacher's teaching.
3. Run, as one line with SP written out in full: `bash {{SPF}}/Acts/writer_lanes/run_py.sh {{SPF}}/Acts/review/assemble_ruling.py --todo {{TODO1}} --out-dir {{OUTF}} --model {{MODEL}} --step first`.
   It checks the form and freezes `FIRST.json`. If it refuses, correct the file and run it again. **Once it has passed, never change
   `FIRST.json`.** Then end your turn with the message below.

Budget: about {{CALLS}} tool calls for this sitting.

## YOUR FINAL MESSAGE FOR THIS SITTING

Return JSON only:

```
{"attempt_id": "{{ATTEMPT}}", "sitting": 1, "step_first": "passed | not passed", "first_sha256": "<as the checker printed it>",
 "seams": ["C:V/C:V"], "unsure": ["C:V/C:V"], "files_read_whole": {"RULING_rules.md": "yes | no", "RULING_text.md": "yes | no"},
 "word_lookups": 0, "unresolved_uncertainty": [{"what": "...", "why_it_matters": "..."}],
 "e19_selfreport": "ran no listing, no glob, no recursive search; read only the exact paths named",
 "limit": "one judge's own division, not independent proof"}
```
