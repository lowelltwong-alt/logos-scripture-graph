# LXA final message - heb_lexical_check_lxa_a1#e1 (claude-opus-5-5, grader_fallback OW-25)
Verdict: **fit_to_install**. Candidate `577ecdb6...`, source `15266549...`. All 21 pinned digests match.
DEFECTs by item: 1:0, 2:0, 3:0, 4:0, 5:0, 6:0, 7:0, 8:0, 9:0. Flags that do not block: 7 (F1-F7).
- Diff: 5 hunks, one ROW and four LINK. Undoing them gives the source byte for byte. The Rev and Rom rows are unchanged.
- Pins: `witness_sha256` hashes `SP/<Book>/<Book>_rp.txt` and `_sbl.txt` (lines 272-278). All six pins reproduce.
- LINK: K_AS_STRONG is REPORTED and K_AS_LEMMA_UNNUMBERED is INFERRED. I reached the same tiers from the manifest's definitions.
- F4: the new selftest check can pass on a wrong link (an unnumbered entry labelled K_AS_STRONG). The candidate does not do this.
- For the install receipt: F1 and F2 (the tool and its manifest still carry Revelation's attempts and decision D1); F7 (list the three codes).
- F3: `link_test_result.v1.json` names no tool digest. F5: Hebrew items under the 5 inferred rows do not show that step. F6: wording.
Undecoded codes (5 tokens, all written UNRESOLVED, none guessed):
- COND-K, Heb 12:20, 1 token: declare. TEGMC's other -K codes disagree with each other.
- HEB, Heb 9:4, 13:21, 13:25, 3 tokens: declare. TEGMC line 8363 is `HEB | KJV`, which decodes nothing.
- N-APN-S, Heb 12:16, 1 token: declare. The only known -S is Superlative, which does not fit a noun.
Not verified: the Abbott-Smith counts (1044 entries, 5 inferred, 1054 rows); that file is not in my inputs.
lexical_review_lxa.json sha256 abe95a8db85312c4ce99bed12a99956c03822f78b2a4ab83a63f032d41f33a0e
I ran no listing and no glob. I ran no git and no pinned file, and wrote only in OUT.
