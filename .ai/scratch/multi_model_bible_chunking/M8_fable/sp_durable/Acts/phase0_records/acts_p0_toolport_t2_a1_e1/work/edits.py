"""Lane T2 line-anchored edits over the adapter's pass-1 output (work/pass1_base). Each edit:
  (line, anchor, "sub", old_fragment|"*", new, logic)      one line; "*" = whole line; <<SELF>> = the original line
  (line, anchor, "block", end_line, new_text, logic)       lines line..end_line replaced
  (line, anchor, "keep", substring, why)
Witness text only through <<WEB|RP|SBL c:v [w]a:b>> / <<WEBLINE n a:b>> tokens (gen_spec.py resolves them)."""

TOOLS = [
    "check_web_quotes.py", "check_refs_mirror.py", "check_universals.py", "cap_sweep.py", "check_register.py",
    "check_role_tokens.py", "check_tiling.py", "check_placeholders.py", "check_brief_vs_suite.py", "ngram7.py",
    "_punct_boundary_sweep.py", "check_atomic_isolation.py", "sweep.py", "_audit_book_token_transform.py",
]

LIN = ("true lineage (history of where the line came from), not an Acts fact; re-read for Acts: the arm it names is "
       "book-neutral and works unchanged (or stays inert) on Acts rows")
LIN_ROM = ("true lineage of this Acts line: it names Romans (and the books before it) as the toolkit this tool was "
           "ported from (T2), not a Romans fact about Acts")
HEB = ("Hebrew-device vocabulary inherited through the campaign's shared clause-6/register vocabulary; re-read for "
       "Acts: inert on Greek rows (no Acts row can carry it truthfully); kept for parity with the other books' members")
GMASK = ("true lineage: the 1Cor port introduced the Greek-run mask; re-read for Acts: the mask is what the Acts tool "
         "does (Greek runs inside English prose; Acts' witnesses are Greek)")
IDENT = "'identity' here names the row-identity fields (decision_id ...), not the numbering claim"
MTQ = ("the 'MT n:m' qualifier arm is kept for parity: acts_lib's MT_* names are the RP face (API parity), offset "
       "zero, so an MT-qualified cite converts through mt_to_web_all to the same WEB numerals, and to none at RP's "
       "separate-file 24:7; no Acts row is expected to write it")
LV_BOUND = ("LAST_VERSE is acts_lib's highest WEB verse NUMBER per chapter (built from WEB_VERSES), used here only as "
            "a bound or a chapter end, never as membership or a count; every verse the line yields is a WEB verse "
            "or is filtered by WEB_VERSES")

EDITS = {}

# ------------------------------------------------------------------------------------------------ check_web_quotes
EDITS["check_web_quotes.py"] = [
    (2, "gloss-as-WEB detector), Romans.", "sub", "Romans.", "Acts."),
    (4, "ROM NOTE (T2 port from John)", "block", 11, r'''ACTS NOTE (T2 port from Romans): WEB and RP carry the same numbers in Acts
(offset zero), but a number is not always a verse: WEB prints 1004 verses, RP
1005 (24:7 only from its separate file ACT24.csv, merged by greek_lib) and
SBLGNT 1002 (no 24:7 or 28:29; the words of 19:41 close its 19:40). WEB's 8:37,
15:34 and 24:7 are empty footnote markers, not verses (WEB_EMPTY; acts_lib's
load_web_clean skips them, and no witness prints 8:37 or 15:34): a web: ref
there names no WEB verse and verifies nothing, and a widened neighbor steps over
the marker to the next printed verse (T2 logic changes in _web_pairs and widen,
which ask WEB_VERSES). No PSALM_RULES entry names an offset, so the
NEIGHBOR-ONLY WARN arm below is inert in Acts (there is no offset chapter); it
is kept for parity with the source toolkit, where offset zones made it live.
Every WEB check here reads Acts_web_clean.txt through acts_lib.load_verse_maps.''', True),
    (4, "ROM NOTE", "keep", "ACTS NOTE (T2 port from Romans)", LIN_ROM),
    (14, "web:Rom.C.V ref", "sub", "web:Rom.C.V", "web:Acts.C.V"),
    (18, "ezek_controlling", "keep", "(ezek_controlling_rulings_a1#e10 ruling TOOLFIX-5 (2); #e9 S2-15 (3))", LIN),
    (29, "E-15 ARMS", "keep", "E-15 ARMS (NEW for Jer and inherited by Ezek and Dan", LIN + " (the arms were introduced for Jer and reach Acts through Romans)"),
    (53, "(Romans has no such chapter)", "sub", "(Romans has no such chapter)", "(Acts has no such chapter)"),
    (67, "from acts_lib import (LAST_VERSE", "sub", "*",
     "from acts_lib import (PSALM_RULES, WEB_VERSES, expand_ref_token, load_verse_maps,", True),
    (117, "Vectors over one WEB verse", "block", 120, r'''    """Vectors over one WEB verse passed in directly (no verse-map lookup): WEB Acts 2:3, a verse inside its WEB
    paragraph (it opens none), sliced from Acts_web_clean.txt by the T2 port spec (ported: it replaces the
    predecessor's verse text; the run phrases below are sliced from it by code)."""'''),
    (121, "texts = [", "sub", "*", "    texts = ['<<WEB 2:3 :>>']"),
    (124, "the row argues that", "sub", "Now to him who is able to", "<<WEB 2:3 w0:6>>"),
    (127, "the gloss", "sub", "him who is", "<<WEB 2:3 w1:4>>"),
    (130, "the phrase", "sub", "to him who is able to", "<<WEB 2:3 w1:7>>"),
    (134, "as the text has it", "sub", "Now to him who is able to", "<<WEB 2:3 w0:6>>"),
    (140, "establish entirely", "sub", "Now to him who is able to establish", "<<WEB 2:3 w0:8>>"),
    (156, "Rom T2 logic change", "block", 159, r'''    """Acts T2 logic change: the verses of a web: ref that WEB prints. expand_ref_token returns a single token as
    written, so a ref at 8:37, 15:34 or 24:7 (WEB's empty footnote markers, not verses) would name a verse the WEB
    map lacks and crash the lookup, or be rescued by a widened neighbor; it now names no verse and verifies nothing.
    A chapter's highest verse number is not membership (the predecessor's 1..last test), so this asks WEB_VERSES."""
    return [(c, v) for c, v in expand_ref_token(r) if (c, v) in WEB_VERSES]''', True),
    (164, "v=0 handling below is inert in Romans", "block", 165, r'''    v=0 handling below is inert in Acts - Acts has NO title pseudo-verses (no verse-0 line in any witness
    file) and an Acts.N.0 ref names no verse in any witness; kept for tool parity.)"""'''),
    (169, "if v > 1:", "block", 176, r'''        if v >= 1:   # Acts T2 logic change: the previous WEB verse, stepping over an empty marker (8:37, 15:34, 24:7)
            prv = max((p for p in WEB_VERSES if p < (c, v)), default=None)
            if prv:
                out.add(prv)
        c, v = pairs[-1]
        out.add(min((p for p in WEB_VERSES if p > (c, v)), default=(c + 1, 1)))   # Acts T2: the next WEB verse
    valid = set(WEB_VERSES)   # Acts T2 logic change: a WEB verse, never an empty marker inside 1..last
    valid |= {(c, 0) for c, _v in WEB_VERSES}''', True),
    (223, "one-word WEB word near its ref", "sub", chr(92) + "u201cgrace" + chr(92) + "u201d (web:Acts.16.24)",
     chr(92) + "u201c<<WEB 28:31 w2:3>>" + chr(92) + "u201d (web:Acts.28.31)", True),
    (224, "second WEB paragraph inside 16:20", "sub", "inside 16:20 matches its verse (Acts, created)",
     "inside 9:19 matches its verse (ported from the predecessor's created case, re-pointed)", True),
    (224, "second WEB paragraph inside 16:20", "sub",
     chr(92) + "u201cThe grace of our Lord Jesus Christ be with you." + chr(92) + "u201d (web:Acts.16.20)",
     chr(92) + "u201c<<WEBLINE 466 2:>>" + chr(92) + "u201d (web:Acts.9.19)", True),
    (251, "[CWO-EZ-17]", "keep", "[CWO-EZ-17]", LIN),
    (331, "U-QUOTE-LABEL", "keep", "U-QUOTE-LABEL (dan_controlling_agent_rulings_E1", LIN),
    (412, '"rule") != "identity"', "keep", '"rule") != "identity"',
     "code, not prose: it compares against acts_lib.PSALM_RULES, whose every rule value is the string 'identity' "
     "(no chapter-level offset; API parity), so the arm stays inert in Acts; the string must match acts_lib. "
     "Acts' verse-level zones are handled by WEB_VERSES in _web_pairs and widen, not here"),
]

