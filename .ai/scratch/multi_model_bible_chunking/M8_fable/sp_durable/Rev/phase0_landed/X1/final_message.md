# Lane X1 (rev_lexical_build_x1_a1#e1, claude-opus-5-5): original-language layer, final message

- Inputs: brief, contract and all 11 pinned inputs equal disk; all 63 staged files equal the receipt (MEASURED). Authority checked at OW-36, OW-42 and OW-18.
- Built `lexical_layer.py` (stdlib only, sha256 45d0d64d...). One BOOKS table maps Rev to REV.csv / 87-Re-morphgnt.txt and Rom to ROM.csv / 66-Ro-morphgnt.txt. It was run for Rev only, and nothing under SP\Rom was opened.
- Products (deterministic, LF-only): rev_words.v1.jsonl, 19730 rows (rp 9897 + sbl 9833, every token aligned); rev_lemmas.v1.jsonl, 965 rows (932 Strong's keys + 33 unlinked SBLGNT lemmas); MANIFEST.v1.json.
- Alignment re-measured: it equals the orchestrator's pinned measurement on all 21 fields, with 0 differences (MEASURED).
- Selftest, strict: every check PASSES except one. That check FAILS on set A codes HEB and N-NPM-S (18 tokens), for which no staged file has a decode key. With `--accept-undecoded HEB --accept-undecoded N-NPM-S` the result is PASS, and the verdict lists both declarations. Two builds give identical bytes, and every stored lexicon entry equals its source bytes.
- Coverage (MEASURED). Lemma: rp 9897/9897, sbl 9833/9833. Strong's: rp 9897/9897, sbl 9748/9833 (85 tokens UNRESOLVED). Abbott-Smith, TBESG and LSJ entries: 932/932 Strong's rows. Hebrew named items: 2794 resolved and 262 UNRESOLVED (169 no match, 88 ambiguous, 5 where two keys disagree).
- FINDING, tier: no staged file documents MorphGNT's parse codes. The set B decode is a table I transcribed, labelled ASSUMED (the brief names only three tiers). Corroboration (MEASURED, 3159 identical-token pairs) found values present on both sides and unequal at: case 1, number 1, gender 4, voice 5, tense 0, mood 0, person 0. The 130 part-of-speech differences come from the two schemes classifying words differently. Fable should rule on the tier, or the MorphGNT key should be staged.
- FINDING: the 3 adjectival `-S` codes are decoded by the declared suffix rule K_A_DECODE_TEGMC_SUFFIX (all words come from TEGMC).
- FINDING: `python -I` ignores PYTHONUTF8 (-I implies -E). I ran with `-X utf8`, and the tool reconfigures stdout itself.
- FINDING: Rom's witness digests are None in BOOKS, so the tool refuses Rom until the Romans lane pins them there (fail-closed by design).
- Licence note (INFERRED; a question for the owner): set B is recorded as CC BY-SA 3.0, so share-alike travels with every product field that carries set B data.
- Scope limits are stated in the manifest: no tagged Hebrew OT or LXX text (OT usage comes only through lexicon references), Moulton-Milligan UNAVAILABLE, and Hebrew links only from Abbott-Smith and TBESG.
- Sizes: words 16.3 MB, lemmas 29.2 MB. verse and lemma default to products beside the tool (or take --products).
- E-19: I ran no listing, no glob, no recursive search and no existence test. Every call named one exact file; directories were created only inside OUT.
- No git, no receipt, no registry or ledger write, nothing written outside OUT, no network.
- Full detail: report_x1.json; the efficiency deltas are delta_01.json and delta_02.json.
