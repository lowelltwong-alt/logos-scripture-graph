# Lane H1 (rom_review_tooling_h1_a1#e1, claude-opus-5-5, grader_fallback OW-25): review harness under the V1 validator
Result: the harness passes with V1's tools: 139/139 arms in my mirror. V1's validator test with D2: 95/95.
Inputs: 79 pinned digests MATCH (ledger exact, no prefix case). Record run: installed harness on installed tools 124/126
(fails: the two lexical-slot arms of point 6, refused for the missing rom_lemma.v1.jsonl).
D2: find count 1, after-digest ac5eb9b7... equals V1C1's; plus an H1 docstring paragraph -> 7a2c3e8c316b5e6baa7a9640b16e7c92d81619cd795a286592418e159404af4e.
Harness (from the installed a4612793, not V1's copy, whose build_launch/_launch_message_check pins are stale) -> 0a9adb6cb995ca60137f7d60b8f3c9698b985c8885568bf9a9e98fdfa124081c.
Pins: validator 7a2c3e8c316b5e6baa7a9640b16e7c92d81619cd795a286592418e159404af4e, ngram7 20d65fa3..., new entry for V1's test ebd03103...; every other pin unchanged.
Arms 126 -> 139; none deleted, none on the old validator. Renamed with "(synthetic part)": PBB's ruling applied on W6..W9,
PB2's ACCEPT_WITH_CORRECTIONS on W1 and its no-op re-run. New: 9 GREEN-before-use arms (W1..W9 synthetic parts),
2 real-row arms (PB path on W2: RED (C1); PB2 path on W1: RED (A-1); both stage validator), 1 nothing-accepted arm,
1 arm that the installed builder is still refused by the lexical check.
Synthetic parts: built at run time in the harness mirror (<mirror>/_synthetic/) from the plan's parents of each part, the
declared C1 form at cal parent starts, attribution.greek read from the inventory, once per row; digests in report.json.
The unchanged applier sees one only while it runs (swapped in at the mirror's Rom/writer/<P>_rows.jsonl, real rows put
back and checked at their pin). The FIXUP W1 fixture returns the synthetic W1 part; chain_rest's PB on W2..W5 uses them.
Real-row arms run in a second mirror inside the first, because each part has one installed ruling and BB needs all nine.
Point 6: fixture products at the installed LEXICAL_PINS paths, re-digested in a builder copy only; both arms again hit
their intended refusal (lens_L1_W2 / lens_L2_W1 not installed). The real products were never copied.
Finding: the new lexical-check arm's evidence is 'rom_lemma.v1.jsonl is at 2623b2e0..., not its pin' (the fixture file at that
path), not 'is missing'; the refusal is the lexical check either way.
No row changed. Nothing written under SP. No git, receipt or registry. I ran no listing and no glob.
