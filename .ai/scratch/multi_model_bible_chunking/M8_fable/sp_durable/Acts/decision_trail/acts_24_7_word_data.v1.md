# Acts 24:7: why the original-language layer has no data for it, and how that was settled

Version 1, 2026-12-14. Written by the Acts orchestrator. This is about the word data only; no boundary rests on it yet,
because no Acts unit has been written.

## The problem
- RP prints 24:7 (13 words). SBLGNT has no such verse, and WEB keeps only an empty marker. (EXTRACTED: Acts_rp.txt,
  Acts_sbl.txt, Acts_web_clean.txt)
- RP prints it in a separate file, ACT24.csv. The parsed RP file the layer reads, ACT.csv, does not hold it. (MEASURED:
  the layer's selftest found 13 of 18684 RP words with no match, all in 24:7)
- The publisher has no parsed copy of ACT24 at the pinned commit 27a45ff1b7be: it appears only in two unparsed forms.
  (MEASURED: a listing of the whole upstream tree, names only, nothing downloaded)
- So the layer's selftest, which wants every RP word matched, could never pass for Acts.

## What was considered
1. Download a parsed copy. Not possible: none exists upstream.
2. Let the selftest ignore unmatched words. Not proposed: a real fault elsewhere would then pass unseen.
3. Leave the selftest failing and install by ruling alone. Put to the main session as the alternative.
4. A selftest-only option that names the one verse and is listed in the verdict. Recommended by the orchestrator, who did
   not build it at first because it went beyond Revelation's rule of changing only the tool's BOOKS rows.

## Who ruled, and the stated reason
The main session (local_f077ec81-ff5c-48f2-8473-8241f49e34e1), 2026-12-14, in a message to this session. TRANSCRIBED:

> Yes, build the selftest-only option --accept-unaligned for Acts 24:7, in Acts' copy only. Stopping to ask was right.
> The gap is a true fact about the source, and the layer already says UNRESOLVED, so the test should state it rather than
> hide it.

Its six limits: one named verse with its exact word count, failing on any other unmatched word, another count, or the
verse matching after all; no default and no wildcard; a verdict that prints the verse, the count and the reason and never
reads as a plain pass; arms that prove each failure; the writer brief and both readers' extracts say that 24:7 has no
lexical data and that a writer's own parsing there is INFERRED; both blind checks cover the option, and the install
receipt records the departure.

## What changed
- Tool: 538236585aa599e7da9e103580ec7f9f563bbe7bd35954b66e2bffb30164a537 ->
  7b03327665ad2c062fbc43ea9a1b19e0c9a55e6ee00d95385001d89a9bc5a2dd. The word data is byte-identical before and after.
- Evidence: lexical_port/PORT_RECORD.v2.json, lexical_port/accept_unaligned_cases.v1.json (13 cases, none wrong), and the
  scripts patch_accept_unaligned_acts.py and test_accept_unaligned_acts.py in p0_scripts/.

## Still open
- The layer's blind checks have not run, and the tool is a candidate, not installed.
- Any unit whose edge falls at or near 24:7 records its own reasons when it is written. How the plan treats the verse is
  in book_strategy_Acts.md; this record does not restate it.

## What would change it
A parsed copy of ACT24 published upstream: the verse would then match, the option would fail by design, and it should be
removed.
