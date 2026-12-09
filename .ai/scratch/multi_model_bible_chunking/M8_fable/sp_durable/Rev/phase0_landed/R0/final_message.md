# Lane R0, Revelation review tooling: final message
attempt_id: rev_review_tooling_r0_a1; execution_id: rev_review_tooling_r0_a1#e1 (resumed in place after the orchestrating process stopped; the brief was re-verified at 1ed214a0...d7fb before resuming)
sources: 25 brief pins re-hashed by exact path at report time, 0 mismatched
built (OUT\review): build_review_launch.py (lanes L1 L1F L2 L3 PB PB2 FIXUP RC); six .template.md files; append_review_launch_row.py; append_review_landing_row.py; apply_part_ruling.py (with --digest-only); install_review_output.py; _test_review_tooling_rev.py
models: L1, L3 and FIXUP run on Opus; L2, L1F, PB, PB2 and RC on Fable (LENS_MODEL; model lines come from build_launch.py). The builder refuses at load if a Fable role is given to Opus.
harness: 4 runs of 8. Run 1 crashed on a harness bug. Run 2 caught a real applier defect. Runs 3 and 4: 14/14 arms ok, in OUT\review\harness_result.json.
defect found and fixed: the applier wrote its pending file with os.open in text mode, so Windows produced CRLF. It failed closed, because its own digest check refused. Fixed with O_BINARY; arm A14 now checks it.
finding 1: the brief cites §10 for the 8:5/8:6 one-writer/one-reviewer seam, but §10 (lines 310-343) does not say it. The seam is built from the plan's parts table instead (W4 ends 8:5, W5 starts 8:6).
finding 2: the writer validator cannot pass in a mirror built from this brief's pins, because it needs greek_lib and unpinned data files. The applier's GREEN-commit path is therefore UNTESTED. The arms prove every step up to the validator, and that the pending file is removed on refusal.
finding 3 (use-line conflict): m8_execution_efficiency.py is pinned READ-in-ranges, but build_launch.py imports it and _launch_message_check.py runs it, so a byte copy of it sits in the mirror.
finding 4 (my interpretation): the mirror root is OUT\mirror\M8_fable\sp_durable. The launch check's COMMON string requires "M8_fable\ERROR_PATTERN_LEDGER.v1.md", so a mirror named M8 could never MATCH.
deviation: the applier validates a pending copy and commits create-only only on GREEN, rather than writing first and then validating. No file the validator has not passed is ever left under accepted/.
L3: one lane over all ten parts (--half A|B is available). L3_EVIDENCE is empty, so L3 renders at the first rung only until closed Old Testament corpora are pinned.
for Fable: (a) whether a FIXUP stopped by infrastructure counts as the part's one execution, since the builder refuses any relaunch; (b) the L3 recommendation; (c) PB routes tier and wording findings to end review in round 1, which may be stricter than OW-40 intends; (d) the applier's validate-then-commit order.
sequencing: a W4 lens or BOSS needs W5's rows landed first, and a W5 one needs W4's (it fails closed otherwise).
not checked: the applier on GREEN; any run on the real SP (nothing was run or written there); real lens and ruling JSON against a schema validator (none was built); lock contention.
e19_selfreport: I ran no listing and no glob. Every Read and Grep named one exact file. Disclosed: the harness's shutil.rmtree walks the OUT\mirror tree it built, and the mirror copy of _inflight_pin_guard.py rglobs the mirror Rev folder under its use line.
I wrote only under OUT. I ran no git, wrote no receipt to SP and touched no registry.
tool_calls_used: about 85, an ESTIMATE (not measured) across a compaction and a process stop; the budget was about 90.
report: OUT\report.json, written last; its output_sha256 is this file's digest.
limit: an accountable work summary; not chain of thought and not independent proof.
