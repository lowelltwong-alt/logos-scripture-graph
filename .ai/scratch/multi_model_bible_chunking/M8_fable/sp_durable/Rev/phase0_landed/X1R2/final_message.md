# Lane X1R2 (rev_lexical_revise_x1r2_a1#e1, Opus revision, round 2 of 2): final message

- Inputs: brief and contract digests equal; all 26 pinned inputs equal disk (MEASURED); every staged file of both receipts (65) equals its receipt in both selftests.
- Made all eight changes S1-S8 in the byte copy of X1R's tool (not_made empty). Tool sha256 269d7aec2138c8338ea707d242423ff01149b898590b1ff91e852be5bb63ce52.
- S1: the 20 upper-case lettered items (19 numbers) are RESOLVED, REPORTED by K_HEB_USTRONG_TBESH and store 43 TBESH rows from the uStrong column (per item 1 to 6, as X1RB measured); exactly one row per item has dstrong_id_equals_named true; X1's stored row is among them for 18 of 18; coverage K_HEB_STRONG 1411, K_HEB_USTRONG_TBESH 20.
- S2: letter_not_in_tbesh occurs 0 times in both products and the manifest; no_tbesh_row 0; letter_in_no_tbesh_estrong_or_ustrong 0.
- S3: all 1595 lexical_index elements carry link; the 60 under lettered keys are INFERRED by K_HEB_LEXINDEX_DIGITS; distinct key-entry pairs: upper no_aug 17, upper other_letter 4, lower same_letter 17, lower other_letter 19; xref_aug re-derived independently with ElementTree: 0 differ.
- S4: K_HEB_STRONG text corrected; two keys declared with inputs; manifest hebrew_bridge counts; one scope limit added.
- S5: 'lemma G0125' shows INFERRED beside the H4714G LexicalIndex and BDB entries; 0 lines give that key with K_HEB_STRONG; its 5 TBESH rows show key and dstrong_id_equals_named.
- S6: strict selftest FAIL on the undecoded-code check only (28 checks); declared selftest (HEB, N-NPM-S) PASS; the three new checks and the R14 walk pass.
- S7: new revision_record.json. It states that X1R's dStrong sentence was wrong (20 of 20 match a dStrong identifier). It lists every changed or added name by an AST diff. Measured X1R-unlisted names: X1RB's eight, plus the module docstring (difference recorded).
- S8: words byte-equal to X1R (18be8aac...); lemmas: 938 keys same, every non-hebrew field byte-equal; inside hebrew only the 20 items, their tbesh lists, link and the relabel under lettered keys differ. Two builds byte-equal.
- New digests: lemmas 7fb2192df755201e0cc2af46210706f0c7ecbf4f1d4a6ce9ee8f6516257c34b9, manifest bf17db1af23317930aea56dc67125849ba8329dd992f75c35c133aa7f8aa94af.
- Romans witness digests unchanged in BOOKS and the manifest, tier REPORTED (not verified; SP/Rom never opened).
- Found, not fixed: N1, the manifest's tiers.INFERRED wording does not name K_HEB_LEXINDEX_DIGITS (wording; not ordered by S4). N2, four latent Hebrew-bridge cases with 0 occurrences in Revelation that the Romans build must measure.
- Deviation: my first digest check wrote two scratch files of pinned digests to /tmp, outside OUT. I removed them in the next call.
- E-19: I ran no listing and no glob, no recursive search, no existence test. No git, no receipt, no registry or ledger write, nothing under SP or M8 written, no network, nothing under SP/Rom opened.