# ------------------------------------------------------------------------------------------------ check_refs_mirror
EDITS["check_refs_mirror.py"] = [
    (2, "every Romans verse", "sub", "every Romans verse", "every Acts verse"),
    (5, "ROM NOTE (T2 port from John)", "block", 13, r'''ACTS NOTE (T2 port from Romans): WEB and RP share one verse numbering in Acts
(offset zero, but with numbering zones: acts_lib, web_greek_offset_map.json), so
mt_to_web_all() returns the same numerals for an rp:-prefixed token, and nothing
for rp:24:7, which RP prints only from its separate file ACT24.csv. SBLGNT prints
1002 verses, with no 24:7 or 28:29 (SBL_ABSENT) and no 19:41, whose words close
its 19:40 (SBL_RENUMBERED), so an sbl: token at any of those contributes no verse.
WEB's 8:37, 15:34 and 24:7 are empty footnote markers, not verses: a bare or web:
token there contributes no verse either (T2 logic change, token_pairs_web, which
asks WEB_VERSES), as an rp: or sbl: one at 8:37 or 15:34 already did (no witness
prints them). Every OSIS pattern below refuses a token preceded by a word
character or a dot, so xActs.1.1 and .Acts.1.1 are never read as Acts, and English
prose naming the book ("the Acts of the Apostles") is not the OSIS form; a bare
C:V cite such as the "1:1" of "Acts 1:1" is read by the colon arm as WEB 1:1.
The witness-prefix-aware matching (rev-round e) and the''', True),
    (5, "ROM NOTE", "keep", "ACTS NOTE (T2 port from Romans)", LIN_ROM),
    (17, '"MT n:m"', "keep", "MT n:m", MTQ),
    (19, "bare Rom.C.V tokens", "sub", "bare Rom.C.V tokens", "bare Acts.C.V tokens"),
    (35, "MT 88:11-88:13", "keep", "MT 88:11-88:13", "lineage: the Psalms example that motivated rev-round (b); a historical example, not an Acts ref"),
    (43, "an unprefixed Rom.C.V token", "sub", "an unprefixed Rom.C.V token", "an unprefixed Acts.C.V token"),
    (57, "LAST_VERSE is built from", "sub", "LAST_VERSE is built from", "acts_lib's per-chapter verse counts are built from"),
    (71, "from acts_lib import (LAST_VERSE", "sub", "*",
     "from acts_lib import (LAST_VERSE, MT_LAST_VERSE, PSALM_RULES, RP_VERSES, WEB_VERSES, expand_ref_token,", True),
    (71, "from acts_lib import", "keep", "from acts_lib import (LAST_VERSE, MT_LAST_VERSE, PSALM_RULES, RP_VERSES, WEB_VERSES",
     "import line: " + LV_BOUND + "; RP_VERSES and WEB_VERSES are added for membership"),
    (77, "carried to Jer", "keep", "carried to Jer at Phase 0 per lesson b, inherited by Ezek and then Dan", LIN),
    (79, '"F1 Rom.1.1-Rom.1.32"', "sub", '"F1 Rom.1.1-Rom.1.32"', '"F1 Acts.1.1-Acts.1.26"'),
    (86, '"rp: Rom.x.y"', "sub", '"rp: Rom.x.y"', '"rp: Acts.x.y"'),
    (103, "paseq|selah", "keep", "paseq|selah", HEB + " (count-unit nouns: a numeral followed by one is a size, not a verse)"),
    (136, "if c1 not in LAST_VERSE", "sub", "*",
     "    if (c1, v1) not in WEB_VERSES:   # Acts T2 logic change: a bare C:V names a verse only where WEB prints one", True),
    (145, "if c2 not in LAST_VERSE", "keep", "if c2 not in LAST_VERSE or not (1 <= v2 <= LAST_VERSE[c2]) or (c2, v2) < (c1, v1):",
     "a range END is a bound: " + LV_BOUND),
    (150, "hi = v2 if c == c2 else LAST_VERSE[c]", "keep", "hi = v2 if c == c2 else LAST_VERSE[c]", LV_BOUND),
    (151, "out.update((c, v) for v in range(lo, hi + 1))", "sub", "out.update((c, v) for v in range(lo, hi + 1))",
     "out.update((c, v) for v in range(lo, hi + 1) if (c, v) in WEB_VERSES)   # Acts T2 logic change: no empty marker", True),
    (157, "exactly one WEB ref per RP verse in Romans", "sub", "*",
     "    (one WEB ref per RP verse in Acts - the offset-zero crosswalk - and none at 24:7, RP's separate-file verse).\"\"\""),
    (188, "paseq COUNT", "keep", "paseq COUNT", HEB),
    (222, '"rp:Rom.4.9, 4.14 and 4.17"', "sub", '"rp:Rom.4.9, 4.14 and 4.17"', '"rp:Acts.4.9, 4.14 and 4.17"'),
    (236, '"rp:Rom.4.9, 4.14"', "sub", '"rp:Rom.4.9, 4.14"', '"rp:Acts.4.9, 4.14"'),
    (236, "offset zero in Romans,", "sub", "offset zero in Romans,", "offset zero in Acts,"),
    (246, "# T2: SBLGNT prints no 14:24-26", "sub", "# T2: SBLGNT prints no 14:24-26", "# T2: SBLGNT prints no 24:7, 28:29 or 19:41"),
    (248, "space = MT_LAST_VERSE if is_greek else LAST_VERSE", "block", 249, r'''        space = RP_VERSES if is_greek else WEB_VERSES   # Acts T2 logic change: a printed verse, not 1..last
        if (c, v) not in space or (sbl_face and not sbl_prints(c, v)):''', True),
    (329, "if c in LAST_VERSE and 1 <= v <= LAST_VERSE[c]:", "sub", "if c in LAST_VERSE and 1 <= v <= LAST_VERSE[c]:",
     'if (c, v) in WEB_VERSES:   # Acts T2 logic change: "verse 37" in chapter 8 names no verse', True),
    (336, "# Rom T2 logic change", "block", 341, r'''        # Acts T2 logic change: a verse WEB does not print (8:37, 15:34, 24:7: empty footnote markers) names no
        # verse; a chapter's highest number is not membership, so this asks WEB_VERSES
        return [p for p in expand_ref_token(tok) if p in WEB_VERSES]
    # T2 logic change: an sbl: verse SBLGNT does not print (24:7, 28:29; 19:41, whose words close its 19:40) names
    # no verse, dropped first
    pairs = [p for p in expand_ref_token(tok, MT_LAST_VERSE) if face != "sbl" or sbl_prints(*p)]
    # mt_to_web_all: one WEB ref per RP verse in Acts (offset zero), none for RP's separate-file 24:7 or a verse no
    # witness prints
    return [w for c, v in pairs for w in mt_to_web_all(c, v)]''', True),
    (376, "binding for Ezekiel", "keep", "binding for Ezekiel and proposed to method section 17", LIN),
    (391, '"DISCLOSURE-paseq"', "keep", '"DISCLOSURE-paseq"', HEB + " (the role vocabulary is shared with check_role_tokens)"),
    (428, "the MT arm owns it", "keep", "the MT arm owns it", MTQ),
    (442, "if ch in LAST_VERSE and 1 <= v <= LAST_VERSE[ch]]", "sub", "if ch in LAST_VERSE and 1 <= v <= LAST_VERSE[ch]],",
     "if (ch, v) in WEB_VERSES],   # Acts T2 logic change: a printed WEB verse", True),
    (578, '("web:Rom.4.1 = rp:Rom.4.1")', "sub", '("web:Rom.4.1 = rp:Rom.4.1")', '("web:Acts.4.1 = rp:Acts.4.1")'),
    (580, '"rp: Rom.4.6"', "sub", '"rp: Rom.4.6"', '"rp: Acts.4.6"'),
    (583, "non-identity psalm", "keep", "non-identity psalm", LIN + " (the Psalms offset hazard that rev-round (e) closed)"),
    (612, "out.add((c0, v0 - 1)", "block", 613, r'''    out.add(_prev_verse(c0, v0) or (c0 - 1, 0))   # Acts T2 logic change: the WEB verse before, past an empty marker
    out.add(_next_verse(c1, v1) or (c1 + 1, 1))   # Acts T2 logic change: the WEB verse after, past an empty marker''', True),
    (639, "return (ch, vs - 1)", "sub", "return (ch, vs - 1)",
     "return (ch, vs - 1) if (ch, vs - 1) in WEB_VERSES else _prev_verse(ch, vs - 1)   # Acts T2 logic change", True),
    (640, "return (ch - 1, LAST_VERSE[ch - 1])", "keep", "return (ch - 1, LAST_VERSE[ch - 1]) if (ch - 1) in LAST_VERSE else None",
     "the previous chapter's highest WEB verse number is a WEB verse (acts_lib builds LAST_VERSE from WEB_VERSES)"),
    (645, "if vs < LAST_VERSE.get(ch, 0):", "keep", "if vs < LAST_VERSE.get(ch, 0):", LV_BOUND),
    (646, "return (ch, vs + 1)", "sub", "return (ch, vs + 1)",
     "return (ch, vs + 1) if (ch, vs + 1) in WEB_VERSES else _next_verse(ch, vs + 1)   # Acts T2 logic change", True),
    (647, "return (ch + 1, 1) if (ch + 1) in LAST_VERSE else None", "keep", "return (ch + 1, 1) if (ch + 1) in LAST_VERSE else None",
     "LAST_VERSE's keys are Acts' 28 chapters, and verse 1 of each is a WEB verse"),
    (683, "span = {(11, 24), (11, 25), (11, 33)}", "sub", "(11, 33)}", "(11, 28)}   # Acts (ported, re-pointed): Acts 11 ends at 30", True),
    (686, "and adds both seam verses", "sub", "(11, 34)", "(11, 29)", True),
    (691, "(10, LAST_VERSE[10]) in w", "keep", "LAST_VERSE[10]",
     "selftest vector: LAST_VERSE[10] is chapter 10's highest WEB number (48), a WEB verse, which is what the chapter-boundary case needs"),
    (702, "last_ch = max(LAST_VERSE)", "keep", "last_ch = max(LAST_VERSE)", "selftest vector: the last chapter (28)"),
    (703, "LAST_VERSE[last_ch]", "keep", "LAST_VERSE[last_ch]",
     "selftest vector: the book's last verse, 28:31, the highest WEB number of chapter 28"),
    (710, 'w == set() and d["resolved"] is False))', "sub", "*", r'''<<SELF>>
    # Acts (created): the seam steps over an empty WEB marker (8:37, 24:7), and a chapter with an interior gap
    # (chapter 8: 39 WEB verses, numbered to 40) closes at its highest number
    w, d = a4_window({(8, 38), (8, 39)})
    cases.append(("Acts: a span opening at 8:38 finds its onset seam at 8:36, past the empty marker 8:37",
                  d["onset_seam"] == "Acts.8.36" and (8, 37) not in w))
    w, d = a4_window({(24, 5), (24, 6)})
    cases.append(("Acts: a span closing at 24:6 finds its close seam at 24:8, past the empty marker 24:7",
                  d["close_seam"] == "Acts.24.8"))
    w, d = a4_window({(8, 40)})
    cases.append(("Acts: 8:40 closes chapter 8 (its count is 39), so its close seam is 9:1",
                  d["close_seam"] == "Acts.9.1"))''', True),
    (771, "Rom (ported from John, re-pointed; RP offset zero)", "sub", "Rom (ported from John, re-pointed; RP offset zero)",
     "Acts (ported from Romans, token-swapped; RP offset zero)"),
    (771, "the dotted continuation", "keep", "Acts (ported from Romans, token-swapped", LIN_ROM),
    (789, "Rom (ported from John's created T2 fixtures", "block", 791, r'''    # ---- ported from Romans' T2 fixtures (re-pointed from John's created ones), re-pointed for Acts: a token
    # preceded by a word character (xActs) or a dot (.Acts) is never read as Acts, English prose naming the book is
    # no OSIS token, and an sbl: token at a verse SBLGNT does not print (28:29; 24:7; 19:41, whose words close its
    # 19:40) contributes no verse, on the prose side or the refs side''', True),
    (789, "Rom (ported", "keep", "ported from Romans' T2 fixtures (re-pointed from John's created ones)", LIN_ROM),
    (793, "compare Romans.4.7", "sub", "*",
     '             "rationale": "compare the Acts of the Apostles 4.7 and xActs.1.5 and web:xActs.4.8, 4.9 and .Acts.4.10"}', True),
    (794, "T2: a Romans.C.V or xRom.C.V token", "sub", "*",
     '    cases.append(("T2 (ported): English prose naming the book, an xActs.C.V or .Acts.C.V token, plain or prefixed, and its dotted continuation are not Acts citations",', True),
    (796, "web:xRom.4.9", "sub", "web:xRom.4.9", "web:xActs.4.9", True),
    (798, "a web:xRom refs entry", "sub", "a web:xRom refs entry", "a web:xActs refs entry"),
    (802, 'row_s = {"decision_id": "FIXTURE-S"', "block", 816, r'''    row_s = {"decision_id": "FIXTURE-S", "span": "Acts.28.25-Acts.28.31", "boundary_evidence_refs": ["sbl:Acts.28.29"],
             "rationale": "the argued verse web:Acts.28.29"}
    cases.append(("T2 (ported, re-pointed): an sbl: refs entry at 28:29, a verse SBLGNT does not print, mirrors nothing",
                  len(analyze_row(row_s, "fixture")["items"]) == 1))
    cases.append(("T2 control: rp:Acts.28.29 mirrors web:Acts.28.29 (RP prints 28:29; offset zero)",
                  len(analyze_row(dict(row_s, boundary_evidence_refs=["rp:Acts.28.29"]), "fixture")["items"]) == 0))
    row_p = {"decision_id": "FIXTURE-P", "span": "Acts.28.25-Acts.28.31", "boundary_evidence_refs": [],
             "rationale": "the argued verse sbl:Acts.28.29"}
    cases.append(("T2 (ported, re-pointed): an sbl: prose token at 28:29 names no verse, so it is not a citation",
                  analyze_row(row_p, "fixture")["citations_read"] == 0))
    row_dx = {"decision_id": "FIXTURE-DX", "span": "Acts.19.35-Acts.19.41", "boundary_evidence_refs": ["web:Acts.19.41"],
              "rationale": "the closing verse at web:Acts.19.41"}
    rdx = analyze_row(row_dx, "fixture")
    cases.append(("Acts (re-pointed from the predecessor's zone case): 19:41, printed by SBLGNT inside its 19:40, is read and mirrored on the WEB face as any other WEB verse",
                  rdx["citations_read"] == 1 and len(rdx["items"]) == 0))
    # ---- Acts (created): the empty WEB markers and RP's separate-file verse name no WEB verse
    row_m = {"decision_id": "FIXTURE-M", "span": "Acts.8.36-Acts.8.40", "boundary_evidence_refs": [],
             "rationale": "compare Acts.8.37, web:Acts.8.37, rp:Acts.8.37 and verse 37"}
    cases.append(("Acts: 8:37, bare, web:, rp: or as 'verse 37', is no witness's verse and is not a citation",
                  analyze_row(row_m, "fixture")["citations_read"] == 0))
    row_r = {"decision_id": "FIXTURE-R", "span": "Acts.24.5-Acts.24.9", "boundary_evidence_refs": ["rp:Acts.24.7"],
             "rationale": "the argued verse web:Acts.24.6"}
    cases.append(("Acts: rp:Acts.24.7 (RP's separate-file verse) maps to no WEB verse, so it mirrors nothing",
                  len(analyze_row(row_r, "fixture")["items"]) == 1))
    row_r2 = {"decision_id": "FIXTURE-R2", "span": "Acts.24.5-Acts.24.9", "boundary_evidence_refs": [],
              "rationale": "compare rp:Acts.24.7, web:Acts.24.7 and Acts.24.7"}
    cases.append(("Acts: 24:7 in prose, rp:, web: or unprefixed, contributes no WEB verse, so it is not a citation",
                  analyze_row(row_r2, "fixture")["citations_read"] == 0))
    row_n = {"decision_id": "FIXTURE-N", "span": "Acts.19.35-Acts.19.41", "boundary_evidence_refs": ["web:Acts.19.40"],
             "rationale": "the argued verses sbl:Acts.19.40 and sbl:Acts.19.41"}
    rn = analyze_row(row_n, "fixture")
    cases.append(("Acts: an sbl: token at 19:40 is a citation of WEB 19:40 (mirrored); one at 19:41 names no verse",
                  rn["citations_read"] == 1 and len(rn["items"]) == 0))''', True),
    (802, "row_s", "keep", '"boundary_evidence_refs": ["sbl:Acts.28.29"]',
     "a deliberate negative fixture: SBLGNT prints no 28:29 and the case asserts the sbl: entry mirrors nothing"),
    (802, "row_s", "keep", '"the argued verse sbl:Acts.28.29"',
     "a deliberate negative fixture: SBLGNT prints no 28:29 and the case asserts the sbl: token names no verse"),
    (802, "row_s", "keep", '"compare Acts.8.37, web:Acts.8.37, rp:Acts.8.37 and verse 37"',
     "a deliberate negative fixture (created): no witness prints 8:37 and the case asserts none of these is a citation"),
    (802, "row_s", "keep", '"compare rp:Acts.24.7, web:Acts.24.7 and Acts.24.7"',
     "a deliberate negative fixture (created): WEB prints only an empty marker at 24:7 and RP's separate-file 24:7 maps to no WEB verse"),
    (802, "row_s", "keep", '"the argued verses sbl:Acts.19.40 and sbl:Acts.19.41"',
     "a deliberate fixture (created): SBLGNT has no 19:41 (its words close its 19:40), so only the 19:40 token is a citation"),
]

