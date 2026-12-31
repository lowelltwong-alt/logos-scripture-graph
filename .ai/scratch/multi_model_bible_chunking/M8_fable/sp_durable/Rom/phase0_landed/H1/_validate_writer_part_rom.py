#!/usr/bin/env python3
"""Deterministic validation of one Romans writer part (W1..W9).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right.

WRITE SITES (E-67): NONE. It prints one JSON object to stdout and writes no file. It starts one child process,
BASE/tools/check_tiling.py (which prints only), with -B and PYTHONDONTWRITEBYTECODE=1 so that no __pycache__ is written
under SP/Rom/tools; rom_lib (imported in place) binds greek_lib by exact path and this process sets
sys.dont_write_bytecode, so no bytecode is written under SP/Rom/tools or greek_substrate/tools either.

Ported 2026-12-09 from John/writer_lanes/_validate_writer_part_john.py (OW-36; lane rom_writer_tooling_w0_a1,
claude-opus-5-5, grader_fallback (OW-25)). Every Romans fact is read from Romans' own files, by paths relative to BASE:
strategy_plan_Rom.json (parts, parents, cal_no_onset), rom_device_inventory.json (citation_sweep_constants: the family
verse pairs; attribution), web_greek_offset_map.json (zones), pmarks_Rom.json (rp_sbl_differences, sbl_variant_sites),
book_strategy_Rom.md (§2 sweep question list, §5 seam grades), and the staged witnesses through rom_lib. The John arms
with no Romans meaning are gone (John's transition/festival onset, double amen, 5:4 absence, PA rows, closing
statements, calendar list, John §7 hinges). The arms below implement book_strategy_Rom.md §10 C1-C10. Verses are named
as literals only where the §10 text names them (C4's catenae, C6's 14:24-26, C7's 16:25) or §6 does (the thesis
1:16-17; the under-split parents 9:6-29 and 9:30-10:21), and every such literal is asserted against the artifacts at
start-up (fail closed). Where §10 states a convention in words, the predicate is this port's ASSUMED reading of it,
named as such per arm.

V1 (2026-12-09, attempt rom_review_tooling_v1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)) implements the
validator_change of each class ruling of the class boss TB (claude-fable-5-2; Rom/review/landed/ruling_TB_BOOK.json
sha256 f204142f...), in TB's order N, C1, S6, T, R, A, and nothing else. No row is changed; the rows are judged.
  N   NOT implemented. TB makes it conditional ("once the tag vocabulary is confirmed") and rules prose use not
      computable. No pinned file defines the [WARRANT-onset:near] / [WARRANT-close:far] tags the rows carry (MEASURED:
      no "WARRANT" in the writer template, the strategy, TOOLKIT.md, build_writer_launch.py or the review templates).
  C1  (1) a CLOSURE match counts only in a clause (CLAUSE split of each onset-evidence string: boundary_rationale and
      boundary_evidence_refs) that holds no NEGATOR word (TB's list: no, not, none, neither, nor, without, never, lacks,
      absent); (2) a row opening at a cal_no_onset verse that is a plan parent start is judged INSTEAD on the declared
      form (C1-R1: the parent id, the words "plan" and "seam", and an un-negated closure clause or "no listed closure",
      all in its onset evidence); with it the row is a WARNING tagged C1-PLAN-SEAM, without it a problem (C1);
      (3) a row opening at a cal_no_onset verse that is no parent start, with no un-negated closure clause, is a problem
      (C1) unless the row carries "no listed closure", frontier_flag_considered true and a confidence other than high,
      which is a WARNING tagged C1-ROW-NO-CLOSURE for the part BOSS; (4) C1-R5: a row whose first verse is not a plan
      parent start is a problem when an un-negated onset-evidence clause calls its seam the plan's ("plan's own seam",
      "plan seam", "parent seam") and the sentence holding it (split at a full stop; an evidence-ref entry is its own
      sentence) names no verse other than the row's first verse or the verse before it (ASSUMED reading of "named for
      its own opening edge": a mention whose sentence names the closing edge's verses is about that edge).
  S6  (1) S6-C: a one-verse row whose unit_type is not doxology, benediction or thesis is a problem (was a warning);
      (2) S6-E: a closing_appeal row holding 16:20 is a problem unless a clause tiered (MEASURED) names 16:20;
      (3) S6-F: a WARNING when a row ends on a CITATION_PAIRS verse and the next row of the same file opens with two
      verses whose RP skeleton shares two or more stems of four or more letters with it. ASSUMED stem test: a stem is
      the first four letters of a skeleton token of four or more letters, shared when it stands inside a token of the
      other side (so the augment does not hide it); the next row across a part edge is not seen. S6-a, S6-b and S6-d
      are not computable beyond C1 (TB).
  T   C8-READING-TIER, a WARNING (advisory: the tier of a reading is not computable): a clause of a prose field whose
      tier words are only MEASURED or EXTRACTED and which holds one of TB's reading verbs (closes, ends, begins,
      resumes, answers, continues, concludes, "closed unit") or grammatical labels (aorist, participle, imperative,
      indicative, second person, first person, vocative, main verb). An all-capital hit (an inventory family name such
      as VOCATIVE) is not counted. One warning per field, with the clause count.
  R   (1) R-5: a problem when a prose field says a reading is "attributed to" or "belongs to" its or their
      tradition(s) and that field does not carry (UNAVAILABLE); (2) R-1: a WARNING when the span holds a verse of
      section 8 rule 7's list (parsed from book_strategy_Rom.md and asserted equal to TB's copy, RULE7_TB) and
      device_notes carries neither the word "divided" nor (UNAVAILABLE).
  A   (1) A-1: ATTR_KEYS is gone; a row carrying Greek must hold rom_device_inventory.json attribution.greek exactly
      once; (2) C8 removes attribution.greek and attribution.english, read from the inventory and never typed, from a
      field's text before its tier test and clause split; device_notes that hold nothing else need no tier word, since
      A-2 makes the line a licence statement and not a claim. (3), the ngram7 mask, is in Rom/tools/ngram7.py.

H1 (2026-12-09, attempt rom_review_tooling_h1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)) applied V1C1's
exact correction D2 and nothing else: NEGATOR also matches a contracted 'not' (n't, with a straight or curly
apostrophe), so a clause such as "doesn't end on a doxology" no longer counts as a closure clause under C1 (1).
The byte-exact D2 result is sha256 ac5eb9b731f0c8ad5b544bf1ae8c65ed336fce4512eeea213a4a5f9c784f4fa0; this file adds only this paragraph.

Checks (problems make the verdict RED; warnings are for the orchestrator's review and never turn it RED):
  SCHEMA   John's 23 fields (none added or dropped: §6, §9 and §10 name no field John lacks); unit_type in §6's closed
           17; confidence in the closed 4; non_authorizing true; book "Rom", model_id "M8_fable", review_status
           "pending", writer_part and language "G" fixed; decision_id "<part>-NNN" and chunk_index_in_book ascending
           from 1 (or, with --book-index, contiguous from the index the combined file gives the slice's first row)
  UNIT     §6: a thesis row lies inside 1:16-1:17; a benediction row is one verse; a single row covering all of
           9:6-9:29 or 9:30-10:21 is a defect (§6 under-split); a one-verse row other than doxology, benediction or
           thesis, and a row above 8 verses (§6: "two to eight verses are expected"; ASSUMED review prompt), are warnings
  TILING   the rows cover the part's WEB range exactly (strategy_plan_Rom.json parts), checked here AND by the
           installed tools/check_tiling.py run on the same rows file (its RED is a problem). check_tiling clamps a range
           end to a real verse (rom_lib.expand_ref_token), so a span ending 16:25 is caught by C7 here, not by it
  SEAMS    no row straddles a parent start; parent_collection opens with the id of the parent that holds the row
  REFS     no oshb: or mt: token and no Hebrew character; a bare C:V that is not a Romans verse is a WARNING
  GREEK    every Greek run of two or more Greek letters (rom_lib.GREEK_RUN) stands byte-exact in Rom_rp.txt or
           Rom_sbl.txt; one that stands only once SBLGNT's signs are removed is a WARNING; any other run is a problem
           (E-01). A row carrying Greek holds rom_device_inventory.json attribution.greek exactly once (V1, A-1; the
           four-key test ATTR_KEYS is gone)
  C1  device onset (V1 rewrites this arm under TB's C1 ruling; see V1 above). The CLOSURE words, counted only in a
      clause free of a negator: one of "me genoito",
      "ME_GENOITO", "citation end(s/ed)/closes", "catena end(s/ed)/closes", "end of the citation/catena", "doxology",
      "amen", "benediction", "addressee change", "change of addressee".
  C2  question-with-answer. Literal predicate: no row ends on a verse of DIATRIBE_QUESTION (inventory pairs) or of the
      §2 sweep question list (parsed from book_strategy_Rom.md "question forms at ...") when ME_GENOITO (inventory
      pairs) hits that verse or the next. ORCHESTRATOR RULING (2026-12-09, grader_fallback, for Fable's end review):
      C2's evidence is "the answer stays in the row of the question it answers". A site that ends a plan parent
      AND where ME_GENOITO hits that same verse keeps the answer inside the row, so it is reported as a WARNING
      tagged C2-PLAN-CONFLICT, never as a problem. MEASURED: 3:31 (the end of P08 and of W2) is the only such site.
      A parent end whose me genoito stands only in the next verse stays RED.
  C3  voice extent. ASSUMED predicate: boundary_rationale and boundary_evidence_refs carry none of (a) the words
      quotation mark, quote mark, inverted comma, speech mark, opening/closing quote; (b) WEB paragraphing ("WEB"
      within 40 characters of "paragraph" in one clause, or "web_paragraph"); (c) a curly quotation character standing
      alone, i.e. cited as an object rather than used to delimit a quotation.
  C4  catena with frame. Literal spans from §10: 3:10-3:18, 9:25-9:29, 10:18-10:21, 11:8-11:10, 15:9-15:12. ASSUMED
      predicate for "names a resumption of the argument's voice": a seam strictly inside a catena is a problem unless
      the row ending there or the row opening there carries a "resum..." word and "voice" in boundary_rationale.
  C5  witness-difference disclosure. (a) ASSUMED predicate for "a warrant field rests on its wording": a verse of the
      row's span listed in pmarks rp_sbl_differences rests a warrant when boundary_rationale or boundary_evidence_refs
      names it (a bare C:V or a Rom.C.V token) or when any field carries a byte-exact RP run of that verse whose
      skeleton is not in that verse's SBLGNT skeleton; it then needs an sbl:Rom.C.V token covering it, "SBL reads" or
      "SBLGNT reads" with the C:V named, or a byte-exact SBLGNT-only run of that verse. (b) Literal: every verse of the
      span listed in pmarks sbl_variant_sites is named in the row as a bare location (a bare C:V, or a Rom.C.V token
      or range end naming it).
  C6  doxology zone (literal). Every row holding any of 14:24-26 (asserted equal to the offset map's absent_in_sbl
      zones and to pmarks sbl_absent_verses) names SBLGNT and an absence (absent, absence, lacks, omits, does not
      print, prints no, prints nothing), lies inside P32 (asserted 14:24-14:26 in the plan), and carries no sbl: token
      naming or spanning those verses.
  C7  not-a-verse (literal). No span, token or citation names 16:25 (asserted equal to the offset map's
      web_empty_marker zone) or any later verse of chapter 16, and no span runs past 16:24.
  C8  tier form. ASSUMED predicate: each required prose field (boundary_rationale, strongest_rejected_alternative,
      and device_notes when non-empty) carries at least one annotation \\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|
      INFERRED|ASSUMED|UNAVAILABLE)\\), the inventory's attribution lines removed first (V1, A); a clause (split at
      . ; and newline) of any prose field that names a pilcrow
      carries (EXTRACTED), and one tiered MEASURED without EXTRACTED is a problem (literal). A clause of a required
      field with no tier word is a WARNING ("after each claim" is approximated, not measured).
  C9  unquoted run. Greek (as John's port): a Greek run that is not byte-exact and shares 4 consecutive
      greek_lib.skeleton tokens with the RP or SBLGNT text of the context verses is a problem; every byte-exact run is
      exempt (NARROWER than the method record, ASSUMED). English (new): after rom_lib.norm_english, casefold and the
      removal of double-quoted and single-quoted segments and of Greek runs, 4 consecutive words of a prose string
      that stand in the WEB text of the context verses are a problem. Context verses: the span, one verse either
      side, and every verse the string itself cites. Run length 4 is §10's ASSUMED value. Prose fields: every string
      field except the structural keys (STRUCTURAL below), tag and gloss lists included.
  C10 seam-grade ceiling (literal, a working rule): a row whose opening verse is a parent start graded C, or whose
      last verse precedes a parent start graded C (grades parsed from the §5 table of book_strategy_Rom.md and
      asserted A20 B15 C4 over the plan's 39 parents), may not carry confidence high.
  HINT     §7: a row ending at 5:12 (§7: "5:12 never closes a row by itself") is a WARNING.
  E-65     the words Dan, Daniel, Ezek, Ezekiel, 1Cor, Corinthians or John in a row are a warning

usage: _validate_writer_part_rom.py [ROWS.jsonl | --rows ROWS.jsonl] --part W1..W9 [--attempt ATTEMPT_ID]
       [--book-index [COMBINED.jsonl]] [--book-dir SP/Rom]   (read-only; --book-dir defaults to BASE; --book-index
       alone reads Rom/writer/draft_rows_combined.jsonl)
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

BASE = Path(__file__).resolve().parents[1]   # SP/Rom once installed at SP/Rom/writer_lanes/

FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
UNIT_TYPES = {"prescript", "thanksgiving", "thesis", "argument", "diatribe_exchange", "scriptural_exposition",
              "scripture_catena", "personal_statement", "doxology", "paraenesis", "maxim_series",
              "apostolic_statement", "travel_notice", "commendation", "greeting_list", "closing_appeal", "benediction"}
ONE_VERSE_OK = {"doxology", "benediction", "thesis"}
CONFIDENCE = {"high", "medium", "medium_low", "low"}
PARTS = ["W%d" % i for i in range(1, 10)]
STRUCTURAL = {"decision_id", "book", "model_id", "chunk_index_in_book", "span", "confidence", "non_authorizing",
              "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
              "writer_attempt_id", "language", "wj_or_red_letter_considered", "frontier_flag_considered"}
REQ_PROSE = ("boundary_rationale", "strongest_rejected_alternative")
SPAN = re.compile(r"Rom\.(\d+)\.(\d+)-Rom\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
BARE_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})-(?:(\d{1,2}):)?(\d{1,3})(?![\d:])")
REF_TOK = re.compile(r"(?<![\w.])(?:(?:web|rp|sbl):)?Rom\.(\d+)\.(\d+)(?:-(?:Rom\.)?(\d+)(?:\.(\d+))?)?")
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FOREIGN_TOK = re.compile(r"\b(oshb|mt):")
E65 = re.compile(r"\b(Dan|Daniel|Ezek|Ezekiel|1Cor|Corinthians|John)\b")
SBL_TOK = re.compile(r"sbl:Rom\.\d+\.\d+(?:-(?:Rom\.)?\d+(?:\.\d+)?)?")
SBL_READS = re.compile(r"SBL(?:GNT)? reads")
QUOTE_MARK = re.compile(r"quot(?:ation|e)[- ]marks?|inverted[- ]commas?|speech[- ]marks?|(?:opening|closing|open|close)"
                        r" quot(?:e|ation)", re.I)
WEB_PARA = re.compile(r"\bWEB\b[^.;]{0,40}\b[Pp]aragraph|\b[Pp]aragraph[^.;]{0,40}\bWEB\b|web_paragraph")
CURLY_LONE = re.compile("(?:^|(?<=[\\s(`'\"]))[“”‘’„](?=$|[\\s)`'\".,;:])")
CLOSURE = re.compile(r"me genoito|ME_GENOITO|citation (?:ends?|ended|closes|closed)|catena (?:ends?|ended|closes|closed)"
                     r"|end of (?:the |a )?(?:citation|catena)|doxology|\bamen\b|benediction|addressee change"
                     r"|change of addressee", re.I)
NEGATOR = re.compile(r"\b(?:no|not|none|neither|nor|without|never|lacks|absent)\b|n['\u2019]t\b", re.I)   # V1 C1 (1): TB's list
NO_LISTED = re.compile(r"no listed closure", re.I)                                           # V1 C1 (2), (3)
PLAN_SEAM = re.compile(r"\bplan(?:'s|\u2019s)?\s+(?:own\s+)?(?:parent\s+)?seam|\bparent\s+seam", re.I)   # V1 C1-R5
SENTENCE = re.compile(r"(?<=\.)\s+|\n")                                                       # V1 C1-R5: the edge test's unit
READING = re.compile(r"\b(?:closes|ends|begins|resumes|answers|continues|concludes|closed unit|aorist|participle"
                     r"|imperative|indicative|second[- ]person|first[- ]person|vocative|main verb)\b", re.I)  # V1 T
TRADITION = re.compile(r"\b(?:attributed|belongs?)\s+to\s+(?:its|their)\s+(?:\w+\s+)?traditions?\b", re.I)  # V1 R-5
RULE7_TB = ["1:26-27", "3:22", "3:25", "3:26", "3:28", "5:12", "7:7-25", "8:28-30", "9:5", "9:6-29", "10:4",
            "11:25-32", "13:1-7", "14:5-6", "14:14", "16:1-2", "16:7"]   # V1 R (2): TB's copy, asserted against §8 rule 7
RESUME = re.compile(r"resum\w*", re.I)
ABSENCE = re.compile(r"absent|absence|lacks|omits|does not print|prints no\b|prints nothing", re.I)
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
DQUOTED = re.compile("[\"“][^\"“”]*[\"”]")
SQUOTED = re.compile(r"(?<![A-Za-z])'[^']+'(?![A-Za-z])")
STRIP = " ,.·;·’ʼ;"
# Literal sites named by the strategy text itself (each asserted against the artifacts in main()).
C4_CATENAE = [((3, 10), (3, 18)), ((9, 25), (9, 29)), ((10, 18), (10, 21)), ((11, 8), (11, 10)), ((15, 9), (15, 12))]
C6_VERSES = {(14, 24), (14, 25), (14, 26)}
C7_VERSE = (16, 25)
THESIS = ((1, 16), (1, 17))
UNDER_SPLIT = [((9, 6), (9, 29)), ((9, 30), (10, 21))]
HINT_NO_CLOSE = [(5, 12)]


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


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
    """Every (start, end) a string names: Rom.C.V tokens (ranges unclamped) and bare C:V / C:V-V / C:V-C:V."""
    out = []
    for m in REF_TOK.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        if m.group(3) is None:
            b = a
        elif m.group(4) is None:
            b = (a[0], int(m.group(3)))
        else:
            b = (int(m.group(3)), int(m.group(4)))
        out.append((a, b))
    for m in BARE_RANGE.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        b = (int(m.group(3)) if m.group(3) else a[0], int(m.group(4)))
        out.append((a, b))
    for m in BARE_CV.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        out.append((a, a))
    return out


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
    if not (BK / "strategy_plan_Rom.json").is_file():
        raise SystemExit("ERROR: %s holds no strategy_plan_Rom.json" % BK)
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import rom_lib as R  # noqa: E402

    def greek_letters(s):
        return sum(1 for ch in s if R.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def grams(text, n=4):
        t = R.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def egrams(text, n=4):
        t = re.findall(r"[a-z']+", R.norm_english(text).lower())
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    plan = json.loads((BK / "strategy_plan_Rom.json").read_text(encoding="utf-8"))
    dinv = json.loads((BK / "rom_device_inventory.json").read_text(encoding="utf-8"))
    csc = dinv["citation_sweep_constants"]
    omap = json.loads((BK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Rom.md").read_text(encoding="utf-8")
    pm = R.load_pmarks()
    # ---- fail-closed start-up assertions: every literal is checked against the artifacts ----
    attr = dinv.get("attribution") or {}
    AG, AE = attr.get("greek"), attr.get("english")      # V1 A: read from the inventory, never typed
    if not (isinstance(AG, str) and AG.strip() and isinstance(AE, str) and AE.strip()):
        raise SystemExit("ERROR: the inventory carries no attribution.greek and attribution.english line (V1, A)")

    def unattr(t):   # V1 A (2): the licence lines are not claims; each becomes a clause break
        return t.replace(AG, "\n").replace(AE, "\n")
    if omap.get("ref_offset_zero_throughout") is not True or omap.get("identity_throughout") is not False:
        raise SystemExit("ERROR: the offset map is not 'offset zero, not identity'; every zone needs re-handling")
    zone = {}
    for z in omap["zones"]:
        zone.setdefault(z["kind"], set()).add(tuple(int(n) for n in z["ref"].split(".")[1:]))
    if set(zone) != {"absent_in_sbl", "web_empty_marker"}:
        raise SystemExit("ERROR: unexpected zone kinds %s" % sorted(zone))
    if zone["absent_in_sbl"] != C6_VERSES or set(R.SBL_ABSENT) != C6_VERSES:
        raise SystemExit("ERROR: C6's 14:24-26 does not equal the absent_in_sbl zones / rom_lib.SBL_ABSENT")
    if zone["web_empty_marker"] != {C7_VERSE} or set(R.WEB_EMPTY) != {C7_VERSE} or R.LAST_VERSE[16] != 24:
        raise SystemExit("ERROR: C7's 16:25 does not equal the web_empty_marker zone, or 16 does not end at 16:24")
    part = next(p for p in plan["parts"] if p["id"] == a.part)
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pstarts = {ps for _, ps, _ in parents}
    pends = {pe for _, _, pe in parents}
    p32 = [pid for pid, ps, pe in parents if ps == (14, 24) and pe == (14, 26)]
    if p32 != ["P32"]:
        raise SystemExit("ERROR: the plan has no parent P32 at 14:24-14:26 (C6)")
    for s, e in C4_CATENAE + UNDER_SPLIT + [THESIS]:
        if not any(ps <= s and e <= pe for _, ps, pe in parents):
            raise SystemExit("ERROR: strategy-named span %d:%d-%d:%d lies in no single plan parent" % (*s, *e))
    for s, e in UNDER_SPLIT:
        if (s, e) not in {(ps, pe) for _, ps, pe in parents}:
            raise SystemExit("ERROR: §6 under-split span %d:%d-%d:%d is not a plan parent" % (*s, *e))
    cal = {cv(x) for x in plan["cal_no_onset"]["verses_web"]}
    dq = {tuple(x) for x in csc["DIATRIBE_QUESTION_PAIRS"]}
    mg = {tuple(x) for x in csc["ME_GENOITO_PAIRS"]}
    m = re.search(r"question forms at ((?:\d+:\d+ ?)+)", strat)
    if not m:
        raise SystemExit("ERROR: book_strategy_Rom.md §2 carries no 'question forms at ...' sweep list (C2)")
    swq = {cv(x) for x in m.group(1).split()}
    # V1 R (2): section 8 rule 7's list, parsed from the strategy and asserted equal to TB's copy (fail closed)
    s8 = strat[strat.index("\n## §8"):strat.index("\n## §9")]
    m7 = re.search(r"^7\. Reception neutrality:(.*)$", s8, re.M)
    if not m7:
        raise SystemExit("ERROR: book_strategy_Rom.md §8 carries no rule 7 'Reception neutrality' (V1, R)")
    r7_items = [g.group(0) for g in re.finditer(r"\d+:\d+(?:-\d+)?", m7.group(1))]
    if sorted(r7_items) != sorted(RULE7_TB):
        raise SystemExit("ERROR: §8 rule 7 lists %s, not TB's copy %s (V1, R)" % (r7_items, RULE7_TB))
    cit = {tuple(x) for x in csc["CITATION_PAIRS"]}     # V1 S6-F: the CITATION family verses
    grade = {}
    for g in re.finditer(r"^\| (P\d\d) \| (\d+:\d+)-(\d+:\d+) \| \d+ \| ([ABC]) \|", strat, re.M):
        grade[g.group(1)] = (cv(g.group(2)), cv(g.group(3)), g.group(4))
    if {k: v[:2] for k, v in grade.items()} != {pid: (ps, pe) for pid, ps, pe in parents}:
        raise SystemExit("ERROR: the §5 grade table and the plan's parents disagree (C10)")
    tally = {k: sum(1 for v in grade.values() if v[2] == k) for k in "ABC"}
    if tally != {"A": 20, "B": 15, "C": 4}:
        raise SystemExit("ERROR: §5 grades tally %s, not §1's A 20, B 15, C 4 (C10)" % tally)
    c_starts = {v[0] for v in grade.values() if v[2] == "C"}
    last = R.LAST_VERSE
    order = [(c, v) for c in sorted(last) for v in range(1, last[c] + 1)]
    pos = {x: i for i, x in enumerate(order)}
    nxt = {order[i]: order[i + 1] for i in range(len(order) - 1)}
    rule7 = set()
    for it in RULE7_TB:
        c_, v_ = it.split("-")[0].split(":")
        e_ = it.split("-")[1] if "-" in it else v_
        rule7 |= set(order[pos[(int(c_), int(v_))]:pos[(int(c_), int(e_))] + 1])
    c2_sites = {q for q in dq | swq if q in mg or nxt.get(q) in mg}
    c2_conflict = {q for q in c2_sites & pends if q in mg}  # the C2 ruling: answer inside the row
    diff = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_sbl_differences"]}
    signs = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["sbl_variant_sites"]}
    wit = R.load_witnesses()
    rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    sbl_unsigned = re.sub("[" + R.SIGLA + "]", "", sbl_all)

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
    want = order[pos[cv(part["start"])]:pos[cv(part["end"])] + 1]
    wset = set(want)
    seen, spans, holder, row_vs = {}, [], {}, {}
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the 23 %s" % (did, extra))
        fixed = {"book": "Rom", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
                 "non_authorizing": True, "decision_id": "%s-%03d" % (a.part, n), "chunk_index_in_book": n,
                 "language": "G"}
        if a.attempt:
            fixed["writer_attempt_id"] = a.attempt
        if a.book_index is not None:
            del fixed["chunk_index_in_book"]
            if base is not None and r.get("chunk_index_in_book") != base + n - 1:
                problems.append("%s: chunk_index_in_book is %r, expected %r (--book-index: contiguous and strictly "
                                "increasing from the combined file's index for the slice's first row)"
                                % (did, r.get("chunk_index_in_book"), base + n - 1))
        for k, v in fixed.items():
            if r.get(k) != v:
                problems.append("%s: %s is %r, expected %r" % (did, k, r.get(k), v))
        ut = r.get("unit_type")
        if ut not in UNIT_TYPES:
            problems.append("%s: unit_type %r is not in the closed 17 (§6)" % (did, ut))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        blob = json.dumps(r, ensure_ascii=False)
        low = blob.lower()
        rat = str(r.get("boundary_rationale") or "")
        warrant = json.dumps([r.get("boundary_rationale"), r.get("boundary_evidence_refs")], ensure_ascii=False)
        # C7 first: a span naming 16:25 or running past 16:24 is refused before it is parsed as a WEB range
        for path, s in strings(r):
            for x, y in ref_spans(s):
                if any(z[0] == 16 and z[1] >= C7_VERSE[1] for z in (x, y)):
                    problems.append("%s %s: names %d:%d-%d:%d, at or past 16:25, which is not a verse (C7)"
                                    % (did, path, *x, *y))
                    break
        m = SPAN.match(r.get("span") or "")
        vs = []
        if not m:
            problems.append("%s: unparseable span %r" % (did, r.get("span")))
        else:
            s, e = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
            if s not in pos or e not in pos or pos[s] > pos[e]:
                problems.append("%s: span %r is not a WEB range" % (did, r["span"]))
            else:
                vs = order[pos[s]:pos[e] + 1]
                spans.append((pos[s], did))
        row_vs[did] = vs
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
            holder[x] = r
        row_runs = [q for _, s in strings(r) for q in (x.strip(STRIP) for x in R.GREEK_RUN.findall(s))
                    if greek_letters(q) >= 2]

        def sbl_disclosed(x, need_cv):
            for t in SBL_TOK.finditer(blob):
                if x in R.expand_ref_token(t.group(0)):
                    return True
            if SBL_READS.search(blob) and (not need_cv or re.search(r"(?<![\w.:])%d:%d(?!\d)" % x, blob)):
                return True
            return any(q in sbl.get(x, "") and q not in rp[x] for q in row_runs)

        # C3
        for label, rx in (("quotation-mark words", QUOTE_MARK), ("WEB paragraphing", WEB_PARA),
                          ("a lone curly quotation mark", CURLY_LONE)):
            hit = rx.search(warrant if rx is not CURLY_LONE else "\n".join(s for _, s in strings(
                [r.get("boundary_rationale"), r.get("boundary_evidence_refs")])))
            if hit:
                problems.append("%s: boundary_rationale or boundary_evidence_refs cites %s (C3): %r"
                                % (did, label, hit.group(0)))
        # C6 token arm
        for t in SBL_TOK.finditer(blob):
            if set(R.expand_ref_token(t.group(0))) & C6_VERSES:
                problems.append("%s: sbl token %s names or spans 14:24-26, which SBLGNT does not print (C6)"
                                % (did, t.group(0)))
        # C8
        dn_txt = unattr("\n".join(s for _, s in strings(r.get("device_notes"))))   # V1 A (2)
        for f in REQ_PROSE + (("device_notes",) if dn_txt.strip() else ()):
            val = r.get(f)
            txt = unattr("\n".join(s for _, s in strings(val)) if val is not None else "")   # V1 A (2)
            if not TIER.search(txt):
                problems.append("%s: %s carries no tier annotation (C8)" % (did, f))
            else:
                for cl in CLAUSE.split(txt):
                    if len(cl.split()) >= 4 and not TIER.search(cl):
                        warnings.append("%s: a clause of %s has no tier word (C8, each claim): %r"
                                        % (did, f, cl[:60]))
                        break
        for path, s in strings(r):
            if path.split("[")[0] in STRUCTURAL:
                continue
            for cl in CLAUSE.split(s):
                if re.search(r"pilcrow", cl, re.I):
                    tiers = set(TIER.findall(cl))
                    if "EXTRACTED" not in tiers:
                        problems.append("%s %s: a pilcrow claim is tiered %s, not (EXTRACTED) (C8): %r"
                                        % (did, path, sorted(tiers) or "nowhere", cl[:60]))
        # V1 T: C8-READING-TIER (advisory), one warning per field
        rt = {}
        for path, s in strings(r):
            if path.split("[")[0] in STRUCTURAL:
                continue
            for cl in CLAUSE.split(unattr(s)):
                tiers = set(TIER.findall(cl))
                if tiers and tiers <= {"MEASURED", "EXTRACTED"} and any(not h.group(0).isupper()
                                                                         for h in READING.finditer(cl)):
                    rt.setdefault(path.split("[")[0].split(".")[0], []).append(cl)
        for f, cls in rt.items():
            warnings.append("%s %s: %d clause(s) tiered only MEASURED or EXTRACTED hold a reading verb or a grammatical "
                            "label (C8-READING-TIER, advisory): %r" % (did, f, len(cls), cls[0][:80]))
        # V1 R (1): R-5, an attribution to a tradition that was not performed
        for f in r:
            if f in STRUCTURAL:
                continue
            ftxt = "\n".join(s for _, s in strings(r[f]))
            hit = TRADITION.search(ftxt)
            if hit and "(UNAVAILABLE)" not in ftxt:
                problems.append("%s %s: says a reading is %r, but no reception source is staged and the field carries "
                                "no (UNAVAILABLE) (R-5)" % (did, f, hit.group(0)))
        if vs:
            home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs:
                    problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
            pc = str(r.get("parent_collection") or "")
            if re.match(r"P\d\d\b", pc) is None or pc[:3] != home:
                problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
            # §6 unit rules
            if ut == "thesis" and not (pos[THESIS[0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[THESIS[1]]):
                problems.append("%s: thesis outside 1:16-1:17 (§6)" % did)
            if ut == "benediction" and len(vs) != 1:
                problems.append("%s: a benediction row of %d verses; §6 allows it only as one verse" % (did, len(vs)))
            for s_, e_ in UNDER_SPLIT:
                if vs[0] == s_ and vs[-1] == e_:
                    problems.append("%s: one row covers all of %d:%d-%d:%d (§6 under-split defect)" % (did, *s_, *e_))
            # C1 (V1: TB's C1 ruling, points 1-4)
            onset_cls = [cl for _, s in strings([r.get("boundary_rationale"), r.get("boundary_evidence_refs")])
                         for cl in CLAUSE.split(s)]
            unneg = [cl for cl in onset_cls if CLOSURE.search(cl) and not NEGATOR.search(cl)]
            start_pid = next((pid for pid, ps, _ in parents if ps == vs[0]), None)
            if vs[0] in cal:
                if start_pid:
                    decl = (re.search(r"\b%s\b" % start_pid, warrant) and re.search(r"\bplan", warrant, re.I)
                            and re.search(r"\bseam", warrant, re.I) and (unneg or NO_LISTED.search(warrant)))
                    if decl:
                        warnings.append("%s: opens at device-onset verse %d:%d, the plan parent start of %s, on the "
                                        "declared form (C1-PLAN-SEAM, for the part BOSS)" % (did, *vs[0], start_pid))
                    else:
                        problems.append("%s: opens at device-onset verse %d:%d, the plan parent start of %s, and its "
                                        "onset evidence lacks the declared form: the parent id, 'plan', 'seam', and an "
                                        "un-negated closure clause or 'no listed closure' (C1)" % (did, *vs[0], start_pid))
                elif not unneg:
                    if (NO_LISTED.search(blob) and r.get("frontier_flag_considered") is True
                            and r.get("confidence") != "high"):
                        warnings.append("%s: opens at device-onset verse %d:%d inside a parent with no listed closure; "
                                        "it stands only on device-independent warrant (C1-ROW-NO-CLOSURE, for the part "
                                        "BOSS)" % (did, *vs[0]))
                    else:
                        problems.append("%s: opens at device-onset verse %d:%d and its onset evidence names no closure of "
                                        "the row before in a clause free of a negator (C1)" % (did, *vs[0]))
            if start_pid is None:
                prev_v = order[pos[vs[0]] - 1] if pos[vs[0]] else None
                r5 = [sent for _, s in strings([r.get("boundary_rationale"), r.get("boundary_evidence_refs")])
                      for sent in SENTENCE.split(s)
                      if any(PLAN_SEAM.search(cl) and not NEGATOR.search(cl) for cl in CLAUSE.split(sent))
                      and {z for x, y in ref_spans(sent) for z in (x, y)} <= {vs[0], prev_v}]
                if r5:
                    problems.append("%s: does not open at a plan parent start, yet its onset evidence calls its seam "
                                    "the plan's: %r (C1-R5)" % (did, r5[0][:100]))
            # C2
            if vs[-1] in c2_sites:
                msg = ("%s: ends at %d:%d, a question verse whose me genoito answer stands at that verse or the next "
                       "(C2)" % (did, *vs[-1]))
                if vs[-1] in c2_conflict:
                    warnings.append(msg + " [C2-PLAN-CONFLICT: the verse ends a plan parent and holds its own me genoito answer; orchestrator ruling 2026-12-09, not RED]")
                else:
                    problems.append(msg)
            # C4 (the opening seam of this row)
            for cs, ce in C4_CATENAE:
                if pos[cs] < pos[vs[0]] <= pos[ce]:
                    prev = holder.get(order[pos[vs[0]] - 1])
                    prev_rat = str(prev.get("boundary_rationale") or "") if prev else ""
                    if not any(RESUME.search(t) and "voice" in t.lower() for t in (rat, prev_rat)):
                        problems.append("%s: a row seam %d:%d/%d:%d falls inside the catena %d:%d-%d:%d and neither "
                                        "row names a resumption of the argument's voice (C4)"
                                        % (did, *order[pos[vs[0]] - 1], *vs[0], *cs, *ce))
            # C5
            named = set()
            for s in (r.get("boundary_rationale"), r.get("boundary_evidence_refs")):
                for _, t in strings(s):
                    for x, y in ref_spans(t):
                        named |= {x, y}
            for x in vs:
                if x not in diff:
                    continue
                rests = x in named or any(q in rp[x] and R.skeleton(q) not in R.skeleton(sbl.get(x, ""))
                                          for q in row_runs)
                if rests and not sbl_disclosed(x, True):
                    problems.append("%s: rests a warrant on difference verse %d:%d without naming the SBLGNT reading "
                                    "(C5)" % (did, *x))
            listed = set()
            for _, t in strings(r):
                for x, y in ref_spans(t):
                    listed |= {x, y}
            unl = [x for x in vs if x in signs and x not in listed]
            if unl:
                problems.append("%s: sign verse(s) %s of the span are not listed as bare locations (C5, rule 3a)"
                                % (did, ", ".join("%d:%d" % x for x in unl)))
            # C6
            if set(vs) & C6_VERSES:
                if not (pos[(14, 24)] <= pos[vs[0]] and pos[vs[-1]] <= pos[(14, 26)]):
                    problems.append("%s: holds part of 14:24-26 but does not stay inside P32 (C6)" % did)
                if not ("SBLGNT" in blob and ABSENCE.search(blob)):
                    problems.append("%s: holds 14:24-26 without the SBLGNT-absence disclosure (C6)" % did)
            # C10
            if r.get("confidence") == "high":
                if vs[0] in c_starts:
                    problems.append("%s: high, but its opening seam (%d:%d) is graded C (C10)" % (did, *vs[0]))
                elif nxt.get(vs[-1]) in c_starts:
                    problems.append("%s: high, but its closing seam (before %d:%d) is graded C (C10)"
                                    % (did, *nxt[vs[-1]]))
            # granularity and hints
            if len(vs) == 1 and ut not in ONE_VERSE_OK:   # V1 S6-c: a problem, no longer a warning
                problems.append("%s: one-verse row typed %r; §6's one-verse limit allows only a doxology, a benediction "
                                "or the thesis (S6-C)" % (did, ut))
            if ut == "closing_appeal" and (16, 20) in vs:   # V1 S6-e
                m1620 = any("MEASURED" in TIER.findall(cl) and (16, 20) in {z for x, y in ref_spans(cl) for z in (x, y)}
                            for p_, s_ in strings(r) if p_.split("[")[0] not in STRUCTURAL for cl in CLAUSE.split(s_))
                if not m1620:
                    problems.append("%s: a closing_appeal row holds 16:20 and carries no MEASURED statement naming 16:20 "
                                    "(S6-E)" % did)
            r7 = sorted(set(vs) & rule7)   # V1 R (2)
            if r7:
                dn = "\n".join(s for _, s in strings(r.get("device_notes")))
                if not (re.search(r"\bdivided\b", dn, re.I) or "(UNAVAILABLE)" in dn):
                    warnings.append("%s: the span holds %s of §8 rule 7's divided-reception list and device_notes "
                                    "carries neither 'divided' nor (UNAVAILABLE) (R-1)"
                                    % (did, ", ".join("%d:%d" % x for x in r7)))
            if len(vs) > 8:
                warnings.append("%s: %d verses; §6 expects two to eight in the argument: confirm one unit" % (did, len(vs)))
            if vs[-1] in HINT_NO_CLOSE:
                warnings.append("%s: ends at %d:%d, which §7 says never closes a row by itself" % (did, *vs[-1]))
            ctx = [order[i] for i in range(max(0, pos[vs[0]] - 1), min(len(order), pos[vs[-1]] + 2))]
        else:
            ctx = []
        has_greek = False
        for path, s in strings(r):
            if path == "span":
                continue
            if HEBREW.search(s):
                problems.append("%s %s: Hebrew character in a Romans row" % (did, path))
            if FOREIGN_TOK.search(s):
                problems.append("%s %s: oshb: or mt: token" % (did, path))
            if E65.search(s):
                warnings.append("%s %s: names %s (E-65)" % (did, path, E65.search(s).group(0)))
            for t in BARE_CV.finditer(s):
                x = (int(t.group(1)), int(t.group(2)))
                if x not in pos and x != C7_VERSE:
                    warnings.append("%s %s: bare C:V %s is not a Romans verse (another book's ref?)" %
                                    (did, path, t.group(0)))
            prose = path.split("[")[0].split(".")[0] not in STRUCTURAL
            cited = {z for x, y in ref_spans(s) for z in (x, y) if z in pos}
            fctx = set(ctx) | cited
            ctx_grams = set()
            for x in fctx:
                ctx_grams |= grams(rp[x]) | grams(sbl.get(x, ""))
            for run in R.GREEK_RUN.findall(s):
                run = run.strip(STRIP)
                if greek_letters(run) < 2:
                    continue
                has_greek = True
                if run in rp_all or run in sbl_all:
                    continue
                if run in sbl_unsigned:
                    warnings.append("%s %s: Greek run stands in SBLGNT only without its signs; disclose the sign: %r"
                                    % (did, path, run[:30]))
                    continue
                if grams(run) & ctx_grams:
                    problems.append("%s %s: unquoted witness run of 4+ tokens, not byte-sliced (C9): %r" %
                                    (did, path, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r" %
                                    (did, path, run[:30]))
            if prose and fctx:
                bare = SQUOTED.sub(" ", DQUOTED.sub(" ", R.norm_english(R.GREEK_RUN.sub(" ", s))))
                eg = set()
                for x in fctx:
                    eg |= egrams(web.get(x, ""))
                hit = egrams(bare) & eg
                if hit:
                    problems.append("%s %s: unquoted WEB run of 4+ words (C9): %r" % (did, path, " ".join(sorted(hit)[0])))
        n_ag = sum(s.count(AG) for _, s in strings(r))   # V1 A-1: the exact inventory line, exactly once
        if has_greek and n_ag != 1:
            problems.append("%s: carries Greek and holds the inventory's attribution.greek line %d times, not exactly "
                            "once (A-1)" % (did, n_ag))

    # V1 S6-F (advisory): a row ending on a CITATION verse, and the next row of this file opening on its wording
    for ra, rb in zip(rows, rows[1:]):
        va, vb = row_vs.get(ra.get("decision_id")), row_vs.get(rb.get("decision_id"))
        if va and vb and va[-1] in cit:
            ta = [t for t in R.skeleton(rp.get(va[-1], "")).split() if len(t) >= 4]
            tb = [t for x in vb[:2] for t in R.skeleton(rp.get(x, "")).split() if len(t) >= 4]
            shared = ({t[:4] for t in tb if any(t[:4] in u for u in ta)}
                      | {t[:4] for t in ta if any(t[:4] in u for u in tb)})
            if len(shared) >= 2:
                warnings.append("%s: ends on citation verse %d:%d and the next row %s opens with %d skeleton stems in "
                                "common (%s): citation and exposition may be one row (S6-F, advisory)"
                                % (ra.get("decision_id"), *va[-1], rb.get("decision_id"), len(shared),
                                   " ".join(sorted(shared))))

    if [p for p, _ in spans] != sorted(p for p, _ in spans):
        problems.append("rows are not in span order")
    miss = [x for x in want if x not in seen]
    over = [x for x in seen if x not in wset]
    if miss:
        problems.append("TILING GAP: %d verses uncovered, first %s" % (len(miss), miss[:5]))
    if over:
        problems.append("TILING OVERRUN: %d verses outside the part, first %s" % (len(over), over[:5]))
    rng = "Rom.%d.%d-Rom.%d.%d" % (cv(part["start"]) + cv(part["end"]))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    ct = subprocess.run([sys.executable, "-B", str(BK / "tools" / "check_tiling.py"), str(rows_file), "--range", rng],
                        capture_output=True, text=True, encoding="utf-8", env=env)
    try:
        ctj = json.loads(ct.stdout)
        ct_status = ctj.get("status")
        if ct_status != "GREEN":
            problems.append("TILING (check_tiling.py) %s: %s" % (ct_status, ctj.get("problems", [])[:3]))
    except ValueError:
        ct_status = "ERROR"
        problems.append("TILING (check_tiling.py) ERROR: %s" % ct.stderr[-300:])
    out = {
        "part": a.part, "rows_file": str(rows_file), "rows": len(rows), "assigned_verses": len(want),
        "covered_verses": len(seen), "tiling": "EXACT" if not miss and not over else "BROKEN",
        "check_tiling": ct_status,
        "confidence_spread": {k: sum(1 for r in rows if r.get("confidence") == k) for k in sorted(CONFIDENCE)},
        "unit_types_used": sorted({str(r.get("unit_type")) for r in rows}),
        "c2_plan_conflict_sites": ["%d:%d" % x for x in sorted(c2_conflict)],
        "problems": problems, "warnings": warnings, "verdict": "GREEN" if not problems else "RED",
        "limit": "a deterministic pass is NOT semantic verification; it proves form, not judgment",
    }
    if a.book_index is not None:
        out["index_mode"] = {"mode": "book-index", "combined": str(a.book_index), "first_index": base}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
