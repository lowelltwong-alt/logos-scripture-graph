# Acts Phase 0 lane K2 (toolkit review, code): final

- attempt acts_toolkit_review_k2_a1, execution acts_toolkit_review_k2_a1#e1, claude-opus-5-5 (OW-25 grader_fallback)
- verdict: not_fit (8 DEFECTs stand; every one carries an exact correction whose `find` occurs exactly once in TOOLKIT.md)
- DEFECTs by section: 1 tool table 4 (K2-D1, D2, D3, D7); 2 invocation and encoding 1 (D6); 3 selfcheck 1 (D4); 4 E-65 guard 2 (D5, D8); 5 rules naming tools 0; 6 provenance 0 more
- K2-D1: refs_mirror prints no flag_count, so it does not feed triage_flags (TF-2 worklists instead)
- K2-D2: W1 neighbour rule is RP/WEB only; an SBLGNT sign claim reads N only
- K2-D3: check_tiling clamps a span end past a chapter's last verse (28:30-40 passes)
- K2-D4: cross-book skip misses `Gal`; `Gal 1:15-2:14` is checked as Acts verses
- K2-D5: an E-65 exemption excuses every occurrence of its number in the string holding the context
- K2-D6: a sign-free SBLGNT quote that RP also carries is `ok`, not `sbl_unsigned`
- K2-D7: `--tools-dir` does not redirect the INSTALLED -B check or the brief-checker pair
- K2-D8: the floor's blind list omits bytes literals
- Confirmed: suite HARD set, write-site census (re-derived: same 10 writers, same lines), skeleton behaviour, selfcheck census = generator census
- toolkit_review_k2.json sha256: e47d72d8a8787184e6d38048f73cb39c0c775da5f87620cddf6fe2bd501803c9
- All 37 pinned digests matched. No pinned file was run; nothing was written outside OUT.
- E-19: I ran no listing and no glob (and no existence check or recursive search), on SP, on OUT or anywhere else.