# ------------------------------------------------------------------------------------------------ check_universals
EDITS["check_universals.py"] = [
    (2, "(Romans; lexicon WIDENED", "sub", "(Romans; lexicon", "(Acts; lexicon"),
    (18, "TF-3 (john_controlling", "keep", "TF-3 (john_controlling_rulings_r1_a1#e1, S1-11)", LIN + " (TF-3 was ruled on John's rows; the two narrow changes are book-neutral)"),
    (31, "(Rom.C.V,", "sub", "(Rom.C.V,", "(Acts.C.V,"),
    (45, "E-16 PATCH", "keep", "E-16 PATCH (NEW for Jer and inherited by Ezek and Dan", LIN),
    (67, "1Cor logic change (T2)", "keep", "1Cor logic change (T2): a Greek run is masked", GMASK),
    (139, "S1-08 (a)", "keep", "S1-08 (a) (dan_controlling_agent_rulings_E1)", LIN),
    (159, "(Rom.3.1,", "sub", "(Rom.3.1,", "(Acts.3.1,"),
]

# ------------------------------------------------------------------------------------------------ cap_sweep
EDITS["cap_sweep.py"] = [
    (2, "confidence-cap sweep, Romans", "sub", "sweep, Romans -", "sweep, Acts -"),
    (25, "from acts_lib import LAST_VERSE", "sub", "*", "from acts_lib import LAST_VERSE, VERSE_COUNT", True),
    (25, "from acts_lib import", "keep", "from acts_lib import LAST_VERSE, VERSE_COUNT",
     "import line: LAST_VERSE (the highest WEB verse NUMBER) still ends a whole-chapter span; VERSE_COUNT (the WEB "
     "verse COUNT) is the number a cap disclosure cites; they differ in chapters 8, 15 and 24"),
    (42, "assert len(LAST_VERSE) == 16", "block", 43, r'''    assert len(VERSE_COUNT) == 28 and sum(VERSE_COUNT.values()) == 1004 and set(LAST_VERSE) == set(VERSE_COUNT), \
        (len(VERSE_COUNT), sum(VERSE_COUNT.values()))   # Acts T2 logic change: 28 chapters, 1004 WEB verses''', True),
    (42, "assert", "keep", "assert len(VERSE_COUNT) == 28 and sum(VERSE_COUNT.values()) == 1004",
     "the measured Acts WEB face (verse_inventory.json: 28 chapters, 1004 verses); a count, so VERSE_COUNT, not LAST_VERSE"),
    (42, "assert", "keep", "(len(VERSE_COUNT), sum(VERSE_COUNT.values()))   # Acts T2", "the assertion's message (see the line above)"),
    (59, "v2 == LAST_VERSE.get(c1, -1)", "keep", "v2 == LAST_VERSE.get(c1, -1)",
     "a whole chapter runs from verse 1 to the chapter's highest WEB verse NUMBER (8:1-40, not 8:1-39), so LAST_VERSE, a number, is right here"),
    (69, "has_count = str(LAST_VERSE[c1]) in prose", "sub", "*",
     "        has_count = str(VERSE_COUNT[c1]) in prose   # Acts T2 logic change: the WEB verse COUNT (39 in chapter 8), not the last number", True),
    (69, "has_count", "keep", "has_count = str(VERSE_COUNT[c1]) in prose",
     "the disclosure heuristic asks for the chapter's verse COUNT (the docstring's rule); in Romans LAST_VERSE was that count, in Acts VERSE_COUNT is"),
]

