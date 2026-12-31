lane R2 (rev_review_tooling_r2_a1#e1, claude-opus-5-5): word-study extract added to the INSTALLED review tooling (OW-47 rule 4)
inputs: brief and contract digests equal; 35/35 pins equal on raw bytes, all LF (tools/inputs_verified.json)
make_part_extract.py: R1's landed copy reviewed against the brief; kept, plus R1's open gap closed: every digest the manifest gives a Rev witness file is checked against SP/Rev's file, refused on a difference; LayerAbsent marks "not installed"
build_review_launch.py: L2, PB, PB2 re-make the extract in memory and pin SP/Rev/review/extracts/<P>_word_study.v1.jsonl, refused unless the layer is installed and the file is byte-equal; L1F pins it once installed, else one not-installed line
  the five lens/boss templates must carry {{WORD_STUDY}} once; nothing else in the builder changed (AST: only main gained 8 extract lines)
templates: {{WORD_STUDY}} before "## The rows" (L1, L2) and "## Your round" (PB); L2 step 7: extract labels and senses keep their row's tier and source (OW-18)
harness: 22/22 GREEN on OUT copies (14 kept unchanged, A15-A22 new), 316 s; needs --baseline = a byte copy of lane R0's installed tooling (OUT/baseline)
  L1, L3, FIXUP, RC render byte-identical to R0's builder (43 renders, and again with the landed rows); W4/W5 seam rows match R0B P11 digests
MEASURED: stand-in extracts 10.79-17.70 MB per part; all 19,730 word rows fall in exactly one part; shared pin check gives DRIFT naming the extract when its digest is wrong
install note: L2, PB, PB2 refuse until a layer is installed at SP/Rev/lexical and the ten extracts are made; re-make them after any layer, plan, witness or tool change
unresolved: OW-47 lifted the 80% stop, but the report's ow44_hold text and R0B P1/P6 still say 80% (not changed); build_launch and the shared checkers were not read
e19: no listing or glob; one `[ -s ]` existence test on my own rc file in OUT while waiting (disclosed); 3 governance files read by exact path
no git, receipt, registry or ledger write; nothing outside OUT; nothing under SP\Rom opened; no network
files: OUT\review\ (7), harness_result.json, change_record.json, report_r2.json, delta_01/02.json, tools\
limit: accountable work summary; not chain of thought and not independent proof
