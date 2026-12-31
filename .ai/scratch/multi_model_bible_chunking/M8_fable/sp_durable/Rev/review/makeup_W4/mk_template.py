"""BRIEF_PBRW4.template.md: the make-up ruling's brief, derived from the first ruling's brief (BRIEF_PB_W4.md) so that the binding text is the same bytes; what differs is listed in EDITS."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; sha = lambda b: hashlib.sha256(b).hexdigest()
b = (R / "review/BRIEF_PB_W4.md").read_text(encoding="utf-8"); OUTOLD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W4"
pk = json.loads(Path("packets.json").read_text(encoding="utf-8")); T2 = ("W2-003", "W2-006", "W2-007")
def sec(a, z, new):
    """replace from the first line starting with a up to (not including) the line starting with z"""
    global b
    i = b.index("\n" + a) + 1; j = b.index("\n" + z, i) + 1; b = b[:i] + new.rstrip("\n") + "\n\n" + b[j:]
def sub(a, n, k=1):
    global b
    assert b.count(a) == k, (b.count(a), a[:70]); b = b.replace(a, n)
# head
i = b.index("You are the BOSS for part W4"); j = b.index("## E-19: the two binding lines")
b = b[:i] + """You are the BOSS for a make-up ruling. The first boss of part W4 (6:1-8:5) ruled after its tools had shown it only part of the rows' text, so the campaign's rule applies: a verdict made on a partial read is given again, by a fresh reader. You rule on part W4 anew, all 11 rows, from the writer's landed rows and the four blind reviewers' findings; and on three rows of part W2 (2:12-2:17, 3:1-3:6, 3:7-3:13), whose evidence entries the first boss of that part was not shown whole. You authored none of the rows and none of the findings. The work is candidate-only, NON-AUTHORIZING research. This brief is binding. Attempt `rev_review_pbr_w4_a1`, execution `rev_review_pbr_w4_a1#e1`. You run on Fable as the BOSS: you rule, and the orchestrator applies and byte-verifies; the model line of your launch message governs. Your authority (OW-36) and your model line travel in your launch message; you may verify the grant in `SP\\..\\ERROR_PATTERN_LEDGER.v1.md` lines 3412-3434 (that file is append-only and is not pinned here).

**Two steps.** STEP ONE is this brief: rule, save both ruling files, and end your turn with the final message below. STEP TWO comes afterwards in one message from the orchestrator, which will name the earlier rulings by path and digest; you then compare them with yours and explain every difference. **Until that message comes, never open, look for or guess at an earlier ruling, an accepted row of part W4 or W2, or any file that quotes one.** If anything you read shows you one, say so in `unresolved_uncertainty`. Your step-one files are hashed before step two and are not changed after it.

**Your reading is measured.** The orchestrator compares every line of the reading packets with what your tools displayed to you. Under 99% the ruling is not accepted. So open each packet WHOLE with your file-reading tool (each is under 40,000 characters and no line is longer than 1,200), one packet at a time, and rule on its row before you open the next. A script that prints counts or excerpts is not a read. Scripts are for byte tests, and those run on the row files and the witness files, not on the packets (a packet wraps long lines).

{{EFFICIENCY}}
""" + b[j:]
b = b.replace(OUTOLD, "{{OUT}}").replace("ruling_PB_W4.json", "ruling_PBRW4.json")
# what you see + pins
sub("The part's rows at their digest, the lens deliverables listed below (installed by receipt), the strategy,", "The reading packets (the rows and the reviewers' files, passage by passage), the same files as landed, the strategy,")
sec("| input | sha256 |", "**The part's word-study extract**", "{{PINS}}")
i = b.index("**The part's word-study extract**"); j = b.index("Its first line is a header", i); b = b[:i] + "**The word-study extracts** of parts W4 and W2 are pinned above, made by `make_part_extract.py` from the installed original-language layer (OW-47 rule 4). For each: " + b[j:]
sec("## Your round", "## The rows, your part and its edges", """## Your round