# ------------------------------------------------------------------------------------------------ check_register
EDITS["check_register.py"] = [
    (2, "Register sweep, Romans -", "sub", "Register sweep, Romans -", "Register sweep, Acts -"),
    (10, "TOOLFIX-5 (ezek", "keep", "TOOLFIX-5 (ezek_controlling_rulings_a1#e10 ruling TOOLFIX-5)", LIN),
    (14, "Identity fields (decision_id", "keep", "Identity fields (decision_id", IDENT),
    (22, "TF-1 (john", "keep", "TF-1 (john_controlling_rulings_r1_a1#e1, S1-03 and CWO-JOHN-01)", LIN + " (TF-1 was ruled on John's rows; the predicate is book-neutral)"),
    (46, "1Cor logic change (T2)", "keep", "1Cor logic change (T2): a Greek run is masked", GMASK),
    (52, "# TOOLFIX-5 (ezek", "keep", "# TOOLFIX-5 (ezek_controlling_rulings_a1#e10 ruling TOOLFIX-5 (1))", LIN),
    (87, "S1-05 (ezek", "keep", "S1-05 (ezek_controlling_rulings_a1#e4", LIN),
    (89, "REG-TF2-1", "keep", "REG-TF2-1 (ezek_controlling_rulings_a1#e5)", LIN),
    (98, r"\bRom_rp\w*", "sub", r"\bRom_rp\w*|\bRom_sbl\w*|\bRom_web\w*", r"\bActs_rp\w*|\bActs_sbl\w*|\bActs_web\w*", True),
    (119, "(?:marks|kq|paseq)", "keep", "(?:marks|kq|paseq)", HEB),
    (136, "copied from ezek", "keep", "copied from ezek_controlling_rulings_a1#e10 corpus_wide_orders", LIN),
    (142, "launch_assignment_staged_actor", "keep", '"launch_assignment_staged_actor": re.compile(',
     "a CWO-EZ-22 arm copied verbatim from the Ezekiel ruling (TOOLFIX-5 (2)); the flagged word is inside the verbatim predicate, which is book-neutral register vocabulary"),
    (145, "OSS_CLASSES", "keep", 'OSS_CLASSES = {"oss_parashah_key"', HEB),
    (146, "# TF-1 (a): CWO-JOHN-01", "keep", "# TF-1 (a): CWO-JOHN-01, verbatim from the ruling", LIN),
    (183, "identity fields are never yielded", "keep", "identity fields are never yielded", IDENT),
    (226, "each identity exemption stays GREEN", "keep", "each identity exemption stays GREEN", IDENT),
    (257, "oss_parashah_key", "keep", '("oss_parashah_key", row(observed_substrate_signals=["closure.pe"]))', HEB + "; the fixture proves the inherited arm still fires"),
    (297, "TF-4 (john", "keep", "TF-4 (john_controlling_rulings_r2_a1#e1 S2-05)", LIN),
    (298, "CWO-JOHN-01 predicate verbatim", "keep", "the arm is the CWO-JOHN-01 predicate verbatim", LIN),
]

