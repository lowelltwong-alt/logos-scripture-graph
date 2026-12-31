"""Lane T3: _test_marks_tools_acts.py edits over stage0 (pass-1 output of _test_marks_tools_rom.py)."""

TEST = [
(2, 13, r'''"""_test_marks_tools_acts.py - T3 (acts_p0_toolport_t3_a1#e1) test of the three Acts ports: check_marks.py,
normalize_greek_in_json.py and run_validator_suite.py (static checks only; the suite is run on its own).

Every Greek fixture is sliced from Acts_rp.txt / Acts_sbl.txt by code at run time, and every verse fixture is chosen
from pmarks_Acts.json and acts_lib by code, so nothing Greek and no site is typed here. Each vector is labelled
'ported' (from Romans' test, Rom/tools/_test_marks_tools_rom.py, with Romans' own lineage for it: John's test SRC0,
the 1Cor test SRC1, the predecessor test DANTEST, or 'created' in Romans or in John) or 'created' (written for Acts by
this lane). The marks sections that the citation_sweep lane's test defers live here.

Usage: _test_marks_tools_acts.py [--tools-dir DIR] [--manifest OUT.json]
  --tools-dir  the directory holding the tools under test (default: this file's directory). acts_lib, greek_lib and the
               Acts data always come from this file's directory and its parent (PYTHONPATH), so a deliberately broken
               copy of a tool can be tested alone.''', None),
(36, 36, r'''from acts_lib import GREEK_RUN, RP_VERSES, SBL_VERSES, SIGLA, WEB_VERSES, bounded_in, nfc, strip_accents  # noqa: E402''', None),
(47, 61, r'''SRC1 = "1Cor/tools/_test_marks_tools_1cor.py"   # lineage: the test John's test was ported from
SRC0 = "John/tools/_test_marks_tools_john.py"   # lineage: the test Romans' test was ported from
SRC_ROM = "Rom/tools/_test_marks_tools_rom.py"   # lineage: the test this one is ported from (Acts T3)


def PC(n):
    return "ported: %s line %d" % (SRC1, n)


def PD(n):
    return "ported: %s line %d, from %s" % (SRC1, n, DANTEST)


def JL(n, prior):
    """Acts T3: a vector carried from Romans' test, which carried it from John's test (its line n there), with John's
    own lineage for it."""
    return "ported: %s (Romans lineage: ported: %s line %d (John lineage: %s))" % (SRC_ROM, SRC0, n, prior)


RC = "ported: %s (Romans lineage: created)" % SRC_ROM   # Acts T3: a vector Romans' lane created, carried here
NEW = "created"   # Acts T3: a vector written for Acts by this lane''', None),
(79, 83, r'''RP = RPS | RPM   # T3 (Acts, re-measured: 10 mid-verse pilcrows, 24:10 also a start): a mid-verse RP pilcrow is claimable at its own verse, as check_marks.build_marks keys it
WEBS = set(pm["web_paragraph_starts"])
WEB = WEBS | set(pm["web_paragraph_midverse"])
SBL = set(pm["sbl_variant_sites"])
ALLV = sorted(WEB_VERSES)   # Acts T3 logic change: the WEB face (1004 verses; never 8:37, 15:34 or 24:7), not 1..highest number''',
 {"what": "ALLV is the WEB face (sorted WEB_VERSES), not 1..LAST_VERSE per chapter",
  "why": "1..LAST_VERSE holds 8:37, 15:34 and 24:7, which WEB does not print",
  "evidence": "acts_lib WEB_VERSES 1004; count_ne_last 8, 15, 24"}),
(90, 91, r'''def nxt(c, v):
    # Acts T3 logic change: the next WEB verse, past an empty marker; None after the book's end
    return min((p for p in WEB_VERSES if p > (c, v)), default=None)''',
 {"what": "the test's nxt() steps to the next WEB verse", "why": "the numeric step named 8:37/15:34/24:7",
  "evidence": "acts_lib WEB_EMPTY"}),
(123, 127, r'''rp_int = first(lambda c, v: key(c, v) in RP and all((c, x) in WEB_VERSES for x in range(v - 2, v + 4))
               and none_in(RP, c, v - 2, v - 1) and none_in(RP, c, v + 1, v + 3), "rp_interior")
web_int = first(lambda c, v: key(c, v) in WEBS and all((c, x) in WEB_VERSES for x in range(v - 1, v + 3))
                and none_in(RP, c, v - 1, v + 2), "web_interior")
q_span = first(lambda c, v: all((c, x) in WEB_VERSES for x in range(v, v + 6)) and none_in(RP, c, v, v + 5), "quiet_span")''',
 {"what": "fixture spans require every verse they cover to be a WEB verse", "why": "the predecessor bounded them by LAST_VERSE only",
  "evidence": "acts_lib WEB_VERSES"}),
(207, 208, r'''for k in sorted(WEB):
    # Acts T3: tested as pmarks_Acts.json holds the set; its start at 8:37 (WEB's empty marker) names no verse, so a
    # claim there is RED (whether that start belongs to 8:38 is for the end review)
    k_on = tuple(int(x) for x in k.split(".")[1:]) in WEB_VERSES
    cmv("every WEB start", JL(203, PC(192)), "WEB paragraph at %s." % k.split(".", 1)[1].replace(".", ":"),
        dict({"paragraph_mark_claim": not k_on}, **({} if k_on else {"note~no verse on any face": True})), ref=k)''', None),
(223, 225, r'''mid_rp = [p for p in ALLV if key(*p) in RPM and p[1] >= 2 and key(p[0], p[1] - 1) not in RPS]
check("fixture: the RP mid-verse pilcrows with no RP start before them (Acts: 7 of the 10; 15:7, 15:13 and 20:18 "
      "follow an RP start)", len(mid_rp) == 7, mid_rp)''', None),
(236, 236, r'''        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_M)
# Acts T3 (created, logic change): a mid-verse RP pilcrow at a row's FIRST verse stands inside the row: a span-scoped or
# verse-named absence claim there is false, and the pilcrow still takes the symmetry duty
MD = "mid-verse pilcrow at the first verse (Acts)"
for k in sorted(RPM, key=lambda s: tuple(int(x) for x in s.split(".")[1:])):
    p_ = tuple(int(x) for x in k.split(".")[1:])
    span_ = "%s-%s" % (key(*p_), key(*nxt(*p_)))
    cmv(MD, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": True}, span=span_)
    cmv(MD, NEW, "No pilcrow stands at %s." % cv(p_), {"false_mark_absence_claim": True}, span=span_)
    cmv(MD, NEW, "The argument turns here.", {"mark_symmetry_gap": True}, span=span_)
# control: a verse-start RP pilcrow at a row's first verse is its onset seam, outside a span-scoped absence claim and
# dropped from a verse-named one (the inherited seam rule)
vs_ = first(lambda c, v: key(c, v) in RPS and key(c, v) not in RPM and nxt(c, v) is not None
            and ks(nxt(c, v)) not in RP and ks(nxt(*nxt(c, v))) not in RP, "rp_start_first_verse")
SPAN_VS = "%s-%s" % (key(*vs_), key(*nxt(*vs_)))
FIXTURES["span_rp_start_first_verse"] = SPAN_VS
cmv(MD, NEW, "No pilcrow stands in this span.", {"false_mark_absence_claim": False}, span=SPAN_VS)
cmv(MD, NEW, "No pilcrow stands at %s." % cv(vs_), {"false_mark_absence_claim": False}, span=SPAN_VS)''', None),
(240, 243, r'''# T3 (John's lane, kept for Romans and Acts): the ruled negation reading (W2: a negator at most one word before the token) is kept; "No ketiv or qere"
# leaves "qere" unnegated, so each token carries its own negator here (the wider reading is a question for review)
cmv(H, JL(233, C), "No ketiv and no qere stands in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
SBL_GAP = sorted(RP_VERSES - SBL_VERSES)   # Acts T3 logic change: every RP verse SBLGNT does not print (19:41, 24:7, 28:29), not the WEB face only''',
 {"what": "SBL_GAP is every RP verse SBLGNT does not print (19:41, 24:7, 28:29)", "why": "over the WEB face it would miss RP's 24:7",
  "evidence": "acts_lib RP_VERSES - SBL_VERSES"}),
(249, 250, r'''    cmv("SBLGNT does not print the verse", JL(240, C), "SBL critical sign at %s." % cv(p),
        {"paragraph_mark_claim": True, "note~SBLGNT does not print this verse": True}, ref=key(*p))''', None),
(253, 256, r'''# Acts T3: the John section on its double-bracketed passage (John test lines 244-259, carried disabled by Romans) has
# no Acts instance: acts_lib names no such passage and no Acts witness carries a double bracket (checked below). Each
# vector stays disabled.
PA_WHY = ("no Acts instance: acts_lib names no double-bracketed passage and no Acts witness carries a double bracket "
          "(MEASURED over Acts_rp.txt, Acts_sbl.txt and Acts_web_clean.txt; the test's own check 'no double bracket in "
          "any Acts witness')")''', None),
(263, 305, r'''# ---------------------------------------------------------------- Acts T3 zone vectors (fixtures chosen by code)
# Romans T3 (created there, ported here), re-pointed at Acts' zone verses: its doxology (absent_in_sbl) and empty-marker
# vectors become the Acts absent_in_sbl (24:7, 28:29) and web_empty_marker (8:37, 15:34, 24:7) ones; the zone kinds
# Romans lacked (sbl_renumbered 19:41 with its host 19:40; rp_alternate_file_differs 24:6 and 24:8) are created here
EMPTY_ = sorted(acts_lib.WEB_EMPTY)
ZV = sorted(set(EMPTY_) | acts_lib.SBL_ABSENT | set(acts_lib.SBL_RENUMBERED) | set(acts_lib.SBL_RENUMBERED.values())
            | acts_lib.RP_SEPARATE_DIFFERS)
FIXTURES["zone_verses"] = [key(*p) for p in ZV]
FIXTURES["web_empty"] = [key(*p) for p in EMPTY_]
Z = "Acts zones (empty WEB markers, RP's separate-file verse, SBLGNT gaps and its renumbered 19:41)"
RC_Z = RC + " (re-pointed at an Acts zone verse)"


def _rp_next(p):
    return min((x for x in RP_VERSES if x > p), default=None)


for p in ZV:
    lin_ = RC_Z if p in acts_lib.WEB_EMPTY | acts_lib.SBL_ABSENT else NEW
    # W1 start keying on the claim's own face: a claim at N is met by a start at N or at that face's next verse
    rp_ok = p in RP_VERSES and (key(*p) in RP or ks(_rp_next(p)) in RP)
    web_ok = p in WEB_VERSES and (key(*p) in WEB or ks(nxt(*p)) in WEB)
    sbl_ok = p in SBL_VERSES and key(*p) in SBL
    none_ = {"note~no verse on any face": True} if p in acts_lib.NONE_PRINTS else {}
    cmv(Z, lin_, "RP pilcrow at %s." % cv(p), dict({"paragraph_mark_claim": not rp_ok}, **none_), ref=key(*p))
    cmv(Z, lin_, "A pilcrow stands at %s." % cv(p), dict({"paragraph_mark_claim": not rp_ok}, **none_), ref=key(*p))
    cmv(Z, lin_, "WEB paragraph at %s." % cv(p), dict({"paragraph_mark_claim": not web_ok}, **(
        none_ or ({"note~no verse on the WEB face": True} if p not in WEB_VERSES else {}))), ref=key(*p))
    cmv(Z, lin_, "SBL critical sign at %s." % cv(p), dict({"paragraph_mark_claim": not sbl_ok}, **(
        none_ or ({"note~SBLGNT does not print this verse": True} if p not in SBL_VERSES else {}))), ref=key(*p))
    cmv(Z, NEW, "No SBL sign stands at %s." % cv(p), {"false_mark_absence_claim": p in SBL_VERSES and key(*p) in SBL},
        ref=key(*p))
# a one-verse span on a number WEB does not print is read without a crash (Acts T3 logic change in the absence arm)
for p in ((24, 7), (8, 37)):
    cmv(Z, NEW, "No pilcrow stands at %s." % cv(p), {"false_mark_absence_claim": False}, span=key(*p))
# the WEB start pmarks_Acts.json keys at the empty marker 8:37 (tested as the set holds it; whether it belongs to 8:38 is
# for the end review): no claim reaches it - a claim at 8:37 names no verse, and W1 from 8:36 steps to 8:38
cmv(Z, NEW, "WEB paragraph after %s." % cv((8, 36)),
    {"paragraph_mark_claim": not (key(8, 36) in WEB or key(8, 38) in WEB)}, ref=key(8, 36))
cmv(Z, NEW, "WEB paragraph at %s." % cv((8, 38)),
    {"paragraph_mark_claim": not (key(8, 38) in WEB or ks(nxt(8, 38)) in WEB)}, ref=key(8, 38))
TY = "typed claims (Acts)"
m0 = sorted(RPM)[0]
cmv(TY, RC, "The Byzantine pilcrow at %s opens a paragraph." % cv(rp_only), {"paragraph_mark_claim": False}, ref=key(*rp_only))
cmv(TY, RC, "A Robinson-Pierpont paragraph begins at %s." % cv(non_rp), {"paragraph_mark_claim": True}, ref=key(*non_rp))
cmv(TY, RC, "A ¶ stands inside %s, mid-verse." % pcv(m0), {"paragraph_mark_claim": False}, ref=m0)
cmv(TY, RC, "A Robinson-Pierpont pilcrow stands at %s." % cv(web_only), {"paragraph_mark_claim": True}, ref=key(*web_only))
cmv(TY, RC, "A WEB section break stands at %s." % cv(web_only), {"paragraph_mark_claim": False}, ref=key(*web_only))
cmv(TY, RC, "The SBLGNT variant site at %s is disclosed." % cv(sbl_site), {"paragraph_mark_claim": False}, ref=key(*sbl_site))
cmv(TY, RC, "An SBLGNT sign stands at %s." % cv(quiet), {"paragraph_mark_claim": True}, ref=key(*quiet))
z29 = sorted(acts_lib.SBL_ABSENT & WEB_VERSES)[0]   # 28:29, which WEB and RP print and SBLGNT does not
dox_span = sorted(p for p in WEB_VERSES if p[0] == z29[0] and z29[1] - 2 <= p[1] <= z29[1])
SPAN_D = "%s-%s" % (key(*dox_span[0]), key(*dox_span[-1]))
FIXTURES["span_sbl_absent"] = SPAN_D
rel_rp = sorted(key(*p) for p in dox_span + [nxt(*dox_span[-1])] if p and key(*p) in RP)
FIXTURES["span_sbl_absent_rp_starts"] = rel_rp
SD = "symmetry and absence (Acts span closing at 28:29, which SBLGNT does not print)"
cmv(SD, RC_Z, "The argument closes here.", {"mark_symmetry_gap": bool(rel_rp)}, span=SPAN_D)
if rel_rp:
    cmv(SD, RC_Z, " ".join("The RP pilcrow at %s opens the next paragraph." % pcv(k_) for k_ in rel_rp),
        {"mark_symmetry_gap": False, "paragraph_mark_claim": False}, span=SPAN_D)
cmv(SD, RC_Z, "No SBL sign stands in this span.", {"false_mark_absence_claim": any(key(*p) in SBL for p in dox_span)},
    span=SPAN_D)
cmv(H, RC, "A petuchah closes %s." % q, {"paragraph_mark_claim": True}, ref=key(*quiet))
cmv(H, RC, "No petuchah stands in this span.", {"paragraph_mark_claim": False, "false_mark_absence_claim": False},
    span=SPAN_Q)
cmv(H, RC, "The ketiv at %s reads otherwise." % q, {"kq_claim": True}, ref=key(*quiet))
cmv(H, RC, "There is no ketiv in this span.", {"kq_claim": False, "false_kq_absence_claim": False}, span=SPAN_Q)
# Acts T3 (created): the K/Q note route stays closed at a WEB footnote verse (re-measured: bare [fn] markers only)
fn0 = sorted(tuple(int(x) for x in k_.split(".")[1:]) for k_ in pm["web_footnote_verses"]
             if tuple(int(x) for x in k_.split(".")[1:]) in WEB_VERSES)[0]
FIXTURES["web_footnote_verse"] = key(*fn0)
cmv(H, NEW, "The editorial note at %s records a ketiv/qere." % cv(fn0), {"kq_claim": True}, ref=key(*fn0))
cmv(H, NEW, "No K/Q note stands at %s." % cv(fn0), {"kq_claim": False, "false_kq_absence_claim": False}, ref=key(*fn0))''',
 {"what": "zone vectors re-pointed from Romans' doxology/empty-marker section to every Acts zone verse (8:37, 15:34, 19:40, 19:41, 24:6, 24:7, 24:8, 28:29) on all three types, plus crash-guard, 8:37 WEB-start and K/Q note-route vectors",
  "why": "Romans' zone verses (14:24-26, 16:25) do not exist in Acts; Acts has five zone kinds",
  "evidence": "web_greek_offset_map.json zones (9, five kinds)"}),
(440, 443, r'''# Romans T3 (created there, ported here): the predecessor's double-bracket fixtures (John test lines 394-414) have no
# Acts instance; the fixtures below are sliced by code, each from a verse other than its ported counterpart's
k_dox2, dox_run = pick(((k, w) for k, w in windows({p: RPV[p] for p in SBL_GAP if p != k_dox}, 3)
                        if nfd(w) != w and not bounded_in(w, sbl_j)), "rp_sbl_absent_ported")''', None),
(454, 454, r'''                         and one_run(strip_accents(w))), "mention_created")
# Acts T3 (created): RP's 24:7 (from its separate file; SBLGNT prints none) binds to RP alone, and the words RP numbers
# 19:41 stand in SBLGNT at the end of its 19:40, in SBLGNT's own wording (every run sliced by code)


def _from(kv, n, pred):
    ws = WORD.findall(kv[1])
    for i in range(len(ws) - n + 1):
        cand = " ".join(ws[i:i + n])
        if cand in kv[1] and pure(cand) and one_run(cand) and pred(cand):
            yield kv[0], cand


R247 = sorted(acts_lib.RP_SEPARATE_ONLY)[0]
k_247, r247_run = pick(_from((R247, RPV[R247]), 3, lambda w: nfd(w) != w and not bounded_in(w, sbl_j)), "rp_24_7")
R1941, H1940 = sorted(acts_lib.SBL_RENUMBERED.items())[0]
n1941 = len(WORD.findall(RPV[R1941]))
tail1940 = " ".join(WORD.findall(SBLV[H1940])[-n1941:])
k_s40, s1940_run = pick(((H1940, w) for _k, w in _from((H1940, tail1940), 2, lambda w: True)
                         if w in SBLV[H1940] and nfd(w) != w and not bounded_in(w, rp_j) and bounded_in(w, sbl_j)),
                        "sbl_19_40_tail")
k_r41, r1941_run = pick(_from((R1941, RPV[R1941]), 2, lambda w: bounded_in(w, SBLV[H1940])), "rp_19_41_in_sbl_19_40")
check("fixture: 19:41's words close SBLGNT 19:40 (the SBLGNT-worded run stands in no RP verse; the RP run stands in "
      "SBLGNT 19:40 too)", bounded_in(s1940_run, SBLV[H1940]) and not bounded_in(s1940_run, rp_j)
      and bounded_in(r1941_run, RPV[R1941]) and bounded_in(r1941_run, SBLV[H1940]), (k_s40, k_r41))
NV3 = [
    ("n29", "RP's separate-file verse (RP alone)", NEW, "Acts_rp.txt %d:%d (RP's separate-file verse; SBLGNT prints none)"
     % k_247, r247_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n30", "RP's separate-file verse (RP alone)", NEW, "Acts_rp.txt %d:%d, NFD" % k_247, nfd(r247_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n31", "19:41 inside SBLGNT 19:40", NEW, "Acts_sbl.txt %d:%d (the words RP numbers 19:41, SBLGNT wording)" % k_s40,
     s1940_run, {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n32", "19:41 inside SBLGNT 19:40", NEW, "Acts_sbl.txt %d:%d, NFD" % k_s40, nfd(s1940_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n33", "19:41 inside SBLGNT 19:40", NEW, "Acts_rp.txt %d:%d (a run SBLGNT also prints in its 19:40)" % k_r41,
     r1941_run, {"ok": 1, "defect_count": 0, "src.rp": 1}),
]''', None),
(466, 482, r'''    ("n19", "SBLGNT-absent verse (RP alone)", RC, "Acts_rp.txt %d:%d (SBLGNT prints none)" % k_dox2, dox_run,
     {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n20", "SBLGNT-absent verse (RP alone)", RC, "Acts_rp.txt %d:%d, NFD" % k_dox2, nfd(dox_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n21", "differing verse", RC, "Acts_sbl.txt %d:%d (an rp_sbl_differences verse, SBLGNT wording)" % k_sbd, sbd_run,
     {"ok": 1, "defect_count": 0, "src.sbl": 1}),
    ("n22", "differing verse", RC, "Acts_sbl.txt %d:%d, NFD" % k_sbd, nfd(sbd_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_sbl": 1}),
    ("n23", "differing verse", RC, "Acts_rp.txt %d:%d (an rp_sbl_differences verse, RP wording), NFD" % k_rpd2,
     nfd(rpd2_run), {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n24", "tiers", RC, "Acts_rp.txt %d:%d" % k_rp2, rp2_run, {"ok": 1, "fixed": 0, "defect_count": 0, "src.rp": 1}),
    ("n25", "tiers", RC, "Acts_rp.txt %d:%d, NFD" % k_rp2, nfd(rp2_run),
     {"ok": 0, "fixed": 1, "defect_count": 0, "src.fixed_from_rp": 1}),
    ("n26", "tiers", RC, "Acts_sbl.txt %d:%d, with its critical sign" % k_sg2, sg2_run,
     {"defect_count": 0, "sbl_unsigned": 0, "fixed": 0}),
    ("n27", "tiers", RC, "Acts_sbl.txt %d:%d, sign removed" % k_uns2, uns2_run, {"ok": 0, "sbl_unsigned": 1, "defect_count": 0}),
    ("n28", "tiers", RC, "Acts_rp.txt %d:%d, accent-stripped" % k_men2, men2_run, {"mention": 1, "defect_count": 0}),''', None),
(488, 488, r'''NV += NV2 + NV3''', None),
(513, 513, r'''            if rule.startswith("note~"):   # Romans T3 (created there, ported here): a flag note must carry this text''', None),
(557, 557, r'''    # John's T3 --write case (ported): an SBLGNT-only NFD run becomes the SBL bytes (fixed_from_sbl)''', None),
(564, 566, r'''    # Romans T3 (created there, ported here) and Acts T3 (w06, w07, created): in a verse where RP and SBLGNT differ, in
    # a verse SBLGNT does not print (RP's 24:7) and at 19:41's words inside SBLGNT 19:40, --write supplies the bytes of
    # the witness that carries the run: RP's for an RP-only run, SBLGNT's for an SBLGNT-only one
    for wid_, run_ in (("w03", rpd2_run), ("w04", sbd_run), ("w05", dox_run), ("w06", r247_run), ("w07", s1940_run)):''', None),
(574, 575, r'''    # Acts T3 (created): the WEB source file Acts_web.usfm is refused too
    for arg in [BOOKDIR / w_ for w_ in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm")] + \
               [td / w_ for w_ in ("ACTS_RP.TXT", "ACTS_SBL.TXT", "acts_web_clean.TXT", "ACTS_WEB.USFM")]:''', None),
(582, 582, r'''    # Romans T3 (created there, ported here): a witness argument beside a real file refuses the whole run before anything is read or''', None),
(587, 587, r'''    for w_ in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "Acts_web.usfm"):''', None),
(605, 611, r'''for wid_, k_w, src_w, lin_w in (("w03", k_rpd2, "Acts_rp.txt", RC), ("w04", k_sbd, "Acts_sbl.txt", RC),
                                ("w05", k_dox2, "Acts_rp.txt", RC), ("w06", k_247, "Acts_rp.txt", NEW),
                                ("w07", k_s40, "Acts_sbl.txt", NEW)):
    VEC.append({"id": wid_, "section": "write path (Acts)", "ref": "%s %d:%d" % (src_w, *k_w), "lineage": lin_w,
                "text_source": "%s %d:%d, NFD" % (src_w, *k_w), "tool": NORM})
VEC.append({"id": "r02", "section": "witness refusal (Acts)", "ref": "each witness beside a real file, with --write",
            "lineage": RC + " (extended to Acts_web.usfm)", "text_source": "path only (never read)", "tool": NORM})
VEC.append({"id": "r03", "section": "witness refusal (Acts)", "ref": "each witness by bare relative name",
            "lineage": RC + " (extended to Acts_web.usfm)", "text_source": "name only (never read)", "tool": NORM})
VEC.append({"id": "r04", "section": "witness refusal (Acts)", "ref": "Acts_web.usfm by path and by case-folded name",
            "lineage": NEW, "text_source": "path only (never read)", "tool": NORM})''', None),
(613, 683, r'''# ---------------------------------------------------------------- data, readings and the SBLGNT face (T3, Acts)
WV, RV, SV = sorted(WEB_VERSES), sorted(RP_VERSES), sorted(SBL_VERSES)
check("verse counts: 1004 WEB verses over 28 chapters (verse_inventory counts), 1005 RP, 1002 SBLGNT",
      (len(WV), len(RV), len(SV), len(acts_lib.VERSE_COUNT), sum(acts_lib.VERSE_COUNT.values())) == (1004, 1005, 1002, 28, 1004)
      and (len(RPV), len(SBLV)) == (1005, 1002), (len(WV), len(RV), len(SV)))
cnt_ne = {c: (acts_lib.VERSE_COUNT[c], max(v for cc, v in WV if cc == c)) for c in acts_lib.VERSE_COUNT
          if acts_lib.VERSE_COUNT[c] != max(v for cc, v in WV if cc == c)}
check("a count is not a last verse: chapters 8, 15 and 24 count 39, 40 and 26 WEB verses numbered to 40, 41 and 27",
      cnt_ne == {8: (39, 40), 15: (40, 41), 24: (26, 27)}, cnt_ne)
check("the faces: RP minus WEB is 24:7; WEB minus SBLGNT is 19:41 and 28:29; SBLGNT prints nothing RP lacks",
      sorted(RP_VERSES - WEB_VERSES) == [(24, 7)] and sorted(WEB_VERSES - SBL_VERSES) == [(19, 41), (28, 29)]
      and not (SBL_VERSES - RP_VERSES) and set(RPV) == RP_VERSES and set(SBLV) == SBL_VERSES)
bad_id = [p_ for p_ in WV if not (acts_lib.web_to_greek(*p_) == p_ and acts_lib.greek_to_web(*p_) == p_
                                  and acts_lib.mt_to_web_all(*p_) == [p_] and acts_lib.web_to_mt(*p_) == p_)]
check("zero-offset readings hold over every WEB verse (1004: web_to_greek, greek_to_web, mt_to_web_all, web_to_mt)",
      len(WV) == 1004 and not bad_id, bad_id[:5])
brk = [p_ for p_ in RV if not (acts_lib.web_to_greek(*p_) == p_ and acts_lib.greek_to_web(*p_) == p_
                               and acts_lib.mt_to_web_all(*p_) == [p_])]
check("over the 1005 RP verses those equalities break only at 24:7 (no WEB verse: each mapping is None or [])",
      brk == [(24, 7)] and acts_lib.web_to_greek(24, 7) is None and acts_lib.greek_to_web(24, 7) is None
      and acts_lib.mt_to_web_all(24, 7) == [], brk)
check("sbl_prints is False only at 19:41, 24:7 and 28:29 over the RP face, and matches Acts_sbl.txt at every verse",
      SBL_GAP == [(19, 41), (24, 7), (28, 29)]
      and all(acts_lib.sbl_prints(*p_) == (p_ in SBLV) for p_ in RV + sorted(acts_lib.WEB_EMPTY)), SBL_GAP)
check("sbl_ref: 19:41 -> 19:40 (its words close SBLGNT 19:40), itself on the SBLGNT face, None at 24:7, 28:29, 8:37, 15:34",
      acts_lib.sbl_ref(19, 41) == (19, 40) and all(acts_lib.sbl_ref(*p_) == p_ for p_ in SV)
      and all(acts_lib.sbl_ref(*p_) is None for p_ in ((24, 7), (28, 29), (8, 37), (15, 34))))
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location("check_marks_under_test", TOOLS / CM)
_cmm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cmm)
for face_, vs_ in (("WEB", WV), ("RP", RV), ("SBLGNT", SV)):
    bad_r = [p_ for p_ in vs_ if _cmm.readings(*p_) != [p_]]
    check("check_marks.readings over all %d %s verses is the one direct pair" % (len(vs_), face_),
          len(vs_) == {"WEB": 1004, "RP": 1005, "SBLGNT": 1002}[face_] and not bad_r, bad_r[:5])
# Acts T3 (created): readings per zone kind, exhaustively
OM = json.loads((BOOKDIR / "web_greek_offset_map.json").read_text(encoding="utf-8"))
zk = {}
for z_ in OM.get("zones", []):
    zk.setdefault(z_.get("kind"), set()).add(tuple(int(x) for x in z_["ref"].split(".")[1:]))
check("the offset map: offset zero throughout, identity_throughout false, 9 zones of five kinds matching acts_lib",
      OM.get("identity_throughout") is False and OM.get("ref_offset_zero_throughout") is True
      and len(OM.get("zones", [])) == 9 and all(z_.get("offset") == 0 for z_ in OM["zones"])
      and zk == {"web_empty_marker": set(acts_lib.WEB_EMPTY), "absent_in_sbl": set(acts_lib.SBL_ABSENT),
                 "rp_separate_file_only": set(acts_lib.RP_SEPARATE_ONLY),
                 "rp_alternate_file_differs": set(acts_lib.RP_SEPARATE_DIFFERS),
                 "sbl_renumbered": set(acts_lib.SBL_RENUMBERED)}, {k_: sorted(v_) for k_, v_ in zk.items()})
ZEXP = {(8, 37): [], (15, 34): [], (24, 7): [(24, 7)], (28, 29): [(28, 29)], (24, 6): [(24, 6)], (24, 8): [(24, 8)],
        (19, 41): [(19, 41)], (19, 40): [(19, 40)]}
check("readings per zone kind: web_empty_marker 8:37 and 15:34 -> []; 24:7 (web_empty_marker, absent_in_sbl, "
      "rp_separate_file_only) -> its RP pair; 28:29 (absent_in_sbl), 24:6 and 24:8 (rp_alternate_file_differs), 19:41 "
      "(sbl_renumbered) and its SBLGNT host 19:40 -> the one pair",
      all(_cmm.readings(*p_) == e_ for p_, e_ in ZEXP.items()), {cv(p_): _cmm.readings(*p_) for p_ in ZEXP})
check("the zone verses on each face: 8:37 and 15:34 on none; 24:7 on RP only; 19:41 and 28:29 on WEB and RP, not SBLGNT",
      all(p_ not in RP_VERSES | WEB_VERSES | SBL_VERSES for p_ in ((8, 37), (15, 34)))
      and (24, 7) in RP_VERSES and (24, 7) not in WEB_VERSES and (24, 7) not in SBL_VERSES
      and all(p_ in WEB_VERSES and p_ in RP_VERSES and p_ not in SBL_VERSES for p_ in ((19, 41), (28, 29))))
check("the web_empty_markers (8:37, 15:34, 24:7): no WEB verse maps them, SBLGNT prints none, RP prints only 24:7 (its "
      "separate file), and the inventory does not count them", EMPTY_ == [(8, 37), (15, 34), (24, 7)] and all(
          acts_lib.web_to_greek(*p_) is None and not acts_lib.sbl_prints(*p_) and p_ not in SBLV
          and (p_ in RPV) == (p_ in acts_lib.RP_SEPARATE_ONLY) for p_ in EMPTY_)
      and sum(acts_lib.VERSE_COUNT.values()) == len(WV), EMPTY_)
check("language_of is Greek at every WEB verse (no language zone)", {acts_lib.language_of(*p_) for p_ in WV} == {"Greek"})
P_SINGLE = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if nfc(t_) != t_)
check("witness letters and marks are NFC (RP, SBL); punctuation singletons only: %s" % P_SINGLE,
      all(nfc(x) == x for x in ("".join(nfc(ch) if unicodedata.category(ch)[0] == "P" else ch for ch in t_)
                                for t_ in list(RPV.values()) + list(SBLV.values()))))
U387 = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if chr(0x0387) in t_)
U37E = sorted("%s %d:%d" % (n_, *k_) for n_, vs_ in (("rp", RPV), ("sbl", SBLV)) for k_, t_ in vs_.items() if chr(0x037E) in t_)
check("the only non-NFC witness verse is the GREEK ANO TELEIA one (%s), as the normalizer's letters_nfc states; no "
      "witness carries GREEK QUESTION MARK" % U387, P_SINGLE == U387 and len(U387) == 1 and not U37E, (P_SINGLE, U387, U37E))
web_text = (BOOKDIR / "Acts_web_clean.txt").read_text(encoding="utf-8")
HEB_RANGE = "[" + chr(0x0590) + "-" + chr(0x05FF) + "]"
heb = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if re.search(HEB_RANGE, t)]
check("no Hebrew code point (U+0590-U+05FF) in any witness", not heb, heb)
dbl = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if any(ch in t for ch in acts_lib.DOUBLE_BRACKETS)]
check("no double bracket in any Acts witness (the predecessor's double-bracket arms stay disabled)", not dbl, dbl)
DEVICE = re.compile(r"\b(?:keti[bv]|qere|petuchah|setumah|puncta|paseq|selah|parashah)\b", re.I)
dev = [n for n, t in (("rp", rp_j), ("sbl", sbl_j), ("web", web_text)) if DEVICE.search(t)]
check("no Hebrew device word in any Acts witness (the Hebrew-only arms keep EMPTY site sets)", not dev, dev)
check("WEB footnotes: 62 bare [fn] markers on the 60 web_footnote_verses entries (9:29 and 27:28 carry two), the clean "
      "text carrying markers only; each empty marker is a line '[v] N [fn]' and a footnote verse",
      web_text.count("[fn]") == sum(pm["web_footnote_verses"].values()) == 62 and len(pm["web_footnote_verses"]) == 60
      and all("[v] %d [fn]" % p_[1] in web_text.splitlines() and key(*p_) in pm["web_footnote_verses"] for p_ in EMPTY_),
      web_text.count("[fn]"))
check("pmarks counts (RP 100 + 10 mid-verse, WEB 271 + 22 mid-verse, SBL 677, RP-SBL differences 689, WEB footnotes 60, "
      "81 starts shared by RP and WEB)",
      (len(RPS), len(RPM), len(WEBS), len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])), len(SBL),
       len(pm["rp_sbl_differences"]), len(pm["web_footnote_verses"]), len(RPS & WEBS))
      == (100, 10, 271, 22, 22, 677, 689, 60, 81), (len(RPS), len(RPM), len(WEBS), len(SBL)))
off_web = sorted(k_ for k_ in WEBS if tuple(int(x) for x in k_.split(".")[1:]) not in WEB_VERSES)
check("one WEB start stands off the WEB face, at the empty marker 8:37 (kept as pmarks_Acts.json holds it; 270 on "
      "printed verses)", off_web == [key(8, 37)] and len(WEBS) - len(off_web) == 270, off_web)
check("every RP key stands on the WEB face (no RP mark at 24:7) and every SBL key on the SBLGNT face",
      all(tuple(int(x) for x in k_.split(".")[1:]) in WEB_VERSES for k_ in RP)
      and all(acts_lib.sbl_prints(*tuple(int(x) for x in k_.split(".")[1:])) for k_ in SBL))
check("the one RP mid-verse pilcrow that is also an RP start is 24:10", sorted(RPM & RPS) == [key(24, 10)], sorted(RPM & RPS))
check("every RP mid-verse pilcrow stands strictly inside its RP body (0 < offset < body length); RP and WEB share the "
      "mid-verse verses 9:19 and 10:23 only",
      all(0 < off_ < len(RPV[tuple(int(x) for x in k_.split(".")[1:])]) for k_, off_ in pm["rp_paragraph_midverse"].items())
      and sorted(set(pm["rp_paragraph_midverse"]) & set(pm["web_paragraph_midverse"])) == sorted([key(9, 19), key(10, 23)]),
      pm["rp_paragraph_midverse"])''',
 {"what": "data/readings section rewritten: exhaustive readings over 1004 WEB, 1005 RP and 1002 SBLGNT verses, the five zone kinds checked against acts_lib, where each zero-offset equality holds and breaks, Acts counts, U+037E verse, footnote markers, mid-verse facts",
  "why": "the Romans section asserted 433/430 verses, 14:24-26, 16:25, 4 zones, 19 footnotes and its own counts",
  "evidence": "measure_pmarks.json, measure_fixtures.json"}),
(686, 692, r'''LINEAGE_LINE = re.compile(r"\bDan\b|Daniel|Ezek|1Cor|Corinth|cor_lib|\bJer\b|\bIsa\b|\bPs\b|S1-\d|\bE-\d|#e\d|\bT\d-|"
                          r"\bR4|\bK2\b|\bD\d\b|\bW\d\b|lineage|predecessor|\bported\b|§\d|\bP[CD]\(|OW-\d|TOOLFIX|"
                          r"FLAGS-|ruling|\bRom\b|Romans|rom_lib|\bJohn\b", re.I)
# Acts T3: the measured Acts figures the tools may state - the counts (1004 WEB, 1005 RP and 1002 SBLGNT verses; 28
# chapters; 100 RP starts and 10 mid-verse; 271 WEB starts, 270 on printed verses, and 22 mid-verse; 677 SBLGNT sign
# verses; 689 RP-SBLGNT differences; 60 footnote verses with 62 markers; 81 shared starts), the zone verse numbers
# (8:36-38, 15:34, 19:40-41, 24:6-8, 28:29), the chapter counts and last numbers (8: 39/40, 15: 40/41, 24: 26/27,
# chapter 1 ends at 26), the mid-verse pilcrow verses (7:2, 9:19, 10:23, 10:34, 13:16, 15:7, 15:13, 20:18, 24:2,
# 24:10) and the U+037E verse (SBLGNT 3:25)
MEASURED = {1004, 1005, 1002, 28, 100, 10, 271, 270, 22, 677, 689, 60, 62, 81, 36, 37, 38, 15, 34, 19, 40, 41, 24, 29,
            39, 26, 27, 23, 13, 16, 20, 18, 25}
PRED_TOTALS = {357, 437, 879, 878, 433, 430}   # lineage: the predecessor verse totals (Dan 357, 1Cor 437, John 879/878, Romans 433/430); no string may carry one''', None),
(720, 720, r'''        elif tok.type in (tokenize.STRING, tokenize.COMMENT):   # Romans T3 (created there, ported here): comments too (E-65: tokenize sees them)''', None),
(747, 747, r'''# K2-D6: a Python child started without -B caches acts_lib's bytecode inside SP''', None),
(752, 752, r'''# E-19: every file is named; there is no directory glob. citation_sweep.py (the citation_sweep lane's Acts port) is not installed yet.''', None),
]