A make-up of round 1. The rows are the writer's landed rows. No writer re-execution has run on either part. If you find that a boundary should move, or that a row should be split or merged, order it (disposition `fixup_order`): the orchestrator will then stop and take it to the campaign's coordinator before anything changes.""")
i = b.index("The rows are `SP\\Rev\\writer_landed\\W4\\W4_rows.jsonl` at"); j = b.index("<!-- VERBATIM BEGIN PART_FACTS", i)
w4 = (R / "writer_landed/W4/W4_rows.jsonl").read_bytes(); w2 = (R / "writer_landed/W2/W2_rows.jsonl").read_bytes()
b = b[:i] + """- Part W4: `SP\\Rev\\writer_landed\\W4\\W4_rows.jsonl` at `%s`, 11 rows, `W4-001` to `W4-011`. **Rule on every row. There is no sampling.**
- Part W2, three rows only: `W2-003` (2:12-2:17), `W2-006` (3:1-3:6) and `W2-007` (3:7-3:13) of `SP\\Rev\\writer_landed\\W2\\W2_rows.jsonl` at `%s`. The part's other five rows are not yours: give them no finding.

Read the rows in the packets; run tools on private copies of the row files in `work\\`.

""" % (sha(w4), sha(w2)) + b[j:]
pf2 = re.search(r"<!-- VERBATIM BEGIN PART_FACTS.*?END PART_FACTS -->", (R / "review/BRIEF_PB_W2.md").read_text(encoding="utf-8"), re.S)[0]
i = b.index("<!-- VERBATIM END PART_FACTS -->") + len("<!-- VERBATIM END PART_FACTS -->"); b = b[:i] + "\n\n" + pf2 + b[i:]
acc = (R / "review/accepted/W5_rows.jsonl").read_text(encoding="utf-8").split("\n")[:2]; assert [json.loads(x)["span"] for x in acc] == ["Rev.8.6-Rev.8.6", "Rev.8.7-Rev.8.7"]
sec("<!-- VERBATIM BEGIN SEAM_CONTEXT", "## Questions you are given", """<!-- VERBATIM BEGIN SEAM_CONTEXT: copied by script from SP\\Rev\\review\\accepted\\W5_rows.jsonl -->
The 8:5/8:6 parent seam divides part W4 from part W5, so this brief carries the two ACCEPTED W5 rows that follow it as READ-ONLY context: lines 1 and 2 of `SP\\Rev\\review\\accepted\\W5_rows.jsonl` (line sha256 `%s` and `%s`), copied by script. 8:6 and 8:7 stand apart there; the two Greek reviewers of part W4 were shown an older draft in which they were one row, so read what they say of that neighbour with this in mind. Weigh both rows for the both-sides test of the edge at 8:5/8:6. Give them no finding: they are reviewed in their own part.

```json
%s
%s
```
<!-- VERBATIM END SEAM_CONTEXT -->""" % (sha(acc[0].encode()), sha(acc[1].encode()), *acc))
# findings
T = ["| part | lane | model | deliverable | sha256 | findings you rule on |", "|---|---|---|---|---|---|"]; ids = {}
for P in ("W4", "W2"):
    for l, mod in (("L1", "opus"), ("L1F", "fable"), ("L2", "fable"), ("L2O", "opus")):
        f = R / ("review/landed/lens_%s_%s.json" % (l, P)); d = json.loads(f.read_text(encoding="utf-8")); ids[(P, l)] = [x["id"] for x in d["findings"] if P == "W4" or x["row_id"] in T2]
        T.append("| %s | %s | %s | `SP\\Rev\\review\\landed\\%s` | `%s` | %d |" % (P, l, mod, f.name, sha(f.read_bytes()), len(ids[(P, l)])))
sec("| lane | model | deliverable |", "## Round-1 orders", "\n".join(T) + "\n\n" + "\n".join("- %s %s: %s" % (P, l, ", ".join(v)) for (P, l), v in ids.items()) + "\n\nThat is %d findings of part W4 and %d of part W2. The packets hold each finding whole under the row it names, and after it the reviewers' own notes on every step they ran on that row: read those too. A note that reports a problem with no finding attached is a point for you to rule on (id prefixed `PBR-`)." % (sum(len(v) for (P, _), v in ids.items() if P == "W4"), sum(len(v) for (P, _), v in ids.items() if P == "W2")))
sec("## Round-1 orders", "## THE STRATEGY'S BINDING SECTIONS", "<!-- no orders: this is a fresh ruling -->"); sub("<!-- no orders: this is a fresh ruling -->\n\n", "")
# discipline
sub("prefixed `PB-`", "prefixed `PBR-`"); sub("for ACCEPT, the rows' digest above; for", "(part W4's file only; in part W2's file give null) for ACCEPT, the rows' digest above; for")
sec("## Save as you go", "## Budget", """## Form of every reason

