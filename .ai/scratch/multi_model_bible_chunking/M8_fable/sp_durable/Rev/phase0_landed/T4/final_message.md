# Lane T4 (rev_p0_toolkit_t4_a1#e1), claude-opus-5-5, Opus build lane under OW-42 (Fable checks it)
Result: generator, selfcheck and TOOLKIT.md for Revelation ported from Romans and run in a byte-exact mirror.
- gen_toolkit_rev.py sha256 4aff85aeba316614a9c92cfe52fedae3c4619a282cf99b8af30e312a416a6229
- _toolkit_selfcheck.py sha256 a51b1b18f971df91ef272e4e9a8081c6d252e7443ac1f475c7c790041fd9a9fc
- TOOLKIT.md sha256 011fede68ceac7bd9a7ea63d7f9465b9cfb28c9153a7a537c88f3e2a312c0849 (367 lines; written by the generator in the mirror, copied here)
Inputs: 44/44 pinned digests match; mirror copies 39 files, all digests match.
Runs: generator 4 (1 crash on a formatting bug, then 3 clean, each rewriting only this lane's own output); selfcheck 5:
full RED (E-65 hits) -> full GREEN -> artifacts-only GREEN 146/146 (generator c44969aa9b9e) -> final full GREEN 173/173 -> broken copies.
Broken copies all exit 1: verse total -> totals pin; zone verse 12:18->12:19 -> zone pin + chapter:verse check;
Romans WEB total (read from Rom/verse_inventory.json) inserted -> E-65 floor pin.
E-65 floor (mirror, 1 predecessor source): blind spots measured, none fixed: below 100 (49 predecessor numbers dropped),
true-Revelation-figure (0 collisions here; blind by construction), non-integers (NUM and _ints see none).
Findings: F1 pmarks 'Every ref is WEB' vs Rev.12.18 in two lists; F2 rev_lib docstring's skeleton-quote clause vs
citation_sweep's tier rule; F3 token NU absent from citation_sweep (CROSS cannot catch it); F4 RP has 0 U+037E but 9 U+003B,
SBLGNT 1 U+037E (15:4). No artifact contradicted a fact the generator states: no hard stop.
Deviation: Rom/tools/TOOLKIT.md (pinned, read in ranges) was also copied into the mirror as the one readable E-65
predecessor source; the other 36 predecessor JSON files and John's toolkit are declared --absent-ok in mirror runs.
E-67: the generator scans every tool's syntax tree for write and subprocess sites and refuses on an undescribed count.
Fix-up lane: tool facts (usage, flags, status words, REFUSED text, write sites, seam sentences) are read at run time.
E-19: I ran no listing and no glob, no recursive search and no existence check; every file was opened by exact path.
No git, no receipts, no registry; nothing written outside OUT. Details: report.json.