# ------------------------------------------------------------------------------------------------ check_role_tokens
EDITS["check_role_tokens.py"] = [
    (22, "The zone is read from rom_lib's", "block", 25, r'''is counted, not derived, and its other face is not re-derived by arithmetic. The zone is read from acts_lib's
crosswalk over each face's printed verses, never typed: Acts is offset zero between WEB and RP, so the WEB zone is
empty and the RP zone is {24:7}, which RP prints only from its separate file and which has no WEB verse. SBLGNT's
lack of 24:7 and 28:29, and its 19:41 (whose words close its 19:40), are checked per entry, and a web: or rp: ref
its face does not print (WEB's empty markers 8:37, 15:34 and 24:7; RP's 8:37 and 15:34) names no verse and is
flagged. Neighbor verses step over an empty marker, and a chapter's last verse is its highest WEB number, not the
verse_inventory count (T2 logic changes).''', True),
    (37, "from acts_lib import LAST_VERSE", "sub", "*",
     "from acts_lib import RP_VERSES, WEB_VERSES, mt_to_web, sbl_prints, web_to_mt  # noqa: E402", True),
    (40, '"DISCLOSURE-paseq"', "keep", '"DISCLOSURE-paseq"', HEB),
    (44, "DEVICE_WORD = re.compile", "keep", 'DEVICE_WORD = re.compile(r"samekh|petuchah|setumah', HEB),
    (45, "dateline|son of man", "keep", 'r"dateline|son of man|transport|paseq|ketiv|qere', HEB),
    (51, "ZONE_WEB = ", "block", 52, r'''ZONE_WEB = {(c, v) for (c, v) in WEB_VERSES if web_to_mt(c, v) != (c, v)}   # Acts T2 logic change: printed verses
ZONE_MT = {(c, v) for (c, v) in RP_VERSES if mt_to_web(c, v) != (c, v)}     # only; Acts: {} and {(24, 7)}''', True),
    (65, "def prev_v(c, v):", "block", 70, r'''def prev_v(c, v):
    # Acts T2 logic change: the previous WEB verse. CH holds verse_inventory COUNTS, which are not last verse numbers
    # in chapters 8, 15 and 24 (39/40, 40/41, 26/27), and an empty WEB marker (8:37, 15:34, 24:7) is no verse.
    return max((p for p in WEB_VERSES if p < (c, v)), default=None)


def next_v(c, v):
    # Acts T2 logic change: the next WEB verse (see prev_v)
    return min((p for p in WEB_VERSES if p > (c, v)), default=None)''', True),
    (95, "# T2 logic change: SBLGNT prints no 14:24-26", "sub", "# T2 logic change: SBLGNT prints no 14:24-26",
     "# T2 logic change: SBLGNT prints no 24:7, 28:29 or 19:41"),
    (96, "(SBL_ABSENT)", "sub", "(SBL_ABSENT)", "(SBL_ABSENT, or 19:41, whose words close SBLGNT 19:40)"),
    (100, "and not 1 <= int(x[2])", "block", 102, r'''                        and (int(x[1]), int(x[2])) not in (WEB_VERSES if x[0] == "web" else RP_VERSES)]
            if face_bad:                                  # Acts T2 logic change: WEB prints no 8:37, 15:34, 24:7
                f("a %s: ref names no verse on its face (WEB's 8:37, 15:34 and 24:7 are empty footnote markers; no witness prints 8:37 or 15:34)" % face_bad[0][0])''', True),
    (196, "rp:Acts.8.39 [WARRANT-onset:far]", "sub", "rp:Acts.8.39 [WARRANT-onset:far]", "rp:Acts.8.40 [WARRANT-onset:far]", True),
    (197, "shaped as Ezek rows", "sub", "refs carried by the John port's token swap, each checked against Romans verse counts, ported",
     "refs carried by the John and Romans ports' token swaps, each re-checked against Acts' WEB verses, ported"),
    (197, "shaped as Ezek rows", "keep", "shaped as Ezek rows P03-011, P01-006, P03-012",
     LIN + "; the refs on these fixtures were re-checked against acts_lib.WEB_VERSES (none touches a chapter end or a zone)"),
    (207, "# Rom (ported from John, logic change)", "sub", "*",
     "    # Acts (ported from Romans, logic change): offset zero, and no ref here lies in a numbering zone, so none is counted"),
    (207, "# Rom (ported", "keep", "# Acts (ported from Romans, logic change)", LIN_ROM),
    (214, "the crosswalk derives an empty zone on each face", "sub",
     '("Acts offset zero: the crosswalk derives an empty zone on each face", len(ZONE_WEB) == 0 == len(ZONE_MT))',
     '''("Acts: the crosswalk derives an empty WEB zone and an RP zone of exactly 24:7, RP's separate-file verse", len(ZONE_WEB) == 0 and ZONE_MT == {(24, 7)})''', True),
    (215, "# Rom (re-pointed from John's created T2 fixture", "block", 222, r'''    # Acts (re-pointed from the predecessor's T2 fixture, logic change): SBLGNT prints no 28:29, so an sbl: entry at
    # 28:29 names no verse on its face
    sbl_row = {"decision_id": "S", "span": "Acts.28.25-Acts.28.31", "boundary_evidence_refs": [
        "sbl:Acts.28.29 [WARRANT-absence] planted: SBLGNT prints no 28:29",
        "rp:Acts.28.29 [WARRANT-absence] the RP face prints 28:29"]}
    s_flags, _ = check_rows([sbl_row], "pre")
    zone_cases.append(("T2 (re-pointed): an sbl: entry at 28:29 is flagged and its rp: twin is not",
                       len(s_flags) == 1 and s_flags[0]["entry"].startswith("sbl:")))
    # Acts (created, logic change): the empty WEB markers, SBLGNT's renumbered 19:41 and RP's separate-file 24:7
    face_row = {"decision_id": "F", "span": "Acts.24.8-Acts.24.12", "boundary_evidence_refs": [
        "web:Acts.24.7 [WARRANT-absence] planted: WEB prints only an empty marker at 24:7",
        "rp:Acts.8.37 [WARRANT-absence] planted: no witness prints 8:37",
        "sbl:Acts.19.41 [WARRANT-absence] planted: SBLGNT has no 19:41",
        "sbl:Acts.19.40 [WARRANT-absence] SBLGNT prints 19:40",
        "rp:Acts.24.7 [WARRANT-onset:far] RP prints 24:7 from its separate file: no WEB verse, so a zone entry"]}
    fz_flags, fz_counts = check_rows([face_row], "pre")
    zone_cases.append(("T2 (created): web 24:7, rp 8:37 and sbl 19:41 are flagged, sbl 19:40 is not, rp 24:7 is a zone entry",
                       sorted(x["entry"].split(" ")[0] for x in fz_flags) == ["rp:Acts.8.37", "sbl:Acts.19.41", "web:Acts.24.7"]
                       and fz_counts["zone_entries_not_derived"] == 1))
    # Acts (created, logic change): the far face across chapter 8's end is 8:40 (8:39 is its COUNT), and an onset
    # after an empty marker has its far face before the marker
    gap_row = {"decision_id": "G", "span": "Acts.8.38-Acts.8.40", "boundary_evidence_refs": [
        "rp:Acts.8.36 [WARRANT-onset:far] the verse behind the onset, past the empty marker 8:37",
        "web:Acts.9.1 [WARRANT-close:far] the verse after chapter 8's last verse, 8:40"]}
    g2_flags, _ = check_rows([gap_row], "post")
    zone_cases.append(("T2 (created): neighbors step over 8:37 and chapter 8 closes at 8:40", not g2_flags))''', True),
    (215, "# Rom (re-pointed", "keep", '"sbl:Acts.28.29 [WARRANT-absence] planted: SBLGNT prints no 28:29"',
     "a deliberate negative fixture: SBLGNT prints no 28:29 and the case asserts the entry is flagged"),
    (215, "# Rom (re-pointed", "keep", '"web:Acts.24.7 [WARRANT-absence] planted: WEB prints only an empty marker at 24:7"',
     "a deliberate negative fixture (created): WEB prints only an empty marker at 24:7"),
    (215, "# Rom (re-pointed", "keep", '"rp:Acts.8.37 [WARRANT-absence] planted: no witness prints 8:37"',
     "a deliberate negative fixture (created): no witness prints 8:37"),
    (215, "# Rom (re-pointed", "keep", '"sbl:Acts.19.41 [WARRANT-absence] planted: SBLGNT has no 19:41"',
     "a deliberate negative fixture (created): SBLGNT has no 19:41 (its words close its 19:40)"),
    (215, "# Rom (re-pointed", "keep", '["rp:Acts.8.37", "sbl:Acts.19.41", "web:Acts.24.7"]',
     "the created case's expected flag list: exactly the three refs no face prints"),
]

