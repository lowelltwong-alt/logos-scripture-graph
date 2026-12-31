"""Lane T3: normalizer and suite edits over stage0 (pass-1 output), as (first, last, new, logic)."""

NORM = [
(2, 10, r'''"""normalize_greek_in_json.py - Acts (T3 port of Romans' port, itself from John's port, which came by way of the 1Cor
port from the predecessor's normalize_hebrew_in_json.py: its file walk, output line and --write path are kept; its
tiers are replaced by Greek ones modelled on greek_substrate/tools/normalize_greek_in_json.py).

Every Greek run (acts_lib.GREEK_RUN, at least MIN_LEN letters) in every string value at any depth of every row is
looked for in the two Greek witnesses, Acts_rp.txt and Acts_sbl.txt, the only files the tiers read: ok and fixed read
RP and then SBLGNT as printed, sbl_unsigned reads SBLGNT with its critical signs removed, and mention reads both
accent-stripped. Acts_web_clean.txt and Acts_web.usfm are refused as arguments and never read. Runs are word-bounded
at letter and mark edges (S1-07: acts_lib.bounded_in). Tiers, first match wins:''', None),
(26, 36, r'''A quote that carries critical signs is split at them by GREEK_RUN, and each side is judged alone. Acts is a Greek
book: there is no tier for a Hebrew reading layer (no Acts witness carries a Hebrew code point, MEASURED).
Acts (re-measured from the predecessor's double-bracket rule): no Acts witness carries a double bracket (MEASURED over
Acts_rp.txt, Acts_sbl.txt and Acts_web_clean.txt), so the bracket split that greek_lib.GREEK_RUN makes is inert here
and is kept as lineage. RP and SBLGNT differ at 689 verses (pmarks rp_sbl_differences, 19:40 compared as RP 19:40 +
19:41): a run from one of them may stand in one witness only, and it is ok from the witness that carries it (RP
first); --write supplies its NFC form, which is that witness's own bytes (witness letters are NFC, checked fail-closed
below): RP's when RP carries it, else SBLGNT's. SBLGNT does not print 24:7 (RP prints it from its separate file
ACT24.csv, merged by greek_lib) or 28:29: an RP run from either binds to RP alone, and --write supplies RP's bytes for
its NFD copy. SBLGNT prints the words RP numbers 19:41 at the end of its 19:40; each witness is searched as one text,
so a run of those words in SBLGNT's wording is ok from SBLGNT (found in its 19:40), and --write supplies SBLGNT's bytes.
Fail closed: a witness verse whose letters and marks are not NFC stops the run (punctuation singletons such as
GREEK ANO TELEIA are tolerated: letters_nfc) (status ERROR, exit 2); so does any argument naming a witness file (Acts_rp.txt,
Acts_sbl.txt, Acts_web_clean.txt or Acts_web.usfm, by case-folded name or by resolved path), refused before anything
is read, so --write can never touch a witness.''', None),
(55, 55, r'''from greek_lib import TONE  # noqa: E402   (importable once acts_lib has put greek_substrate/tools on the path)''', None),
(58, 58, r'''WITNESSES = ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm")   # Acts T3 logic change: the WEB source file too''',
 {"what": "WITNESSES adds Acts_web.usfm, so the WEB source file is refused by name or path like the three staged witnesses",
  "why": "the brief requires the normalizer to refuse every witness path, Acts_web.usfm included; the Romans list held three",
  "evidence": "test vectors r01/r02/r03 extended and r04 (Acts_web.usfm and ACTS_WEB.USFM refused, exit 2, nothing written)"}),
(70, 71, r'''    """NFC everywhere except a canonical-singleton punctuation code point (in Acts, GREEK ANO TELEIA, which NFC turns
    into MIDDLE DOT; it stands in one SBLGNT verse, 3:25, which the T3 test lists, and no Acts witness carries the
    predecessor's GREEK QUESTION MARK). Runs are letters, so it never sits inside one."""''',
 {"what": "none (docstring): the tolerated punctuation singleton re-measured for Acts", "why": "the Romans docstring named U+037E in three SBLGNT verses; no Acts witness carries it, and the one non-NFC Acts verse is SBLGNT 3:25 (GREEK ANO TELEIA)",
  "evidence": "measure_nfc.py: {'sbl 3:25': ['U+0387 Po GREEK ANO TELEIA'], letters_nfc true}; gen_spec.py u037e_verses []"}),
]

SUITE = [
(2, 2, r'''"""Tier-0 validator suite runner (m8-mesh-r3), Acts (T3 port; its lineage is the T3 note below). Orchestrator-run AND''', None),
(34, 45, r'''T3 port to Acts (acts_p0_toolport_t3_a1#e1), from Romans' port (rom_p0_toolport_t3_a1#e1), itself from John's port
(john_p0_toolport_t3_a1#e1) and the 1Cor port before it (cor_p0_toolport_t3_a1#e3); members and suppliers:
 citation_sweep        the citation_sweep lane's Acts port; absent until it lands, so it is a dead member and RED
                       under D1
 greek_normalize_dryrun normalize_greek_in_json.py, this lane (T3); counts ok/fixed/sbl_unsigned/mention, per file (D2)
 mark_symmetry         check_marks.py, this lane (T3)
 web_quotes, refs_mirror, universals, ngram7, cap_sweep, register, role_tokens, placeholders: installed in
                       Acts/tools by the T2 lane's adapter install
 language_zones        OUT OF SCOPE: acts_lib.language_of is Greek at all 1004 WEB verses, and each of the 9 offset
                       zones is at offset zero (WEB's empty markers 8:37, 15:34 and 24:7; SBLGNT's gaps at 24:7 and
                       28:29 and its renumbered 19:41; RP's separate-file 24:7 and its differing 24:6 and 24:8): no
                       language change and no WEB/RP renumbering; each zone is checked per ref by refs_mirror and
                       role_tokens, and check_brief_vs_suite.py declares language_zones out of scope for Acts''', None),
(62, 62, r'''    # K2-D6: -B, so a member that imports acts_lib writes no __pycache__ into Acts/tools or greek_substrate/tools''', None),
]
