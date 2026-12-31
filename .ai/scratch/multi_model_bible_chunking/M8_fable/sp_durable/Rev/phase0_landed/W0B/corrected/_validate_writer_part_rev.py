#!/usr/bin/env python3
"""Deterministic validation of one Revelation writer part (W1..W10).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right.

WRITE SITES (E-67): NONE. It prints one JSON object to stdout and writes no file (as Romans' validator). It starts one
child process, BASE/tools/check_tiling.py (which prints only), with -B and PYTHONDONTWRITEBYTECODE=1, so that no
__pycache__ is written under SP/Rev/tools; rev_lib (imported in place) binds greek_lib by exact path and this process
sets sys.dont_write_bytecode, so no bytecode is written under SP/Rev/tools or greek_substrate/tools either.

Ported 2026-12-09 from Rom/writer_lanes/_validate_writer_part_rom.py (OW-36; lane rev_writer_tooling_w0_a1,
claude-opus-5-5, bounded build work checked by Fable under OW-42). Every Revelation fact is read from Revelation's own
files by paths relative to BASE: strategy_plan_Rev.json (parts, parents, cal_no_onset and its rule's family list),
rev_device_inventory.json (family roles, members, pairs, formula patterns, attribution), web_greek_offset_map.json
(the 12:18 and 13:1 zones), pmarks_Rev.json (RP pilcrows at verse start and mid-verse, sign sites, RP/SBLGNT
differences; through rev_lib), rev_web_departures.v1.json (the WRB departure list), book_strategy_Rev.md (§2 the
legein pattern's count, §5 the grade table and the series register, §6 the unit_type table and one-verse candidates,
§8 rules 4, 5 and 7, §10 the C1-C15 table), and the staged witnesses through rev_lib. Verses are written as literals
only where §10 names them (C1's exception 22:6 and its four not-barred verses; C5's 13:1 and sbl:Rev.12.18; C14's
P04 to P10), and each is parsed from the §10 text and asserted against the artifacts at start-up (fail closed).

ROW SCHEMA: Romans' 23 fields, none added or dropped (§6, §9 and §10 name no field Romans' lacks). Two §10 checks need
a place the schema does not name, so this port binds them to device_notes (ASSUMED, for Fable's end review): C3's
speaker warrant is a sentence "Speaker: <value> (TIER)." followed by "Signal: <RP slice> ..." in device_notes; C4's
register citation is the words "series register" anywhere in the row.

Checks (problems make the verdict RED; warnings are for the orchestrator's review and never turn it RED). ASSUMED
marks a predicate that is this port's reading of the strategy's words, not a literal of them.
  SCHEMA  Romans' 23 fields; book "Rev", model_id "M8_fable", review_status "pending", writer_part, language "G",
          non_authorizing true; confidence in the closed 4; decision_id "<part>-NNN" and chunk_index_in_book from 1
          (or contiguous from --book-index).
  TILING  the rows cover the part's WEB range exactly (strategy_plan_Rev.json parts), here AND by the installed
          tools/check_tiling.py on the same rows file (its RED is a problem).
  SEAMS   no row straddles a parent start; parent_collection opens with the id of the parent that holds the row.
  C1      device onsets (§10 C1, SB-corrected). (a) Claim arm, reading the claim and not the verse: a refs entry
          tagged [WARRANT-onset:near] that names an onset family of the plan's cal_no_onset rule (or LETTER_COMMISSION
          or TADE_LEGEI, whose pairs are LETTER_OPENING's) requires the row's first verse in cal_no_onset.verses_web;
          one that names EN_PNEUMATI or BEATITUDE as the onset is a problem (§2 device-review item 3, ASSUMED).
          (b) Closing arm: a row of more than one verse whose first verse carries a closing_candidate family formula
          AT THE HEAD of the verse is a problem, except 22:6. ASSUMED head predicate: the first words of one of the
          family's formula patterns (up to any "...") are the verse's first skeleton words, or follow a verse-initial
          kai. Asserted at start-up: under it none of §10's not-barred verses (3:14, 11:15, 1:7, 22:20) has a
          closing formula at the head, and every HEARING and WOE_DEPARTED pair has one. A one-verse row (11:14,
          22:21) is never barred. (c) Collation (SB item 4): Greek in an onset claim stands byte-exact in the claimed
          verse; an English double-quoted segment is found in that verse's WEB text by rev_lib.web_quote_found,
          which removes the [fn] token on both sides (tolerant of [fn]).
  C2      hymn extent. A row typed hymn opens at a verse of §2's legein pattern (a skeleton token beginning
          legont- or legous-, or legon; computed from Rev_rp.txt and asserted equal to §2's count of 63) and its
          boundary_rationale carries an end-signal sentence. ASSUMED lexicon (§8 rule 6's three signals): narrative
          verb; change of (grammatical) person; change of addressee / addressee change; amen; response by/of/from
          another group.
  C3      speakers. Every row holding a verse of §8 rule 7's spans (parsed from the rule) carries in device_notes a
          "Speaker:" value from rule 7's closed list (parsed; 8 values) or "contested (X or Y)" with two listed
          candidates, and a "Signal:" segment carrying a Greek run byte-exact in Rev_rp.txt at a verse of the row.
  C4      septet members. A septet_member row's first verse is in the SEAL, TRUMPET or BOWL pairs (literal check) and
          the row cites the series register (ASSUMED: the words "series register"); and (ASSUMED, §8 rule 12) any row
          holding a verse of the §5 register's seal, trumpet, bowl, woe or sign lines cites the register.
  C5      standing clause. The row holding 13:1 carries (a) a Greek run inside RP 13:1's standing clause (the RP
          words before the point where SBLGNT's 13:1 opens; computed), (b) the token sbl:Rev.12.18, (c) no web: or
          rp: token at 12:18 (the C10 arm, tagged C5 too), and (d) an onset warrant ([WARRANT-onset:near] entries)
          that quotes from 13:1 beyond the clause (Greek of RP's remainder or English of WEB's after its first
          sentence); an onset warrant that quotes only the clause, or none, is a problem (ASSUMED reading of "rests
          its onset on kai eidon"). (e) §8 rule 11 with FXB F03: the row ending at 12:17 carries sbl:Rev.12.18.
  C6      witness disclosure (§8 rule 10). (a) every sign verse of the span (pmarks sbl_variant_sites) is
          named as a bare location (C:V, or a Rev.C.V token or range end) in a prose sentence that names SBL or
          SBLGNT and the word sign (Fable W0B ruling: the span field, a refs token or another sentence lists none). (b) ASSUMED predicate: a Greek
          run byte-exact in RP at a difference verse (pmarks rp_sbl_differences) of the span or cited by the row,
          whose word sequence is not contiguous in SBLGNT's verse (on greek_lib.skeleton, word by word) or meets a
          word carrying a sign there, needs the SBLGNT wording: a Greek run of the row byte-exact in SBLGNT's verse
          (or, at 13:1, SBLGNT's 12:18, the offset map's partner) that RP's verse does not contain.
  C7      narrated order and reception neutrality. Rule 4's banned words (parsed from "do not use ... or the like")
          and rule 5's school names (parsed from "No school (...)") are absent from every prose sentence that does
          not carry (REPORTED); in boundary_evidence_refs a hit is never cleared. ASSUMED: word stems (a final -ion
          dropped) match case-insensitively; rule 5 lists no referent names, so no referent lexicon is invented.
  C8      marks (§8 rule 9; T3B I01 and the mid-verse binding). The disclosure set is the RP verse-start pilcrow on
          the first verse, every interior one, every mid-verse site in the span and the verse-start pilcrow on the
          verse after the last. Each member is named by its bare C:V in a prose sentence carrying "RP", the word
          pilcrow and an affirmative claim; a mid-verse member's sentence also says mid-verse or inside. Off-by-one
          arm: a sentence that claims a pilcrow at a verse with none (start or mid) is a problem. Absence arm: a
          denial (T3B's forms: no pilcrow, no RP pilcrow, ... is absent) at a verse that carries one is a problem.
          T3B-1 arm (Fable W0B ruling): a negation (no, not, n't, none, never, without, absent, absence, lacks) that
          stands before the verse in a pilcrow sentence and is not one of T3B binding 1's forms is a problem; it is
          read neither as a claim nor as a denial.
          ASSUMED claim reader: a verse is claimed when the text since the previous C:V names a pilcrow (or denies
          one), or continues a list; a verse named before the word pilcrow takes the polarity of the text after it.
  C9      tiers. boundary_rationale, strongest_rejected_alternative and a non-empty device_notes each carry the
          campaign's one annotation form, \\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\\)
          (Romans' validator line 140, its C8 arm at lines 384-389); and every sentence of a prose field (label
          fields excepted) that states a count, a mark, a device hit, a reading or a denial carries one. ASSUMED claim
          lexicon: a digit, pilcrow, paragraph, sign(s), read(s), print(s), no, not, none, never, absent, absence, or
          an inventory family name. A (MEASURED) sentence that names no script (.py), or an (EXTRACTED) one that
          names no file, is a WARNING (§8 rule 3).
  C10     numbering (§8 rule 1; T1B W6, W7). span is "Rev.C.V-Rev.C.V" on the WEB face and never starts or ends at
          12:18; a web:, rp: or bare Rev.C.V token names a WEB verse and never 12:18; an sbl: token names a verse
          SBLGNT prints (rev_lib.sbl_prints); no dual (a ref "=" another ref); no oshb: or mt: token; no Hebrew
          character; a range is joined with a plain hyphen (an en or em dash between digits is a problem).
  C11     allusions (§8 rule 8). ASSUMED lexicon of other biblical books (names, numbered forms, abbreviations with a
          chapter and verse). A hit in boundary_evidence_refs is a problem; elsewhere its sentence must carry
          (REPORTED) or (INFERRED) and the words "extent not measured".
  C12     seam grade and confidence (§6). A row with confidence high whose first verse opens a C-graded parent, or
          whose last verse precedes one (grades parsed from §5 and asserted A 10, B 17, C 10), must name the recorded
          rival: ASSUMED, the word rival and a C:V of that parent's §5 "against" cell in boundary_rationale or
          strongest_rejected_alternative.
  C13     unquoted runs (§8 rule 14). The campaign's form, taken from Romans' validator (lines 77-83 and 216-222,
          504-531): run length 4 (ASSUMED value). Greek: a run not byte-exact that shares 4 consecutive
          greek_lib.skeleton tokens with the RP or SBLGNT text of the context verses. English: after
          rev_lib.norm_english, casefold, and removal of quoted segments and Greek runs, 4 consecutive words that
          stand in the WEB text of the context verses. Context: the span, one verse either side and every verse the
          string cites. Fields: every string field except the structural keys.
  C14     proclamations. Each of P04 to P10 (parsed from §10) held by the part has its first row opening at its
          LETTER_OPENING verse and its last row ending at its HEARING verse (asserted for the plan at start-up); and
          (§2 ruling 1, ASSUMED) no row ends on a VICTOR verse that a HEARING verse of the same parent follows.
  C15     unit_type in §6's table (parsed; 14 values). §6 also: title only inside 1:1-1:3 (parsed from the table); a
          one-verse row outside §6's candidates and a row above 9 verses are WARNINGS.
  WRB     a row whose span holds a verse of rev_web_departures.v1.json carries that entry's disclosure_line verbatim.
  ATTR    a row carrying Greek carries the inventory's Greek attribution line verbatim; a row quoting WEB English
          (a double- or single-quoted segment of 3+ words found in the WEB) carries the English line verbatim (§3, §8 rule 2).
  E-01    every Greek run of two or more Greek letters stands byte-exact in one verse of Rev_rp.txt or Rev_sbl.txt;
          T1B W5: a run that stands only across two RP verses is a problem; one found only after SBLGNT's signs are
          removed is a WARNING.
  Bindings tested as arms (each named for its source): T1B-W1 (no large/small letter in a ref annotation), T1B-W3
          (no Greek on an armed entry whose ref is a range), T1B-W4 (an :interior entry names an inventory family),
          T1B-W5, T1B-W6 and T1B-W7 (above), T3B-0 (no majuscule or minuscule), T3B-2 (no decimal: a problem in prose,
          a WARNING in boundary_evidence_refs, where the binding's own gate is hand inspection), T3B-4 and T3B-5
          (C8), T3B-6 and FXB-I11 (a sentence naming SBL or SBLGNT writes 12:18 only as sbl:Rev.12.18; no range ends
          at 12:18), FXB-F02 (a denial sentence carries no other book's chapter:verse and no decimal), FXB-F03 (the
          pairs 12.17/12.18 and 12.18/13.1 stand only in an sbl:Rev.12.18 entry), FXB-F04 (no WARRANT-onset, -close
          or -rival token on sbl:Rev.12.17 or sbl:Rev.13.1), FXB-F06 (no :merge rival at sbl:Rev.12.18).
  Lexical arms (C7, C9, C11, C8's claim reader, T3B-0/2, FXB-F02, C13 English) read each string with the two
  attribution lines and the departure lines masked: those are pinned text a row must carry verbatim.

usage: _validate_writer_part_rev.py [ROWS.jsonl | --rows ROWS.jsonl] --part W1..W10 [--attempt ATTEMPT_ID]
       [--book-index [COMBINED.jsonl]] [--book-dir SP/Rev]   (read-only; --book-dir defaults to BASE; --book-index
       alone reads Rev/writer/draft_rows_combined.jsonl)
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

BASE = Path(__file__).resolve().parents[1]   # SP/Rev once installed at SP/Rev/writer_lanes/

FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
CONFIDENCE = {"high", "medium", "medium_low", "low"}
PARTS = ["W%d" % i for i in range(1, 11)]
STRUCTURAL = {"decision_id", "book", "model_id", "chunk_index_in_book", "span", "confidence", "non_authorizing",
              "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
              "writer_attempt_id", "language", "wj_or_red_letter_considered", "frontier_flag_considered"}
LABELS = {"literature_type_guess", "observed_substrate_signals", "strong_or_hebrew_tags_used"}   # C9 not applied
REQ_PROSE = ("boundary_rationale", "strongest_rejected_alternative")
SPAN = re.compile(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
BARE_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})-(?:(\d{1,2}):)?(\d{1,3})(?![\d:])")
REF_TOK = re.compile(r"(?<![\w.])((?:web|rp|sbl):)?Rev\.(\d+)\.(\d+)(?:-(?:Rev\.)?(\d+)(?:\.(\d+))?)?")
HEBREW = re.compile("[֐-׿יִ-ﭏ]")
FOREIGN_TOK = re.compile(r"\b(oshb|mt):")
SBL_TOK = re.compile(r"sbl:Rev\.\d+\.\d+(?:-(?:Rev\.)?\d+(?:\.\d+)?)?")
DUAL = re.compile(r"(?:web|rp|sbl):Rev\.\d+\.\d+\s*=\s*(?:(?:web|rp|sbl):)?Rev\.")
DASH_RANGE = re.compile("\\d\\s*[‒–—―]\\s*\\d")
DECIMAL = re.compile(r"\d\.\d")
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
DQUOTED = re.compile("[\"“][^\"“”]*[\"”]")
SQUOTED = re.compile(r"(?<![A-Za-z])'[^']+'(?![A-Za-z])")
STRIP = " ,.·;·’ʼ;"
END_SIGNAL = re.compile(r"narrative verb|change of (?:grammatical )?person|change of addressee|addressee change|\bamen\b"
                        r"|response (?:by|of|from) another group|another group respond", re.I)
REGISTER = re.compile(r"series register", re.I)
PILCROW = re.compile(r"pilcrow", re.I)
DENIAL = re.compile(r"\bno (?:RP |verse-start |mid-verse )?pilcrows?\b|pilcrows? (?:is|are) absent", re.I)
LIST_SEP = re.compile(r"^\s*(?:,|and|or|,\s*and|,\s*or)\s*$")
NEG = re.compile(r"\bno\b|\bnot\b|\bnone\b|\babsent\b|\babsence\b|\blacks?\b", re.I)
NEGX = re.compile(r"\bno\b|\bnot\b|n't\b|\bnone\b|\bnever\b|\bwithout\b|\babsent\b|\babsence\b|\blacks?\b", re.I)
MAJ = re.compile(r"\b(?:majuscule|minuscule)s?\b", re.I)
LARGE_SMALL = re.compile(r"\b(?:large|small)\s+(?:letter|initial|capital|form|character)s?\b"
                         r"|\b(?:letter|initial|capital)s?\s+(?:is\s+|are\s+)?(?:large|small)\b", re.I)
SBL_WORD = re.compile(r"\bSBL(?:GNT)?\b")
CV1218 = re.compile(r"(?<![\w.:])12:18(?!\d)")
F03_PAIR = re.compile(r"12\.17/12\.18|12\.18/13\.1(?!\d)")
F04_TOK = re.compile(r"^sbl:Rev\.(?:12\.17|13\.1)(?![\d.])[^\[]*\[WARRANT-(?:onset|close|rival)")
F06_TOK = re.compile(r"^sbl:Rev\.12\.18(?![\d.])[^\[]*\[WARRANT-rival:merge\]")
ONSET_NEAR = "[WARRANT-onset:near]"
WARRANT = re.compile(r"\[WARRANT-[a-z-]+(?::[a-z]+)?\]")
# ASSUMED lexicon of other biblical books (C11): whole names that are not English words or Revelation's own names;
# numbered books; abbreviations followed by a chapter and verse. Bare "John" is the seer (§8 rule 7) and is not listed.
BOOKS = re.compile(
    r"\b(?:Genesis|Exodus|Leviticus|Deuteronomy|Joshua|Judges|Ruth|Samuel|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?"
    r"|Proverbs|Ecclesiastes|Song of (?:Songs|Solomon)|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos"
    r"|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Luke|Romans|Corinthians"
    r"|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews)\b"
    r"|\b[12] ?(?:Kings|Peter)\b|\b[123] ?John\b|\bGospel of (?:John|Mark)\b|\b(?:Mark|Acts|James|Jude|Numbers) \d+(?::\d+)?"
    r"|\b1 ?Cor\b|\b(?:Gen|Exod|Lev|Num|Deut|Josh|Judg|Sam|Kgs|Chr|Neh|Esth|Ps|Pss|Prov|Eccl|Isa|Jer|Lam|Ezek|Dan"
    r"|Hos|Obad|Mic|Nah|Hab|Zeph|Hag|Zech|Mal|Matt|Mk|Lk|Jn|Rom|Cor|Gal|Eph|Phil|Col|Thess|Tim|Phlm|Heb|Jas|Pet)"
    r"\.? ?\d+[:.]\d+")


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


def top(path):
    return path.split("[")[0].split(".")[0]


def ref_spans(s):
    """Every (prefix, start, end, is_range) a string names: Rev.C.V tokens (ranges unclamped) and bare C:V forms."""
    out = []
    for m in REF_TOK.finditer(s):
        a = (int(m.group(2)), int(m.group(3)))
        if m.group(4) is None:
            b = a
        elif m.group(5) is None:
            b = (a[0], int(m.group(4)))
        else:
            b = (int(m.group(4)), int(m.group(5)))
        out.append((m.group(1) or "", a, b, m.group(4) is not None))
    for m in BARE_RANGE.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        b = (int(m.group(3)) if m.group(3) else a[0], int(m.group(4)))
        out.append(("bare", a, b, True))
    for m in BARE_CV.finditer(s):
        a = (int(m.group(1)), int(m.group(2)))
        out.append(("bare", a, a, False))
    return out


def sentences(s):
    return [x for x in CLAUSE.split(s) if x.strip()]


def pilcrow_claims(sentence):
    """[(verse, 'aff'|'deny', lead)] for each bare C:V a sentence names as carrying or lacking a pilcrow (ASSUMED)."""
    if not PILCROW.search(sentence):
        return []
    ms = list(BARE_CV.finditer(sentence))
    out, prev_end, prev_pol = [], 0, None
    for i, m in enumerate(ms):
        lead = sentence[prev_end:m.start()]
        if DENIAL.search(lead):
            pol = "deny"
        elif PILCROW.search(lead):
            pol = "odd" if NEGX.search(lead) else "aff"   # T3B-1: a negation outside DENIAL's forms
        elif prev_pol and LIST_SEP.match(lead):
            pol = prev_pol
        elif i == 0:
            trail = sentence[m.end():ms[1].start() if len(ms) > 1 else len(sentence)]
            pol = ("deny" if DENIAL.search(trail) or (NEG.search(trail) and PILCROW.search(trail))
                   else "aff" if PILCROW.search(trail) else None)
            lead = trail
        else:
            pol = None
        if pol:
            out.append(((int(m.group(1)), int(m.group(2))), pol, lead))
        prev_end, prev_pol = m.end(), pol
    return out


def section(strat, num):
    a = strat.index("\n## %s " % num) + 1
    return strat[a:strat.index("\n## ", a)]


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
    try:   # opened by its exact path; no existence check (E-19)
        plan_text = (BK / "strategy_plan_Rev.json").read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit("ERROR: %s holds no strategy_plan_Rev.json" % BK)
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import rev_lib as R  # noqa: E402

    def greek_letters(s):
        return sum(1 for ch in s if R.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def grams(text, n=4):
        t = R.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def egrams(text, n=4):
        t = re.findall(r"[a-z']+", R.norm_english(text).lower())
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def fail(msg):
        raise SystemExit("ERROR (fail-closed start-up assertion): " + msg)

    plan = json.loads(plan_text)
    dinv = json.loads((BK / "rev_device_inventory.json").read_text(encoding="utf-8"))
    csc = dinv["citation_sweep_constants"]
    omap = json.loads((BK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    deps = json.loads((BK / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Rev.md").read_text(encoding="utf-8")
    pm = R.load_pmarks()
    wit = R.load_witnesses()
    rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]

    # ---- fail-closed start-up: every literal and every parsed list is checked against the artifacts ----
    ATTR_G, ATTR_E = dinv["attribution"]["greek"], dinv["attribution"]["english"]
    for k in ("Robinson-Pierpont", "Unlicense", "SBLGNT", "CC BY 4.0"):
        if k not in ATTR_G:
            fail("the inventory's Greek attribution line lacks %r" % k)
    sec3 = section(strat, "§3")
    if ("- " + ATTR_G) not in sec3 or ("- " + ATTR_E) not in sec3:
        fail("§3's attribution lines differ from the inventory's attribution")
    if omap.get("ref_offset_zero_throughout") is not True or omap.get("identity_throughout") is not False:
        fail("the offset map is not 'offset zero, not identity'; every zone needs re-handling")
    zone = {}
    partner = {}
    for z in omap["zones"]:
        zone.setdefault(z["kind"], set()).add(tuple(int(n) for n in z["ref"].split(".")[1:]))
        if z["kind"] == "sbl_split_remainder":
            partner[tuple(int(n) for n in z["ref"].split(".")[1:])] = tuple(int(n) for n in z["sbl_only_partner"].split(".")[1:])
    if set(zone) != {"sbl_only_verse", "sbl_split_remainder"}:
        fail("unexpected zone kinds %s" % sorted(zone))
    (SBL_ONLY,), (SPLIT,) = zone["sbl_only_verse"], zone["sbl_split_remainder"]
    if set(R.SBL_ONLY) != {SBL_ONLY} or set(R.SBL_SPLIT_REMAINDER) != {SPLIT} or partner != {SPLIT: SBL_ONLY}:
        fail("the offset map's zones disagree with rev_lib.SBL_ONLY / SBL_SPLIT_REMAINDER")
    sec10 = section(strat, "§10")
    conv = {m.group(1): (m.group(2), m.group(3), m.group(4)) for m in
            re.finditer(r"^\| (C\d+) \| (.*?) \| (.*?) \| (.*?) \|$", sec10, re.M)}
    if sorted(conv, key=lambda x: int(x[1:])) != ["C%d" % i for i in range(1, 16)]:
        fail("§10's convention table is not C1-C15: %s" % sorted(conv))
    if (SPLIT, SBL_ONLY) != ((13, 1), (12, 18)) or "13:1" not in conv["C5"][1] or "sbl:Rev.12.18" not in conv["C5"][1]:
        fail("C5's 13:1 and sbl:Rev.12.18 do not equal the offset map's zones")
    c1p = conv["C1"][1]
    m = re.search(r"except (\d+:\d+);", c1p)
    m2 = re.search(r"later in it \(((?:\d+:\d+(?:, )?)+)\)", c1p)
    m3 = re.search(r"one-verse row at (\d+:\d+) or (\d+:\d+) is tested as a close", c1p)
    if not (m and m2 and m3):
        fail("C1's pattern no longer carries its exception, its not-barred list and its one-verse closes")
    C1_EXCEPT = cv(m.group(1))
    C1_NOT_BARRED = [cv(x) for x in m2.group(1).split(", ")]
    m = re.search(r"each of (P\d\d) to (P\d\d)", conv["C14"][1])
    if not m:
        fail("C14's pattern names no parent range")
    C14_IDS = ["P%02d" % i for i in range(int(m.group(1)[1:]), int(m.group(2)[1:]) + 1)]
    part = next(p for p in plan["parts"] if p["id"] == a.part)
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pstart_of = {pid: ps for pid, ps, _ in parents}
    last = R.LAST_VERSE
    order = [(c, v) for c in sorted(last) for v in range(1, last[c] + 1)]
    pos = {x: i for i, x in enumerate(order)}
    nxt = {order[i]: order[i + 1] for i in range(len(order) - 1)}
    if len(order) != 404 or sum(p["verses"] for p in plan["parts"]) != 404:
        fail("the WEB face is not 404 verses, or the parts do not sum to it")
    cal = {cv(x) for x in plan["cal_no_onset"]["verses_web"]}
    rule = plan["cal_no_onset"]["rule"]
    m = re.search(r"onset families (.+?) may open", rule)
    if not m:
        fail("the cal_no_onset rule names no onset families")
    CAL_FAMS = m.group(1).split(", ")
    role = csc["family_role"]
    pairs = {f: {tuple(x) for x in csc[f + "_PAIRS"]} for f in role}
    if len(CAL_FAMS) != 10 or any(role.get(f) != "onset_candidate" for f in CAL_FAMS):
        fail("the rule's onset families are not ten inventory onset candidates: %s" % CAL_FAMS)
    if set().union(*(pairs[f] for f in CAL_FAMS)) != cal:
        fail("cal_no_onset.verses_web is not the union of the ten onset families' RP pairs")
    LETTER_ALIKE = [f for f in role if role[f] == "onset_candidate" and f not in CAL_FAMS
                    and pairs[f] == pairs["LETTER_OPENING"]]
    BARRED = sorted(f for f in role if role[f] == "onset_candidate" and f not in CAL_FAMS and f not in LETTER_ALIKE)
    if BARRED != ["BEATITUDE", "EN_PNEUMATI"] or "EN_PNEUMATI opens nothing" not in rule or "BEATITUDE opens a row only" not in rule:
        fail("the onset candidates outside the rule are not EN_PNEUMATI and BEATITUDE: %s" % BARRED)
    CLAIM_FAMS = set(CAL_FAMS) | set(LETTER_ALIKE)
    FAM_RX = re.compile(r"\b(%s)\b" % "|".join(sorted(role, key=len, reverse=True)))
    closing = [f for f in role if role[f] == "closing_candidate"]
    formulae = dinv["formulae"]

    def at_head(x, fam):
        if x not in pairs[fam] or x not in rp:
            return False
        toks = R.skeleton(rp[x]).split()
        for mem in csc["family_members"][fam]:
            f = formulae[mem]
            if f.get("pattern_kind") != "word sequence":
                continue
            for pat in f["pattern"]:
                pre = pat.split("...")[0].split()
                if pre and (toks[:len(pre)] == pre or (toks[:1] == ["και"] and toks[1:1 + len(pre)] == pre)):
                    return True
        return False

    head_close = {x: [f for f in closing if at_head(x, f)] for x in order}
    head_close = {x: fs for x, fs in head_close.items() if fs}
    if any(x in head_close for x in C1_NOT_BARRED):
        fail("the ASSUMED head predicate bars a verse §10 C1 says is not barred: %s"
             % [x for x in C1_NOT_BARRED if x in head_close])
    if not all(x in head_close for f in ("HEARING", "WOE_DEPARTED") for x in pairs[f]):
        fail("the ASSUMED head predicate misses a hearing or woe-notice verse")
    leg = {x for x, t in rp.items() if any(w.startswith(("λεγοντ", "λεγουσ")) or w == "λεγων"
                                            for w in R.skeleton(t).split())}
    m = re.search(r"\): (\d+) RP verses\. They mark where speech begins", section(strat, "§2"))
    if not m or int(m.group(1)) != len(leg):
        fail("the legein pattern yields %d RP verses, not §2's count" % len(leg))
    sec5 = section(strat, "§5")
    grade = {}
    for g in re.finditer(r"^\| (P\d\d) \| (\d+:\d+)-(\d+:\d+) \| (\d+) \| [^|]* \| \[([ABC-])\] ([^|]*)\|$", sec5, re.M):
        grade[g.group(1)] = (cv(g.group(2)), cv(g.group(3)), g.group(5), g.group(6))
    if {k: v[:2] for k, v in grade.items()} != {pid: (ps, pe) for pid, ps, pe in parents}:
        fail("the §5 grade table and the plan's parents disagree (C12)")
    tally = {k: sum(1 for v in grade.values() if v[2] == k) for k in "ABC"}
    if tally != {"A": 10, "B": 17, "C": 10}:
        fail("§5 grades tally %s, not §1's A 10, B 17, C 10 (C12)" % tally)
    c_open = {}
    for pid, v in grade.items():
        if v[2] == "C":
            against = v[3].split("// against:")[-1]
            c_open[v[0]] = (pid, {x for _, x0, y0, _ in ref_spans(against) for x in (x0, y0)})
    reg = {}
    for mm in re.finditer(r"^- (Seals|Trumpets|Bowls|Woes|Signs)\b(.*)$", sec5, re.M):
        reg[mm.group(1)] = {cv(x) for x in re.findall(r"(?<![\w.:])\d+:\d+(?!\d)", mm.group(2).split("Parents")[0])}
    if (reg.get("Seals") != pairs["SEAL"] or reg.get("Trumpets") != pairs["TRUMPET"] or reg.get("Bowls") != pairs["BOWL"]
            or not pairs["WOE_DEPARTED"] <= reg.get("Woes", set()) or not pairs["SIGN_OPHTHE"] <= reg.get("Signs", set())):
        fail("the §5 series register disagrees with the inventory's pairs (C4)")
    MEMBERS = set().union(*reg.values())
    SEPTET = pairs["SEAL"] | pairs["TRUMPET"] | pairs["BOWL"]
    sec6 = section(strat, "§6")
    utab = {mm.group(1): mm.group(2) for mm in re.finditer(r"^\| ([a-z_]+) \| (.+) \|$", sec6, re.M)}
    utab.pop("unit_type", None)
    if len(utab) != 14:
        fail("§6's unit_type table has %d values, not 14" % len(utab))
    UNIT_TYPES = set(utab)
    m = re.search(r"(\d+:\d+)-(\d+:\d+) only", utab.get("title", ""))
    if not m:
        fail("§6's title row names no 'only' span")
    TITLE = (cv(m.group(1)), cv(m.group(2)))
    m = re.search(r"the candidates this record expects are (.+?), each", sec6)
    m2 = re.search(r"A one-verse member row \((.+?) are the candidates\)", sec6)
    if not (m and m2):
        fail("§6 names no one-verse candidates")
    ONE_OK = {cv(x) for x in re.findall(r"\d+:\d+", m.group(1) + " " + m2.group(1))}
    sec8 = section(strat, "§8")
    rules = {int(mm.group(1)): mm.group(2) for mm in re.finditer(r"^(\d+)\. (.*)$", sec8, re.M)}
    m = re.search(r"do not use (.+?) or the like", rules[4])
    m2 = re.search(r"No school \(([^)]*)\)", rules[5])
    if not (m and m2):
        fail("§8 rules 4 and 5 no longer carry their word lists (C7)")
    LEX4 = [w.strip() for w in m.group(1).split(",")]
    LEX5 = [w.strip() for w in re.split(r"[,;]", m2.group(1))]

    def stem_rx(words):
        return re.compile(r"\b(%s)\w*" % "|".join(re.escape(w[:-3] if w.endswith("ion") else w) for w in words), re.I)

    C7_RX = [("rule 4 (narrated order)", stem_rx(LEX4)), ("rule 5 (school)", stem_rx(LEX5))]
    m = re.search(r"^Speakers\. (.+?), every row names its speaker as one of: (.+?)\. It quotes", rules[7])
    if not m:
        fail("§8 rule 7 no longer carries its spans and its closed list (C3)")
    SPEAKER_SPANS = set()
    for _, x0, y0, _ in ref_spans(m.group(1)):
        SPEAKER_SPANS |= set(order[pos[x0]:pos[y0] + 1])
    SPEAKERS = [re.sub(r"^or ", "", re.sub(r"\s*\([^)]*\)", "", s)).strip() for s in m.group(2).split(", ")]
    if len(SPEAKERS) != 8 or "contested" not in SPEAKERS:
        fail("§8 rule 7's closed list parsed to %s" % SPEAKERS)
    NAMED = [s for s in SPEAKERS if s != "contested"]
    DEP = {}
    for d in deps["departure_list"]:
        DEP[tuple(int(n) for n in d["ref"].split(".")[1:])] = d["disclosure_line"]
    if len(DEP) != deps["count"]:
        fail("the departure list's count disagrees with its entries")
    MASK = [ATTR_G, ATTR_E] + list(DEP.values())

    def masked(s):
        for t in MASK:
            s = s.replace(t, " ")
        return s

    # standing clause: RP 13:1 up to where SBLGNT's 13:1 opens (computed, ASSUMED split)
    rtoks = rp[SPLIT].split()
    head3 = R.skeleton(" ".join(sbl[SPLIT].split()[:3])).split()
    k = next((i for i in range(1, len(rtoks)) if R.skeleton(" ".join(rtoks[i:i + 3])).split() == head3), None)
    if k is None:
        fail("SBLGNT's 13:1 opening is not found inside RP's 13:1")
    CLAUSE_RP, REMAINDER_RP = " ".join(rtoks[:k]), " ".join(rtoks[k:])
    ct, st = R.skeleton(CLAUSE_RP).split(), R.skeleton(sbl[SBL_ONLY]).split()
    if len(ct) != len(st) or sum(1 for x, y in zip(ct, st) if x != y) > 1:
        fail("RP's standing clause and SBLGNT's 12:18 differ by more than the verb")
    w13 = web[SPLIT]
    j = w13.find(". ")
    CLAUSE_WEB, REMAINDER_WEB = w13[:j + 1], w13[j + 2:]
    starts = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_paragraph_starts"]}
    mids = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_paragraph_midverse_offsets"]}
    diff = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["rp_sbl_differences"]}
    signs = {tuple(int(n) for n in r.split(".")[1:]) for r in pm["sbl_variant_sites"]}
    for pid in C14_IDS:
        q = [(ps, pe) for p_, ps, pe in parents if p_ == pid][0]
        if q[0] not in pairs["LETTER_OPENING"] or q[1] not in pairs["HEARING"]:
            fail("%s does not open on LETTER_OPENING and close on HEARING" % pid)
    SIGLA_RX = re.compile("[" + R.SIGLA + "]")
    _g = "Ͱ-Ͽἀ-῿̀-ͯʼ’" + R.SIGLA
    SRUN = re.compile("[%s]+(?:[ ,.·;·]+[%s]+)*" % (_g, _g))
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    rp_cross = " ".join(rp[x] for x in order)
    sbl_unsigned = SIGLA_RX.sub("", sbl_all)
    web_norm_all = R.norm_english(" ".join(web[x] for x in order))

    def in_one_verse(run):
        return any(run in t for t in rp.values()) or any(run in t for t in sbl.values())

    def sbl_tokens(x):
        out = []
        for t in sbl.get(x, "").split():
            sk = R.skeleton(t)
            if sk:
                out.append((sk, bool(SIGLA_RX.search(t))))
            elif out:
                out[-1] = (out[-1][0], out[-1][1] or bool(SIGLA_RX.search(t)))
        return out

    def needs_sbl(run, x):
        """True when an RP run at difference verse x is not contiguous in SBLGNT's x or meets a signed word there."""
        qs = R.skeleton(run).split()
        toks = sbl_tokens(x)
        sk = [t[0] for t in toks]
        for i in range(len(sk) - len(qs) + 1):
            if sk[i:i + len(qs)] == qs:
                return any(t[1] for t in toks[i:i + len(qs)])
        return True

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
    seen, spans, row_vs = {}, [], {}
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the 23 %s" % (did, extra))
        fixed = {"book": "Rev", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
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
        for k_, v in fixed.items():
            if r.get(k_) != v:
                problems.append("%s: %s is %r, expected %r" % (did, k_, r.get(k_), v))
        ut = r.get("unit_type")
        if ut not in UNIT_TYPES:
            problems.append("%s: unit_type %r is not in §6's closed list of 14 (C15)" % (did, ut))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        blob = json.dumps(r, ensure_ascii=False)
        refs = [x for x in (r.get("boundary_evidence_refs") or []) if isinstance(x, str)]
        prose = [(p, s) for p, s in strings(r) if top(p) not in STRUCTURAL]
        mprose = [(p, masked(s)) for p, s in prose]
        warrant = "\n".join(s for _, s in strings([r.get("boundary_rationale"), r.get("strongest_rejected_alternative")]))
        # C10: span, tokens, dual, dash
        m_ = SPAN.match(r.get("span") or "")
        vs = []
        if not m_:
            problems.append("%s: unparseable span %r (C10)" % (did, r.get("span")))
        else:
            s, e = (int(m_.group(1)), int(m_.group(2))), (int(m_.group(3)), int(m_.group(4)))
            if SBL_ONLY in (s, e):
                problems.append("%s: span %r starts or ends at 12:18, which names no WEB or RP verse (C10; C5)"
                                % (did, r["span"]))
            elif s not in pos or e not in pos or pos[s] > pos[e]:
                problems.append("%s: span %r is not a WEB range (C10)" % (did, r["span"]))
            else:
                vs = order[pos[s]:pos[e] + 1]
                spans.append((pos[s], did))
        row_vs[did] = vs
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
        for path, s in strings(r):
            if path == "span":
                continue
            if DUAL.search(s):
                problems.append("%s %s: a dual ref %r; no dual is written (C10)" % (did, path, DUAL.search(s).group(0)))
            if DASH_RANGE.search(s):
                problems.append("%s %s: a range joined with an en or em dash; join it with a plain hyphen (C10; T1B-W7)"
                                % (did, path))
            for pre, x, y, is_rng in ref_spans(s):
                if pre == "bare":
                    continue
                for z in (x, y):
                    if pre == "sbl:":
                        if not R.sbl_prints(*z):
                            problems.append("%s %s: sbl: token names %d:%d, which SBLGNT does not print (C10)" % (did, path, *z))
                    elif z == SBL_ONLY:
                        problems.append("%s %s: a %s token names 12:18, which names no verse on the WEB or RP face "
                                        "(C10; C5; T1B-W6)" % (did, path, pre or "bare Rev."))
                    elif z not in pos:
                        problems.append("%s %s: %sRev.%d.%d names no verse on its face (C10; T1B-W6)" % (did, path, pre, *z))
                if is_rng and y == SBL_ONLY:
                    problems.append("%s %s: a range ends at 12:18 (FXB-I11)" % (did, path))
        row_runs = [q for _, s in strings(r) for q in (x.strip(STRIP) for x in R.GREEK_RUN.findall(s))
                    if greek_letters(q) >= 2]
        # bindings on refs entries
        for i, ent in enumerate(refs):
            tag = "boundary_evidence_refs[%d]" % i
            if LARGE_SMALL.search(ent):
                problems.append("%s %s: a ref annotation calls a letter large or small; say long or short (T1B-W1)" % (did, tag))
            tok = REF_TOK.match(ent)
            if WARRANT.search(ent) and tok and tok.group(4) is not None and any(
                    greek_letters(q) >= 2 for q in R.GREEK_RUN.findall(ent)):
                problems.append("%s %s: a quoted formula on an armed entry whose ref is a range; quote it beside its "
                                "single verse (T1B-W3)" % (did, tag))
            if ":interior]" in ent and not FAM_RX.search(ent):
                problems.append("%s %s: an :interior entry names no inventory family (T1B-W4)" % (did, tag))
            if F03_PAIR.search(ent) and not ent.startswith("sbl:Rev.12.18"):
                problems.append("%s %s: the rival pair %s is tokened outside an sbl:Rev.12.18 entry (FXB-F03)"
                                % (did, tag, F03_PAIR.search(ent).group(0)))
            if F04_TOK.search(ent):
                problems.append("%s %s: a WARRANT token on sbl:Rev.12.17 or sbl:Rev.13.1 (FXB-F04)" % (did, tag))
            if F06_TOK.search(ent):
                problems.append("%s %s: a :merge rival at sbl:Rev.12.18 (FXB-F06)" % (did, tag))
        # C1 claim arm and collation
        for i, ent in enumerate(refs):
            if ONSET_NEAR not in ent:
                continue
            fams = set(FAM_RX.findall(ent))
            if fams & set(BARRED):
                problems.append("%s: its onset claim names %s, which opens nothing by itself (C1)"
                                % (did, "/".join(sorted(fams & set(BARRED)))))
            if fams & CLAIM_FAMS and vs and vs[0] not in cal:
                problems.append("%s: claims the onset device %s but its first verse %d:%d is not in cal_no_onset (C1)"
                                % (did, "/".join(sorted(fams & CLAIM_FAMS)), *vs[0]))
            tok = REF_TOK.match(ent)
            tv = set(R.expand_ref_token(tok.group(0))) if tok else set(vs[:1])
            for q in (x.strip(STRIP) for x in R.GREEK_RUN.findall(ent)):
                if greek_letters(q) >= 2 and not any(q in rp.get(x, "") or q in sbl.get(x, "") for x in tv):
                    problems.append("%s: its onset claim quotes Greek %r that is not in the claimed verse (C1)" % (did, q[:30]))
            for dq in DQUOTED.findall(ent):
                seg = dq[1:-1]
                if greek_letters(seg) < 2 and not R.web_quote_found(seg, [web.get(x, "") for x in tv]):
                    problems.append("%s: its onset claim quotes English %r that is not in the claimed verse's WEB "
                                    "text ([fn] tolerated) (C1)" % (did, seg[:40]))
        # C9 tiers
        for f in REQ_PROSE + (("device_notes",) if str(r.get("device_notes") or "").strip() else ()):
            val = r.get(f)
            txt = "\n".join(s for _, s in strings(val)) if val is not None else ""
            if not TIER.search(txt):
                problems.append("%s: %s carries no tier annotation (C9)" % (did, f))
        claim_rx = re.compile(r"\d|pilcrow|paragraph|\bsigns?\b|\breads?\b|\bprints?\b|\bno\b|\bnot\b|\bnone\b|\bnever\b"
                              r"|absent|absence|" + FAM_RX.pattern, re.I)
        c9_done = set()
        mwarn = ewarn = False
        for path, s in mprose:
            if top(path) in LABELS:
                continue
            for sen in sentences(s):
                sen_ = sen.strip(" .;")
                if not sen_:
                    continue
                if claim_rx.search(sen_) and not TIER.search(sen_) and top(path) not in c9_done:
                    problems.append("%s %s: a sentence states a count, mark, device, reading or denial without a tier "
                                    "word (C9): %r" % (did, path, sen_[:60]))
                    c9_done.add(top(path))
                if "(MEASURED)" in sen_ and ".py" not in sen_ and not mwarn:
                    warnings.append("%s %s: a (MEASURED) sentence names no script (§8 rule 3): %r" % (did, path, sen_[:50]))
                    mwarn = True
                if "(EXTRACTED)" in sen_ and not re.search(r"\.(?:json|txt|md|py|jsonl)\b", sen_) and not ewarn:
                    warnings.append("%s %s: an (EXTRACTED) sentence names no file (§8 rule 3): %r" % (did, path, sen_[:50]))
                    ewarn = True
        # C7, C11, T3B-0, T3B-2, FXB-F02, FXB-I11 (sentence level, masked)
        for path, s in mprose:
            is_refs = top(path) == "boundary_evidence_refs"
            for sen in sentences(s):
                for label, rx in C7_RX:
                    h = rx.search(sen)
                    if h and (is_refs or "(REPORTED)" not in sen):
                        problems.append("%s %s: %r, a %s word, outside an attributed (REPORTED) metadata sentence (C7)"
                                        % (did, path, h.group(0), label))
                h = BOOKS.search(sen)
                if h:
                    if is_refs:
                        problems.append("%s %s: another book (%r) in a refs entry (C11)" % (did, path, h.group(0)))
                    elif not re.search(r"\((?:REPORTED|INFERRED)\)", sen) or "extent not measured" not in sen:
                        problems.append("%s %s: another book (%r) outside a metadata sentence with REPORTED or INFERRED and "
                                        "'extent not measured' (C11)" % (did, path, h.group(0)))
                if MAJ.search(sen):
                    problems.append("%s %s: %r (T3B-0)" % (did, path, MAJ.search(sen).group(0)))
                nodec = REF_TOK.sub(" ", sen)
                if DECIMAL.search(nodec):
                    msg = "%s %s: a decimal number %r (T3B-2)" % (did, path, nodec[max(0, DECIMAL.search(nodec).start() - 8):][:20])
                    (warnings if is_refs else problems).append(msg + (" [refs entry: hand-inspect]" if is_refs else ""))
                if (DENIAL.search(sen) or NEG.search(sen.replace("extent not measured", " "))) and ((h and BARE_CV.search(sen[h.end():] + " ")) or (h and re.search(r"\d+[:.]\d+", h.group(0)))
                                                               or DECIMAL.search(nodec)):
                    problems.append("%s %s: a denial sentence carries another book's chapter:verse or a decimal (FXB-F02)"
                                    % (did, path))
                if SBL_WORD.search(sen) and CV1218.search(sen):
                    problems.append("%s %s: a statement about SBLGNT's 12:18 writes it bare; write sbl:Rev.12.18 "
                                    "(FXB-I11; T3B-6)" % (did, path))
        # C6 (b) and the C13/E-01 Greek arms use the context verses
        if vs:
            home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs:
                    problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
            pc = str(r.get("parent_collection") or "")
            if re.match(r"P\d\d\b", pc) is None or pc[:3] != home:
                problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
            # C1 closing arm
            if len(vs) > 1 and vs[0] in head_close and vs[0] != C1_EXCEPT:
                problems.append("%s: a row of %d verses opens with the closing formula %s at the head of %d:%d (C1)"
                                % (did, len(vs), "/".join(head_close[vs[0]]), *vs[0]))
            # C2
            if ut == "hymn":
                if vs[0] not in leg:
                    problems.append("%s: a hymn row opening at %d:%d, which carries no speech-introducing legein form (C2)"
                                    % (did, *vs[0]))
                if not any(END_SIGNAL.search(x) for x in sentences(masked(str(r.get("boundary_rationale") or "")))):
                    problems.append("%s: a hymn row whose boundary_rationale names none of rule 6's end signals (C2)" % did)
            # C3
            if set(vs) & SPEAKER_SPANS:
                dn = str(r.get("device_notes") or "")
                vals = [TIER.sub("", x).strip(" ,") for x in re.findall(r"Speaker: ([^.;\n]*)", dn)]
                ok_vals = []
                for v_ in vals:
                    mc = re.fullmatch(r"contested \((.+?) or (.+?)\)", v_)
                    if v_ in NAMED or (mc and mc.group(1) in NAMED and mc.group(2) in NAMED and mc.group(1) != mc.group(2)):
                        ok_vals.append(v_)
                    else:
                        problems.append("%s: speaker %r is not in §8 rule 7's closed list (C3)" % (did, v_[:40]))
                if not vals:
                    problems.append("%s: holds a verse of §8 rule 7's spans but names no speaker (C3)" % did)
                sig = [seg for seg in re.split(r"(?=Speaker: )", dn) if "Signal:" in seg]
                sig_runs = [q for seg in sig for q in (x.strip(STRIP) for x in R.GREEK_RUN.findall((sentences(seg.split("Signal:", 1)[1]) or [""])[0]))
                            if greek_letters(q) >= 2]
                if vals and not any(q in rp[x] for q in sig_runs for x in vs):
                    problems.append("%s: its speaker warrant quotes no signal that collates to RP in the span (C3)" % did)
            # C4
            if ut == "septet_member":
                if vs[0] not in SEPTET:
                    problems.append("%s: a septet_member row opening at %d:%d, which is no SEAL, TRUMPET or BOWL verse (C4)"
                                    % (did, *vs[0]))
                if not REGISTER.search(blob):
                    problems.append("%s: a septet_member row that does not cite the series register (C4)" % did)
            elif set(vs) & MEMBERS and not REGISTER.search(blob):
                problems.append("%s: holds a numbered series member (%s) without citing the series register (C4; §8 rule 12)"
                                % (did, ", ".join("%d:%d" % x for x in sorted(set(vs) & MEMBERS)[:3])))
            # C5
            if SPLIT in vs:
                if not any(q in CLAUSE_RP and len(q.split()) >= 2 for q in row_runs):
                    problems.append("%s: holds 13:1 without an RP slice of the standing clause (C5)" % did)
                if not any(SBL_ONLY in R.expand_ref_token(t.group(0)) for t in SBL_TOK.finditer(blob)):
                    problems.append("%s: holds 13:1 without the token sbl:Rev.12.18 (C5)" % did)
                onset = [e_ for e_ in refs if ONSET_NEAR in e_]
                rem_q = [q for e_ in onset for q in (x.strip(STRIP) for x in R.GREEK_RUN.findall(e_))
                         if greek_letters(q) >= 2 and q in REMAINDER_RP and q not in CLAUSE_RP]
                rem_q += [d_ for e_ in onset for d_ in DQUOTED.findall(e_)
                          if R.norm_english(d_[1:-1]) and R.norm_english(d_[1:-1]) in R.norm_english(REMAINDER_WEB)
                          and R.norm_english(d_[1:-1]) not in R.norm_english(CLAUSE_WEB)]
                if not rem_q:
                    problems.append("%s: the 13:1 row's onset warrant quotes nothing of 13:1 beyond the standing clause "
                                    "(only the clause, or nothing); it must rest on kai eidon (C5)" % did)
            if vs[-1] == order[pos[SPLIT] - 1] and not any(
                    SBL_ONLY in R.expand_ref_token(t.group(0)) for t in SBL_TOK.finditer(blob)):
                problems.append("%s: ends at 12:17 without sbl:Rev.12.18 (C5; §8 rule 11; FXB-F03)" % did)
            # C6
            listed = set()
            for _, t in mprose:
                for sen in sentences(t):
                    if SBL_WORD.search(sen) and re.search(r"\bsigns?\b", sen, re.I):
                        for _, x, y, _ in ref_spans(sen):
                            listed |= {x, y}
            unl = [x for x in vs if x in signs and x not in listed]
            if unl:
                problems.append("%s: sign verse(s) %s of the span are not listed as bare locations in a sentence naming SBLGNT "
                                "and the word sign (C6)"
                                % (did, ", ".join("%d:%d" % x for x in unl)))
            cited_all = {z for _, t in strings(r) for _, x, y, _ in ref_spans(t) for z in (x, y) if z in pos}
            # runs read with SBLGNT's signs kept (rev_lib.GREEK_RUN breaks at a sign): a signed run is never an RP quote
            srun = [q for _, s in strings(r) for q in (x.strip(STRIP) for x in SRUN.findall(s)) if greek_letters(q) >= 2]
            rp_q = [q for q in srun if not SIGLA_RX.search(q)]
            for q in rp_q:
                for x in [x for x in vs if q in rp[x]] or [x for x in sorted(cited_all) if q in rp[x]]:
                    if x in diff and needs_sbl(q, x):
                        alts = [x] + ([partner[x]] if x in partner else [])
                        if not any(q2 in sbl.get(y, "") and q2 not in rp[x] for q2 in srun for y in alts):
                            problems.append("%s: quotes RP %r at difference verse %d:%d, where SBLGNT's words are not "
                                            "contiguous or carry a sign, without SBLGNT's wording (C6)" % (did, q[:30], *x))
                        break
            # C8
            dset = ([vs[0]] if vs[0] in starts else []) + [x for x in vs[1:] if x in starts] \
                + [x for x in vs if x in mids] + ([nxt[vs[-1]]] if vs[-1] in nxt and nxt[vs[-1]] in starts else [])
            sens = [sen for _, s in mprose for sen in sentences(s)]
            mid_in = {x for x in vs if x in mids}
            for x in dict.fromkeys(dset):
                rx = re.compile(r"(?<![\w.:])%d:%d(?!\d)" % x)
                good = [sen for sen in sens if PILCROW.search(sen) and re.search(r"\bRP\b", sen) and rx.search(sen)
                        and any(z == x and p_ == "aff" for z, p_, _ in pilcrow_claims(sen))]
                if not good:
                    problems.append("%s: the RP pilcrow at %d:%d (%s) is not named by its verse in a prose RP claim "
                                    "(C8; T3B-5 I01)" % (did, *x, "mid-verse" if x in mid_in else "verse start"))
                elif x in mid_in and not any(re.search(r"mid-verse|inside", sen, re.I) for sen in good):
                    problems.append("%s: the mid-verse RP pilcrow at %d:%d is not called mid-verse or inside (C8; T3B-4)"
                                    % (did, *x))
                elif x in mid_in and x in starts and not any(
                        re.search(r"verse[- ]start", sen, re.I) or not re.search(r"mid-verse|inside", sen, re.I)
                        for sen in good):
                    problems.append("%s: the verse-start RP pilcrow at %d:%d is not named apart from its mid-verse one; "
                                    "give it a sentence of its own or say verse-start (C8; T3B-5 I01)" % (did, *x))
            for sen in sens:
                for z, p_, lead in pilcrow_claims(sen):
                    if p_ == "aff" and z not in starts and z not in mids and z in pos:
                        problems.append("%s: claims an RP pilcrow at %d:%d, which carries none (C8 off-by-one arm)" % (did, *z))
                    if p_ == "odd":
                        problems.append("%s: a negation before %d:%d in a pilcrow sentence is not one of T3B binding 1's "
                                        "denial forms; write 'no RP pilcrow at C:V' (C8; T3B-1)" % (did, *z))
                    if p_ == "deny" and (z in starts or z in mids):
                        if not (("verse-start" in lead and z not in starts) or ("mid-verse" in lead and z not in mids)):
                            problems.append("%s: denies an RP pilcrow at %d:%d, which carries one (C8 absence arm)" % (did, *z))
            # C12
            if r.get("confidence") == "high":
                for seam, side in ((vs[0], "opening"), (nxt.get(vs[-1]), "closing")):
                    if seam in c_open:
                        pid, rivals = c_open[seam]
                        named_r = {z for _, x, y, _ in ref_spans(warrant) for z in (x, y)}
                        if not (re.search(r"\brival", warrant, re.I) and named_r & rivals):
                            problems.append("%s: high, but its %s seam (%s at %d:%d) is graded C and its warrant does not "
                                            "name the recorded rival (C12)" % (did, side, pid, *seam))
            # C14 ruling-1 arm
            if vs[-1] in pairs["VICTOR"] and vs[-1] not in pairs["HEARING"] and home in C14_IDS:
                pe = [pe for p_, _, pe in parents if p_ == home][0]
                if any(pos[vs[-1]] < pos[h] <= pos[pe] for h in pairs["HEARING"]):
                    problems.append("%s: ends on the victor verse %d:%d, which a hearing verse follows (C14; §2 ruling 1)"
                                    % (did, *vs[-1]))
            # §6 unit rules
            if ut == "title" and not (pos[TITLE[0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[TITLE[1]]):
                problems.append("%s: a title row outside %d:%d-%d:%d (§6)" % (did, *TITLE[0], *TITLE[1]))
            if len(vs) == 1 and vs[0] not in ONE_OK:
                warnings.append("%s: one-verse row at %d:%d, outside §6's candidates; both faces need a stated warrant" % (did, *vs[0]))
            if len(vs) > 9:
                warnings.append("%s: %d verses; §6's guidance is three to nine: confirm one unit" % (did, len(vs)))
            # WRB
            for x in vs:
                if x in DEP and DEP[x] not in blob.encode("utf-8").decode("utf-8") and not any(DEP[x] in s for _, s in strings(r)):
                    problems.append("%s: spans the departure verse %d:%d without its disclosure line (WRB)" % (did, *x))
            ctx = [order[i] for i in range(max(0, pos[vs[0]] - 1), min(len(order), pos[vs[-1]] + 2))]
        else:
            ctx = []
        has_greek = False
        for path, s in strings(r):
            if path == "span":
                continue
            if HEBREW.search(s):
                problems.append("%s %s: Hebrew character in a Revelation row (C10)" % (did, path))
            if FOREIGN_TOK.search(s):
                problems.append("%s %s: oshb: or mt: token (C10)" % (did, path))
            for t in BARE_CV.finditer(s):
                x = (int(t.group(1)), int(t.group(2)))
                if x not in pos and x != SBL_ONLY:
                    warnings.append("%s %s: bare C:V %s is not a Revelation verse (another book's ref?)" % (did, path, t.group(0)))
            is_prose = top(path) not in STRUCTURAL
            spans_here = ref_spans(s)
            cited = {z for _, x, y, _ in spans_here for z in (x, y) if z in pos}
            if any(pre == "sbl:" and SBL_ONLY in (x, y) for pre, x, y, _ in spans_here):
                cited.add(SBL_ONLY)
            fctx = set(ctx) | cited
            ctx_grams = set()
            for x in fctx:
                ctx_grams |= grams(rp.get(x, "")) | grams(sbl.get(x, ""))
            for run in R.GREEK_RUN.findall(s):
                run = run.strip(STRIP)
                if greek_letters(run) < 2:
                    continue
                has_greek = True
                if in_one_verse(run):
                    continue
                if run in rp_cross:
                    problems.append("%s %s: a Greek quotation that runs across two verses (T1B-W5): %r" % (did, path, run[:30]))
                    continue
                if run in sbl_unsigned:
                    warnings.append("%s %s: Greek run stands in SBLGNT only without its signs; disclose the sign: %r"
                                    % (did, path, run[:30]))
                    continue
                if grams(run) & ctx_grams:
                    problems.append("%s %s: unquoted witness run of 4+ tokens, not byte-sliced (C13): %r" % (did, path, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r"
                                    % (did, path, run[:30]))
            if is_prose and fctx:
                bare = SQUOTED.sub(" ", DQUOTED.sub(" ", R.norm_english(R.GREEK_RUN.sub(" ", re.sub(r"Speaker: (?:contested \((?:%s) or (?:%s)\)|(?:%s))(?= \(|[.;]|$)" % (("|".join(re.escape(x_) for x_ in NAMED),) * 3), "Speaker: ", masked(s))))))
                eg = set()
                for x in fctx:
                    eg |= egrams(web.get(x, ""))
                hit = egrams(bare) & eg
                if hit:
                    problems.append("%s %s: unquoted WEB run of 4+ words (C13): %r" % (did, path, " ".join(sorted(hit)[0])))
        if has_greek and ATTR_G not in blob:
            problems.append("%s: carries Greek without the §3 Greek attribution line verbatim (ATTR)" % did)
        quotes_web = any(len(dq[1:-1].split()) >= 3 and greek_letters(dq) < 2 and R.norm_english(dq[1:-1]) in web_norm_all
                         for _, s in strings(r) for dq in DQUOTED.findall(masked(s)) + SQUOTED.findall(masked(s)))
        if quotes_web and ATTR_E not in blob:
            problems.append("%s: quotes WEB English without the §3 English attribution line verbatim (ATTR)" % did)

    # C14 first and last rows of each proclamation parent in the part
    for pid in C14_IDS:
        ps, pe = [(ps, pe) for p_, ps, pe in parents if p_ == pid][0]
        if pos[ps] < pos[cv(part["start"])] or pos[pe] > pos[cv(part["end"])]:
            continue
        held = [vs for vs in row_vs.values() if vs and pos[ps] <= pos[vs[0]] <= pos[pe]]
        firsts = sorted(pos[vs[0]] for vs in held)
        lasts = sorted(pos[vs[-1]] for vs in held)
        if not held or order[firsts[0]] != ps or order[firsts[0]] not in pairs["LETTER_OPENING"]:
            problems.append("%s: its first row does not open at its commission verse %d:%d (C14)" % (pid, *ps))
        if not held or order[lasts[-1]] != pe or order[lasts[-1]] not in pairs["HEARING"]:
            problems.append("%s: its last row does not end at its hearing verse %d:%d (C14)" % (pid, *pe))
    if [p for p, _ in spans] != sorted(p for p, _ in spans):
        problems.append("rows are not in span order")
    miss = [x for x in want if x not in seen]
    over = [x for x in seen if x not in wset]
    if miss:
        problems.append("TILING GAP: %d verses uncovered, first %s" % (len(miss), miss[:5]))
    if over:
        problems.append("TILING OVERRUN: %d verses outside the part, first %s" % (len(over), over[:5]))
    rng = "Rev.%d.%d-Rev.%d.%d" % (cv(part["start"]) + cv(part["end"]))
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