# ------------------------------------------------------------------------------------------------ check_tiling
EDITS["check_tiling.py"] = [
    (6, "--range Rom.1.1-Rom.2.29", "sub", "--range Rom.1.1-Rom.2.29", "--range Acts.1.1-Acts.2.47"),
    (8, '("Rom.C.V-Rom.C.V" or single verse;', "sub", '("Rom.C.V-Rom.C.V" or single verse;', '("Acts.C.V-Acts.C.V" or single verse;'),
]

# ------------------------------------------------------------------------------------------------ check_placeholders
EDITS["check_placeholders.py"] = [
    (2, '"placeholders"), Romans.', "sub", '"placeholders"), Romans.', '"placeholders"), Acts.'),
    (4, "Controlling ruling S1-02", "keep", "Controlling ruling S1-02 (dan_controlling_rulings_a1#e3", LIN),
    (7, "CWO-DAN-01 predicate", "keep", "CWO-DAN-01 predicate", LIN),
    (62, "oshb:Dan.10.2 begins %s (OSHB/WLC)", "keep", "oshb:Dan.10.2 begins %s (OSHB/WLC)",
     "the S1-02 order pins Daniel row W6-001 verbatim (413 chars asserted) as the predicate's regression vector; the "
     "predicate is book-neutral and re-pointing would break the pinned vector"),
    (66, "must_pass = [", "block", 67, r'''    must_pass = ["50%", "a 100 % count", '<<RP 1:1 w0:2>>',
                 '<<SBL 1:1 w9:13>>', '<<RP 24:7 w0:2>>', '<<RP 9:19 18:40>>', "{ a b }"]  # Acts RP 1:1, SBLGNT 1:1 (a critical sign), RP 24:7 (RP's separate-file verse; SBLGNT prints none) (T2, ported, re-pointed); RP 9:19 across its mid-verse pilcrow (created)''', True),
]

