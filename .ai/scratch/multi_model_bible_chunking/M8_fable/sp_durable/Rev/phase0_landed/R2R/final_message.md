lane R2R (rev_review_tooling_r2r_a1#e1, claude-opus-5-5): fix-up round 1 of lane R2's word-study extract change (OW-47 rule 4)
inputs: brief and contract digests equal; 44/44 pins equal on raw sha256; the layer's install receipt names the on-disk words, lemmas and manifest digests
C4 (applied first): harness COPIES no longer pins campaign/_launch_message_check.py; copied, digest recorded (now 6bee41d9..., NOT R2's pin e0cfb440...: without C4 this run would have hard-stopped)
C1: make_part_extract.py follows every key the manifest gives a word (lexeme_keys + contested_keys, normalisation G1); refuses a *_keys field it does not follow; header "how" and keys_without_lemma_row cover both
  builder: one WS_TEXT clause now says the lemma rows are reached "through every key the layer's manifest gives a word (its lexeme_keys and contested_keys)"; nothing else changed; templates byte-identical to R2's
C2: arm A24 rebuilds each part's word and lemma rows without the tool; all ten extracts byte-equal; fail fixture (W1 minus contested-only G1210) refused
C3: root_guard refuses (exit 3, reason names sp_durable, any case) before reading args or writing; arm A23: sp_durable and SP_Durable copies refused, copy elsewhere ALLOWED
test 1: harness from OUT on the REAL installed layer: 24/24 arms GREEN, every fail fixture refused, 513 subprocess runs
test 2 (real layer, real plan e343203b..., tool 71c5100f...): ten extracts in OUT/extracts, second run byte-equal on all ten
  W1 945w/170l 10,884,443 B; W2 2313/286 17,158,908; W3 1269/179 11,327,478; W4 1843/248 14,030,455; W5 2679/314 17,803,036
  W6 2072/261 16,419,339; W7 2481/290 17,045,403; W8 2609/315 17,069,571; W9 1798/247 15,392,617; W10 1721/253 14,257,818
  C1 adds 24 lemma rows (W1 2, W2 3, W3 3, W4 3, W5 1, W6 2, W7 1, W8 2, W9 3, W10 4), all reached only via contested_keys; word rows unchanged; keys_without_lemma_row 0 everywhere
test 3: L1 x10, L3 x3, FIXUP x10, RC x10 briefs identical to R2's (after each mirror's own root path is normalised)
  L2, L1F, PB, PB2 x10 each: exactly 2 lines differ: the extract pin row (digest, C1) and the extract paragraph (digest, size, C1 clause); 0 unexplained
fixes: F1 -> C1; F2 -> C2; F3, F4, F5 no change (reasons in change_record.json); orchestrator finding 1 -> C3; finding 2 -> C4
note: WS_TEXT/WS_USE still cite "lane R1 measured 10.8 to 17.7 MB"; real extracts are 10.88-17.80 MB (left as R1's attributed figure)
e19: no listing, glob or recursive search; one Get-Content of my own rc file before it was written (an existence probe in OUT, disclosed)
no git, receipt, registry or ledger write; nothing outside OUT; nothing under SP\Rom opened; no network
files: OUT\review\ (7 incl. harness_result.json), extracts\ (10), change_record.json, report_r2r.json, delta_01.json, work\test2.json, work\test3.json
limit: accountable work summary; not chain of thought and not independent proof
