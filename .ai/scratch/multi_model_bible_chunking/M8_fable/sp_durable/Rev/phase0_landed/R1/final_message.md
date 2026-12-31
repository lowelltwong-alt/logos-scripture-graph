lane R1 (rev_review_tooling_r1_a1#e1, claude-opus-5-5): narrow Fable check inputs and batched boss rulings (OW-46)
inputs: brief and contract digests equal; 29/29 pins equal on disk, no CRLF (inputs_verified.json)
OW-46 (a): FABLE_CHECK_PINS in build_review_launch.py is the whole pin set of L2/L1F: rows, word-study extract, seam row (W4/W5), files the steps open
  dropped from both: strategy, plan, TOOLKIT.md, verse_inventory, 6 RUN tools, 3 binding rulings (L2 14 pins dropped, L1F 17); reasons in change_record.json
  new make_part_extract.py (header + byte-copied word and lemma rows; deterministic; refuses absent layer/manifest or a digest that differs)
  the builder re-makes the extract in memory and refuses L2/L1F unless the file equals it and SP/Rev/lexical is installed
  new BRIEF_L1F.template.md; L1 is unchanged (byte-identical renders)
OW-46 (b): PB takes --half A|B only (new BRIEF_PBH.template.md); a half is refused while a part lacks a landed lens
  new split_half_ruling.py writes per-part rulings + install rows; apply_part_ruling.py UNCHANGED; PB2 stays per part
  recorders and install_review_output.py now know PB_HALVES (E-92 check kept)
harness: 24/24 GREEN (14 existing kept, A1 adapted to PB per half; A15-A24 new), run on OUT copies only
MEASURED finding: extracts are 10.8-17.7 MB per part (87-92% lemma rows; LSJ about 14.4 MB of the layer's lexicon bytes)
  because lexicon entries stay whole; the cost saving holds only if the lane reads the extract by script
for the Fable check: L2 step 7 wording (tiers of labels from the extract); the TOOLKIT and binding-ruling drops
unresolved: rev_lib's own file reads not verified; witness digests not cross-checked by the tool; PB budget 150 ASSUMED
install step needed: layer at SP/Rev/lexical, then make_part_extract.py per part into SP/Rev/review/extracts/
e19: no listing, no glob, no existence test; the R0 harness reads some SP files by exact path and clears its own OUT mirror
no git, receipt, registry or ledger write; nothing outside OUT; nothing under SP\Rom opened; no network
files: OUT\review\ (changed + new), harness_result.json, change_record.json, report_r1.json
limit: accountable work summary; not chain of thought and not independent proof