- A reason stands alone: a reader who sees only that entry must understand which verses are meant, what was claimed, what you found and why you ruled so. Cite passages by VERSES, never by a row number alone. Never write "see above", "as L1 says" or a bare rule number.
- Where the Byzantine text and the SBLGNT differ at the place, say what each reads and whether the ruling rests on it.
- Say what would settle the question or change the ruling. If nothing would, say why.
- Do not pad. Two to five plain sentences is the usual length; a hard boundary may need more.
- Never state what a church, teacher or tradition holds: no source for one is saved here.
- For EVERY boundary in and around the 11 rows (the eleven starts and the close at 8:5) and for both edges of each of the three W2 rows, write one `boundary_rulings` entry with the case for the boundary, the strongest case against it, why one prevails, and what would change it. These are your own rulings from the bytes and the binding strategy, whether or not a reviewer raised the place.

## Save as you go (the efficiency contract)

After you finish a packet, append its finished records (the rulings, corrections and boundary rulings of that row) as JSON lines to `{{OUT}}\\work\\items.jsonl` and overwrite `{{OUT}}\\work\\cursor.json` with `{"next": "<packet or DONE>", "saved": N}`. If your context is compacted or you are interrupted, resume from those two files only; packets already ruled on need not be opened again. A partial file is not acceptance; only the deliverables are.""")
sec("Keep to roughly 40 tool calls.", "## Deliverable", "Keep to roughly 60 tool calls: one for each packet, one save after each, and one or two scripts of your own in `work\\` for the byte tests, whose output is a summary and not a dump. Report exactly what you ran and what it returned; a claimed run that did not happen is the worst thing you can put in a record.")
sub('''"attempt_id":"rev_review_pb_w4_a1"''', '''"attempt_id":"rev_review_pbr_w4_a1"''')
sub(''' "layer_rulings":[''', ''' "boundary_rulings":[{"boundary":"<C:V/C:V, e.g. 6:17/7:1>","rows":["<ids>"],"decision":"holds | should_move | end_review","case_for":"...","case_against":"...","why":"...","would_change_it":"...","confidence":"high | medium | medium_low | low"}],
 "layer_rulings":[''')
sub("Every finding id appears once in `rulings`;", "Then write a second file of the same shape, `{{OUT}}\\ruling_PBRW4_W2rows.json`, for the three W2 rows: `\"part\":\"W2\"`, `rows_file` the W2 file, `lens_inputs` its four reviewers' files, only the 12 findings listed for part W2, `expected_rows_sha256_after` null. In both files `\"lane\"` stays `\"PB\"`: the ruling applier knows a boss ruling by that name.\n\nEvery finding id appears once in `rulings`;")
sub("`deliverable` (its path) and `deliverable_sha256`;", "both deliverables (path and sha256);")
b = b.replace("# BOSS RULING BRIEF PB: Revelation part W4 (M8_fable, Revelation review round)", "# MAKE-UP BOSS RULING BRIEF: Revelation part W4 whole, and three rows of part W2 (M8_fable, Revelation review round)")
left = [x for x in ("lane_PB_W4", "rev_review_pb_w4", "826c6763", "Round 1.", "ruling_PB_W4", "review\\landed\\ruling") if x in b]; assert not left, left
assert b.count("execution `rev_review_pbr_w4_a1#e1`.") == 1 and b.count("#e1") == 1, b.count("#e1")
Path("BRIEF_PBRW4.template.md").write_text(b, encoding="utf-8", newline="\n"); print(len(b), "characters;", {k: b.count(k) for k in ("{{OUT}}", "{{PINS}}", "{{EFFICIENCY}}")}, {"%s %s" % k: len(v) for k, v in ids.items()})