# ------------------------------------------------------------------------------------------------ check_brief_vs_suite
EDITS["check_brief_vs_suite.py"] = [
    (4, "Rom port (T2) of the John control", "block", 5, r'''Acts port (T2) of the Romans control (the Romans port of the John control), by Acts/tools/_adapt_tools_acts.py:
book tokens and paths now name Acts, and the language_zones duty stays declared out of scope (Acts is in one
language; its numbering zones are checked per ref by refs_mirror and role_tokens, not by an author duty here).'''),
    (4, "Rom port", "keep", "Acts port (T2) of the Romans control (the Romans port of the John control)", LIN_ROM),
    (6, "Lineage, kept: Daniel", "keep", "Lineage, kept: Daniel ported this from the Ezek control", LIN),
    (7, "EZEKIEL's", "keep", "EZEKIEL's; the Daniel changes were", LIN),
    (9, "Ezekiel's brief wrote Daniel's report", "keep", "Ezekiel's brief wrote Daniel's report into SP", LIN),
    (12, "I wrote the Ezekiel author brief", "keep", "I wrote the Ezekiel author brief from the RULINGS", LIN),
    (16, '"single-witness" on any mark/paseq/puncta', "keep", 'the literal phrase "single-witness" on any mark/paseq/puncta entry',
     HEB + "; the duty text names citation_sweep's inherited arm, which the Greek lane ports"),
    (47, "the literal single-witness disclosure", "keep", '"the literal single-witness disclosure on any mark, paseq or puncta entry"',
     HEB + "; kept in step with citation_sweep, which the Greek lane ports"),
    (63, "(SBLGNT lacks 14:24-26", "sub", "(SBLGNT lacks 14:24-26, an omission, not a renumbering; WEB's 16:25 is an empty footnote marker, not a verse)",
     "(WEB's 8:37, 15:34 and 24:7 are empty footnote markers; SBLGNT lacks 24:7 and 28:29 and prints the words of 19:41 in its 19:40; each is checked per ref by refs_mirror and role_tokens)", True),
    (64, "numbering zone to disclose (T2 port;", "sub", "numbering zone to disclose (T2 port;",
     "numbering-zone author duty (whether Acts needs one is a Fable end-review question; T2 port;", True),
    (81, "a brief inside SP/Rom is the only one", "sub", "inside SP/Rom is", "inside SP/Acts is"),
    (130, "# 1Cor (Dan lineage): no fallback.", "keep", "# 1Cor (Dan lineage): no fallback.", LIN),
    (147, "# 1Cor (Dan lineage): a member", "keep", "# 1Cor (Dan lineage): a member may carry several duties", LIN),
    (159, '"why": ("lineage (Ezek)', "keep", '"why": ("lineage (Ezek): the Ezekiel author brief', LIN),
    (167, "It would have caught all three", "keep", "It would have caught all three of Ezekiel's regressions", LIN),
    (170, "(inside SP/Rom)", "sub", "(inside SP/Rom)", "(inside SP/Acts)"),
]

# ------------------------------------------------------------------------------------------------ ngram7
EDITS["ngram7.py"] = [
    (2, "Greek-quotation-aware), Romans.", "sub", "Greek-quotation-aware), Romans.", "Greek-quotation-aware), Acts."),
    (14, "bare Rom.C.V tokens", "sub", "bare Rom.C.V tokens", "bare Acts.C.V tokens"),
    (14, '"MT c:v" /', "keep", '"MT c:v" /', "the MT/WEB qualifier strip is kept for parity (acts_lib's MT names are the RP face); stripping an absent form is inert"),
    (15, 'qualifiers tokenize into "web ps oshb ps', "keep", 'qualifiers tokenize into "web ps oshb ps', LIN + " (the Psalms dual-cite artifact that motivated the strip)"),
    (18, '("web ps oshb ps web ps oshb" x10 rows)', "keep", '("web ps oshb ps web ps oshb" x10 rows)', LIN),
    (21, "Dan amendment", "keep", "Dan amendment (controlling ruling S1-07, 2026-09-29)", LIN),
    (23, "rom_device_inventory.json (every key", "sub", "rom_device_inventory.json (every key", "acts_device_inventory.json (every key"),
    (32, "The John port kept it empty, ASSUMED", "keep", "The John port kept it empty, ASSUMED", LIN),
    (33, "Rom port (T2): kept empty, UNMEASURED", "sub", "*",
     "inventory. Romans port (T2): kept empty, UNMEASURED at its port. Acts port (T2): kept empty, UNMEASURED: "
     "acts_device_inventory.json is being written by another lane; this port was run against a synthetic inventory "
     "carrying the Romans inventory's key set."),
    (33, "Rom port", "keep", "Romans port (T2): kept empty, UNMEASURED at its port.", LIN_ROM),
    (34, "1Cor amendment TF-2", "keep", "1Cor amendment TF-2 (controlling ruling S1-08, cor_controlling_rulings_r1_a1#e1", LIN),
    (36, "book_strategy_1Cor.md section 8 rule 14", "keep", "book_strategy_1Cor.md section 8 rule 14 mandates verbatim",
     LIN + "; the two licence strings name the RP and SBLGNT witnesses Acts reads too (ASSUMED, not measured, that "
     "Acts' strategy mandates them verbatim: for the Fable end review)"),
    (42, "Fixtures F1..F4", "keep", "Fixtures F1..F4 (1Cor/review/tool_fixes/fixtures_tf2.py) gate this.", LIN),
    (57, "1Cor logic change (T2)", "keep", "1Cor logic change (T2): a Greek run is masked", GMASK),
    (63, "bare Rom.C.V tokens, MT/WEB", "sub", "bare Rom.C.V tokens, MT/WEB", "bare Acts.C.V tokens, MT/WEB"),
    (63, "MT/WEB", "keep", "bare Acts.C.V tokens, MT/WEB", "the MT/WEB qualifier strip is kept for parity; inert when absent"),
    (68, "(?:MT|WEB)", "keep", "(?:MT|WEB)", "code: the MT/WEB qualifier strip (parity; inert when absent)"),
    (72, "TOP_LEVEL_KEYS = ()", "sub", "*",
     "TOP_LEVEL_KEYS = ()  # Acts: empty as in the predecessor ports; UNMEASURED against Acts' inventory, not yet written (see the docstring)"),
    (113, '"C2 Rom.1.1-..."', "sub", '"C2 Rom.1.1-..."', '"C2 Acts.1.1-..."'),
    (126, 'Rom rows carry "Rom"', "sub", '(the Jer run; Rom rows carry "Rom" and are excluded the same way)',
     '(the Jer run; Acts rows carry "Acts" and are excluded the same way)'),
]

