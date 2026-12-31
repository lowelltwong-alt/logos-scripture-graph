lane R2A2 (rev_review_tooling_check_r2a2_a1#e1, claude-opus-5-5, blind Opus checker): verdict INSTALL_AFTER_FIXES
inputs: brief and contract digests equal; 40/40 pins equal on disk at start and again at end (inputs_verified*.json)
harness: R2's harness run in my OUT (--baseline = byte copies of the installed tooling): 22/22 GREEN, rc=0; A1-A14 call text identical to installed (AST)
item 1 extract: deterministic (W4, W6 twice byte-equal, equal to harness extracts); all specified refusals fire (no layer, no manifest, product digest, witness digest in witnesses and in book_table, non-bare name, absent witness, outfile clash); my sizes equal R2's (W1 10,791,746; W4 13,785,935; W6 16,336,443)
item 2 builder: L2/PB/PB2 pin when matched, refuse with layer off and with a mismatched extract; L1F pins when installed, one not-installed line when not; L1 unchanged
item 3 templates: placeholder once in L1/L2/PB; L2 step 7 carries the OW-18 tier rule; rendered L2/L1F/PB/PB2 name the extract with digest, scripts-only reading, tier and source kept
item 4: my own renders: L1 x10, L3 x3, RC x8 byte-identical to R0's builder; FIXUP x10 and RC W2/W6 refused identically by both (mirror state), so FIXUP renders rest on R2's A19 only
DEFECT F1 (logic): extract follows lexeme_keys only; the layer's manifest says an SBLGNT token's keys are lexeme_keys AND contested_keys. 62 contested tokens (lexeme_keys empty) reach lemma rows that are omitted: 24 (part,key) rows, 1-4 in every part (G2400 in 7). The brief text "the lemma rows they reach" is then untrue for them.
  fix: add contested_keys to the reached keys (and to keys_without_lemma_row); re-make the ten extracts
CONCERN F2 (test): no arm recomputes which word/lemma rows an extract should hold; A15 checks determinism and header only, so F1 passed GREEN
NOTE F3: installed harness_result.json is pinned 686c91e2.. in BRIEF_R2 but 64bcf1a2.. in BRIEF_R2A2 (disk now); R2 reported 0 mismatches, so it changed after R2 ran
NOTE F4: a manifest with no witness digests yields an extract with an empty witness_check (as specified); a tampered witness then passes unnoticed
NOTE F5: RC W6 crashes (JSONDecodeError) in both R0's and R2's builder on the post-harness mirror state; pre-existing, not R2's change
e19: no listing, no glob, no existence test; every read by exact path; a wait loop grepped my own harness output file by exact path
writes: only in OUT; no git, receipt, registry or ledger; nothing under SP/Rom opened; no network
