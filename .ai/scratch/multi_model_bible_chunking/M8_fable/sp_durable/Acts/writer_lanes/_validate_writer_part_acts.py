#!/usr/bin/env python3
"""Deterministic validation of one Acts writer part (W01..W12).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right.

WRITE SITES (E-67): NONE, as Romans' validator. It prints one JSON object to stdout and writes no file. It starts one
child process, BASE/tools/check_tiling.py (which prints only), with -B and PYTHONDONTWRITEBYTECODE=1; acts_lib (imported
in place) binds greek_lib by exact path and this process sets sys.dont_write_bytecode, so no bytecode is written under
SP/Acts/tools or greek_substrate/tools.

Ported 2026-12-10 from Rom/writer_lanes/_validate_writer_part_rom.py (OW-48; lane acts_writer_tooling_w0_a1#e2,
claude-opus-5-5, grader_fallback (OW-25)). Every Acts fact is read from Acts' own files, by paths relative to BASE:
strategy_plan_Acts.json (parts, parents, cal_no_onset = the five panel notices, zone_dispositions),
acts_device_inventory.json (citation_sweep_constants family pairs; attribution), web_greek_offset_map.json (zones),
pmarks_Acts.json (RP pilcrows, WEB paragraph starts, SBLGNT sign sites, RP/SBLGNT differences), book_strategy_Acts.md
(§2 rule 4 pairs, §3 shift table, §5 same-parent pairs, §6 long parents and catalogue lists, §8 rules 6 and 7, §10 C4
source slices) and the witnesses through acts_lib. Verses are literals only where the §10 text names them (C2's six
notice verses, C3's eight, C4's six spans, C5's retold portions and accounts, C6's two letters and 23:30); each is
asserted against the artifacts at start-up (fail closed). Romans' arms with no Acts meaning are gone (me genoito,
catenae, the 14:24-26 doxology zone, 16:25, seam grades, 16:20, the TB class rulings N, C1-R5, S6 and T).

ARMS (book_strategy_Acts.md §10, read whole; L = literal predicate, A = this port's ASSUMED reading of the §10 words).
Problems make the verdict RED; warnings never do. "Named" means a bare C:V, a C:V range end or an Acts.C.V token end.
  C1  (A) every row's onset evidence (boundary_rationale, boundary_evidence_refs) holds, in a clause free of a negator,
      a frame-change kind word (time, place, cast, audience, travel) AND a Greek run byte-exact in RP at the row's first
      verse. WARNING C1-DEVICE-VERSE when the first verse is a device-family verse of the inventory. Left to reviewers:
      whether the named kind is real and whether the onset rests on more than the device.
  C2  (L sites; A form) the plan's cal_no_onset verses (the five panel notices) are asserted to be parent ends. A row
      holding 2:41, 2:47, 4:4, 5:14, 11:21 or 11:24 carries notice_scope {"C:V": closes_preceding | opens_following |
      stands_alone} for each such verse it holds, and no other key. Left to reviewers: "argues both sides".
  C3  (L sites; A form) at 4:1, 10:44, 22:22, 26:24 (interruptions) and 2:37, 7:54, 13:42, 17:32 (reactions), each
      asserted to be the second verse of a §5 same-parent pair: a row opening at the verse (the default) names it in
      boundary_rationale, counterevidence or strongest_rejected_alternative; a row holding it without opening there (a
      departure) names it in boundary_rationale. A row opening at either verse of a §2 rule 4 pair (parsed) names the
      other verse in one of those three fields. Each §5 pair is asserted to lie in one parent. Left to reviewers: the
      weighing itself.
  C4  (L spans; A departure and source) no row seam falls strictly inside 2:16-2:21, 2:25-2:28, 8:32-8:33, 13:33-13:35,
      15:15-15:18 or 28:25-28:27 unless the row opening there or the row before it carries a "depart..." word and names
      a verse of that span in boundary_rationale. A row holding a formula verse of §10 C4's source list (parsed, each
      slice asserted byte-exact in RP; the verse that "names no source" excluded) carries that RP slice.
  C5  (L sites; A form) a row holding any verse of 11:4-17, 22:6-16 or 26:12-18 is typed retold_account or
      speech_with_frame (unit_type or secondary_unit_type) and names, in cross_reference, a verse of the account it
      retells (10:1-48 for 11:4-17; 9:1-19 for the others). A row holding 9:7 names 22:9 and vice versa. Left to
      reviewers: the retelling's extent and that the tellings' difference grounds no seam.
  C6  (L) no row seam falls strictly inside 15:23-15:29 or 23:26-23:30; a row holding 23:30 (asserted an RP/SBLGNT
      difference verse) carries the SBLGNT reading (an sbl: token on it, "SBLGNT reads/prints" with 23:30 named, or an
      SBLGNT-only byte-exact run of it).
  C7  (L 3a; A 3b) (a) every pmarks sign verse of the span is named. (b) a Greek run byte-exact in RP at a difference
      verse of the span or of a verse the string cites, standing in a warrant field (boundary_rationale,
      boundary_evidence_refs, counterevidence, strongest_rejected_alternative), whose skeleton words are not contiguous
      in that verse's SBLGNT text or touch a sign there, needs the SBLGNT reading in the row (as C6). No dedicated
      quotation field exists in the schema; quotations stay inline (ASSUMED reading of "quotation field").
  C8  (L) tokens: web: names only WEB verses, rp: only RP verses, sbl: only SBLGNT verses (acts_lib's sets, asserted
      equal to the offset map's zones); no ref of any kind names 8:37 or 15:34; a span never starts or ends off the WEB
      face. (A) disclosures: a row holding 19:41 has a clause naming SBLGNT and 19:40; a row holding 24:6 or 24:8 names
      the separate file (or ACT24.csv) and carries [UNAVAILABLE]; a row running across 24:7 carries a byte-exact RP
      run of 24:7 and names the separate file; a row holding 24:7 or 28:29 has a clause naming SBLGNT, an absence word
      and the verse. §6: no row ends at 19:40 (19:40 and 19:41 share one row).
  C9  (A) a row whose first or last verse belongs to a §3 shift pair (parsed: seven pairs plus 25:7/25:8, asserted
      equal to §8 rule 7's list) names both verses, says SBLGNT, and carries a byte-exact RP run and a byte-exact
      SBLGNT run of a pair verse. WARNING S8-R7 for an interior pair whose two verses are not both named.
  C10 (L form; A clauses) boundary_rationale, counterevidence, strongest_rejected_alternative, a non-empty
      boundary_evidence_refs and a non-empty device_notes each carry [TIER] (square brackets, capitals); a clause of
      four or more words without one is a WARNING. A parenthesised tier word is the wrong form (problem). A clause
      naming a pilcrow, a paragraph start or a sign carries a tier, and, unless negated, [EXTRACTED] or [INFERRED]. An
      un-negated "language zone" claim is a problem. A file name (.py .json .jsonl .txt .md .csv .usfm) in a prose field
      is a problem (it belongs in provenance); the RP separate file's own name is exempt (§3 names it). Left to
      reviewers: whether a negative MEASURED claim had a named sweep.
  C11 (L list; A ellipsis) no field holds TBD, TODO, XXX, ???, an angle-bracket or brace placeholder, or a bare
      ellipsis: a whole value, a bracketed one, or one ending a value, outside a quotation.
  C12 (L lengths ASSUMED by §10) prose fields (every string field but the structural keys; tags included), with
      quoted segments removed («», “”, "", ''), hold no 4 consecutive greek_lib skeleton words and no 6 consecutive
      English words (acts_lib.norm_english, lower-cased, a hyphenated word one word) of the span or a cited verse.
  C13 (A) a clause claiming an RP pilcrow ("pilcrow") or a WEB paragraph start at a named verse is checked against
      pmarks (verse-start and mid-verse lists): a miss is a problem, tagged off-by-one when the mark stands one verse
      away; a front-seam claim must name the row's first verse and an end-seam claim the verse after its last; a
      negated claim naming a marked verse, or denying a mark in "the span", is a problem.
  C14 (A) a row opening at a chapter's first verse cites no pilcrow absence in its evidence, counterevidence or rival
      fields, unless the clause says it is no evidence or no ground.
  C15 reviewer reading. WARNING C15-REVIEW naming the §8 rule 6 verses the span holds; WARNING C15-TEACHING for any
      clause that names a church, tradition or school or says what one holds, whatever its tier (R40, R41).
  K12-K14 real reasons (the owner's order of 2026-12-14; ported from Matthew's validator, same numbers): the rival is
      named by a verse (K12); no reason sentence of five words or more stands in two rows (K13; a warning, K13-FRAME,
      when only the verse numbers differ); boundary_rationale quotes two or more words of the verse before the unit,
      English or Greek (K14; the book's first unit excepted).
  SCHEMA Romans' 23 fields plus counterevidence (§10 C7, C10), cross_reference (C5), notice_scope (C2), provenance
      (C10) and secondary_unit_type (§6 combined types); unit_type in §6's closed 14; prologue opens at 1:1 and a
      catalogue row holds a verse of §6's lists (A); a single row over a §6 long parent is a defect; one-verse rows and
      rows above 9 verses are WARNINGS (§6 target 4-9, A). Fixed: book "Acts", model_id "M8_fable", review_status
      "pending", writer_part, non_authorizing true, language "G", decision_id "<part>-NNN", chunk_index_in_book.
  TILING exact cover of the part's WEB range here AND by the installed tools/check_tiling.py; SEAMS no row straddles
      a parent start; parent_collection opens with the holding parent's id.
  GREEK every Greek run stands byte-exact in Acts_rp.txt or Acts_sbl.txt (E-01); a row carrying Greek holds the
      inventory's attribution.greek line exactly once (§3: the terms travel with any quotation).
  E-65 a row naming Dan, Daniel, Ezek, Ezekiel, 1Cor, Revelation, Hebrews or Matthew is a WARNING (John, Mark, Luke,
      Romans and Corinthians are Acts persons, peoples or the Luke 24 overlap).

usage: _validate_writer_part_acts.py [ROWS.jsonl | --rows ROWS.jsonl] --part W01..W12 [--attempt ATTEMPT_ID]
       [--book-index [COMBINED.jsonl]] [--book-dir SP/Acts]   (read-only; --book-dir defaults to BASE)
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parents[1]   # SP/Acts once installed at SP/Acts/writer_lanes/

ROM_FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
              "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
              "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
              "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
              "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
ADDED = ["counterevidence", "cross_reference", "notice_scope", "provenance", "secondary_unit_type"]
FIELDS = ROM_FIELDS + ADDED
UNIT_TYPES = {"prologue", "narrative_episode", "speech_with_frame", "retold_account", "community_summary",
              "growth_notice", "travel_notice", "miracle_account", "vision_account", "hearing_scene", "prayer", "letter",
              "catalogue", "voyage_narrative"}
SPEECH_TYPES = {"retold_account", "speech_with_frame"}
CONFIDENCE = {"high", "medium", "medium_low", "low"}
SCOPES = {"closes_preceding", "opens_following", "stands_alone"}
PARTS = ["W%02d" % i for i in range(1, 13)]
STRUCTURAL = {"decision_id", "book", "model_id", "chunk_index_in_book", "span", "confidence", "non_authorizing",
              "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
              "writer_attempt_id", "language", "wj_or_red_letter_considered", "frontier_flag_considered",
              "cross_reference", "notice_scope", "provenance", "secondary_unit_type"}
EVIDENCE = ("boundary_rationale", "boundary_evidence_refs")
WARRANT = EVIDENCE + ("counterevidence", "strongest_rejected_alternative")      # C7: warrant, counterevidence, rival
WEIGH = ("boundary_rationale", "counterevidence", "strongest_rejected_alternative")   # C3
TIERS = "MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE"
TIER = re.compile(r"\[(%s)\]" % TIERS)
PAREN_TIER = re.compile(r"\((%s)\)" % TIERS)
SPAN = re.compile(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
BARE_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})-(?:(\d{1,2}):)?(\d{1,3})(?![\d:])")
REF_TOK = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Acts\.(\d+)\.(\d+)(?:-(?:Acts\.)?(\d+)(?:\.(\d+))?)?")
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FOREIGN_TOK = re.compile(r"\b(oshb|mt):")
E65 = re.compile(r"\b(Dan|Daniel|Ezek|Ezekiel|1Cor|Revelation|Hebrews|Matthew)\b")
FRAME = re.compile(r"\b(?:time|place|cast|audience|travel)\b", re.I)
NEGATOR = re.compile(r"\b(?:no|not|none|neither|nor|without|never|lacks|absent)\b|n['’]t\b", re.I)
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
ABSENCE = re.compile(r"absent|absence|lacks|omits|does not print|prints no\b|prints nothing", re.I)
SEPFILE = re.compile(r"separate file", re.I)
MARK = re.compile(r"pilcrow|paragraph start", re.I)
SIGNWORD = re.compile(r"critical sign|\bsign verse|SBLGNT sign", re.I)
LANGZONE = re.compile(r"language[- ]zone", re.I)
FILENAME = re.compile(r"\b[\w-]+\.(?:py|json|jsonl|txt|md|csv|usfm)\b")
PLACEHOLDER = re.compile(r"\bTBD\b|\bTODO\b|XXX|\?\?\?|<[^<>\n]{1,60}>|\{[^{}\n]{0,60}\}")
ELLIPSIS = re.compile(r"^\s*(?:\.\.\.|…)\s*$|[\[(<]\s*(?:\.\.\.|…)\s*[\])>]|\s(?:\.\.\.|…)\s*$")
QUOTED = re.compile("«[^»]*»|“[^”]*”|\"[^\"]*\"|(?<![A-Za-z])'[^'\n]+'(?![A-Za-z])")
NOEVID = re.compile(r"\b(?:no|not|never)\s+(?:evidence|ground)\b", re.I)
SILENT = re.compile(r"\bsilen(?:t|ce)\b", re.I)
DEPART = re.compile(r"\bdepart", re.I)
FRONT = re.compile(r"\bfront|\bopening seam|\bfirst verse", re.I)
ENDSEAM = re.compile(r"\bend[- ]seam|\bclosing seam|after (?:its|the row's) last", re.I)
REQ_PROSE = ("boundary_rationale", "strongest_rejected_alternative")
REASON_END = re.compile(r"(?<=[.!?])[\"”’']?\s+|\n")
EN_QUOTED = re.compile("[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d]")
TEACHING = re.compile(r"\btradition|\bdenominat|\bpatristic|Church Father|\b(?:Catholic|Protestant|Reformed|Lutheran|Anglican|"
                      r"Methodist|Baptists|Pentecostal|[Cc]essationist|Restorationist|Oneness|Adventist|Jehovah)|\b(?:Eastern|Greek) "
                      r"Orthodox|\b(?:churches|church|theologians|commentators|scholars) (?:has |have )?(?:hold|teach|read|see|under"
                      r"stand|take|claim|argue|baptize|held|taught)", re.I)
SBL_READS = re.compile(r"SBL(?:GNT)? (?:reads|prints)")
STRIP = " ,.·;·’ʼ;:"
N_GREEK, N_ENGLISH = 4, 6           # C12 run lengths: ASSUMED by §10 itself until fixtures calibrate them
# Literal sites named by the §10 text itself (each asserted against the artifacts in main()).
C2_NOTICES = ["2:41", "2:47", "4:4", "5:14", "11:21", "11:24"]
C3_VERSES = ["4:1", "10:44", "22:22", "26:24", "2:37", "7:54", "13:42", "17:32"]
C4_SPANS = [("2:16", "2:21"), ("2:25", "2:28"), ("8:32", "8:33"), ("13:33", "13:35"), ("15:15", "15:18"),
            ("28:25", "28:27")]
C5_RETOLD = [("11:4", "11:17", "10:1", "10:48"), ("22:6", "22:16", "9:1", "9:19"), ("26:12", "26:18", "9:1", "9:19")]
C5_PAIR = ("9:7", "22:9")
C6_LETTERS = [("15:23", "15:29"), ("23:26", "23:30")]
C6_FAREWELL = "23:30"
OPENERS, CLOSERS = "⸂⸄", "⸃⸅"   # SBLGNT range signs: a run between them touches a sign (C7)


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def kref(r):
    """'Acts.C.V', 'C:V', a [C, V] pair or a {'ref': ...} object -> (C, V)."""
    if isinstance(r, dict):
        r = r.get("ref") or r.get("verse")
    if isinstance(r, (list, tuple)):
        return int(r[0]), int(r[1])
    return cv(r) if ":" in r else tuple(int(n) for n in r.split(".")[1:3])


def strings(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from strings(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from strings(y, "%s.%s" % (path, k) if path else k)


def ref_spans(s):
    """Every (face, start, end) a string names: Acts.C.V tokens (face web/rp/sbl or None) and bare C:V forms."""
    out = []
    for m in REF_TOK.finditer(s):
        a = (int(m.group(2)), int(m.group(3)))
        b = a if m.group(4) is None else ((a[0], int(m.group(4))) if m.group(5) is None
                                          else (int(m.group(4)), int(m.group(5))))
        out.append((m.group(1), a, b))
    for m in BARE_RANGE.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        out.append((None, a, (int(m.group(3)) if m.group(3) else a[0], int(m.group(4)))))
    for m in BARE_CV.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        out.append((None, a, a))
    return out


def ends_named(s):
    return {z for _, x, y in ref_spans(s) for z in (x, y)}


def reused_reasons(rows, unattr):
    """({sentence: [decision_id, ...]}, {clause with verse numbers masked: [...]}), each in two or more rows (K13)."""
    def words(s):
        s = TIER.sub(" ", s)
        return re.findall(r"[^\W_]+", s.casefold())

    said, frame = {}, {}
    for r in rows:
        for f in REQ_PROSE:
            t = unattr(str(r.get(f) or ""))
            for cut, seen, mask in ((REASON_END, said, False), (CLAUSE, frame, True)):
                for s in cut.split(t):
                    w = words(re.sub(r"\d+(?::\d+)?", "#", s) if mask else s)
                    if len(w) >= 5:
                        seen.setdefault(" ".join(w), {})[r.get("decision_id")] = 1
    many = lambda d: {k: list(v) for k, v in d.items() if len(v) > 1}  # noqa: E731
    return many(said), many(frame)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rows_pos", nargs="?", metavar="ROWS")
    ap.add_argument("--rows")
    ap.add_argument("--part", required=True, choices=PARTS)
    ap.add_argument("--attempt")
    ap.add_argument("--book-dir", default=str(BASE))
    ap.add_argument("--book-index", nargs="?", const="")
    a = ap.parse_args()
    rows_file = a.rows or a.rows_pos
    if not rows_file or (a.rows and a.rows_pos and a.rows != a.rows_pos):
        raise SystemExit("ERROR: give the rows file once, positionally or as --rows")
    BK = Path(a.book_dir).resolve()
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import acts_lib as A  # noqa: E402

    def fail(msg):
        raise SystemExit("ERROR: " + msg)
    plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
    dinv = json.loads((BK / "acts_device_inventory.json").read_text(encoding="utf-8"))
    csc = dinv["citation_sweep_constants"]
    omap = json.loads((BK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Acts.md").read_text(encoding="utf-8")
    pm = A.load_pmarks()
    wit = A.load_witnesses()
    rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    sbl_unsigned = re.sub("[" + A.SIGLA + "]", "", sbl_all)
    # ---- fail-closed start-up assertions: every literal and every parsed list is checked against the artifacts ----
    attr = dinv.get("attribution") or {}
    AG, AE = attr.get("greek"), attr.get("english")
    if not (isinstance(AG, str) and AG.strip() and isinstance(AE, str) and AE.strip()) or AG not in strat \
            or AE not in strat:
        fail("the inventory's attribution.greek / attribution.english lines are missing or are not §3's lines")

    def unattr(t):   # the licence lines are not claims; each becomes a clause break
        return t.replace(AG, "\n").replace(AE, "\n")
    if omap.get("ref_offset_zero_throughout") is not True or omap.get("identity_throughout") is not False:
        fail("the offset map is not 'offset zero, not identity'; every zone needs re-handling")
    zk = {}
    for z in omap["zones"]:
        zk.setdefault(z["kind"], set()).add(kref(z["ref"]))
    lib = {"web_empty_marker": set(A.WEB_EMPTY), "absent_in_sbl": set(A.SBL_ABSENT),
           "rp_separate_file_only": set(A.RP_SEPARATE_ONLY), "rp_alternate_file_differs": set(A.RP_SEPARATE_DIFFERS),
           "sbl_renumbered": set(A.SBL_RENUMBERED)}
    if zk != lib:
        fail("the offset map's zones %s differ from acts_lib's sets %s" % (sorted(zk), sorted(lib)))
    if {kref(z["ref"]) for z in plan["zone_dispositions"]} != set().union(*zk.values()):
        fail("the plan's zone_dispositions do not name exactly the offset map's zone verses (C8)")
    WEBV, RPV, SBLV, NONE = set(A.WEB_VERSES), set(A.RP_VERSES), set(A.SBL_VERSES), set(A.NONE_PRINTS)
    if NONE != zk["web_empty_marker"] - RPV or WEBV & zk["web_empty_marker"] \
            or SBLV & (zk["absent_in_sbl"] | zk["sbl_renumbered"]):
        fail("acts_lib's witness verse sets disagree with the zones (C8)")
    order = sorted(WEBV)
    pos = {x: i for i, x in enumerate(order)}
    nxt = {order[i]: order[i + 1] for i in range(len(order) - 1)}
    prv = {order[i + 1]: order[i] for i in range(len(order) - 1)}

    def vr(s, e):
        return order[pos[s]:pos[e] + 1] if s in pos and e in pos and pos[s] <= pos[e] else []
    part = next(p for p in plan["parts"] if p["id"] == a.part)
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pends = {pe for _, _, pe in parents}

    def one_parent(s, e):
        return any(pos[ps] <= pos[s] and pos[e] <= pos[pe] for _, ps, pe in parents)
    panel = [cv(x) for x in plan["cal_no_onset"]["verses_web"]]                       # C2: the five panel notices
    if len(panel) != 5 or not set(panel) <= pends:
        fail("the plan's cal_no_onset does not list five parent ends (C2)")
    c2 = {cv(x) for x in C2_NOTICES}
    if not c2 <= WEBV or c2 & set(panel):
        fail("C2's six notice verses are not WEB verses outside the five panel notices")
    m = re.search(r"speech-end and reaction or interruption pairs lie in one parent \(([^)]*)\)", strat)
    sp_pairs = [tuple(cv(y) for y in x.strip().split("/")) for x in m.group(1).split(",")] if m else []
    c3 = {cv(x) for x in C3_VERSES}
    if len(sp_pairs) != 12 or not all(one_parent(p, q) for p, q in sp_pairs) or not c3 <= {q for _, q in sp_pairs}:
        fail("§5's twelve same-parent pairs are missing, cross a parent seam, or omit a C3 verse (C3)")
    m = re.search(r"stands in the verse before the address \(([^)]*)\)", strat)
    r4 = [tuple(cv(y) for y in x.strip().split("/")) for x in m.group(1).split(",")] if m else []
    if not r4 or not all(p in WEBV and q in WEBV for p, q in r4):
        fail("§2 rule 4 carries no readable pair list (C3)")
    c4 = [(cv(s), cv(e)) for s, e in C4_SPANS]
    s10 = strat[strat.index("\n## §10 "):]
    c4txt = s10[s10.index("- **C4,"):s10.index("- **C5,")]
    nosrc = {cv(x) for x in re.findall(r"(\d+:\d+) names no source", c4txt)}
    c4src = {}
    for v, q in re.findall("RP (\\d+:\\d+) «([^»]+)»", c4txt):
        x, q = cv(v), q.strip(STRIP)
        if q not in rp.get(x, ""):
            fail("§10 C4's source slice at %s is not byte-exact in RP" % v)
        if x not in nosrc:
            c4src[x] = q
    retold = [(vr(cv(a_), cv(b_)), vr(cv(c_), cv(d_))) for a_, b_, c_, d_ in C5_RETOLD]
    c6 = [(cv(s), cv(e)) for s, e in C6_LETTERS]
    if not c4src or not all(one_parent(s, e) for s, e in c4 + c6) or not all(r_ and c_ for r_, c_ in retold):
        fail("a C4 span or C6 letter crosses a parent seam, a C5 range is not a WEB range, or C4 names no source")
    diff = {kref(r) for r in pm["rp_sbl_differences"]}
    signs = {kref(r) for r in pm["sbl_variant_sites"]}
    if cv(C6_FAREWELL) not in diff:
        fail("23:30 is not an RP/SBLGNT difference verse in pmarks (C6)")
    s3 = strat[strat.index("**Verse-division shifts.**"):strat.index("Two of the pairs bear")]
    shifts = [(cv(p), cv(q)) for p, q in re.findall(r"^\| (\d+:\d+)/(\d+:\d+) \|", s3, re.M)]
    s8 = strat[strat.index("\n## §8 "):strat.index("\n## §9 ")]
    m = re.search(r"every verse-division shift pair it holds \(([^)]*)\)", s8)
    r7 = [(cv(p), cv(q)) for p, q in re.findall(r"(\d+:\d+)/(\d+:\d+)", m.group(1))] if m else []
    if len(shifts) != 8 or sorted(shifts) != sorted(r7) or not all(p in WEBV and q in WEBV for p, q in shifts):
        fail("the §3 shift table and §8 rule 7's shift list disagree, or are not eight WEB pairs (C9)")
    s6 = strat[strat.index("\n## §6 "):strat.index("\n## §7 ")]
    m = re.search(r"The long parents are ((?:P\d\d, )+P\d\d) and (P\d\d)\.", s6)
    longp = (set(m.group(1).split(", ")) | {m.group(2)}) if m else set()
    m = re.search(r"catalogue \(the lists at ([^)]*)\)", s6)
    catv = {z for _, x, y in (ref_spans(m.group(1)) if m else []) for z in vr(x, y)}
    if not longp or not longp <= {pid for pid, _, _ in parents} or not catv:
        fail("§6 names no long parents of the plan, or no catalogue lists")
    m = re.search(r"The contested readings are those at (.*?)\. Source", s8)
    contested = {z for _, x, y in (ref_spans(m.group(1)) if m else []) for z in vr(x, y)}
    if not contested:
        fail("§8 rule 6 carries no contested-reading list (C15)")
    dev = {}
    for k, v in csc.items():
        if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"):
            for p_ in v:
                dev.setdefault(kref(p_), k[:-6])
    if not dev:
        fail("the inventory's citation_sweep_constants carry no device family pairs (C1)")
    rpm = {kref(r) for r in pm["rp_paragraph_starts"]} | {kref(r) for r in pm["rp_paragraph_midverse"]}
    webm = {kref(r) for r in pm["web_paragraph_starts"]} | {kref(r) for r in pm["web_paragraph_midverse"]}
    gcache, ecache = {}, {}

    def greek_letters(s):
        return sum(1 for ch in s if A.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def runs(s):
        return [q for q in (x.strip(STRIP) for x in A.GREEK_RUN.findall(s)) if greek_letters(q) >= 2]

    def grams(text, n):
        t = A.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def egrams(text, n):
        t = re.findall(r"[a-z0-9']+(?:-[a-z0-9']+)*", A.norm_english(text).lower())
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def sbl_text(x):
        return sbl.get(A.SBL_RENUMBERED.get(x, x), "")

    def vgrams(x):
        if x not in gcache:
            gcache[x] = grams(rp.get(x, ""), N_GREEK) | grams(sbl_text(x), N_GREEK)
        return gcache[x]

    def wgrams(x):
        if x not in ecache:
            ecache[x] = egrams(re.sub(r"\[fn\]", " ", web.get(x, "")), N_ENGLISH)
        return ecache[x]

    def sbl_tokens(text):
        out, inside = [], False
        for w in text.split():
            signed = inside or any(ch in A.SIGLA for ch in w)
            if any(ch in OPENERS for ch in w):
                inside = True
            if any(ch in CLOSERS for ch in w):
                inside = False
            out += [(t, signed) for t in A.skeleton(re.sub("[" + A.SIGLA + "]", "", w)).split()]
        return out

    def needs_sbl(q, x):   # C7 3(b): not contiguous in SBLGNT, or on or across a sign
        rt, st = A.skeleton(q).split(), sbl_tokens(sbl_text(x))
        k = len(rt)
        return not any([t for t, _ in st[i:i + k]] == rt and not any(g for _, g in st[i:i + k])
                       for i in range(len(st) - k + 1))

    def sbl_disclosed(x, blob, row_runs):
        h = A.SBL_RENUMBERED.get(x, x)
        for t in re.finditer(r"sbl:Acts\.\d+\.\d+(?:-(?:Acts\.)?\d+(?:\.\d+)?)?", blob):
            if h in A.expand_ref_token(t.group(0)):
                return True
        if SBL_READS.search(blob) and re.search(r"(?<![\w.:])%d:%d(?!\d)" % x, blob):
            return True
        return any(q in sbl_text(x) and q not in rp.get(x, "") for q in row_runs)

    def cites(s):
        return {z for _, x, y in ref_spans(s) for z in (vr(x, y) or [x, y]) if z in RPV}

    rows = [json.loads(x) for x in Path(rows_file).read_text(encoding="utf-8").splitlines() if x.strip()]
    problems, warnings = [], []
    base = None
    if a.book_index is not None:
        comb = {}
        for x in Path(a.book_index).read_text(encoding="utf-8").splitlines():
            if x.strip():
                c = json.loads(x)
                comb[c.get("decision_id")] = c.get("chunk_index_in_book")
        first = rows[0].get("decision_id") if rows else None
        base = comb.get(first)
        if type(base) is not int:
            problems.append("--book-index: %s gives no integer chunk_index_in_book for the slice's first row %r"
                            % (Path(a.book_index).name, first))
            base = None
    want = vr(cv(part["start"]), cv(part["end"]))
    wset = set(want)
    seen, spans, holder = {}, [], {}
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the %d %s" % (did, len(FIELDS), extra))
        fixed = {"book": "Acts", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
                 "non_authorizing": True, "decision_id": "%s-%03d" % (a.part, n), "chunk_index_in_book": n,
                 "language": "G"}
        if a.attempt:
            fixed["writer_attempt_id"] = a.attempt
        if a.book_index is not None:
            del fixed["chunk_index_in_book"]
            if base is not None and r.get("chunk_index_in_book") != base + n - 1:
                problems.append("%s: chunk_index_in_book is %r, expected %r (--book-index)"
                                % (did, r.get("chunk_index_in_book"), base + n - 1))
        for k, v in fixed.items():
            if r.get(k) != v:
                problems.append("%s: %s is %r, expected %r" % (did, k, r.get(k), v))
        ut, sut = r.get("unit_type"), r.get("secondary_unit_type")
        if ut not in UNIT_TYPES:
            problems.append("%s: unit_type %r is not in §6's closed 14" % (did, ut))
        if sut is not None and (sut not in UNIT_TYPES or sut == ut):
            problems.append("%s: secondary_unit_type %r is not null or another §6 type (§6 combined types)" % (did, sut))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        for f, t in (("counterevidence", str), ("cross_reference", list), ("notice_scope", dict), ("provenance", list)):
            if f in r and not isinstance(r[f], t):
                problems.append("%s: %s is not a %s (field type)" % (did, f, t.__name__))
        blob = json.dumps(r, ensure_ascii=False)
        texts = {f: "\n".join(s for _, s in strings(r.get(f))) for f in r}
        all_named = {z for _, s in strings(r) for z in ends_named(s)}
        row_runs = [q for _, s in strings(r) for q in runs(s)]
        m = SPAN.match(r.get("span") or "")
        vs = []
        if not m:
            problems.append("%s: unparseable span %r" % (did, r.get("span")))
        else:
            s, e = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
            vs = vr(s, e)
            if not vs:
                problems.append("%s: span %r is not a WEB range; a span never starts or ends on an empty marker or "
                                "off the WEB face (C8)" % (did, r["span"]))
            else:
                spans.append((pos[s], did))
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
            holder[x] = r
        has_greek = False
        for path, s in strings(r):
            if path == "span":
                continue
            prose = path.split("[")[0].split(".")[0] not in STRUCTURAL
            if HEBREW.search(s):
                problems.append("%s %s: Hebrew character in an Acts row" % (did, path))
            if FOREIGN_TOK.search(s):
                problems.append("%s %s: oshb: or mt: token" % (did, path))
            if E65.search(s):
                warnings.append("%s %s: names %s (E-65)" % (did, path, E65.search(s).group(0)))
            for face, x, y in ref_spans(s):                                              # C8 token rules
                for z in (x, y):
                    if z in NONE:
                        problems.append("%s %s: names %d:%d, which no witness prints; no row cites it (C8)" % (did, path, *z))
                    elif face and z not in {"web": WEBV, "rp": RPV, "sbl": SBLV}[face]:
                        problems.append("%s %s: a %s: token names %d:%d, which that face does not print (C8)"
                                        % (did, path, face, *z))
                    elif z not in RPV:
                        warnings.append("%s %s: %d:%d is not an Acts verse (another book's ref?)" % (did, path, *z))
            hit = PLACEHOLDER.search(s) or ELLIPSIS.search(QUOTED.sub(" ", s))           # C11
            if hit:
                problems.append("%s %s: placeholder %r (C11)" % (did, path, hit.group(0)))
            for run in runs(s):                                                           # GREEK, E-01
                has_greek = True
                if run in rp_all or run in sbl_all:
                    continue
                if run in sbl_unsigned:
                    warnings.append("%s %s: Greek run stands in SBLGNT only without its signs: %r" % (did, path, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r"
                                    % (did, path, run[:30]))
            if not prose:
                continue
            if PAREN_TIER.search(s):                                                      # C10 form
                problems.append("%s %s: tier %r in parentheses; the one allowed form is [WORD] (C10)"
                                % (did, path, PAREN_TIER.search(s).group(0)))
            for cl in CLAUSE.split(unattr(s)):
                if LANGZONE.search(cl) and not NEGATOR.search(cl):
                    problems.append("%s %s: a language-zone claim; Acts has none (C10): %r" % (did, path, cl[:60]))
                if MARK.search(cl) or SIGNWORD.search(cl):
                    t = set(TIER.findall(cl))
                    if not t:
                        problems.append("%s %s: a mark claim carries no tier (C10): %r" % (did, path, cl[:60]))
                    elif not t & {"EXTRACTED", "INFERRED"} and not NEGATOR.search(cl):
                        problems.append("%s %s: a mark claim is tiered %s, not [EXTRACTED] (presence) or [INFERRED] "
                                        "(what it shows) (C10): %r" % (did, path, sorted(t), cl[:60]))
            fn = [f for f in FILENAME.findall(s) if f != A.RP_SEPARATE_FILE]
            if fn:
                problems.append("%s %s: file name %s in prose; it belongs in provenance (C10)" % (did, path, fn[0]))
            unq = QUOTED.sub(" ", s)                                                      # C12
            ctxv = set(vs) | cites(s)
            gg = set().union(*(vgrams(x) for x in ctxv)) if ctxv else set()
            for run in A.GREEK_RUN.findall(unq):
                if grams(run, N_GREEK) & gg:
                    problems.append("%s %s: unquoted witness run of %d+ skeleton words (C12): %r"
                                    % (did, path, N_GREEK, run.strip()[:30]))
            eg = set().union(*(wgrams(x) for x in ctxv)) if ctxv else set()
            ehit = egrams(A.GREEK_RUN.sub(" ", unq), N_ENGLISH) & eg
            if ehit:
                problems.append("%s %s: unquoted WEB run of %d+ words (C12): %r"
                                % (did, path, N_ENGLISH, " ".join(sorted(ehit)[0])))
        n_ag = sum(s.count(AG) for _, s in strings(r))
        if has_greek and n_ag != 1:
            problems.append("%s: carries Greek and holds the inventory's attribution.greek line %d times, not exactly "
                            "once (GREEK; §3)" % (did, n_ag))
        req = WEIGH + (("boundary_evidence_refs",) if r.get("boundary_evidence_refs") else ()) \
            + (("device_notes",) if unattr(texts.get("device_notes", "")).strip() else ())
        for f in req:                                                                     # C10 required tiers
            txt = unattr(texts.get(f, ""))
            if not TIER.search(txt):
                problems.append("%s: %s carries no [TIER] annotation (C10)" % (did, f))
            else:
                bare = [cl for cl in CLAUSE.split(txt) if len(cl.split()) >= 4 and not TIER.search(cl)]
                if bare:
                    warnings.append("%s: a clause of %s has no tier word (C10, each claim): %r" % (did, f, bare[0][:60]))
        if not vs:
            continue
        home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
        for pid, ps, _ in parents:                                                        # SEAMS
            if ps != vs[0] and ps in vs:
                problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
        pc = str(r.get("parent_collection") or "")
        if re.match(r"P\d\d\b", pc) is None or pc[:3] != home:
            problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
        if "prologue" in (ut, sut) and vs[0] != order[0]:                                # §6 unit rules
            problems.append("%s: a prologue row must open at 1:1 (§6, ASSUMED)" % did)
        if "catalogue" in (ut, sut) and not set(vs) & catv:
            problems.append("%s: a catalogue row holds none of §6's lists (§6, ASSUMED)" % did)
        for pid, ps, pe in parents:
            if pid in longp and vs[0] == ps and vs[-1] == pe:
                problems.append("%s: one row covers all of the long parent %s (§6 under-split defect)" % (did, pid))
        if len(vs) == 1:
            warnings.append("%s: a one-verse row; §6 expects none unless both its sides argue for it" % did)
        if len(vs) > 9:
            warnings.append("%s: %d verses; §6's target is about 4 to 9: confirm one unit" % (did, len(vs)))
        for x, h in A.SBL_RENUMBERED.items():
            if prv.get(x) == h and vs[-1] == h:
                problems.append("%s: ends at %d:%d; %d:%d and %d:%d always share one row (§6; C8)" % (did, *h, *h, *x))
        onset = [s for _, s in strings([r.get(f) for f in EVIDENCE])]                    # C1
        kind = any(FRAME.search(cl) and not NEGATOR.search(cl) for s in onset for cl in CLAUSE.split(s))
        quote = any(q in rp.get(vs[0], "") for s in onset for q in runs(s))
        if not (kind and quote):
            problems.append("%s: onset evidence lacks %s (C1)" % (did, " and ".join(
                w for w, ok in (("a frame-change kind (time, place, cast, audience, travel) in an un-negated clause",
                                 kind), ("an RP quotation of the first verse %d:%d" % vs[0], quote)) if not ok)))
        if vs[0] in dev:
            warnings.append("%s: opens at %d:%d, a %s verse: confirm the onset rests on the named frame change, not "
                            "the device (C1-DEVICE-VERSE)" % (did, *vs[0], dev[vs[0]]))
        ns = r.get("notice_scope") if isinstance(r.get("notice_scope"), dict) else {}     # C2
        need = {"%d:%d" % x for x in c2 if x in vs}
        for k in sorted(need):
            if ns.get(k) not in SCOPES:
                problems.append("%s: holds notice verse %s and notice_scope gives it no closes_preceding, "
                                "opens_following or stands_alone (C2)" % (did, k))
        for k in sorted(set(ns) - need):
            problems.append("%s: notice_scope names %s, not a C2 notice verse of the span (C2)" % (did, k))
        for x in sorted(c3 & set(vs)):                                                    # C3
            ok = (any(x in ends_named(texts.get(f, "")) for f in WEIGH) if vs[0] == x
                  else x in ends_named(texts.get("boundary_rationale", "")))
            if not ok:
                problems.append("%s: holds interruption or reaction verse %d:%d %s without naming it in %s (C3)"
                                % (did, *x, "and opens there (the default)" if vs[0] == x else "without opening there",
                                   "the rationale, counterevidence or rival" if vs[0] == x else "boundary_rationale"))
        for p, q in r4:
            if vs[0] in (p, q):
                o = q if vs[0] == p else p
                if not any(o in ends_named(texts.get(f, "")) for f in WEIGH):
                    problems.append("%s: opens at %d:%d of the §2 rule 4 pair %d:%d/%d:%d without naming %d:%d (C3)"
                                    % (did, *vs[0], *p, *q, *o))
        prev = holder.get(prv.get(vs[0])) if vs[0] in prv else None                       # C4
        for s, e in c4:
            if pos[s] < pos[vs[0]] <= pos[e]:
                spv = set(vr(s, e))
                rats = [str(x.get("boundary_rationale") or "") for x in (r, prev) if x]
                if not any(DEPART.search(t) and ends_named(t) & spv for t in rats):
                    problems.append("%s: a row seam %d:%d/%d:%d falls inside the quotation %d:%d-%d:%d and neither row "
                                    "states a departure naming it (C4)" % (did, *prv[vs[0]], *vs[0], *s, *e))
        for x, q in sorted(c4src.items()):
            if x in vs and q not in blob:
                problems.append("%s: holds formula verse %d:%d without the RP slice of the source it names (C4)"
                                % (did, *x))
        for rv, av in retold:                                                             # C5
            if set(vs) & set(rv):
                if not (ut in SPEECH_TYPES or sut in SPEECH_TYPES):
                    problems.append("%s: holds retold verses %d:%d-%d:%d but is not typed retold_account or "
                                    "speech_with_frame (C5)" % (did, *rv[0], *rv[-1]))
                if not ends_named(texts.get("cross_reference", "")) & set(av):
                    problems.append("%s: holds retold verses %d:%d-%d:%d and cross_reference names nothing of the "
                                    "account %d:%d-%d:%d (C5)" % (did, *rv[0], *rv[-1], *av[0], *av[-1]))
        p7, p9 = cv(C5_PAIR[0]), cv(C5_PAIR[1])
        for x, o in ((p7, p9), (p9, p7)):
            if x in vs and o not in all_named:
                problems.append("%s: holds %d:%d and does not name %d:%d, the other telling (C5)" % (did, *x, *o))
        for s, e in c6:                                                                    # C6
            if pos[s] < pos[vs[0]] <= pos[e]:
                problems.append("%s: a row seam %d:%d/%d:%d falls inside the letter %d:%d-%d:%d (C6)"
                                % (did, *prv[vs[0]], *vs[0], *s, *e))
        fw = cv(C6_FAREWELL)
        if fw in vs and not sbl_disclosed(fw, blob, row_runs):
            problems.append("%s: holds %d:%d without the SBLGNT reading of the farewell (C6)" % (did, *fw))
        unl = [x for x in vs if x in signs and x not in all_named]                       # C7 (a)
        if unl:
            problems.append("%s: sign verse(s) %s of the span are not named as bare locations (C7, rule 3a)"
                            % (did, ", ".join("%d:%d" % x for x in unl)))
        for f in WARRANT:                                                                 # C7 (b)
            for _, s in strings(r.get(f)):
                for q in runs(s):
                    cands = [x for x in sorted(set(vs) | cites(s)) if q in rp.get(x, "")]   # ASSUMED: an ambiguous
                    owed = [x for x in cands if x in diff and sbl_text(x) and needs_sbl(q, x)   # quotation is judged
                            and not sbl_disclosed(x, blob, row_runs)]                          # at every verse it fits
                    for x in owed[:1] if cands and len(owed) == len(cands) else []:
                            problems.append("%s %s: RP quotation %r at difference verse %d:%d falls on or across a "
                                            "sign or is not contiguous in SBLGNT, and the row does not carry the "
                                            "SBLGNT reading (C7, rule 3b)" % (did, f, q[:30], *x))
        held = set(vs) | {x for x in RPV - WEBV if vs[0] < x < vs[-1]}                    # C8 disclosures
        clauses = [cl for _, s in strings(r) for cl in CLAUSE.split(s) if not SIGNWORD.search(cl)]   # a sign
        named_ns = {z for cl in clauses for z in ends_named(cl)}         # listing names verses, but discloses nothing
        sepf = bool(SEPFILE.search(blob)) or A.RP_SEPARATE_FILE in blob
        for x in sorted(held & zk["sbl_renumbered"]):
            h = A.SBL_RENUMBERED[x]
            if not any("SBLGNT" in cl and {h, x} <= ends_named(cl) for cl in clauses):
                problems.append("%s: holds %d:%d without a clause naming SBLGNT and %d:%d, where SBLGNT prints its "
                                "words (C8)" % (did, *x, *h))
        for x in sorted(held & zk["rp_alternate_file_differs"]):
            if not (sepf and "[UNAVAILABLE]" in blob):
                problems.append("%s: holds %d:%d without disclosing RP's separate file's own text as [UNAVAILABLE] "
                                "(C8)" % (did, *x))
        for x in sorted(held & zk["rp_separate_file_only"]):
            if not (sepf and any(q in rp.get(x, "") for q in row_runs)):
                problems.append("%s: runs across %d:%d without quoting RP %d:%d and naming the separate file (C8)"
                                % (did, *x, *x))
        for x in sorted(held & zk["absent_in_sbl"]):
            if not any("SBLGNT" in cl and ABSENCE.search(cl) and x in ends_named(cl) for cl in clauses):
                problems.append("%s: holds %d:%d without a clause disclosing SBLGNT's absence there (C8)" % (did, *x))
        for p, q in shifts:                                                               # C9; §8 rule 7
            pr = {p, q}
            if vs[0] in pr or vs[-1] in pr:
                ok = (pr <= named_ns and "SBLGNT" in blob and any(g in rp.get(z, "") for g in row_runs for z in pr)
                      and any(g in sbl.get(z, "") for g in row_runs for z in pr))
                if not ok:
                    problems.append("%s: an edge falls on the shift pair %d:%d/%d:%d without both verses named and an "
                                    "RP and an SBLGNT slice (C9)" % (did, *p, *q))
            elif pr <= set(vs) and not pr <= named_ns:
                warnings.append("%s: holds the shift pair %d:%d/%d:%d without naming both verses (S8-R7)" % (did, *p, *q))
        for path, s in strings(r):                                                        # C13
            if path.split("[")[0].split(".")[0] in STRUCTURAL:
                continue
            for cl in CLAUSE.split(s):
                if not MARK.search(cl):
                    continue
                layer, marks = ("RP pilcrow", rpm) if "pilcrow" in cl.lower() else ("WEB paragraph start", webm)
                nv = sorted({x for _, x, y in ref_spans(cl) if x == y})
                if NEGATOR.search(cl):
                    bad = [z for z in nv if z in marks]
                    if bad or (not nv and re.search(r"\bspan\b", cl) and set(vs) & marks):
                        problems.append("%s %s: denies an %s that pmarks records%s (C13)"
                                        % (did, path, layer, " at %d:%d" % bad[0] if bad else " in the span"))
                    continue
                for z in nv:
                    if z not in marks:
                        tag = ", off-by-one" if (prv.get(z) in marks or nxt.get(z) in marks) else ""
                        problems.append("%s %s: claims an %s at %d:%d, which pmarks does not record (C13%s)"
                                        % (did, path, layer, *z, tag))
                    if FRONT.search(cl) and z != vs[0]:
                        problems.append("%s %s: a front-seam mark claim names %d:%d, not the row's first verse (C13)"
                                        % (did, path, *z))
                    if ENDSEAM.search(cl) and z != nxt.get(vs[-1]):
                        problems.append("%s %s: an end-seam mark claim names %d:%d, not the verse after the row's "
                                        "last (C13)" % (did, path, *z))
        if vs[0][1] == 1:                                                                 # C14
            for f in WARRANT:
                for cl in CLAUSE.split(texts.get(f, "")):
                    if "pilcrow" in cl.lower() and (NEGATOR.search(cl) or ABSENCE.search(cl) or SILENT.search(cl)) \
                            and not NOEVID.search(cl):
                        problems.append("%s %s: cites a pilcrow absence at a chapter's first verse (C14): %r"
                                        % (did, f, cl[:60]))
        cont = sorted(set(vs) & contested)                                                # C15
        if cont:
            warnings.append("%s: holds §8 rule 6 contested-reading verses %s; neutrality is the reviewers' reading "
                            "(C15-REVIEW)" % (did, ", ".join("%d:%d" % x for x in cont[:6])))
        for f in r:
            hit = [cl for cl in CLAUSE.split(texts.get(f, "")) if TEACHING.search(cl)] if f not in STRUCTURAL else []
            if hit:
                warnings.append("%s %s: a clause names a church, tradition or school or what one holds; state none unless a "
                                "source saved in the project is quoted and named (C15-TEACHING, R40): %r" % (did, f, hit[0][:80]))

    for r in rows:
        alt = str(r.get("strongest_rejected_alternative") or "")
        if not (BARE_CV.search(alt) or REF_TOK.search(alt)):
            problems.append("%s: strongest_rejected_alternative names no verse, so the rival boundary cannot be found (K12)"
                            % r.get("decision_id"))
    def en(x):
        return " %s " % " ".join(re.findall(r"[a-z0-9]+", A.norm_english(x).lower()))

    printed = sorted(v for v, t in web.items() if t.strip())
    for r in rows:
        m = re.match(r"Acts\.(\d+)\.(\d+)-", str(r.get("span") or ""))
        before = [v for v in printed if m and v < (int(m[1]), int(m[2]))]
        if not before:
            continue
        start = (int(m[1]), int(m[2]))
        prior = [before[-1]] + [v for v in rp if before[-1] < v < start]   # RP alone prints 24:7
        b, why = before[-1], str(r.get("boundary_rationale") or "")
        eng = any(len(en(q).split()) > 1 and en(q) in en(web[b]) for q in EN_QUOTED.findall(why))
        grk = any(len(g.strip(STRIP).split()) > 1 and any(g.strip(STRIP) in t.get(v, "") for v in prior for t in (rp, sbl))
                  for g in A.GREEK_RUN.findall(why))
        if not (eng or grk):
            problems.append("%s: boundary_rationale quotes no words of %d:%d, the verse before the unit, so the close of "
                            "the unit before cannot be seen (K14)" % (r.get("decision_id"), *b))
    said, frame = reused_reasons(rows, unattr)
    for s, ids in said.items():
        problems.append("%s: the same sentence stands as a reason in %d rows (K13): %r" % (", ".join(map(str, ids[:6])), len(ids), s[:90]))
    for s, ids in frame.items():
        if not any(s in re.sub(r"\d+(?: \d+)?", "#", x) for x in said):
            warnings.append("%s: K13-FRAME: the same wording in %d rows, with at most the verse numbers changed; say what is "
                            "particular to each passage: %r" % (", ".join(map(str, ids[:6])), len(ids), s[:90]))

    if [p for p, _ in spans] != sorted(p for p, _ in spans):
        problems.append("rows are not in span order")
    miss = [x for x in want if x not in seen]
    over = [x for x in seen if x not in wset]
    if miss:
        problems.append("TILING GAP: %d verses uncovered, first %s" % (len(miss), miss[:5]))
    if over:
        problems.append("TILING OVERRUN: %d verses outside the part, first %s" % (len(over), over[:5]))
    rng = "Acts.%d.%d-Acts.%d.%d" % (cv(part["start"]) + cv(part["end"]))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    ct = subprocess.run([sys.executable, "-B", str(BK / "tools" / "check_tiling.py"), str(rows_file), "--range", rng],
                        capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        ctj = json.loads(ct.stdout)
        ct_status = ctj.get("status")
        if ct_status != "GREEN":
            problems.append("TILING (check_tiling.py) %s: %s" % (ct_status, (ctj.get("problems") or [ctj.get("error")])[:3]))
    except ValueError:
        ct_status = "ERROR"
        problems.append("TILING (check_tiling.py) ERROR: %s" % ct.stderr[-300:])
    problems, warnings = list(dict.fromkeys(problems)), list(dict.fromkeys(warnings))
    out = {
        "part": a.part, "rows_file": str(rows_file), "rows": len(rows), "assigned_verses": len(want),
        "covered_verses": len(seen), "tiling": "EXACT" if not miss and not over else "BROKEN",
        "check_tiling": ct_status,
        "confidence_spread": {k: sum(1 for r in rows if r.get("confidence") == k) for k in sorted(CONFIDENCE)},
        "unit_types_used": sorted({str(r.get("unit_type")) for r in rows}),
        "problems": problems, "warnings": warnings, "verdict": "GREEN" if not problems else "RED",
        "limit": "a deterministic pass is NOT semantic verification; it proves form, not judgment",
    }
    if a.book_index is not None:
        out["index_mode"] = {"mode": "book-index", "combined": str(a.book_index), "first_index": base}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
