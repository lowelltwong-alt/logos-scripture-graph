lane R2RA1 (rev_review_tooling_check_r2ra1_a1#e1, Fable, blind checker of fix-up R2R): verdict INSTALL
inputs: brief and contract digests equal; 39/39 pins equal on disk, 0 CR bytes (inputs_verified.json)
harness: R2R's seven files byte-copied to OUT\review, run only there on the real installed layer: 24/24 arms GREEN, 24/24 fail fixtures refused, rc 0, 513 subprocess runs
extracts: my own script (manifest products, T1, G1; part ranges from the landed writer rows) against R2R's tool: all ten bodies byte-equal, header counts, line ranges and keys_without_lemma_row equal; second make byte-equal to the harness's
  word/lemma rows: W1 945/170, W2 2313/286, W3 1269/179, W4 1843/248, W5 2679/314, W6 2072/261, W7 2481/290, W8 2609/315, W9 1798/247, W10 1721/253; word rows equal the staged witnesses' token counts in every part
  contested-only lemma rows: 2, 3, 3, 3, 1, 2, 1, 2, 3, 4 = 24; keys without a lemma row: 0 in every part; 19,730 word rows each in exactly one part
diff vs R2: templates x3 identical; builder +2 -1 (one WS_TEXT clause, C1); extract tool +29 -5 (C1); harness +147 -18 (C2, C3, C4 and the real-layer pins); nothing outside C1-C4
renders, R2R builder vs R2 builder in one mirror: L1 10/10, L3 3/3, RC 8/8 rendered byte-identical; RC W2, W6 and FIXUP x10 refused identically by both (mirror state), so FIXUP rests on arm A19 plus the static diff
in-place refusal: copies under sp_durable (full run, no arguments, upper case, directly inside) all exit 3 naming sp_durable in 0.4 s; sp_durable_copy and elsewhere ALLOWED
R2A2: F1 resolved (C1), F2 resolved (A24), F3 prevented by C3 (cause still INFERRED), F4 and F5 unchanged by design (notes, outside C1-C4)
findings: 0 DEFECT, 0 CONCERN, 8 NOTE (tool hard-codes the two key fields; see_also targets outside the extract 0-4 per part; lemma:<form> rows not keyed by a part's words; stale "10.8 to 17.7 MB"; my brief pinned no baseline; real-plan digests not reproducible here; FIXUP not rendered; C4 runs whatever shared check is on disk)
not checked: extract sha256 under the real plan (bytes equal R2R's ten figures; the plan is not my input); L2/L1F/PB/PB2 line-level differences (digests differ as C1 requires; cause from the static diff, INFERRED)
e19: I ran no listing and no glob, no recursive search; two wait loops grepped my own harness output file by exact path
writes: only in OUT; no git, receipt, registry or ledger; nothing under SP\Rom opened; no network
