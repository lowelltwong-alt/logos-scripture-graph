# rev_writer_tooling_w0_a1#e1 (claude-opus-5-5, Opus build lane under OW-42): Revelation writer-lane tooling
Result: Romans' six writer-lane files were ported onto Revelation, and gen_receipt_scripts.py was written, all in OUT. Nothing was written in SP. No git, no receipts, no registry.
Inputs: the brief (c527f49f...) and the contract (4577a873...) MATCH; all 45 pinned inputs MATCH (inputs_verified.json).
Harness (mirror): 143 cases (107 must-fail, 36 must-pass), 0 failed. It used 4 of its 8 runs.
Builder dry run, W1-W10 (mirror): 0 unfilled placeholders; 34/34 pin digests equal the pinned values; each part carries exactly its own departure lines (9 in all) and all 19 bindings.
Builder, Rom injected into a scratch template copy: REFUSED (E-65).
Real W5 build (mirror): _brief_pin_check MATCH. _launch_message_check REFUSED on one gap, "ledger path to verify". The cause is the mirror's layout: the mirror's ledger path lacks M8_fable. The same message with only the ledger path re-pointed: MATCH. The builder used 5 of its 6 runs.
Receipts (scratch file in the mirror): one launch row and one landing row were appended. Refused: a wrong --expect-before (both scripts), a landing row whose attempt id the builder never builds, and a recorder beside a builder of other ids.
Generator: 16 and 7 counted replacements, every count matched; no Romans token is left.
BLOCKER for the writer wave (MEASURED; a decision for Fable or the orchestrator, not a hard stop of this lane): ngram7.py goes RED (HARD) once 10 or more rows carry §3's attribution lines, which §8 rule 2 requires verbatim. On 38 fixture rows, its five worst grams were all attribution-line grams, each in 38/38 rows. ngram7 strips only the two licence strings. I did not patch it.
Deviation 1: the ledger, the continuation contract and the SB ruling were copied into the mirror byte-exact, though not marked to copy. The builder pins them, and worker_block and the pin check read them.
Deviation 2: build_launch.py reads Rev/toolkit_candidate/_toolkit_selfcheck.py when imported, and that file is not pinned to me. I wrote a mirror-only stub of four empty lists so that it imports in the mirror.
Deviation 3: the receipt proof used the ledger-re-pointed copy as launch_message_W5.txt; the original is kept in OUT\tmp.
Deviation 4: after a context compaction I read the Romans builder and both receipt scripts whole a second time.
Finding: pmarks' mid-verse offsets land on Tade in 2:1 and 3:1, but one character past it in the other five commission verses.
Finding: grader_models.v1.json was dropped from COMMON, because OW-42 supersedes OW-25 for Revelation.
Finding: E-65 exempts the verbatim blocks copied from Revelation's pinned files, because FXB F02 names Daniel, Ezekiel and Isaiah and §5 and §8 name John the seer. Bare "John" is not refused.
Install needs: the builder pins SP\Rev\tools\TOOLKIT.md, so the toolkit must be installed there. The writer OUT root is the session path ...\436798171448\scratchpad\rev_w; please confirm it.
Schema: Romans' 23 fields, none added or dropped. C3's Speaker and Signal sentences, and C4's words "series register", are bound to row text (ASSUMED).
ASSUMED predicates and the class questions are in report.json, under for_fable_end_review.
E-19: I ran no listing and no glob. My commands ran no recursive search, and I opened every path by its exact name. The ported tools keep their own exists() calls, and the pin guard keeps its rglob.
