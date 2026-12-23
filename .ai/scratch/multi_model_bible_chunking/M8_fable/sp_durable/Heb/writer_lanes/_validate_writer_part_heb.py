#!/usr/bin/env python3
"""Deterministic validation of one Hebrews writer part (W1..W8).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right.

WRITE SITES (E-67): NONE. It prints one JSON object to stdout and writes no file. It starts one child process,
BASE/tools/check_tiling.py (which prints only), with -B and PYTHONDONTWRITEBYTECODE=1 so that no __pycache__ is written
under SP/Heb/tools; heb_lib (imported in place) binds greek_lib by exact path and this process sets
sys.dont_write_bytecode, so no bytecode is written under SP/Heb/tools or greek_substrate/tools either.

Ported 2026-12-09 from Rom/writer_lanes/_validate_writer_part_rom.py (sha256 7a2c3e8c316b..., its V1 and H1 amendments
included; OW-36; lane heb_writer_tooling_w0_a1, execution heb_writer_tooling_w0_a1#e1, claude-opus-5-5, grader_fallback
(OW-25)). The arms are book_strategy_Heb.md §10 C1-C14, read whole; they are not Romans' arm names. Every Hebrews fact
is read from Hebrews' own files, by paths relative to BASE: strategy_plan_Heb.json (parts, parents, cal_no_onset),
heb_device_inventory.json (totals.allocation_seams, citation_sweep_constants CITATION_PAIRS and PISTEI_PAIRS,
attribution), web_greek_offset_map.json (identity, no zones), pmarks_Heb.json (rp_sbl_differences, sbl_variant_sites),
book_strategy_Heb.md (§1 grade tally, §2 cal count, §3 verbless introductions, §5 grade table, §6 unit types and
under-split parents, §8 rule 7 warning passages, §10 arm text) and the staged witnesses through heb_lib. Verses are
named as literals only where the §8 or §10 text names them (C2's quotation extents, C3's chains, C4's catena 1:5-1:13
and its 1:7/1:8 pair, C5's warning passages from §8 rule 7, C14's last verse 13:25) or §6 does (exordium_period
1:1-1:4; the grace of 13:25); every such literal is parsed back from the strategy text and asserted at start-up (fail
closed). Where a predicate is this port's reading of the §10 words and not a literal, it is marked ASSUMED below.

Romans arms with no Hebrews meaning are gone: the question-with-answer arm (me genoito), the 14:24-26 doxology zone,
the 16:25 not-a-verse arm (Hebrews has no zone and no verse a witness omits; C14's past-13:25 arm replaces it), the 5:12
hint, and the Romans review-round class rulings that are Romans-specific (C1-ROW-NO-CLOSURE, C1-R5,
S6-E, S6-F, R-1, R-5). Kept from Romans because Hebrews' own text carries the same duty: the negator clause test of C1
(a negated closure names no closure; ASSUMED), the quotation-mark / WEB-paragraph / lone-curly-mark rationale test
(now half of C2), the attribution line exactly once on a row carrying Greek (A-1) and its removal before the tier test
(A-2), the grammatical-label tier advisory (§8 rule 10: "A grammatical label (mood, case, tense) is INFERRED").

Row schema: Romans' 23 fields plus two that Hebrews' strategy names and Romans lacks: `lxx_vs_mt` (§8 rule 5 and
§10 C8, the 'LXX-vs-MT:' label) and `confidence_reason` (§8 rule 10 and §10 C7 name "the confidence reason" as a
field that must carry a tier word on every claim). None dropped.

Checks (problems make the verdict RED; warnings are for the orchestrator's review and never turn it RED):
  SCHEMA   the 25 fields; unit_type in §6's closed 13 (parsed from §6 and asserted); confidence in the closed 4;
           non_authorizing true; book "Heb", model_id "M8_fable", review_status "pending", writer_part and language "G"
           fixed; decision_id "<part>-NNN" and chunk_index_in_book ascending from 1 (or, with --book-index, contiguous);
           lxx_vs_mt and confidence_reason are strings
  UNIT     §6: an exordium_period row lies inside 1:1-1:4 (literal "1:1-1:4 only"); a faith_catalogue_entry or
           catalogue_frame row lies inside P16 (ASSUMED reading of §2 "inside P16" and §6's chapter-11 definitions);
           a scripture_catena row outside 1:5-1:14 is a WARNING (ASSUMED: §6 says "within 1:5-1:14" without "only");
           a single row covering all of P06, P08, P13, P14 or P16 is a defect (§6 under-split, ids parsed from §6);
           a one-verse row other than 13:25 or a benediction row is a problem (§6: "a one-verse row is allowed for the
           grace of 13:25 or a benediction verse rowed alone"; ASSUMED that "allowed for" means "only for"); a row above
           8 verses is a WARNING (§6 "two to eight verses are expected")
  TILING   the rows cover the part's WEB range exactly (strategy_plan_Heb.json parts), checked here AND by the installed
           tools/check_tiling.py run on the same rows file (its RED is a problem)
  SEAMS    no row straddles a parent start (§8 rule 1); parent_collection opens with the id of the parent that holds it
  GREEK    every Greek run of two or more Greek letters (greek_lib.GREEK_RUN through heb_lib) stands byte-exact in
           Heb_rp.txt or Heb_sbl.txt; one that stands only once SBLGNT's signs are removed is a WARNING; any other run is
           a problem (C11 when it shares a 4-gram with the context, else E-01). A row carrying Greek holds
           heb_device_inventory.json attribution.greek exactly once (A-1)
  C1  device onset. A row whose first verse is in strategy_plan_Heb.json cal_no_onset (81 verses, asserted against §2)
      names, in boundary_rationale or boundary_evidence_refs, in a clause free of a negator, the closure of the row
      before: §10's list (a quotation ended, a question, a benediction, doxology or amen, an addressee change, an
      inclusio closed). ASSUMED word forms: "quotation end(s/ed)/close(s/d)", "end of the quotation", "question",
      "benediction", "doxology", "amen", "addressee change", "change of addressee", "inclusio close(s/d)",
      "closes the inclusio", "closed inclusio", "catena end(s)/closes". Negator: no, not, none, neither, nor, without,
      never, lacks, absent, n't.
  C2  quotation extent. Literal: no row opens strictly inside 2:6-2:8, 3:7-3:11, 8:8-8:12, 10:5-10:7, 10:16-10:17,
      10:37-10:38 or 12:5-12:6. ASSUMED predicate for "no boundary rationale cites a WEB quotation mark, indentation or
      mid-verse paragraph": boundary_rationale and boundary_evidence_refs carry none of the quotation-mark words, a lone
      curly quotation mark, "indent...", "mid-verse paragraph/break/start", or "WEB" within 40 characters of
      "paragraph" in one clause (Romans' C3 test, kept).
  C3  re-quotation chain. Literal chains from §10: a row holding 3:15, 4:3, 4:5 or 4:7 names 3:7-3:11; 7:17 or 7:21
      names 5:6; 10:16 or 10:17 names 8:8-8:12; 10:8 or 10:9 names 10:5-10:7; 5:5 names 1:5. ASSUMED "names": some
      string of the row other than `span` holds a ref (bare C:V-C:V, C:V-V, or a Heb.C.V token or range) whose ends
      equal the target's; for a one-verse target, a ref that opens at it.
  C4  catena. Literal: inside 1:5-1:13 no row opens at 1:8 (the 1:7/1:8 pair). ASSUMED for "within one quoted text or
      between an introduction and the text it introduces": inside 1:5-1:13 a row may open only at a verse that holds
      an introduction, the CITATION_PAIRS verses of 1:5-1:13 (inventory) and the two verbless introductions §3 names
      (1:8, 1:10); the set is asserted equal to {1:5, 1:6, 1:7, 1:8, 1:10, 1:13}. So 1:8, 1:9, 1:11 and 1:12 are refused.
  C5  warning edges. Literal passages from §8 rule 7: 2:1-4, 3:12-19, 4:1-13, 6:4-8, 10:26-31, 12:15-17, 12:25-29.
      A row whose first or last verse is the first or last verse of a passage names, in boundary_rationale or
      boundary_evidence_refs, the motivating exposition and the following exhortation or reassurance by span. ASSUMED
      "by span": a ref of two or more verses lying wholly before the passage AND one lying wholly after it.
  C6  allocation seams (heb_device_inventory.json totals.allocation_seams, asserted equal to §10 C6's 1:1/1:2,
      3:9/3:10, 12:22/12:23). No row opens at the second verse of one. A row holding either verse of one names both
      witnesses' allocation: ASSUMED predicate, one string of the row holds the seam written C:V/C:V or C:V|C:V and
      the words RP and SBLGNT.
  C7  witness pair. (a) literal: every sign verse of the span (pmarks sbl_variant_sites) is named as a bare location
      (a C:V, or a Heb.C.V token or range end). (b) a warrant quotation: a Greek run in boundary_rationale,
      boundary_evidence_refs, strongest_rejected_alternative or confidence_reason (§10 C7's fields) that is a byte
      substring of RP at a difference verse (pmarks rp_sbl_differences) whose skeleton is not contiguous in that
      verse's SBLGNT skeleton, or whose contiguous SBLGNT words carry a sign (ASSUMED "on or across a sign": a sign
      character inside the matched SBLGNT tokens), needs the SBLGNT reading: an sbl:Heb.C.V token covering it, "SBLGNT
      reads" with the C:V named, or a byte-exact SBLGNT-only run of that verse.
  C8  LXX-vs-MT. A row holding a quotation verse carries a non-empty lxx_vs_mt with "LXX-vs-MT:" and (REPORTED) or
      (UNAVAILABLE), never MEASURED or EXTRACTED; REPORTED names a file (ASSUMED: a file-name token). Quotation verses
      (ASSUMED site set): CITATION_PAIRS (inventory) and the verses of C2's extents, C3's chains and C4's catena. A
      non-empty label on any row obeys the same tier rule, and a clause of any prose field naming LXX-vs-MT is never
      tiered MEASURED or EXTRACTED (§8 rule 5).
  C9  tier form. boundary_rationale, strongest_rejected_alternative, confidence_reason, and device_notes and lxx_vs_mt
      when non-empty, each carry at least one \\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\\)
      (the attribution lines removed first); a clause (split at . ; and newline) of any prose field that names a
      pilcrow carries (EXTRACTED), or it is a problem (literal). A clause of a required field with no tier word is a
      WARNING ("after each claim" is approximated, not measured). Advisory C9-GRAMMAR-TIER: a clause tiered only
      MEASURED or EXTRACTED that holds a lower-case grammatical label (§8 rule 10: a grammatical label is INFERRED).
  C10 mark direction. ASSUMED predicate: in boundary_rationale and boundary_evidence_refs, a clause free of a negator
      that ties a mark word (pilcrow, paragraph mark/start, critical sign, sign site) to a verse (the mark "at/on/in" a
      C:V or Heb.C.V, or a Heb.C.V token followed by the mark word) may not name the verse before the row's first verse
      nor the row's last verse (the near side of its own seams); a one-verse row's first verse is allowed.
  C11 unquoted run (run length RUN_LEN = 4, ASSUMED by §10). Greek, as Romans' port: a Greek run that is not byte-exact
      and shares 4 consecutive greek_lib.skeleton tokens with the RP or SBLGNT text of the context verses is a problem;
      every byte-exact run is exempt (NARROWER than the method record, ASSUMED). English: after heb_lib.norm_english,
      casefold and the removal of double-quoted and single-quoted segments and of Greek runs, 4 consecutive words of a
      prose string that stand in the WEB text of the context verses are a problem. Context: the span, one verse either
      side, and every verse the string cites. Prose fields: every string field except the structural keys, tag and
      gloss lists included.
  C12 seam-grade ceiling (literal working rule): a row whose first verse is a parent start graded C, or whose last
      verse precedes one, may not carry confidence high (grades parsed from §5 and asserted A 8, B 11, C 2 against §1).
  C13 hook-word weighing. ASSUMED predicate: a sentence of boundary_rationale that cites a hook (hook, hook-word,
      catchword, or a name/stem/word said to be shared, to recur or to return) and names no second signal (a word of
      §8 rule 3's signal list, a connective, or "second signal") fails.
  C14 refs (literal): no oshb: or mt: token, no dual (ASSUMED forms: "MT c:v", or two face-prefixed Heb refs joined by
      = or /), and no ref token (Heb.C.V, with or without a face prefix, or a bare C:V not preceded by another book's
      name) past 13:25. A bare C:V that is not a Hebrews verse (and not another book's ref) is a WARNING.
  E-65     the words Dan, Daniel, Ezek, Ezekiel, 1Cor, Corinthians, John, Rom or Romans in a row are a warning

usage: _validate_writer_part_heb.py [ROWS.jsonl | --rows ROWS.jsonl] --part W1..W8 [--attempt ATTEMPT_ID]
       [--book-index [COMBINED.jsonl]] [--book-dir SP/Heb]   (read-only; --book-dir defaults to BASE; --book-index
       alone reads Heb/writer/draft_rows_combined.jsonl)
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

BASE = Path(__file__).resolve().parents[1]   # SP/Heb once installed at SP/Heb/writer_lanes/

FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language",
          "lxx_vs_mt", "confidence_reason"]
UNIT_TYPES = {"exordium_period", "scripture_catena", "quotation_with_exposition", "exposition", "exhortation",
              "warning", "reassurance", "christological_period", "faith_catalogue_entry", "catalogue_frame",
              "prayer_request", "benediction", "postscript"}
CATALOGUE = {"faith_catalogue_entry", "catalogue_frame"}
CONFIDENCE = {"high", "medium", "medium_low", "low"}
PARTS = ["W%d" % i for i in range(1, 9)]
STRUCTURAL = {"decision_id", "book", "model_id", "chunk_index_in_book", "span", "confidence", "non_authorizing",
              "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
              "writer_attempt_id", "language", "wj_or_red_letter_considered", "frontier_flag_considered"}
REQ_PROSE = ("boundary_rationale", "strongest_rejected_alternative", "confidence_reason")
OPT_PROSE = ("device_notes", "lxx_vs_mt")
SEAM_FIELDS = ("boundary_rationale", "boundary_evidence_refs")
WARRANT_FIELDS = ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "confidence_reason")
RUN_LEN = 4                                                    # C11, §10: "run length 4 (ASSUMED)"
SPAN = re.compile(r"Heb\.(\d+)\.(\d+)-Heb\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
BARE_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})-(?:(\d{1,2}):)?(\d{1,3})(?![\d:])")
REF_TOK = re.compile(r"(?<![\w.])(?:(?:web|rp|sbl):)?Heb\.(\d+)\.(\d+)(?:-(?:Heb\.)?(\d+)(?:\.(\d+))?)?")
OTHER_REF = re.compile(
    r"\b(?:[1-4] ?)?(?:Gen|Genesis|Exod|Ex|Exodus|Lev|Leviticus|Num|Numbers|Deut|Deuteronomy|Josh|Joshua|Judg|Judges"
    r"|Ruth|Sam|Samuel|Kgs|Kings|Chr|Chronicles|Ezra|Neh|Nehemiah|Esth|Esther|Job|Ps|Pss|Psa|Psalm|Psalms|Prov"
    r"|Proverbs|Eccl|Ecclesiastes|Song|Isa|Isaiah|Jer|Jeremiah|Lam|Lamentations|Ezek|Ezekiel|Dan|Daniel|Hos|Hosea"
    r"|Joel|Amos|Obad|Obadiah|Jonah|Mic|Micah|Nah|Nahum|Hab|Habakkuk|Zeph|Zephaniah|Hag|Haggai|Zech|Zechariah|Mal"
    r"|Malachi|Matt|Matthew|Mark|Luke|John|Acts|Rom|Romans|Cor|Corinthians|Gal|Galatians|Eph|Ephesians|Phil"
    r"|Philippians|Col|Colossians|Thess|Thessalonians|Tim|Timothy|Titus|Phlm|Philemon|Jas|James|Pet|Peter|Jude|Rev"
    r"|Revelation)\.?\s+\d{1,3}:\d{1,3}(?:\s*[-–]\s*\d{1,3}(?::\d{1,3})?)?")   # another book's ref: not a Hebrews ref
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FOREIGN_TOK = re.compile(r"\b(?:oshb|mt):|\b(?:OSHB|MT):(?=[A-Za-z0-9])")   # not the C8 label 'LXX-vs-MT: '
DUAL = re.compile(r"\bMT\s+\d{1,3}:\d{1,3}|(?:web|rp|sbl):Heb\.\d+\.\d+\s*[=/]\s*(?:(?:web|rp|sbl|mt|oshb):)?Heb\.\d+\.\d+")
E65 = re.compile(r"\b(Dan|Daniel|Ezek|Ezekiel|1Cor|Corinthians|John|Rom|Romans)\b")
SBL_TOK = re.compile(r"sbl:Heb\.\d+\.\d+(?:-(?:Heb\.)?\d+(?:\.\d+)?)?")
SBL_READS = re.compile(r"SBL(?:GNT)? reads")
QUOTE_MARK = re.compile(r"quot(?:ation|e)[- ]marks?|inverted[- ]commas?|speech[- ]marks?|(?:opening|closing|open|close)"
                        r" quot(?:e|ation)", re.I)
WEB_PARA = re.compile(r"\bWEB\b[^.;]{0,40}\b[Pp]aragraph|\b[Pp]aragraph[^.;]{0,40}\bWEB\b|web_paragraph")
MIDVERSE = re.compile(r"mid-?verse (?:paragraph|break|start)s?", re.I)
INDENT = re.compile(r"\bindent\w*", re.I)
CURLY_LONE = re.compile("(?:^|(?<=[\\s(`'\"]))[“”‘’„](?=$|[\\s)`'\".,;:])")
CLOSURE = re.compile(r"quotation (?:ends?|ended|closes?|closed)|end of (?:the |a |its )?quotation|\bquestions?\b"
                     r"|benediction|doxology|\bamen\b|addressee change|change of addressee"
                     r"|inclusio (?:closes?|closed)|closes? (?:the |an |its )?inclusio|closed inclusio"
                     r"|catena (?:ends?|ended|closes?|closed)|end of (?:the |a )?catena", re.I)
NO_LISTED = re.compile(r"no listed closure", re.I)  # C1 ruling 2026-12-10 (Romans C1 (2))
NEGATOR = re.compile(r"\b(?:no|not|none|neither|nor|without|never|lacks|absent)\b|n['’]t\b", re.I)
HOOK = re.compile(r"\bhook(?:[- ]?words?)?\b|\bcatch-?words?\b|\b(?:name|stem|word)s?\b[^.;]{0,40}?"
                  r"\b(?:shared|recurs?|recurring|returns?|repeated)\b|\bshared\s+(?:name|stem|word)s?\b", re.I)
SECOND = re.compile(r"hortatory|subjunctive|imperative|inferential|connective|vocative|exhortation|exposition|citation"
                    r"|formula|quotation|catena|announced|subject|addressee|inclusio|pistei|anaphora|benediction"
                    r"|doxology|\bamen\b|postscript|question|\bgar\b|\bde\b|\boun\b|\bdio\b|hothen|toigaroun|echontes"
                    r"|\bmen\b|relative pronoun|participle|appeal|closure|second signal", re.I)
MARKWORD = r"(?:(?:RP|SBLGNT|WEB)\s+)?(?:pilcrow|paragraph (?:mark|start)|critical sign|sign site)s?"
MARK_AT = re.compile(MARKWORD + r"\b[^.;\d]{0,25}?\b(?:at|on|in|before|of)\s+(?:verse\s+)?(?:(?:web|rp|sbl):)?"
                     r"(?:Heb\.(\d+)\.(\d+)|(\d{1,2}):(\d{1,3}))", re.I)
MARK_TOK = re.compile(r"(?:(?:web|rp|sbl):)?Heb\.(\d+)\.(\d+)[^.;\d]{0,25}?" + MARKWORD, re.I)
GRAMMAR = re.compile(r"\b(?:aorist|perfect tense|present tense|participles?|imperatives?|indicative|subjunctives?|optative"
                     r"|infinitive|nominative|genitive|dative|accusative|mood|tense|second[- ]person|first[- ]person"
                     r"|third[- ]person)\b")
FILE_TOK = re.compile(r"[\w.\\/-]+\.(?:json|jsonl|md|txt|usfm|py)\b")
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
SENTENCE = re.compile(r"(?<=\.)\s+|\n")
DQUOTED = re.compile("[\"“][^\"“”]*[\"”]")
SQUOTED = re.compile(r"(?<![A-Za-z])'[^']+'(?![A-Za-z])")
STRIP = " ,.·;·’ʼ;"
# Literal sites named by the §8 / §10 / §6 text itself (each parsed back from the strategy in main() and asserted).
C2_SPANS = [((2, 6), (2, 8)), ((3, 7), (3, 11)), ((8, 8), (8, 12)), ((10, 5), (10, 7)), ((10, 16), (10, 17)),
            ((10, 37), (10, 38)), ((12, 5), (12, 6))]
C3_CHAINS = [([(3, 15), (4, 3), (4, 5), (4, 7)], ((3, 7), (3, 11))), ([(7, 17), (7, 21)], ((5, 6), (5, 6))),
             ([(10, 16), (10, 17)], ((8, 8), (8, 12))), ([(10, 8), (10, 9)], ((10, 5), (10, 7))),
             ([(5, 5)], ((1, 5), (1, 5)))]
C4_SPAN = ((1, 5), (1, 13))
C4_PAIR = ((1, 7), (1, 8))
C4_INTRO = {(1, 5), (1, 6), (1, 7), (1, 8), (1, 10), (1, 13)}
C5_PASSAGES = [((2, 1), (2, 4)), ((3, 12), (3, 19)), ((4, 1), (4, 13)), ((6, 4), (6, 8)), ((10, 26), (10, 31)),
               ((12, 15), (12, 17)), ((12, 25), (12, 29))]
C6_TEXT = ["1:1/1:2", "3:9/3:10", "12:22/12:23"]
C14_LAST = (13, 25)
EXORDIUM = ((1, 1), (1, 4))
CATENA_UNIT = ((1, 5), (1, 14))
GRACE = (13, 25)
UNDER_SPLIT_IDS = ["P06", "P08", "P13", "P14", "P16"]
GRADE_TALLY = {"A": 8, "B": 11, "C": 2}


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


def ref_spans(s, tokens_only=False):
    """Every (start, end) a string names: Heb.C.V tokens (ranges unclamped) and bare C:V / C:V-V / C:V-C:V, after
    another book's refs (OTHER_REF) are removed."""
    s = OTHER_REF.sub(" ", s)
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
    if tokens_only:
        return out
    for m in BARE_RANGE.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        b = (int(m.group(3)) if m.group(3) else a[0], int(m.group(4)))
        out.append((a, b))
    for m in BARE_CV.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        out.append((a, a))
    return out


