"""Lane T3: check_marks.py edits, as (first_line, last_line, new_text, logic) over the adapter's pass-1 output
(stage0/check_marks.py, line numbers 1-based inclusive). logic is None for prose, else {what, why, evidence}."""

CM = [
(2, 41, r'''"""check_marks.py - Acts (T3 port of Romans' check_marks.py, itself the T3 port of John's, which came by way of the
1Cor port from the predecessor's check_marks; the tool name, rule ids and selftest flag are kept).

Acts is a Greek book. pmarks_Acts.json carries three mark-like claim types, never conflated here; every key is a WEB ref:
  RP   Byzantine RP pilcrows: rp_paragraph_starts (100 verses), keyed at the verse that BEGINS a paragraph, plus
       rp_paragraph_midverse (10 verses: 7:2, 9:19, 10:23, 10:34, 13:16, 15:7, 15:13, 20:18, 24:2 and 24:10, each
       standing strictly inside its RP body; 24:10 is also a start), keyed at that verse. A mid-verse mark at a row's
       first verse stands inside the row, so it is interior there, never the onset seam (Acts T3 logic change)
  WEB  WEB paragraphs (web_paragraph_starts, 271, plus web_paragraph_midverse, 22), keyed the same way. One WEB start
       is keyed at 8:37, WEB's empty footnote marker: the set is used as pmarks_Acts.json holds it, a claim at 8:37 is
       RED (no verse on any face), and whether that start belongs to 8:38 is left to the end review
  SBL  SBLGNT critical signs (sbl_variant_sites, 677 verses), keyed at the verse that carries the sign. SBLGNT does not
       print 24:7 or 28:29 (acts_lib.SBL_ABSENT) and prints the words of 19:41 at the end of its 19:40
       (acts_lib.SBL_RENUMBERED), so an SBL sign claim at 19:41, 24:7 or 28:29 names no SBLGNT verse and is RED with
       its own note
  No witness prints 8:37 or 15:34 (acts_lib.NONE_PRINTS): a mark claim of any type there names no verse on any face and
  is RED with its own note. WEB prints only an empty marker at 24:7, so a WEB claim there is RED with its own note; RP
  prints 24:7 (from its separate file ACT24.csv), so an RP claim there is read against RP's marks (it has none there).
  No Acts witness carries a double bracket (MEASURED over Acts_rp.txt, Acts_sbl.txt and Acts_web_clean.txt), so the
  predecessor's double-bracket note arm stays disabled.
The claim vocabulary (MARK_CLAIM): 'RP / Robinson-Pierpont / Byzantine paragraph|pilcrow|¶', a bare 'pilcrow', '¶'
or 'paragraph mark' (RP, the primary witness), 'WEB paragraph|pilcrow|section break', 'SBL(GNT) sign|sigla|siglum|
variant site', 'critical|variant sign', and a standalone sign glyph (a glyph touching a letter belongs to a quoted
SBLGNT run and is no claim). A bare 'paragraph' is never a claim.
The Hebrew-witness device arms keep their rule ids over EMPTY inventories (PE/SAMEKH petuchah and setumah, K/Q, paseq,
special letters, puncta, selah): a positive claim is RED and a denial passes. No Acts witness carries a Hebrew code
point or a Hebrew device word (MEASURED over the three witness files), so every such site set stays empty.
The crosswalk (web_greek_offset_map.json; ref_offset_zero_throughout true, identity_throughout: false) has 9 zones of
five kinds, every one at offset zero: web_empty_marker 8:37, 15:34 and 24:7; absent_in_sbl 24:7 and 28:29;
rp_separate_file_only 24:7; rp_alternate_file_differs 24:6 and 24:8; sbl_renumbered 19:41. readings() asks RP_VERSES:
it returns the one direct pair for each of the 1005 RP verses (the 1004 WEB verses and RP's 24:7) and nothing at 8:37
and 15:34; the SBLGNT face (1002 verses) is sbl_prints. --marks3d-selftest and _test_marks_tools_acts.py test all 1004
WEB, 1005 RP and 1002 SBLGNT verses and each zone verse.

Rules:
  0  selah, special letters, fabricated segs, puncta: fabrication classes (no site in Acts: no Hebrew code point and no such device word in any Acts witness).
  1  a mark claim binds to the verse numbers in its own clause (S1-22) under its own type. W1 per keying: an RP or
     WEB claim at N is met by a start at N or at the next verse its own face prints ('a pilcrow after 1:3' names the
     start keyed at 1:4; the next verse steps over an empty marker, and a WEB claim at 24:7 reads nothing); an SBL
     claim reads N only. A claim naming no number is left to rules 2 and 3, except a PE/SAMEKH claim, which is RED.
  2  symmetry, RP only: an RP start at the row's onset seam, interior or close seam that the row does not disclose with
     an RP claim near that verse number is flagged. WEB and SBL take no symmetry duty here.
  3  absence: each absence phrase is typed (absence_types) and judged against its own type only, scoped to the verses
     its clause names or else to the span interior under the type's keying. An SBL absence claim at 19:41, 24:7 or
     28:29 passes: SBLGNT prints no verse there, so no sign stands there.
  4  K/Q (no layer): a positive claim, numbered or not, is RED; a denial passes.
  paseq (no layer): a presence claim, numbered or not, is RED; a denial passes; position claims stay WARN.

Lineage: ported by Acts/tools/_adapt_tools_acts.py with spec_t3.py from Romans' port (Rom/tools/check_marks.py),
itself ported from John's, which came by way of the 1Cor port from the predecessor toolkit's check_marks.py; the rule
ids (selah_claim_in_jer, puncta_claim_in_ezek and the rest) and the ruling ids (S1-22, W1-W6, MARKS-3D, T1-T4, R4(ii))
are kept.''', None),
(54, 58, r'''from acts_lib import (NONE_PRINTS, RP_VERSES, WEB_EMPTY, WEB_VERSES, expand_ref_token,
                     load_pmarks, sbl_prints, web_to_mt)

# Acts T3 (re-measured): the predecessor's double-bracket passage bounds stay dropped (acts_lib names no such passage,
# and no Acts witness carries a double bracket: MEASURED over Acts_rp.txt, Acts_sbl.txt and Acts_web_clean.txt).
# Acts T3 logic change: membership is asked of acts_lib's explicit verse sets, never of a chapter's highest number (WEB's
# count is one less than its last verse number in chapters 8, 15 and 24), and a neighbour steps over an empty marker.
_PM0 = load_pmarks()
MIDVERSE = {"RP": frozenset(_PM0.get("rp_paragraph_midverse", {})),
            "WEB": frozenset(_PM0.get("web_paragraph_midverse", []))}   # Acts T3: a mid-verse mark is inside its verse
del _PM0
_RP_ORDER = sorted(RP_VERSES)


def _next_on(face, c, v):
    """Acts T3: the next verse a face prints after (c, v), past an empty marker; None after the book's end."""
    return min((p for p in face if p > (c, v)), default=None)


def _prev_on(face, c, v):
    """Acts T3: the previous verse a face prints before (c, v); None before the book's start."""
    return max((p for p in face if p < (c, v)), default=None)
''', {"what": "imports acts_lib's explicit verse sets (RP_VERSES, WEB_VERSES, NONE_PRINTS) instead of LAST_VERSE / MT_LAST_VERSE; adds MIDVERSE (per-type mid-verse keys from pmarks_Acts.json) and face-stepping neighbour helpers _next_on/_prev_on",
      "why": "in Acts a chapter's verse count is not its last verse (8, 15, 24) and 8:37, 15:34 (and 24:7 on WEB) are numbers inside 1..last that no face prints; every membership test and neighbour step must ask the explicit sets",
      "evidence": "measure_pmarks.json: count_ne_last {8: [39, 40], 15: [40, 41], 24: [26, 27]}; rp_minus_web [[24, 7]]; web_minus_sbl [[19, 41], [28, 29]]"}),
(83, 83, r'''# T3 (Acts, unchanged from the predecessor ports): the three claim types of pmarks_Acts.json, never conflated (module docstring). The WEB arm is tried at the''', None),
(93, 93, r'''# inside N (SBL). 'after': a mark keyed at N stands after N (the predecessor's PE/SAMEKH; empty in Acts).''', None),
(98, 101, r'''    """{key: [types]} from pmarks_Acts.json: RP from rp_paragraph_starts plus the keys of rp_paragraph_midverse (T3,
    re-measured for Acts and kept: each of the 10 mid-verse pilcrows stands strictly inside its RP body and is keyed at
    its own verse like a start, so a claim at that verse binds to it; 24:10, a start too, is keyed once; no mid-verse
    verse is followed by an RP start), WEB from web_paragraph_starts plus web_paragraph_midverse (the start keyed at the
    empty marker 8:37 included, as pmarks_Acts.json holds it), SBL from the keys of sbl_variant_sites."""''', None),
(148, 148, r'''# Clause and sentence marks. A period ends a clause only before whitespace or the end (so Acts.4.20 and 4.20 never''', None),
(156, 156, r'''PUNCTA_SITE_PAIRS = set()   # Acts: no Hebrew code point stands in Acts_rp.txt, Acts_sbl.txt or Acts_web_clean.txt (MEASURED; _test_marks_tools_acts.py asserts it)''', None),
(255, 258, r'''            # Acts T3 logic change: a written range counts as the RP verses inside it (8:37 and 15:34, which no witness
            # prints, are skipped; RP's 24:7 counts), not every number up to a chapter's highest
            pairs = [p for p in _RP_ORDER if (c1, v1) <= p <= (c2, v2)][:80]''',
 {"what": "_range_items: a written range C:V-V counts as the RP verses inside it (still capped at 80)",
  "why": "the predecessor stepped 1..LAST_VERSE, so '8:36-38' named 8:37, which no witness prints",
  "evidence": "acts_lib NONE_PRINTS {8:37, 15:34}; RP_VERSES 1005 (24:7 included)"}),
(295, 295, r'''KQ_NOTE = re.compile(r"\bketi[bv]\b|\bqere\b|\bK/Q\b", re.I)   # lineage: the predecessor's note route; closed in Acts (kq_note_keys is empty)''', None),
(297, 297, r'''PUNCTA_SITES = set()   # EMPTY in Acts: no Hebrew code point in any Acts witness (MEASURED; the T3 test asserts it)''', None),
(306, 322, r'''def before_readings(c, v, mtype=None):
    # W1, per keying (T3). After-keyed PE/SAMEKH (the predecessor's reading): the cited verse and the verse before it,
    # across a chapter start. Start-keyed RP/WEB: the cited verse and the verse after it, across a chapter end ('a
    # pilcrow after 1:3' names the start keyed at 1:4). Verse-keyed SBL: the cited verse only.
    # Acts T3 logic change: the neighbour is the next (or previous) verse the claim's own face prints - WEB_VERSES for a
    # WEB claim, RP_VERSES otherwise - so it steps over an empty marker (8:37, 15:34; 24:7 on the WEB face), and a WEB
    # claim at a number WEB does not print (24:7) reads nothing
    keying = KEYING.get(mtype, "after")
    face = WEB_VERSES if mtype == "WEB" else RP_VERSES
    if mtype == "WEB" and (c, v) not in WEB_VERSES:
        return []
    out = []
    for rc, rv in readings(c, v):
        if keying == "verse":
            cand = ((rc, rv),)
        elif keying == "start":
            cand = ((rc, rv), _next_on(face, rc, rv))
        else:
            cand = ((rc, rv), _prev_on(face, rc, rv))
        for p in cand:
            if p and p not in out and p in face:
                out.append(p)
    return out''',
 {"what": "before_readings (W1): the neighbour is the next/previous verse the claim's own face prints (WEB_VERSES for WEB, RP_VERSES otherwise); a WEB claim at a number WEB does not print reads nothing",
  "why": "the predecessor stepped by +1/-1 inside 1..MT_LAST_VERSE, so an RP claim at 8:36 read 8:37 (no verse) instead of 8:38, and a WEB claim at 24:7 could pass on WEB's 24:8 start",
  "evidence": "selftest cases 'W1 steps over an empty marker' and 'W1 at a number its face does not print'; brief item 1 (a WEB claim at 24:7 is RED)"}),
(443, 443, r'''            # T3 (Acts): no Hebrew-witness ref space; web:/rp:/sbl: refs share one numbering at offset zero, and a range yields WEB verses only''', None),
(482, 494, r'''    if keying == "start":
        cl, vl = pairs[-1]
        nxt = _next_on(WEB_VERSES, cl, vl)   # Acts T3 logic change: the next WEB verse, past an empty marker
        # Acts T3 logic change: a mid-verse mark at the row's first verse stands inside the row (interior), not at its
        # onset seam; 24:10, which carries a verse-start pilcrow and a mid-verse one, is read as interior too
        k0 = "Acts.%d.%d" % pairs[0]
        d0 = "interior" if any(k0 in MIDVERSE.get(t, ()) for t in inv.get(k0, [])) else "onset_seam"
        tagged = [(pairs[0], d0)] + [(p, "interior") for p in pairs[1:]] + ([(nxt, "close_seam")] if nxt else [])
    elif keying == "verse":
        tagged = [(p, "interior") for p in pairs]
    else:
        prev = _prev_on(WEB_VERSES, *pairs[0])   # Acts T3 logic change: the previous WEB verse, past an empty marker
        tagged = ([(prev, "onset_seam")] if prev else []) + [(p, "interior") for p in pairs[:-1]] + [(pairs[-1], "close_seam")]
    for (c, v), direction in tagged:
        if (c, v) not in WEB_VERSES:   # Acts T3 logic change: a printed WEB verse, not 1..the highest number
            continue''',
 {"what": "relevant_by_direction: seams step over empty markers on the WEB face, membership asks WEB_VERSES, and a mid-verse mark (RP or WEB) at the row's first verse is tagged interior instead of onset_seam",
  "why": "Acts has 10 RP mid-verse pilcrows (Romans 1) and 22 WEB mid-verse starts; a pilcrow inside a row's first verse is inside the row, so the inherited onset-seam tag let a span-scoped or verse-named absence claim pass over it; the numeric seams named 8:37/24:7",
  "evidence": "measure_pmarks.json rp_midverse_raw (10 offsets 10..66, all inside their verse); test section 'mid-verse pilcrow at the first verse (Acts)' and its control"}),
(543, 586, r'''    # T3 Acts (re-pointed from Romans' zone case): web_greek_offset_map.json has 9 zones of five kinds, every one at
    # offset zero, so a WEB verse is read at its own key, the direct and mapped readings coincide on the WEB face, and
    # a neighbour stays outside the span
    zspan = [(4, 1), (4, 2)]
    zkey = "Acts.%d.%d" % web_to_mt(4, 1)
    zinv = {zkey: ["setumah"], "Acts.4.3": ["pe"]}
    zt = relevant_by_direction(zspan, zinv)
    cases.append(("zero offset: WEB 4:1 is read at its own key Acts.4.1 (interior), and 4:3 stays outside the span",
                  zkey == "Acts.4.1" and zt.get(zkey, (None, None))[1] == "interior" and "Acts.4.3" not in zt))
    webv, rpv = sorted(WEB_VERSES), sorted(RP_VERSES)
    cases.append(("the WEB face (%d verses): web_to_mt maps each verse to itself and readings() is that one pair" % len(webv),
                  len(webv) == 1004 and all(web_to_mt(c, v) == (c, v) and readings(c, v) == [(c, v)] for c, v in webv)))
    cases.append(("the RP face (%d verses): readings() is the one direct pair, and 24:7 alone has no WEB verse" % len(rpv),
                  len(rpv) == 1005 and all(readings(c, v) == [(c, v)] for c, v in rpv)
                  and [p for p in rpv if web_to_mt(*p) is None] == [(24, 7)]))
    gap = [p for p in rpv if not sbl_prints(*p)]
    cases.append(("the SBLGNT face: %d of the %d RP verses printed; the unprinted ones are 19:41, 24:7 and 28:29"
                  % (len(rpv) - len(gap), len(rpv)), gap == [(19, 41), (24, 7), (28, 29)] and len(rpv) - len(gap) == 1002))
    cases.append(("8:37 and 15:34 (NONE_PRINTS) name no verse: web_to_mt is None, readings() is empty, SBLGNT prints neither",
                  sorted(NONE_PRINTS) == [(8, 37), (15, 34)] and sorted(WEB_EMPTY) == [(8, 37), (15, 34), (24, 7)]
                  and all(web_to_mt(*p) is None and readings(*p) == [] and not sbl_prints(*p) for p in NONE_PRINTS)))
    last8 = max(v for c, v in WEB_VERSES if c == 8)
    op = [(9, 1), (9, 2)]
    inv4 = {"Acts.8.%d" % last8: ["pe"]}
    cases.append(("a span opening a chapter finds its onset seam at the previous chapter's last verse, 8:40 (39 is its count)",
                  last8 == 40 and relevant_by_direction(op, inv4).get("Acts.8.%d" % last8,
                                                                      (None, None))[1] == "onset_seam"))
    cases.append(("a span opening at 8:38 finds its onset seam at 8:36, past the empty marker 8:37",
                  relevant_by_direction([(8, 38), (8, 39)], {"Acts.8.36": ["pe"]}).get("Acts.8.36", (None, None))[1]
                  == "onset_seam"))
    # T3 start keying (RP, WEB): a start keyed at N begins N
    sinv = {"Acts.9.%d" % v: ["RP"] for v in range(10, 16)}
    st = relevant_by_direction(span, sinv, "start")
    cases.append(("start: the first verse is the onset seam", st.get("Acts.9.10", (None, None))[1] == "onset_seam"))
    cases.append(("start: the second through the last verse are interior",
                  all(st.get("Acts.9.%d" % v, (None, None))[1] == "interior" for v in range(11, 15))))
    cases.append(("start: the verse after the last is the close seam", st.get("Acts.9.15", (None, None))[1] == "close_seam"))
    cases.append(("start: an interior-only view keeps the second through the last verse",
                  sorted(interior_only(span, sinv, "start")) == ["Acts.9.%d" % v for v in range(11, 15)]))
    cases.append(("start: a one-verse row has no interior",
                  interior_only([(9, 20)], {"Acts.9.20": ["RP"], "Acts.9.21": ["RP"]}, "start") == {}))
    cend = [(8, last8 - 1), (8, last8)]
    cases.append(("start: a row closing a chapter has its close seam at the next chapter's first verse",
                  relevant_by_direction(cend, {"Acts.9.1": ["RP"]}, "start").get("Acts.9.1", (None, None))[1] == "close_seam"))
    cases.append(("start: a row closing at 24:6 has its close seam at 24:8, past the empty marker 24:7",
                  relevant_by_direction([(24, 5), (24, 6)], {"Acts.24.8": ["RP"]}, "start").get("Acts.24.8", (None, None))[1]
                  == "close_seam"))
    # Acts T3 (created, logic change): a mid-verse mark at the row's first verse is interior; a verse-start one stays the
    # onset seam
    mids = sorted(MIDVERSE["RP"])
    cases.append(("start: a mid-verse RP pilcrow at the row's first verse is interior (all %d)" % len(mids),
                  len(mids) == 10 and all(
                      interior_only([tuple(int(x) for x in k.split(".")[1:])], {k: ["RP"]}, "start") == {k: ["RP"]}
                      for k in mids)))
    cases.append(("start: a verse-start RP pilcrow at the row's first verse stays the onset seam",
                  "Acts.9.10" not in MIDVERSE["RP"]
                  and interior_only([(9, 10), (9, 11)], {"Acts.9.10": ["RP"]}, "start") == {}))
    vinv = dict(sinv, **{"Acts.9.9": ["SBL"]})
    cases.append(("verse: every span verse is interior and nothing outside the span is read",
                  interior_only(span, vinv, "verse") == {k: x for k, x in sinv.items() if k != "Acts.9.15"}))
    cases.append(("W1 start reads N and N+1; verse keying reads N only",
                  before_readings(1, 3, "RP") == [(1, 3), (1, 4)] and before_readings(1, 3, "SBL") == [(1, 3)]))
    cases.append(("W1 start across a chapter end reads the next chapter's first verse",
                  before_readings(1, 26, "WEB") == [(1, 26), (2, 1)]))
    cases.append(("W1 steps over an empty marker on the claim's own face: RP 8:36 reads 8:38, WEB 24:6 reads 24:8, RP 24:6 reads 24:7",
                  before_readings(8, 36, "RP") == [(8, 36), (8, 38)] and before_readings(24, 6, "WEB") == [(24, 6), (24, 8)]
                  and before_readings(24, 6, "RP") == [(24, 6), (24, 7)]))
    cases.append(("W1 at a number its face does not print: WEB 24:7 and any claim at 8:37 read nothing; RP 24:7 reads 24:7 and 24:8",
                  before_readings(24, 7, "WEB") == [] and before_readings(8, 37, "RP") == [] and before_readings(8, 37, "WEB") == []
                  and before_readings(24, 7, "RP") == [(24, 7), (24, 8)]))''',
 {"what": "--marks3d-selftest zone cases rewritten for Acts: WEB face 1004, RP face 1005 (24:7 alone unmapped), SBLGNT gaps 19:41/24:7/28:29, NONE_PRINTS 8:37/15:34, seams across 8:37 and 24:7, chapter 8 closing at 8:40, mid-verse direction, W1 on each face",
  "why": "the Romans cases asserted 433/430 verses, the 14:24-26 gap and 16:25, and built verse lists from LAST_VERSE",
  "evidence": "measure_pmarks.json facts; acts_lib sets"}),
(601, 605, r'''    prev = _prev_on(WEB_VERSES, *pairs[0])   # Acts T3 logic change: the previous WEB verse, past an empty marker
    for c, v in ([prev] if prev else []) + list(pairs):
        if (c, v) not in WEB_VERSES:   # Acts T3 logic change: a printed WEB verse
            continue''',
 {"what": "relevant(): the onset neighbour is the previous WEB verse and membership asks WEB_VERSES",
  "why": "the predecessor's numeric neighbour and 1..LAST_VERSE test named empty markers",
  "evidence": "acts_lib WEB_VERSES (1004), WEB_EMPTY {8:37, 15:34, 24:7}"}),
(637, 649, r'''def readings(c: int, v: int) -> list[tuple[int, int]]:
    """Both readings of a cited verse number: direct, and WEB->Greek mapped. T3 Acts logic change: the direct reading
    asks RP_VERSES (the predecessor's numeric range held 8:37 and 15:34, which no witness prints). Every zone of
    web_greek_offset_map.json is at offset zero, so the two readings coincide wherever both exist: the one pair (c, v)
    for each of the 1004 WEB verses (19:41, 24:6, 24:8 and 28:29 included) and for RP's 24:7 (which has no WEB verse:
    web_to_mt is None there), and [] at 8:37 and 15:34 (no verse on any face) and outside the book. SBLGNT's lack of
    24:7 and 28:29 and its renumbered 19:41 are gaps on its own face (acts_lib.sbl_prints, sbl_ref), not a WEB/RP
    renumbering; the SBL claim arm handles them."""
    out = []
    if (c, v) in RP_VERSES:
        out.append((c, v))
    mt = web_to_mt(c, v)
    if mt and mt not in out:
        out.append(mt)
    return out''',
 {"what": "readings(): the direct reading asks RP_VERSES instead of 1..MT_LAST_VERSE",
  "why": "MT_LAST_VERSE (the RP face's highest number) is 40 in chapter 8 and 41 in 15, so the numeric test returned (8,37) and (15,34) as readings of verses no witness prints",
  "evidence": "exhaustive test: readings == [p] over 1004 WEB, 1005 RP, 1002 SBLGNT verses; [] at 8:37 and 15:34"}),
(654, 657, r'''    # T3 (Acts): the three claim types of pmarks_Acts.json, never conflated - RP pilcrows (rp_paragraph_starts and the
    # 10 mid-verse ones), WEB paragraphs (web_paragraph_starts + web_paragraph_midverse) and SBLGNT critical signs
    # (sbl_variant_sites). The Hebrew-witness layers (PE/SAMEKH, K/Q, special letters, paseq, editorial notes) have no
    # Acts site: each inventory below is EMPTY, so a positive claim is RED and a denial passes.''', None),
(663, 666, r'''    # T3: the note route stays closed (re-measured for Acts). The predecessor accepted a numbered K/Q claim at a verse
    # whose editorial note spoke of ketib/qere; Acts' web_footnote_verses (60 verses carrying 62 [fn] markers, the empty
    # markers 8:37, 15:34 and 24:7 among them) are bare [fn] markers in Acts_web_clean.txt with no note text, and no Acts
    # witness carries a K/Q word (MEASURED: none in Acts_rp.txt, Acts_sbl.txt or Acts_web_clean.txt), so none qualifies''', None),
(678, 678, r'''            # Rule 0: fabrication classes for Acts (the rule ids are the predecessor toolkit's: lineage)''', None),
(694, 694, r'''            # inventory site - Acts has none (small_inv is empty), so every small-letter claim flags''', None),
(708, 709, r'''            # PUNCTA arm (Acts): U+05C4 stands in no Acts witness (_test_marks_tools_acts.py asserts that no Hebrew
            # code point does); both site sets are empty. A claim is judged on the verse numbers in its own clause within''', None),
(748, 748, r'''                    # layer is empty in Acts, so a positive Masoretic mark claim naming no verse is false wherever it stands''', None),
(767, 777, r'''                # Acts T3 logic change: 8:37 and 15:34 (acts_lib.NONE_PRINTS) are no verse on any face, so a claim of any
                # type there is false with its own note; WEB prints only an empty marker at 24:7, so a WEB claim there is
                # false with its own note (an RP claim there is read against RP's marks); SBLGNT does not print 24:7 or
                # 28:29 and prints 19:41's words in its 19:40 (acts_lib.sbl_prints), so an SBL sign claim at any of the
                # three is false with its own note. The predecessor's double-bracket note arm stays disabled (no Acts
                # witness carries a double bracket, MEASURED)
                if (c, v) in NONE_PRINTS or not readings(c, v):
                    note_ = ("no verse on any face: %d:%d names no verse of Acts (8:37 and 15:34 are WEB's empty "
                             "footnote markers, printed by no witness); a mark claim there is false" % (c, v))
                elif want_type == "WEB" and (c, v) not in WEB_VERSES:
                    note_ = ("no verse on the WEB face: WEB prints only an empty footnote marker at %d:%d "
                             "(acts_lib.WEB_EMPTY); a WEB paragraph claim there is false" % (c, v))
                elif want_type == "SBL" and not sbl_prints(c, v):
                    note_ = ("SBLGNT does not print this verse (acts_lib.sbl_prints: no 24:7 or 28:29, and the words of "
                             "19:41 close its 19:40): an SBL sign claim here is false")''',
 {"what": "claim arm notes: 'no verse on any face' at 8:37/15:34 (NONE_PRINTS or no reading), a new 'no verse on the WEB face' note for a WEB claim at 24:7, and the SBLGNT note naming 19:41, 24:7 and 28:29",
  "why": "the predecessor keyed 'no verse on any face' to WEB_EMPTY, which in Acts holds 24:7, a verse RP prints; a WEB claim at 24:7 needed its own RED",
  "evidence": "acts_lib WEB_EMPTY {8:37, 15:34, 24:7}, NONE_PRINTS {8:37, 15:34}, RP_SEPARATE_ONLY {24:7}"}),
(796, 796, r'''                    named_ += [p for p in _RP_ORDER if p[0] == ch_]   # Acts T3 logic change: the chapter's RP verses (8:37, 15:34 skipped)''',
 {"what": "absence arm: 'chapter N' expands to that chapter's RP verses",
  "why": "the predecessor expanded 1..MT_LAST_VERSE, naming 8:37 and 15:34",
  "evidence": "acts_lib RP_VERSES"}),
(805, 805, r'''                        _seam = {"after": "Acts.%d.%d" % _sp[-1], "start": "Acts.%d.%d" % _sp[0]}   # Acts T3 logic change: offset zero; no crash on a span at 24:7 or 8:37''',
 {"what": "named-absence seam keys are formed from the span pair itself, not from web_to_mt",
  "why": "web_to_mt returns None at 24:7, 8:37 and 15:34, so a one-verse span there crashed the whole run ('%d' % None); offset zero makes the pair its own key",
  "evidence": "test vectors 'No pilcrow stands at 24:7/8:37' with span on that verse: check_marks still prints one JSON object"}),
(816, 816, r'''                                if t_ in marks.get(k_, []) and (k_ != _seam.get(KEYING[t_]) or k_ in MIDVERSE.get(t_, ())):   # Acts T3: a mid-verse mark at the first verse is inside the row''',
 {"what": "named-absence arm: a mid-verse mark at the row's first verse is not dropped as the start-keyed onset seam",
  "why": "same as relevant_by_direction: the pilcrow stands inside the first verse, so 'no pilcrow at 9:19' on a row opening at 9:19 is false",
  "evidence": "test section 'mid-verse pilcrow at the first verse (Acts)'"}),
(833, 838, r'''            # Rule 2 (T3, re-justified from Acts' own notes): symmetry over RP pilcrows only, start-keyed directions; the 10
            # mid-verse pilcrows are keyed at their verses, so a row holding one discloses it (at the row's first verse it is
            # interior). WEB paragraphs take no rule: pmarks_Acts.json web_paragraph_note calls them tier-4 translation
            # formatting that never drives a boundary (E-23). SBLGNT signs take no seam rule: pmarks_Acts.json
            # sbl_variant_note keys each sign to its verse and says a boundary is never argued from a variant alone; its
            # span-scoped duty ("a row spanning one discloses it") is not carried by this tool, nor by its predecessors',
            # and is named for the end review (T3 report)''', None),
(867, 867, r'''            # T3: pmarks_Acts.json has no paseq layer, so a paseq presence claim naming no verse is false too; a denial''', None),
(920, 920, r'''                    # T3: pmarks_Acts.json has no K/Q layer, so a positive K/Q claim naming no verse is false wherever''', None),
]