# ------------------------------------------------------------------------------------------------ _punct_boundary_sweep
EDITS["_punct_boundary_sweep.py"] = [
    (2, "E-23 FLAGS sweep, Romans", "sub", "E-23 FLAGS sweep, Romans", "E-23 FLAGS sweep, Acts"),
    (27, "1Cor logic change (T2)", "keep", "1Cor logic change (T2): a Greek run is masked", GMASK),
]

# ------------------------------------------------------------------------------------------------ check_atomic_isolation
EDITS["check_atomic_isolation.py"] = [
    (2, "cluster builder (Romans,", "sub", "cluster builder (Romans,", "cluster builder (Acts,"),
    (24, "OFFSET-ZERO NOTE (Romans)", "block", 29, r'''OFFSET-ZERO NOTE (Acts): spans are WEB; neighbor verses are computed in WEB space over
the verses WEB prints, and each WEB verse's Greek is fetched from the RP witness via the
acts_lib crosswalk, which maps each WEB verse to the same numerals (1004 WEB verses;
RP's separate-file 24:7 maps to no WEB verse), so there is no split verse and no
by-construction share anywhere. WEB's 8:37, 15:34 and 24:7 are empty markers, not
verses, so the neighbor across each is the next printed verse (8:36 and 8:38 are
neighbors), and a chapter's last verse is its highest WEB number (T2 logic change).''', True),
    (38, "SP/Rom/review_scope.json", "sub", "SP/Rom/review_scope.json", "SP/Acts/review_scope.json"),
    (51, "from acts_lib import BOOK, LAST_VERSE", "sub", "*", "from acts_lib import BOOK, SPBOOK, WEB_VERSES, skeleton, web_to_mt", True),
    (53, "1Cor logic change (T2): the predecessor's STOP list", "keep", "1Cor logic change (T2): the predecessor's STOP list",
     LIN + "; the empty STOP list is what the Acts tool does (a Greek stoplist is the Greek lane's decision)"),
    (64, "MAX_CH = max(LAST_VERSE)", "sub", "*", "MAX_CH = max(c for c, _v in WEB_VERSES)", True),
    (97, "prev = (c1, v1 - 1)", "block", 98, r'''        prev = max((p for p in WEB_VERSES if p < (c1, v1)), default=None)   # Acts T2 logic change: the WEB verse
        nxt = min((p for p in WEB_VERSES if p > (c2, v2)), default=None)    # before / after, past an empty marker''', True),
]

# ------------------------------------------------------------------------------------------------ sweep
EDITS["sweep.py"] = [
    (2, "claim), Romans.", "sub", "claim), Romans.", "claim), Acts."),
    (10, "Romans is offset zero between WEB and RP", "sub", "(the same numbers: Romans is offset zero between WEB and RP);",
     "(the same numbers: Acts is offset zero between WEB and RP; RP's separate-file 24:7 has no WEB counterpart and is annotated null);"),
    (43, "# Rom: the second map is RP", "sub", "# Rom: the second map is RP", "# Acts: the second map is RP"),
]

# ------------------------------------------------------------------------------------------------ _audit_book_token_transform
EDITS["_audit_book_token_transform.py"] = [
    (6, "Rom port (T2): this script aligns every Rom toolkit file", "sub",
     "Rom port (T2): this script aligns every Rom toolkit file", "Acts port (T2): this script aligns every Acts toolkit file"),
    (10, "the Rom copy", "sub", "the Rom copy", "the Acts copy"),
    (11, "every Rom line", "sub", "every Rom line", "every Acts line"),
    (12, "every Rom line pairing a Rom token", "sub", "every Rom line pairing a Rom token", "every Acts line pairing an Acts token"),
    (17, "(a Rom token in the name", "sub", "(a Rom token in the name", "(an Acts token in the name"),
    (17, "_test_zone_tools_dan.py came from", "keep", "_test_zone_tools_dan.py came from", LIN),
    (18, "_test_zone_tools_ezek.py", "keep", "_test_zone_tools_ezek.py under the T1 spec's RENAME", LIN),
    (19, "was written for Rom, not ported", "sub", "was written for Rom, not ported", "was written for Acts, not ported"),
    (20, "Every other Rom file", "sub", "Every other Rom file", "Every other Acts file"),
    (34, 'SRC_TOOLS = BOOK_TOOLS.parent.parent / "John"', "sub", "*",
     'SRC_TOOLS = BOOK_TOOLS.parent.parent / "Rom" / "tools"   # the predecessor: Acts/tools was ported from it (T2)', True),
    (34, "SRC_TOOLS", "keep", 'SRC_TOOLS = BOOK_TOOLS.parent.parent / "Rom"', "code: the predecessor directory the audit compares against (Rom/tools)"),
    (35, "SRC_TOKEN = re.compile(", "sub", "*", r'SRC_TOKEN = re.compile(r"\bRom\b|\bROM\b|rom_lib|\brom\b|\bRomans\b")', True),
    (35, "SRC_TOKEN", "keep", "SRC_TOKEN = re.compile(", "code: the predecessor book's tokens (Romans), which the audit must find"),
    (36, "ACTS_TOKEN = re.compile(", "sub", "*", r'ACTS_TOKEN = re.compile(r"\bActs\b|\bACTS\b|acts_lib|\bacts\b")', True),
    (45, "a Rom tool was ported from", "sub", "a Rom tool was ported from", "an Acts tool was ported from"),
    (48, 'renamed = name.replace("_acts.", "_john.")', "sub", '"_john.").replace("_acts_", "_john_")', '"_rom.").replace("_acts_", "_rom_")', True),
    (48, "renamed", "keep", 'renamed = name.replace("_acts.", "_rom.")', "code: the filename token transform back to the predecessor (Acts -> Rom)"),
]