def section(strat, n):
    a = strat.index("\n## §%d " % n)
    return strat[a:strat.index("\n## §", a + 5)]


def split_top(s, sep=";"):
    """Split at sep outside parentheses, stopping at the first full stop followed by a space outside them."""
    out, depth, cur = [], 0, ""
    for i, ch in enumerate(s):
        depth += (ch == "(") - (ch == ")")
        if ch == "." and depth == 0 and s[i + 1:i + 2] in (" ", ""):
            break
        if ch == sep and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    return out + [cur]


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
    if not (BK / "strategy_plan_Heb.json").is_file():
        raise SystemExit("ERROR: %s holds no strategy_plan_Heb.json" % BK)
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import heb_lib as H  # noqa: E402
    GREEK_RUN = H.g.GREEK_RUN

    def greek_letters(s):
        return sum(1 for ch in s if H.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def grams(text, n=RUN_LEN):
        t = H.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def egrams(text, n=RUN_LEN):
        t = re.findall(r"[a-z']+", H.norm_english(text).lower())
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    plan = json.loads((BK / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
    dinv = json.loads((BK / "heb_device_inventory.json").read_text(encoding="utf-8"))
    csc = dinv["citation_sweep_constants"]
    omap = json.loads((BK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Heb.md").read_text(encoding="utf-8")
    pm = H.load_pmarks()
    # ---- fail-closed start-up assertions: every literal is checked against the artifacts and the strategy text ----
    attr = dinv.get("attribution") or {}
    AG, AE = attr.get("greek"), attr.get("english")      # read from the inventory, never typed (A-1, A-2)
    if not (isinstance(AG, str) and AG.strip() and isinstance(AE, str) and AE.strip()):
        raise SystemExit("ERROR: the inventory carries no attribution.greek and attribution.english line (A)")

    def unattr(t):   # A-2: the licence lines are not claims; each becomes a clause break
        return t.replace(AG, "\n").replace(AE, "\n")
    if omap.get("identity_throughout") is not True or omap.get("ref_offset_zero_throughout") is not True \
            or omap.get("zones") != []:
        raise SystemExit("ERROR: the offset map is not 'identity, offset zero, no zones' (C14)")
    if H.SBL_ABSENT or H.WEB_EMPTY:
        raise SystemExit("ERROR: heb_lib lists an SBLGNT-absent verse or an empty WEB marker; this validator has no zone arm")
    last = H.LAST_VERSE
    if max(last) != C14_LAST[0] or last[C14_LAST[0]] != C14_LAST[1]:
        raise SystemExit("ERROR: the book does not end at 13:25 (C14)")
    s1, s2, s3, s5, s6, s8, s10 = (section(strat, n) for n in (1, 2, 3, 5, 6, 8, 10))
    arm = {}
    for m in re.finditer(r"^- (C\d+) [^:]+: (.*)$", s10, re.M):
        arm[m.group(1)] = m.group(2)
    if sorted(arm, key=lambda k: int(k[1:])) != ["C%d" % i for i in range(1, 15)]:
        raise SystemExit("ERROR: §10 does not carry arms C1-C14 (%s)" % sorted(arm))
    m = re.search(r"strictly inside (.*?) \(", arm["C2"])
    if not m or [((int(x[0]), int(x[1])), (int(x[2]), int(x[3])))
                 for x in re.findall(r"(\d+):(\d+)-(\d+):(\d+)", m.group(1))] != C2_SPANS:
        raise SystemExit("ERROR: §10 C2's quotation extents differ from C2_SPANS")
    got3 = [([cv(x) for x in re.findall(r"\d+:\d+", h)], tuple(cv(x) for x in (t.split("-") * 2)[:2]))
            for h, t in re.findall(r"a row holding ([\d:, or]+?) names (\d+:\d+(?:-\d+:\d+)?)", arm["C3"])]
    if got3 != C3_CHAINS:
        raise SystemExit("ERROR: §10 C3's chains differ from C3_CHAINS: %s" % got3)
    if "inside 1:5-1:13" not in arm["C4"] or "at 1:7/1:8" not in arm["C4"]:
        raise SystemExit("ERROR: §10 C4 no longer names 1:5-1:13 and 1:7/1:8")
    m7 = re.search(r"^7\. Warnings \(the passages (.*?), INFERRED", s8, re.M)
    if not m7 or [((int(c), int(v1)), (int(c), int(v2))) for c, v1, v2 in re.findall(r"(\d+):(\d+)-(\d+)", m7.group(1))] \
            != C5_PASSAGES:
        raise SystemExit("ERROR: §8 rule 7's warning passages differ from C5_PASSAGES")
    alloc_txt = re.findall(r"\d+:\d+/\d+:\d+", arm["C6"])
    alloc = [tuple(cv(x) for x in s.split("|")) for s in dinv["totals"]["allocation_seams"]]
    if alloc_txt != C6_TEXT or [s.replace("|", "/") for s in dinv["totals"]["allocation_seams"]] != C6_TEXT:
        raise SystemExit("ERROR: §10 C6 and totals.allocation_seams disagree with C6_TEXT")
    if "past 13:25" not in arm["C14"]:
        raise SystemExit("ERROR: §10 C14 no longer names 13:25")
    mi = re.search(r"verbless introductions .*?\((\d+:\d+)\) and .*?\((\d+:\d+)\)", s3)
    cit = {tuple(x) for x in csc["CITATION_PAIRS"]}
    order = [(c, v) for c in sorted(last) for v in range(1, last[c] + 1)]
    pos = {x: i for i, x in enumerate(order)}
    nxt = {order[i]: order[i + 1] for i in range(len(order) - 1)}
    prv = {order[i + 1]: order[i] for i in range(len(order) - 1)}
    in4 = set(order[pos[C4_SPAN[0]]:pos[C4_SPAN[1]] + 1])
    intro = ({x for x in cit if x in in4} | {cv(mi.group(1)), cv(mi.group(2))}) if mi else set()
    if intro != C4_INTRO:
        raise SystemExit("ERROR: the catena's introductions (CITATION_PAIRS in 1:5-1:13 and §3's verbless pair) are %s,"
                         " not C4_INTRO" % sorted(intro))
    c4_bad = {x for x in in4 if x != C4_SPAN[0] and (x not in intro or x == C4_PAIR[1])}
    m6 = re.search(r"unit_type values: (.*)$", s6, re.M)
    ut6 = {re.match(r"\s*([a-z_]+)", it).group(1) for it in split_top(m6.group(1))} if m6 else set()
    if ut6 != UNIT_TYPES:
        raise SystemExit("ERROR: §6's unit_type values %s differ from UNIT_TYPES" % sorted(ut6 ^ UNIT_TYPES))
    if "exordium_period (1:1-1:4 only" not in s6 or "allowed for the grace of 13:25 or a benediction verse" not in s6:
        raise SystemExit("ERROR: §6 no longer names exordium_period 1:1-1:4 only and the one-verse allowance")
    mu = re.search(r"Under-split risks: ((?:P\d\d(?:, | and )?)+)", s6)
    if not mu or re.findall(r"P\d\d", mu.group(1)) != UNDER_SPLIT_IDS:
        raise SystemExit("ERROR: §6's under-split parents differ from UNDER_SPLIT_IDS")
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pstarts = {ps for _, ps, _ in parents}
    pspan = {pid: (ps, pe) for pid, ps, pe in parents}
    under = [pspan[i] for i in UNDER_SPLIT_IDS]
    p16 = pspan["P16"]
    if not all(pos[p16[0]] <= pos[tuple(x)] <= pos[p16[1]] for x in csc["PISTEI_PAIRS"]):
        raise SystemExit("ERROR: a PISTEI verse lies outside P16 (catalogue rule)")
    part = next(p for p in plan["parts"] if p["id"] == a.part)
    cal = {cv(x) for x in plan["cal_no_onset"]["verses_web"]}
    mc = re.search(r"The rule.s verses on the WEB face \((\d+), EXTRACTED", s2)
    if not mc or int(mc.group(1)) != len(cal):
        raise SystemExit("ERROR: the plan's cal_no_onset (%d) differs from §2's count" % len(cal))
    grade = {}
    for g in re.finditer(r"^\| (P\d\d) \| (\d+:\d+)-(\d+:\d+) \| \d+ \| ([ABC]|start) \|", s5, re.M):
        grade[g.group(1)] = (cv(g.group(2)), cv(g.group(3)), g.group(4))
    if {k: v[:2] for k, v in grade.items()} != {pid: (ps, pe) for pid, ps, pe in parents}:
        raise SystemExit("ERROR: the §5 grade table and the plan's parents disagree (C12)")
    tally = {k: sum(1 for v in grade.values() if v[2] == k) for k in "ABC"}
    mt = re.search(r"A (\d+), B (\d+), C (\d+), plus the book start", s1)
    if not mt or tally != {"A": int(mt.group(1)), "B": int(mt.group(2)), "C": int(mt.group(3))} or tally != GRADE_TALLY:
        raise SystemExit("ERROR: §5 grades tally %s, not §1's (C12)" % tally)
    c_starts = {v[0] for v in grade.values() if v[2] == "C"}
    quote_vs = set(cit)
    for s_, e_ in C2_SPANS + [C4_SPAN]:
        quote_vs |= set(order[pos[s_]:pos[e_] + 1])
    for trig, (ts, te) in C3_CHAINS:
        quote_vs |= set(trig) | set(order[pos[ts]:pos[te] + 1])
    diff = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_sbl_differences"]}
    signs = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["sbl_variant_sites"]}
    wit = H.load_witnesses()
    rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    SIG = set(H.SIGLA)
    sbl_unsigned = re.sub("[" + H.SIGLA + "]", "", sbl_all)

    def sbl_window(q, x):
        """(contiguous, on_or_across_a_sign) for the skeleton of q against SBLGNT verse x (C7, ASSUMED)."""
        qs = H.skeleton(q).split()
        st = sbl.get(x, "").split()
        sk = [H.skeleton(w).split() for w in st]
        for b in range(len(st)):
            if not sk[b] or sk[b][0] != qs[0]:
                continue
            acc, e = [], b
            while e < len(st) and len(acc) < len(qs):
                acc += sk[e]
                e += 1
            if acc == qs:
                return True, any(ch in SIG for w in st[b:e] for ch in w)
        whole = " %s " % H.skeleton(sbl.get(x, ""))
        return (" %s " % " ".join(qs)) in whole, True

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
    seen, spans = {}, []
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the 25 %s" % (did, extra))
        fixed = {"book": "Heb", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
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
        for k in ("lxx_vs_mt", "confidence_reason"):
            if k in r and not isinstance(r[k], str):
                problems.append("%s: %s is not a string" % (did, k))
        ut = r.get("unit_type")
        if ut not in UNIT_TYPES:
            problems.append("%s: unit_type %r is not in the closed 13 (§6)" % (did, ut))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        blob = json.dumps(r, ensure_ascii=False)
        seam_txt = "\n".join(s for _, s in strings([r.get(f) for f in SEAM_FIELDS]))
        rat = str(r.get("boundary_rationale") or "")
        # C14 first: no foreign token, no dual, no ref past 13:25 (the span included)
        for path, s in strings(r):
            if FOREIGN_TOK.search(s):
                problems.append("%s %s: an oshb: or mt: token %r (C14)" % (did, path, FOREIGN_TOK.search(s).group(0)))
            if DUAL.search(s):
                problems.append("%s %s: a dual ref %r (C14)" % (did, path, DUAL.search(s).group(0)))
            for x, y in ref_spans(s):
                if any(z[0] > C14_LAST[0] or (z[0] == C14_LAST[0] and z[1] > C14_LAST[1]) for z in (x, y)) \
                        and any(z[0] in (13, 14) for z in (x, y)):
                    problems.append("%s %s: names %d:%d-%d:%d, past 13:25 (C14)" % (did, path, *x, *y))
                    break
            for x, y in ref_spans(s, tokens_only=True):
                if any(z not in pos for z in (x, y)):
                    problems.append("%s %s: a Heb ref token %d:%d-%d:%d names no Hebrews verse (C14)" % (did, path, *x, *y))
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
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
        row_runs = [q for _, s in strings(r) for q in (x.strip(STRIP) for x in GREEK_RUN.findall(s))
                    if greek_letters(q) >= 2]

        def sbl_disclosed(x):
            for t in SBL_TOK.finditer(blob):
                if x in H.expand_ref_token(t.group(0)):
                    return True
            if SBL_READS.search(blob) and re.search(r"(?<![\w.:])%d:%d(?!\d)" % x, blob):
                return True
            return any(q in sbl.get(x, "") and q not in rp[x] for q in row_runs)

        # C2 (second half): what a boundary rationale may not cite
        for label, rx in (("quotation-mark words", QUOTE_MARK), ("WEB paragraphing", WEB_PARA),
                          ("a mid-verse paragraph or break", MIDVERSE), ("indentation", INDENT),
                          ("a lone curly quotation mark", CURLY_LONE)):
            hit = rx.search(seam_txt)
            if hit:
                problems.append("%s: boundary_rationale or boundary_evidence_refs cites %s (C2): %r"
                                % (did, label, hit.group(0)))
        # C8: the LXX-vs-MT label
        lab = r.get("lxx_vs_mt") if isinstance(r.get("lxx_vs_mt"), str) else ""
        if lab.strip():
            lt = set(TIER.findall(lab))
            if "LXX-vs-MT:" not in lab:
                problems.append("%s: lxx_vs_mt does not carry the label 'LXX-vs-MT:' (C8)" % did)
            if not lt & {"REPORTED", "UNAVAILABLE"}:
                problems.append("%s: lxx_vs_mt carries neither (REPORTED) nor (UNAVAILABLE) (C8)" % did)
            if lt & {"MEASURED", "EXTRACTED"}:
                problems.append("%s: lxx_vs_mt is tiered %s; never MEASURED or EXTRACTED (C8)"
                                % (did, sorted(lt & {"MEASURED", "EXTRACTED"})))
            if "REPORTED" in lt and not FILE_TOK.search(lab):
                problems.append("%s: lxx_vs_mt is REPORTED but names no pinned file (C8)" % did)
        for path, s in strings(r):
            if path.split("[")[0].split(".")[0] in STRUCTURAL or path == "lxx_vs_mt":
                continue
            for cl in CLAUSE.split(s):
                if "LXX-vs-MT" in cl and set(TIER.findall(cl)) & {"MEASURED", "EXTRACTED"}:
                    problems.append("%s %s: an LXX-vs-MT clause tiered MEASURED or EXTRACTED (C8): %r" % (did, path, cl[:60]))
        # C9: tier form
        for f in REQ_PROSE + tuple(f for f in OPT_PROSE if unattr("\n".join(s for _, s in strings(r.get(f)))).strip()):
            val = r.get(f)
            txt = unattr("\n".join(s for _, s in strings(val)) if val is not None else "")
            if not TIER.search(txt):
                problems.append("%s: %s carries no tier annotation (C9)" % (did, f))
            elif f in REQ_PROSE:
                for cl in CLAUSE.split(txt):
                    if len(cl.split()) >= 4 and not TIER.search(cl):
                        warnings.append("%s: a clause of %s has no tier word (C9, each claim): %r" % (did, f, cl[:60]))
                        break
        gt = {}
        for path, s in strings(r):
            if path.split("[")[0].split(".")[0] in STRUCTURAL:
                continue
            for cl in CLAUSE.split(unattr(s)):
                tiers = set(TIER.findall(cl))
                if re.search(r"pilcrow", cl, re.I) and "EXTRACTED" not in tiers:
                    problems.append("%s %s: a pilcrow claim is tiered %s, not (EXTRACTED) (C9): %r"
                                    % (did, path, sorted(tiers) or "nowhere", cl[:60]))
                if tiers and tiers <= {"MEASURED", "EXTRACTED"} and GRAMMAR.search(cl):
                    gt.setdefault(path.split("[")[0].split(".")[0], []).append(cl)
        for f, cls in gt.items():
            warnings.append("%s %s: %d clause(s) tiered only MEASURED or EXTRACTED hold a grammatical label "
                            "(C9-GRAMMAR-TIER, advisory; §8 rule 10): %r" % (did, f, len(cls), cls[0][:80]))
        # C13: hook-word weighing
        for sent in SENTENCE.split(rat):
            if HOOK.search(sent) and not SECOND.search(sent):
                problems.append("%s: boundary_rationale places a verse on a hook alone, naming no second signal "
                                "(C13): %r" % (did, sent[:100]))
                break
        if vs:
            home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs:
                    problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
            pc = str(r.get("parent_collection") or "")
            if re.match(r"P\d\d\b", pc) is None or pc[:3] != home:
                problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
            # §6 unit rules
            if ut == "exordium_period" and not (pos[EXORDIUM[0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[EXORDIUM[1]]):
                problems.append("%s: exordium_period outside 1:1-1:4 (§6)" % did)
            if ut in CATALOGUE and not (pos[p16[0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[p16[1]]):
                problems.append("%s: %s outside P16 %d:%d-%d:%d (§6, ASSUMED)" % (did, ut, *p16[0], *p16[1]))
            if ut == "scripture_catena" and not (pos[CATENA_UNIT[0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[CATENA_UNIT[1]]):
                warnings.append("%s: scripture_catena outside 1:5-1:14 (§6 names it within 1:5-1:14): confirm" % did)
            for s_, e_ in under:
                if vs[0] == s_ and vs[-1] == e_:
                    problems.append("%s: one row covers all of %d:%d-%d:%d (§6 under-split defect)" % (did, *s_, *e_))
            if len(vs) == 1 and vs[0] != GRACE and ut != "benediction":
                problems.append("%s: one-verse row typed %r; §6 allows a one-verse row only for the grace of 13:25 or a "
                                "benediction verse rowed alone (§6 one-verse)" % (did, ut))
            if len(vs) > 8:
                warnings.append("%s: %d verses; §6 expects two to eight: confirm one unit" % (did, len(vs)))
            # C1
            onset_cls = [cl for _, s in strings([r.get(f) for f in SEAM_FIELDS]) for cl in CLAUSE.split(s)]
            unneg = [cl for cl in onset_cls if CLOSURE.search(cl) and not NEGATOR.search(cl)]
            # C1 orchestrator ruling (2026-12-10, Romans C1 clause (2) ported; for Fable): at a cal_no_onset verse that
            # is a PLAN PARENT START the row is judged on the declared form; elsewhere W0's strict test stands.
            start_pid = next((pid for pid, ps, _ in parents if ps == vs[0]), None)
            warrant = " ".join(s for _, s in strings([r.get(f) for f in SEAM_FIELDS]))
            if vs[0] in cal and start_pid:
                decl = (re.search(r"\b%s\b" % start_pid, warrant) and re.search(r"\bplan", warrant, re.I)
                        and re.search(r"\bseam", warrant, re.I) and (unneg or NO_LISTED.search(warrant)))
                if decl:
                    warnings.append("%s: opens at device-onset verse %d:%d, the plan parent start of %s, on the "
                                    "declared form (C1-PLAN-SEAM, for the part BOSS)" % (did, *vs[0], start_pid))
                else:
                    problems.append("%s: opens at device-onset verse %d:%d, the plan parent start of %s, and its "
                                    "onset evidence lacks the declared form: the parent id, 'plan', 'seam', and an "
                                    "un-negated closure clause or 'no listed closure' (C1)" % (did, *vs[0], start_pid))
            elif vs[0] in cal and not unneg:
                problems.append("%s: opens at device-onset verse %d:%d and its onset evidence names no closure of the "
                                "row before in a clause free of a negator (C1)" % (did, *vs[0]))
            # C2 (first half)
            for cs, ce in C2_SPANS:
                if pos[cs] < pos[vs[0]] <= pos[ce]:
                    problems.append("%s: a row boundary %d:%d/%d:%d falls strictly inside the quotation %d:%d-%d:%d (C2)"
                                    % (did, *prv[vs[0]], *vs[0], *cs, *ce))
            # C3
            named_all = [(x, y) for p_, s in strings(r) if p_ != "span" for x, y in ref_spans(s)]
            for trig, (ts, te) in C3_CHAINS:
                held = [t for t in trig if t in vs]
                if held and not any((x, y) == (ts, te) or (ts == te and x == ts) for x, y in named_all):
                    problems.append("%s: holds %s and names no link to %d:%d-%d:%d (C3)"
                                    % (did, ", ".join("%d:%d" % t for t in held), *ts, *te))
            # C4
            if vs[0] in c4_bad:
                problems.append("%s: a row boundary %d:%d/%d:%d inside the catena 1:5-1:13 falls within a quoted text, "
                                "between an introduction and its text, or at the 1:7/1:8 pair (C4)" % (did, *prv[vs[0]], *vs[0]))
            # C5
            seam_refs = [(x, y) for x, y in ref_spans(seam_txt) if x in pos and y in pos and x != y]
            for ws, we in C5_PASSAGES:
                if vs[0] in (ws, we) or vs[-1] in (ws, we):
                    before = any(pos[y] < pos[ws] for x, y in seam_refs)
                    after = any(pos[x] > pos[we] for x, y in seam_refs)
                    if not (before and after):
                        problems.append("%s: a row edge at the warning %d:%d-%d:%d names %s by span in its seam evidence "
                                        "(C5)" % (did, *ws, *we, "neither the motivating exposition nor the following "
                                                  "exhortation" if not (before or after) else
                                                  "no motivating exposition" if not before else "no following exhortation"))
            # C6
            for x6, y6 in alloc:
                if vs[0] == y6:
                    problems.append("%s: a row boundary at the allocation seam %d:%d/%d:%d (C6)" % (did, *x6, *y6))
                if {x6, y6} & set(vs):
                    tokr = re.compile(r"(?<![\d:])%d:%d\s*[/|]\s*%d:%d(?![\d])" % (*x6, *y6))
                    if not any(tokr.search(s) and re.search(r"\bRP\b", s) and re.search(r"\bSBLGNT\b", s)
                               for p_, s in strings(r) if p_.split("[")[0] not in STRUCTURAL):
                        problems.append("%s: holds the allocation seam %d:%d/%d:%d without naming both witnesses' "
                                        "allocation (C6)" % (did, *x6, *y6))
            # C7 (a)
            listed = set()
            for _, t in strings(r):
                for x, y in ref_spans(t):
                    listed |= {x, y}
            unl = [x for x in vs if x in signs and x not in listed]
            if unl:
                problems.append("%s: sign verse(s) %s of the span are not listed as bare locations (C7, rule 3a)"
                                % (did, ", ".join("%d:%d" % x for x in unl)))
            # C7 (b)
            ctx = [order[i] for i in range(max(0, pos[vs[0]] - 1), min(len(order), pos[vs[-1]] + 2))]
            wtxt = [s for _, s in strings([r.get(f) for f in WARRANT_FIELDS])]
            cited_w = {z for s in wtxt for x, y in ref_spans(s) for z in (x, y) if z in pos}
            for s in wtxt:
                for q in (x.strip(STRIP) for x in GREEK_RUN.findall(s)):
                    if greek_letters(q) < 2 or not H.skeleton(q):
                        continue
                    where = [x for x in order if q in rp[x]]
                    near = [x for x in where if x in set(ctx) | cited_w] or where
                    for x in near:
                        if x not in diff:
                            continue
                        contig, sign = sbl_window(q, x)
                        if (not contig or sign) and not sbl_disclosed(x):
                            problems.append("%s: a warrant quotation of RP at difference verse %d:%d %s SBLGNT, and the "
                                            "row names no SBLGNT reading (C7): %r" % (did, *x, "falls on or across a sign "
                                                                                     "in" if contig else
                                                                                     "is not contiguous in", q[:30]))
            # C10
            wrong = {z for z in (prv.get(vs[0]), vs[-1]) if z and z != vs[0]}
            for cl in (c for _, s in strings([r.get(f) for f in SEAM_FIELDS]) for c in CLAUSE.split(s)):
                if NEGATOR.search(cl):
                    continue
                at = [(int(m_.group(1)), int(m_.group(2))) if m_.group(1) else (int(m_.group(3)), int(m_.group(4)))
                      for m_ in MARK_AT.finditer(cl)] + [(int(m_.group(1)), int(m_.group(2))) for m_ in MARK_TOK.finditer(cl)]
                bad = sorted(set(at) & wrong)
                if bad:
                    problems.append("%s: cites a mark at %s, the near side of its own seam; a mark at verse N divides "
                                    "N-1 from N (C10): %r" % (did, ", ".join("%d:%d" % z for z in bad), cl[:80]))
            # C12
            if r.get("confidence") == "high":
                if vs[0] in c_starts:
                    problems.append("%s: high, but its opening seam (%d:%d) is graded C (C12)" % (did, *vs[0]))
                elif nxt.get(vs[-1]) in c_starts:
                    problems.append("%s: high, but its closing seam (before %d:%d) is graded C (C12)" % (did, *nxt[vs[-1]]))
            # C8: a quotation row carries the label
            if set(vs) & quote_vs and not lab.strip():
                problems.append("%s: holds quotation verse(s) %s and carries no 'LXX-vs-MT:' label (C8)"
                                % (did, ", ".join("%d:%d" % x for x in sorted(set(vs) & quote_vs)[:4])))
        else:
            ctx = []
        has_greek = False
        for path, s in strings(r):
            if path == "span":
                continue
            if HEBREW.search(s):
                problems.append("%s %s: Hebrew character in a Hebrews row" % (did, path))
            if E65.search(s):
                warnings.append("%s %s: names %s (E-65)" % (did, path, E65.search(s).group(0)))
            for t in BARE_CV.finditer(OTHER_REF.sub(" ", s)):
                x = (int(t.group(1)), int(t.group(2)))
                if x not in pos and not (x[0] == 13 and x[1] > 25) and x[0] != 14:
                    warnings.append("%s %s: bare C:V %s is not a Hebrews verse (another book's ref?)" % (did, path, t.group(0)))
            prose = path.split("[")[0].split(".")[0] not in STRUCTURAL
            cited = {z for x, y in ref_spans(s) for z in (x, y) if z in pos}
            fctx = set(ctx) | cited
            ctx_grams = set()
            for x in fctx:
                ctx_grams |= grams(rp[x]) | grams(sbl.get(x, ""))
            for run in GREEK_RUN.findall(s):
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
                    problems.append("%s %s: unquoted witness run of %d+ tokens, not byte-sliced (C11): %r" %
                                    (did, path, RUN_LEN, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r" %
                                    (did, path, run[:30]))
            if prose and fctx:
                bare = SQUOTED.sub(" ", DQUOTED.sub(" ", H.norm_english(GREEK_RUN.sub(" ", unattr(s)))))
                eg = set()
                for x in fctx:
                    eg |= egrams(web.get(x, ""))
                hit = egrams(bare) & eg
                if hit:
                    problems.append("%s %s: unquoted WEB run of %d+ words (C11): %r"
                                    % (did, path, RUN_LEN, " ".join(sorted(hit)[0])))
        n_ag = sum(s.count(AG) for _, s in strings(r))   # A-1: the exact inventory line, exactly once
        if has_greek and n_ag != 1:
            problems.append("%s: carries Greek and holds the inventory's attribution.greek line %d times, not exactly "
                            "once (A-1)" % (did, n_ag))

    if [p for p, _ in spans] != sorted(p for p, _ in spans):
        problems.append("rows are not in span order")
    miss = [x for x in want if x not in seen]
    over = [x for x in seen if x not in wset]
    if miss:
        problems.append("TILING GAP: %d verses uncovered, first %s" % (len(miss), miss[:5]))
    if over:
        problems.append("TILING OVERRUN: %d verses outside the part, first %s" % (len(over), over[:5]))
    rng = "Heb.%d.%d-Heb.%d.%d" % (cv(part["start"]) + cv(part["end"]))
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
        "problems": problems, "warnings": warnings, "verdict": "GREEN" if not problems else "RED",
        "limit": "a deterministic pass is NOT semantic verification; it proves form, not judgment",
    }
    if a.book_index is not None:
        out["index_mode"] = {"mode": "book-index", "combined": str(a.book_index), "first_index": base}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
