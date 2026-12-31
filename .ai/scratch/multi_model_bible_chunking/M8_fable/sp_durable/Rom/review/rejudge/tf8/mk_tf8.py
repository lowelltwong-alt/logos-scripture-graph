"""Brief, launch message, lane table and receipt tool of the one confirm lane TF8 (OW-40 rule 3), made from TF7's.
usage: mk_tf8.py SP PACKETS OUT LANE_OUT(windows path)"""
import hashlib, importlib.util, json, re, sys
from pathlib import Path
SP, PK, OUT = (Path(a) for a in sys.argv[1:4]); LO = sys.argv[4]; R = SP / "Rom/review"; OUT.mkdir(parents=True, exist_ok=True)
WSP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"; ATT = "rom_kr_rows_confirm_a1"; MODEL = "claude-sonnet-5-6"
man = [json.loads(l) for l in (PK / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines()]
for m in man: assert hashlib.sha256((PK / m["file"]).read_bytes()).hexdigest() == m["sha256"]
old = (R / "BRIEF_TF7.md").read_text(encoding="utf-8")
eff = old[old.index("M8-EFFICIENCY-V1"):old.index("EFFICIENCY-OUT:")]; scope = re.search(r"(?m)^AFTER-CLOSE SCOPE: .*$", old)[0]
tail = old[old.index("## E-19: the two binding lines"):]
table, last = [], None
for m in man: table.append("| `SP\\Rom\\review\\rejudge\\tf8\\packets\\%s` | `%s` |" % (m["file"], m["sha256"]))
brief = f"""# BRIEF_TF8: one blind confirm reading of 101 corrections (Romans)

LANE-MODEL: {MODEL}

This work is candidate-only, NON-AUTHORIZING research on the structure of a text. This brief is binding. Attempt `{ATT}`, execution `{ATT}#e1`.

{eff}EFFICIENCY-OUT: {LO}

{scope}

**Your role.** You are the one blind confirm lane for 101 corrections to the record of Romans: two changes in one passage's row (R1, R2) and 99 edits in 32 records of disputed breaks (C001 to C099). You wrote none of the passages, none of the records and none of the corrections. Earlier readers named faults in the records; someone else wrote the new words. Try to refute the new words. A correction stands only if the BEFORE words were false or short, and the AFTER words are true.

**Your papers.** There are six parts, A to F, and each part is two files: the witness lines, then the changes. Read each file whole, one call each, in this order, by its exact path. Check its sha256 first; a mismatch is a hard stop.
(SP is `{WSP}`. The letter after `TF8_` in a file's name is its part.)

| File | sha256 |
|---|---|
""" + "\n".join(table) + f"""

**Work part by part.** Read the two files of a part, judge its changes, and save that part's verdicts in OUT as `part_A.json` to `part_F.json` **before you open the next part**. If your memory is shortened on the way, read this brief again, then your own saved part files, and go on with the first part that has none. If a file is cut short when you open it, read the rest by line range until you have seen all of it.

What a part holds:
- The witness file gives Robinson-Pierpont (RP, the primary witness) and SBLGNT for every verse the part's changes and findings name. A sign in SBLGNT (⸀, ⸂ ⸃ and the like) is printed in its line.
- Part A gives R1 and R2 with BEFORE and AFTER, then the changed passage as it now stands with the passage before and after it.
- Parts B to F give, record by record, each edit: the reader's finding it answers (what the record said, what the source has, why it is a fault), BEFORE, AFTER; then the whole record as it will stand. "Source" in a finding is a row, a review file or a ruling that you are not given; the finding quotes it.
Nothing else is given and nothing else may be opened.

**Check each change, in order.**
1. **Was BEFORE false or short?** For a statement about the text of Romans, look at the witness lines and name the verse and word that show it. For a statement about the review (who said what, which item is open, which grade was given), go by what the finding says the source has. Where nothing stood before, ask whether the field or record was short without it.
2. **Is AFTER true?** Check every verse, word, sign and count it names against the witness lines. Check every statement about the review against the finding. A wrong verse, a word that is not there, a count that does not match, or a statement that goes further than the finding is a defect. If the papers do not let you check it, say `unsettled` and name what is missing.
3. **Is anything lost?** AFTER must keep everything in BEFORE that was true and that the finding does not object to.
4. **Does AFTER read right** in its whole field, and does it contradict nothing else in the same record (or, for R1 and R2, in the passage or its neighbours)? Read the whole record as it will stand, not only the edited line.
5. **Tier words** (MEASURED, EXTRACTED, INFERRED and so on), where AFTER has them: a reading may not carry MEASURED or EXTRACTED; what an edition prints may.

A wording preference is not a defect: put it under `for_the_end_review`. Do not propose new boundaries; no boundary is in question. A confirmation you did not check is worse than `unsettled`.

**Deliverables, in OUT** (`{LO}`; it already exists, write straight into it):
- `part_A.json` to `part_F.json`, each {{"part": "B", "files_read_whole": [names], "changes": [...]}}. One entry for each change: `c` (R1, R2 or C001 to C099), `record` (its number, or null for R1 and R2), `field`, `before_false_or_short` yes/no/unsettled, `after_true` yes/no/unsettled, `nothing_true_lost` yes/no, `reads_right` yes/no, `tier_right` yes/no/none, `checked_against` ("witness lines", "the finding" or "both"), `evidence` (at most 50 words: the verse and the words, or the finding's words, that settle it), `verdict` confirm/refute/unsettled.
- `confirm_tf8.json`, last: `inputs_verified` (each file and whether its sha256 matched), `changes` (all 101 entries, in order), `defects` (each: `c`, `what_is_wrong`, `evidence`, `smallest_repair`), `for_the_end_review`, `not_read_whole`. You may join the six part files with a short Python script of your own in OUT, run with `python -B`, that opens only your own files by exact path.
Then stop and give in at most eight lines: the sha256 of `confirm_tf8.json`, how many confirmed, refuted and unsettled, and every defect.

""" + tail
bb = brief.encode("utf-8"); (OUT / "BRIEF_TF8.md").write_bytes(bb)
sp = importlib.util.spec_from_file_location("lmc", SP / "campaign/_launch_message_check.py"); C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
s = (R / "launch_message_TF7.txt").read_text(encoding="utf-8"); P = s.split("\n\n")
a = "this lane checks nineteen small corrections to the record of the book against the Greek text; it changes no file of the book and writes only in OUT"; assert P[0].count(a) == 1
P[0] = P[0].replace(a, "this lane checks 101 corrections to the record of the book against the Greek text and the readers' findings; it changes no file of the book and writes only in OUT")
i = [k for k, x in enumerate(P) if x.startswith("AUTHORITY (")]; assert len(i) == 1; P[i[0]] = C.after_close_paragraph("Rom", SP.parent, "BRIEF_TF8.md"); s = "\n\n".join(P)
s, k = re.subn(r"(?m)^BRIEF: .*$", lambda m: "BRIEF: %s\\Rom\\review\\BRIEF_TF8.md sha256 %s" % (WSP, hashlib.sha256(bb).hexdigest()), s); assert k == 1
s, k = re.subn(r"(?m)^EFFICIENCY-OUT: .*$", lambda m: "EFFICIENCY-OUT: " + LO, s); assert k == 1
assert "TF7" not in s and "5-5" not in s, re.findall(r".{30}(?:TF7|5-5).{30}", s)
(OUT / "launch_message_TF8.txt").write_bytes(s.encode())
lanes = {"schema": "rom_confirm_lanes.v1", "book": "Rom", "what": "the one blind confirm lane of the 2026-12-26 corrections made after the eight record readers (OW-40 rule 3); read by append_confirm_row_tf8.py",
 "lanes": {"TF8": {"attempt": ATT, "out_dir": LO, "files": ["part_%s.json" % x for x in "ABCDEF"] + ["confirm_tf8.json"],
  "role": "Romans after the close: the one blind confirm reader (OW-40 rule 3) of the two row changes in byte_fix/KR_ROWS_2026-12-26_fix.json and the 99 record edits that answer the 87 findings of the record readers KR1-KR8. Writes in OUT only",
  "catcher": "the reading gate (rejudge/check_packet_read.py --packets rejudge/tf8/packets --packet TF8, stages A to F); the orchestrator's landing checks; a refuted change is not installed"}}}
(OUT / "confirm_lanes.v1.json").write_bytes((json.dumps(lanes, ensure_ascii=False, indent=1) + "\n").encode())
t = (R / "append_confirm_row.py").read_text(encoding="utf-8")
assert t.count("claude-sonnet-5-5") == 4 and t.count('"rejudge" / "tf7"') == 1
t = t.replace("claude-sonnet-5-5", MODEL).replace('"rejudge" / "tf7"', '"rejudge" / "tf8"')
h = 'Made 2026-12-22 from append_judge_row.py, which stays as it is.\n'; assert t.count(h) == 1
g = '"--message", str(msg)]'; assert t.count(g) == 1
t = t.replace(g, '"--message", str(msg), "--lane-model", "%s"]' % MODEL)
t = t.replace(h, "This is the TF8 tool, made 2026-12-26 from append_confirm_row.py, which stays as it is: only the lane table (rejudge/tf8/confirm_lanes.v1.json), the model id and the --lane-model given to the message check differ.\n" + h)
(OUT / "append_confirm_row_tf8.py").write_bytes(t.encode())
for n in ("BRIEF_TF8.md", "launch_message_TF8.txt", "confirm_lanes.v1.json", "append_confirm_row_tf8.py"):
    x = (OUT / n).read_bytes(); print(n, len(x), hashlib.sha256(x).hexdigest(), x.count(b"\r"))
