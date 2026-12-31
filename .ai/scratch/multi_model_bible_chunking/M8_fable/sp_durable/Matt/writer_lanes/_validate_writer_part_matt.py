#!/usr/bin/env python3
"""Deterministic validation of one Matthew writer part (W01..W12).

A DETERMINISTIC PASS IS NOT SEMANTIC VERIFICATION. This tool proves form, not judgment: whether each boundary is
well-formed, disclosed and byte-true, never whether it is right.

WRITE SITES (E-67): NONE. It prints one JSON object to stdout and writes no file. It starts one child process,
BASE/tools/check_tiling.py (which prints only), with -B and PYTHONDONTWRITEBYTECODE=1 so that no __pycache__ is written
under SP/Matt/tools; matt_lib (imported in place) binds greek_lib by exact path and this process sets
sys.dont_write_bytecode, so no bytecode is written under SP/Matt/tools or greek_substrate/tools either.

Ported 2026-12-09 from Rom/writer_lanes/_validate_writer_part_rom.py (OW-36; lane matt_writer_tooling_w0_a1,
claude-opus-5-5, grader_fallback (OW-25)). Every Matthew fact is read from Matthew's own files, by paths relative to
BASE: strategy_plan_Matt.json (parts, parents, cal_no_onset, zone_dispositions), matt_device_inventory.json (formula
verse lists `verses_rp`; attribution), web_greek_offset_map.json (zones), pmarks_Matt.json (rp_sbl_differences,
sbl_variant_sites, sbl_absent_verses), book_strategy_Matt.md (§6 vocabulary, unit ranges and largest parents; §7 (c)
quotation extents; §8 rule 7 loci; §9 part boundaries; §10 C11 phrase list), and the staged witnesses through
matt_lib. Verses are typed as literals only where the §10 text names them (C1's 4:17 and 16:21, C4's 17:21, 18:11 and
23:14, C5's 23:13-14, C7's five closures), and every such literal is asserted against the artifacts at start-up (fail
closed). The Romans arms with no Matthew meaning are gone (question-with-answer, catena frame, the 14:24-26 doxology
zone, the 16:25 not-a-verse arm, the seam-grade ceiling, the 5:12 hint, the thesis/benediction rules, and Romans' class
boss rulings C1-R1/R5, S6-C/E/F, T, R-1, R-5, which are Romans' own). The arms implement book_strategy_Matt.md §10
C1-C12. Where §10 states a convention in words, the predicate is this port's ASSUMED reading, named per arm.

Checks (problems make the verdict RED; warnings are for the orchestrator's review and never turn it RED):
  SCHEMA   Romans' 23 fields (none added or dropped: §6, §9 and §10 name no field Romans lacks); unit_type in §6's closed
           vocabulary (14 names, parsed from the §6 "unit_type values" line); confidence in the closed 4; non_authorizing
           true; book "Matt", model_id "M8_fable", review_status "pending", writer_part and language "G" fixed;
           decision_id "<part>-NNN" and chunk_index_in_book ascending from 1 (or, with --book-index, contiguous)
  UNIT     §6 (ASSUMED readings): a row typed genealogy, beatitude_series, woe_series, passion_scene,
           resurrection_scene or commissioning lies inside the range §6 gives that type (parsed from §6); a
           discourse_closure row holds a whole C7 closure and ends at its last verse; a single row covering a whole
           §6 "largest parent" (P10, P12, P43, P47, P51, parsed) is an under-split defect; an antithesis is never split
           at its response (thesis = an inventory errethe_any verse, response = the next verse, asserted to be its
           ego_de_lego_hymin verse); WARNINGS: a one-verse row other than discourse_closure or summary_statement, a
           row above 8 verses (§6: "2 to 8 verses ... a target, not a gate"), and more than two rows over the
           beatitude series ("one or two rows, never nine")
  TILING   the rows cover the part's WEB range exactly (strategy_plan_Matt.json parts), checked here AND by the
           installed tools/check_tiling.py run on the same rows file (its RED is a problem)
  SEAMS    no row straddles a parent start; parent_collection opens with the id of the parent that holds the row
  REFS     no oshb: or mt: token and no Hebrew character; a bare C:V that is not a Matthew verse is a WARNING
  GREEK    every Greek run of two or more Greek letters (greek_lib.GREEK_RUN via matt_lib.g) stands byte-exact in
           Matt_rp.txt or Matt_sbl.txt; one that stands only once SBLGNT's signs are removed is a WARNING; any other
           run is a problem (E-01). A row carrying Greek holds matt_device_inventory.json attribution.greek exactly
           once (A-1, kept from Romans)
  C1  device onsets (literal): no row opens at a verse of the plan's cal_no_onset.verses_web; a row holding 4:17 or
      16:21 (asserted equal to the inventory's apo_tote_erxato_ho_iesous verses and to plan parent starts) opens there
      unless its boundary_rationale holds the word "rival" and "grade C" (ASSUMED form of "names the rival and grade
      C"; such a row also straddles a parent seam, so this exception never makes a row GREEN)
  C2  voice extent (ASSUMED): a clause of boundary_rationale or boundary_evidence_refs that names a quotation mark,
      quote mark, inverted commas, speech marks, an opening/closing quote, a "WEB quotation", red letter or the
      words-of-Jesus markup, or cites a lone curly quotation mark, is a problem unless the same clause carries a Greek
      run (the "Greek speech signal")
  C3  formula-quotation extent (ASSUMED): for each FULFILMENT verse F (inventory fulfilment_to_rhethen_any) in a row,
      the row does not open at F, and one sentence of a prose or refs field names F and a verse of the span before F;
      a row opening strictly inside a quotation extent F..E (parsed from §7 (c): the hardness entry's list plus
      1:22-23, asserted to open at the ten FULFILMENT verses) is a problem
  C4  SBLGNT-absent verses (literal 17:21, 18:11, 23:14, asserted against the offset map, pmarks, matt_lib and the
      plan's zone_dispositions): no sbl: token names or spans one; a row holding one carries "SBLGNT" and an absence
      word; and a sentence of its boundary_rationale names the verse together with a speech word or a Greek run
      (ASSUMED form of "names the speech signal that places it")
  C5  23:13 displacement (literal 23:13-14): a row holding one holds both; it names both references and carries a
      sentence holding "SBLGNT", "shut" and 23:13 (ASSUMED form of the displacement statement); a clause naming
      23:13 with SBLGNT and a variant word (variant, reads, reading, differs, difference, wording) and no
      displacement word (displace..., shut) presents SBLGNT 23:13 as a variant and is a problem (ASSUMED)
  C6  witness-pair duties: (a) literal, every pmarks sbl_variant_sites verse of the span is named in the row as a bare
      location; (b) ASSUMED, every Greek run of a prose or refs field that is byte-exact in RP at a difference verse
      x of the span or of the verses the field cites, and whose skeleton tokens are not contiguous in SBLGNT x or
      fall on or inside a sign there, needs the SBLGNT disclosure: an sbl: token covering x, "SBLGNT reads" with x
      named, a byte-exact SBLGNT-only run of x, or (x = 23:13) the C5 displacement sentence
  C7  discourse closures (literal 7:28-29, 11:1, 13:53, 19:1-2, 26:1-2; asserted equal to the inventory's
      discourse_ending_any verses and to plan parent ends): a row holding any closure verse holds the whole closure
      and ends at its last verse
      --ruled FILE (added 2026-12-21 for the fix pass; without it C1 and C7 are exactly as the writers had them): a
      ruling may let a discourse closure stand as a row of its own. FILE names each such closure; C1 then accepts a row
      that is exactly that closure and typed discourse_closure, and C7 refuses a row that still holds that closure with
      other verses. Every other cal_no_onset opening and every other closure is checked as before
      --owner-exception FILE (added 2026-12-21; without it nothing changes): one named row, 13:53-13:58 (OWNER_EXC below),
      may open at 13:53, hold that closure at its head and cross the start of P30 at 13:54. The row is written here, not
      in FILE; FILE must repeat it exactly, carry the owner's question, words, time and source, and quote the judge's
      sentence on 13:53 out of RULING.json (digest and words checked). Every other row is checked as before
  C8  synoptic metadata (ASSUMED, broader than "book token"): boundary_rationale and boundary_evidence_refs hold no
      capitalised Mark, Luke, Mk or Lk and no Markan, Lukan, Marcan or Lucan (any case). Other prose fields may name
      a counterpart as metadata (§4), so they are not read here
  C9  unquoted run: Greek, a run whose skeleton shares 4 consecutive tokens with RP or SBLGNT of the context verses
      is a problem unless it stands inside double quotation marks (a non-byte-exact run is a problem either way);
      English, after matt_lib.norm_english, casefold, and the removal of double- and single-quoted segments and
      Greek runs, 6 consecutive words (an apostrophe kept inside a word) standing in the WEB of the context verses
      are a problem. Context: the row's span and the verses the string cites (§10: no neighbour verse). 4 and 6 are
      §10's ASSUMED values, fixed here as constants. Fields: every string field except STRUCTURAL
  C10 tier words: boundary_rationale, boundary_evidence_refs, strongest_rejected_alternative and a non-empty
      device_notes (attribution lines removed first) each carry "(TIER)" or "(TIER: source)" (§8 rule 9); WARNINGS
      for a refs entry or a clause of four words or more with no tier word, and for a (MEASURED) whose clause names
      no script (C10-MEASURED-SCRIPT; §8 rule 9 "MEASURED with the script named", ASSUMED)
  C11 reception neutrality: in a row whose span touches a §8 rule 7 locus (parsed), any prose field holding a phrase of
      §10's list (parsed: correct reading, true meaning, ...) or of this port's ASSUMED extension (correct one, correct
      interpretation, true reading, incorrect reading) is a problem; elsewhere it is a WARNING; a locus row whose prose
      has none of "tradition", "divided" or (UNAVAILABLE) is a WARNING (C11-ATTRIBUTION; attribution is not computable)
  C12 seam pairs (ASSUMED): the first row of W02..W12 and the last row of W01..W11 name their part boundary in
      boundary_rationale or boundary_evidence_refs exactly as "<last verse before>/<first verse after>" (from the
      plan, asserted equal to §9's list), and carry a mark disclosure (the word pilcrow, and WEB within 40 characters
      of paragraph); a WARNING when no sentence naming the seam holds a Greek run, an inventory family name or
      "signal"
  E-65     the words Dan, Ezek, Ezekiel, 1Cor, Corinthians, Rom, Romans, Rev, Revelation, Heb, Hebrews or Acts in a row
           are a WARNING (John, Mark, Luke and Daniel are named by Matthew's own text or strategy)

usage: _validate_writer_part_matt.py [ROWS.jsonl | --rows ROWS.jsonl] --part W01..W12 [--attempt ATTEMPT_ID]
       [--book-index [COMBINED.jsonl]] [--book-dir SP/Matt]   (read-only; --book-dir defaults to BASE; --book-index
       alone reads Matt/writer/draft_rows_combined.jsonl)

Real reasons (three checks of Luke's, under his numbers):
  K12 a real rival (Lowell, 2026-12-14: "make sure those reason are real and easy to find. not thin check the box
      answers"; not a §10 convention): strongest_rejected_alternative names at least one verse, as a bare C:V or a
      Matt.C.V token. One that names none is a problem.
  K14 the seam quoted (the same order): boundary_rationale quotes two or more consecutive words of the verse before the
      unit, in double quotes from the WEB or as Greek from RP or SBLGNT. None is a problem; the book's first unit is
      excepted. ASSUMED: words that also stand in that verse count, wherever the row says it took them from.
  K13 no reused reason (the same order): a sentence of boundary_rationale or strongest_rejected_alternative that stands
      in two rows is a problem. Compared without tier words, case and punctuation, verse numbers kept; a sentence is cut
      at . ! ? or a newline; one shorter than 5 words, are not compared. The same clause in
      two rows with only its verse numbers changed is a WARNING (K13-FRAME). Ported from Luke's
      validator by Matt/p0_scripts/port_real_reasons.py.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(__file__).resolve().parents[1]   # SP/Matt once installed at SP/Matt/writer_lanes/

FIELDS = ["decision_id", "book", "model_id", "chunk_index_in_book", "span", "boundary_rationale",
          "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence",
          "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
          "non_authorizing", "review_status", "parent_collection", "unit_type", "writer_part",
          "writer_decision_id", "writer_attempt_id", "observed_substrate_signals", "device_notes", "language"]
CONFIDENCE = {"high", "medium", "medium_low", "low"}
PARTS = ["W%02d" % i for i in range(1, 13)]
STRUCTURAL = {"decision_id", "book", "model_id", "chunk_index_in_book", "span", "confidence", "non_authorizing",
              "review_status", "parent_collection", "unit_type", "writer_part", "writer_decision_id",
              "writer_attempt_id", "language", "wj_or_red_letter_considered", "frontier_flag_considered"}
WARRANT = ("boundary_rationale", "boundary_evidence_refs")
REQ_TIER = ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative")
ONE_VERSE_OK = {"discourse_closure", "summary_statement"}
SPAN = re.compile(r"Matt\.(\d+)\.(\d+)-Matt\.(\d+)\.(\d+)$")
BARE_CV = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})(?![\d])")
BARE_RANGE = re.compile(r"(?<![\w.:])(\d{1,2}):(\d{1,3})-(?:(\d{1,2}):)?(\d{1,3})(?![\d:])")
REF_TOK = re.compile(r"(?<![\w.])(?:(?:web|rp|sbl):)?Matt\.(\d+)\.(\d+)(?:-(?:Matt\.)?(\d+)(?:\.(\d+))?)?")
HEBREW = re.compile("[\u0590-\u05ff\ufb1d-\ufb4f]")
FOREIGN_TOK = re.compile(r"\b(oshb|mt):")
E65 = re.compile(r"\b(Dan|Ezek|Ezekiel|1Cor|Corinthians|Rom|Romans|Rev|Revelation|Heb|Hebrews|Acts)\b")
SBL_TOK = re.compile(r"sbl:Matt\.\d+\.\d+(?:-(?:Matt\.)?\d+(?:\.\d+)?)?")
SBL_READS = re.compile(r"SBL(?:GNT)? reads")
QUOTE_MARK = re.compile(r"quot(?:ation|e)[- ]marks?|inverted[- ]commas?|speech[- ]marks?|(?:opening|closing|open|close)"
                        r"[- ]quot(?:e|ation)s?\b", re.I)                                   # C2
WEB_QUOTE = re.compile(r"\bWEB(?:'s|\u2019s)?\s+(?:(?:closing|opening)\s+)?quot(?:ation|e)s?\b")   # C2
RED_LETTER = re.compile(r"red[- ]letter|words[- ]of[- ]Jesus|\\wj\b", re.I)                # C2
CURLY_LONE = re.compile("(?:^|(?<=[\\s(`'\"]))[\u201c\u201d\u2018\u2019\u201e](?=$|[\\s)`'\".,;:])")   # C2
ABSENCE = re.compile(r"absent|absence|lacks|omits|does not print|prints no\b|prints nothing", re.I)   # C4
SPEECH = re.compile(r"\b(?:speech|speak\w*|speaker\w*|spoke|saying\w*|said|says|answer\w*|repl\w*|address\w*"
                    r"|voice|turns?|woes?)\b", re.I)                                       # C4 (ASSUMED)
SHUT = re.compile(r"\bshut", re.I)                                                          # C5
VARIANT = re.compile(r"\bvariant|\breads\b|\breading\b|\bdiffers?\b|\bdifference\b|\bwording\b", re.I)   # C5
DISPLACE = re.compile(r"displace\w*|\bshut", re.I)                                          # C5
SYNOPTIC = re.compile(r"\b(?:Mark|Luke|Mk|Lk)\b|(?i:\b(?:markan|lukan|marcan|lucan)\b)")     # C8 (ASSUMED)
DQUOTED = re.compile("[\"\u201c][^\"\u201c\u201d]*[\"\u201d]")
SQUOTED = re.compile(r"(?<![A-Za-z])'[^']+'(?![A-Za-z])")
EWORD = re.compile(r"[a-z0-9]+(?:'[a-z0-9]+)*")
GREEK_N, WEB_N = 4, 6                                                                       # C9 (§10 ASSUMED values)
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)(?::[^()]*)?\)")
SCRIPT = re.compile(r"\b[\w.-]+\.py\b")
CLAUSE = re.compile(r"(?<=[.;])\s+|\n")
SENTENCE = re.compile(r"(?<=\.)\s+|\n")
ATTRIB = re.compile(r"tradition|\(UNAVAILABLE\)|divided", re.I)                             # C11 (ASSUMED)
C11_EXTRA = ["correct one", "correct interpretation", "true reading", "incorrect reading"]  # C11 (ASSUMED extension)
PILCROW = re.compile(r"pilcrow", re.I)                                                      # C12 (ASSUMED)
WEB_PARA = re.compile(r"\bWEB\b[^.;]{0,40}\b[Pp]aragraph|\b[Pp]aragraph[^.;]{0,40}\bWEB\b")   # C12 (ASSUMED)
SIGNAL = re.compile(r"signal", re.I)
REQ_PROSE = ("boundary_rationale", "strongest_rejected_alternative")
REASON_END = re.compile(r"(?<=[.!?])[\"”’']?\s+|\n")
QUOTED = re.compile("[\"\u201c]([^\"\u201c\u201d]+)[\"\u201d]")
STRIP = " ,.·;·’ʼ;"
OPEN_SIGN, CLOSE_SIGN = "\u2e02\u2e04", "\u2e03\u2e05"
# Literal sites named by the §10 text itself (each asserted against the artifacts in main()).
C1_TURNING = [(4, 17), (16, 21)]
C4_VERSES = {(17, 21), (18, 11), (23, 14)}
C5_PAIR = ((23, 13), (23, 14))
OWNER_EXC = {"decision_id": "M8-Matt-089", "writer_decision_id": "W05-17", "from": "13:53", "to": "13:58",
             "unit_type": "narrative_scene", "section": "P30"}
OWNER_EXC_RULES = ["C1 opening at 13:53", "C7 closure 13:53", "SEAMS before 13:54"]
C7_CLOSURES = [((7, 28), (7, 29)), ((11, 1), (11, 1)), ((13, 53), (13, 53)), ((19, 1), (19, 2)), ((26, 1), (26, 2))]


def cv(s):
    c, v = s.split(":")
    return int(c), int(v)


def cvk(r):
    return tuple(int(n) for n in r.split(".")[1:])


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
    """Every (start, end) a string names: Matt.C.V tokens (ranges unclamped) and bare C:V / C:V-V / C:V-C:V."""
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


def ends_named(s):
    return {z for x, y in ref_spans(s) for z in (x, y)}


def section(strat, n):
    a = strat.index("\n## §%d " % n)
    return strat[a:strat.index("\n## §", a + 1)]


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
    ap.add_argument("--ruled")
    ap.add_argument("--owner-exception")
    a = ap.parse_args()
    rows_file = a.rows or a.rows_pos
    if not rows_file or (a.rows and a.rows_pos and a.rows != a.rows_pos):
        raise SystemExit("ERROR: give the rows file once, positionally or as --rows")
    BK = Path(a.book_dir).resolve()
    if not (BK / "strategy_plan_Matt.json").is_file():
        raise SystemExit("ERROR: %s holds no strategy_plan_Matt.json" % BK)
    if a.book_index == "":
        a.book_index = str(BK / "writer" / "draft_rows_combined.jsonl")
    sys.path.insert(0, str(BK / "tools"))
    import matt_lib as R  # noqa: E402
    GREEK_RUN = R.g.GREEK_RUN

    def greek_letters(s):
        return sum(1 for ch in s if R.is_letter(ch) and ("Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿"))

    def grams(text, n=GREEK_N):
        t = R.skeleton(text).split()
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    def egrams(text, n=WEB_N):
        t = EWORD.findall(R.norm_english(text).casefold())
        return {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}

    plan = json.loads((BK / "strategy_plan_Matt.json").read_text(encoding="utf-8"))
    dinv = json.loads((BK / "matt_device_inventory.json").read_text(encoding="utf-8"))
    omap = json.loads((BK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Matt.md").read_text(encoding="utf-8")
    pm = R.load_pmarks()

    def fam(k):
        return {cvk(x) for x in dinv["formulae"][k]["verses_rp"]}

    # ---- fail-closed start-up assertions: every literal and every parsed list is checked against the artifacts ----
    attr = dinv.get("attribution") or {}
    AG, AE = attr.get("greek"), attr.get("english")      # read from the inventory, never typed
    if not (isinstance(AG, str) and AG.strip() and isinstance(AE, str) and AE.strip()):
        raise SystemExit("ERROR: the inventory carries no attribution.greek and attribution.english line")

    def unattr(t):   # the licence lines are not claims; each becomes a clause break
        return t.replace(AG, "\n").replace(AE, "\n")
    if omap.get("ref_offset_zero_throughout") is not True or omap.get("identity_throughout") is not False:
        raise SystemExit("ERROR: the offset map is not 'offset zero, not identity'; every zone needs re-handling")
    zone = {}
    for z in omap["zones"]:
        zone.setdefault(z["kind"], set()).add(cvk(z["ref"]))
    zd = {cvk(z["ref"]) for z in plan.get("zone_dispositions", [])}
    if (set(zone) != {"absent_in_sbl"} or zone["absent_in_sbl"] != C4_VERSES or set(R.SBL_ABSENT) != C4_VERSES
            or {cvk(r) for r in pm["sbl_absent_verses"]} != C4_VERSES or zd != C4_VERSES or R.WEB_EMPTY):
        raise SystemExit("ERROR: C4's 17:21, 18:11, 23:14 disagree with the offset map, pmarks, matt_lib or the plan")
    parts = [p["id"] for p in plan["parts"]]
    if parts != PARTS:
        raise SystemExit("ERROR: the plan's parts are %s, not W01..W12" % parts)
    part = plan["parts"][parts.index(a.part)]
    parents = [(p["id"], cv(p["start"]), cv(p["end"])) for p in plan["parents"]]
    pstarts = {ps for _, ps, _ in parents}
    pends = {pe for _, _, pe in parents}
    cal = {cv(x) for x in plan["cal_no_onset"]["verses_web"]}
    if cal & pstarts:
        raise SystemExit("ERROR: cal_no_onset verses open plan parents: %s" % sorted(cal & pstarts))
    last = R.LAST_VERSE
    order = [(c, v) for c in sorted(last) for v in range(1, last[c] + 1)]
    pos = {x: i for i, x in enumerate(order)}
    nxt = {order[i]: order[i + 1] for i in range(len(order) - 1)}

    def vr(s, e):
        return order[pos[s]:pos[e] + 1]
    if fam("apo_tote_erxato_ho_iesous") != set(C1_TURNING) or not set(C1_TURNING) <= pstarts:
        raise SystemExit("ERROR: C1's 4:17 and 16:21 are not the TURNING_POINT verses and plan parent starts")
    FULFIL = fam("fulfilment_to_rhethen_any")
    if not FULFIL or not FULFIL <= cal:
        raise SystemExit("ERROR: the FULFILMENT verses are missing or not all in cal_no_onset (D3)")
    if fam("discourse_ending_any") != {s for s, _ in C7_CLOSURES}:
        raise SystemExit("ERROR: C7's closures do not open at the inventory's discourse_ending_any verses")
    for s, e in C7_CLOSURES:
        if e not in pends or not any(ps <= s and e == pe for _, ps, pe in parents) or not set(vr(s, e)) <= cal:
            raise SystemExit("ERROR: C7 closure %d:%d-%d:%d does not end a plan parent inside it, or is not in "
                             "cal_no_onset (D1)" % (*s, *e))
    ruled = set()
    if a.ruled:
        rj = json.loads(Path(a.ruled).read_text(encoding="utf-8"))
        ruled = {(cv(x["from"]), cv(x["to"])) for x in rj["closures_as_rows"]}
        if rj.get("schema") != "m8_matt_ruled_closures.v1" or not ruled or not ruled <= set(C7_CLOSURES) \
                or not all(len(str(rj.get(k) or "")) > 20 for k in ("ruled_by", "ordered_by")):
            raise SystemExit("ERROR: --ruled names something other than whole C7 closures, or no ruling")
    exc = None
    if a.owner_exception:
        xj = json.loads(Path(a.owner_exception).read_text(encoding="utf-8"))
        ow, jd = xj.get("owner") or {}, xj.get("judge") or {}
        rb = (BK / "decision_trail/judge/RULING.json").read_bytes()
        if xj.get("schema") != "m8_matt_owner_exception.v1" or xj.get("row") != OWNER_EXC \
                or xj.get("rules_not_applied_to_this_row") != OWNER_EXC_RULES:
            raise SystemExit("ERROR: --owner-exception names something other than the one row 13:53-13:58")
        if not all(len(str(ow.get(k) or "").strip()) > 9 for k in ("question", "words", "at", "source")) \
                or not re.match(r"20\d\d-\d\d-\d\dT\d\d:\d\d:\d\d", str(ow["at"])):
            raise SystemExit("ERROR: --owner-exception lacks the owner's question, words, time or source")
        if jd.get("sha256") != hashlib.sha256(rb).hexdigest() or len(str(jd.get("words") or "")) < 60 \
                or jd["words"] not in json.loads(rb)["formula_exceptions"]:
            raise SystemExit("ERROR: --owner-exception does not quote the judge's sentence of this RULING.json")
        exc = OWNER_EXC
    woe, diff = fam("woe_hymin_any"), {cvk(r) for r in pm["rp_sbl_differences"]}
    if not (set(C5_PAIR) <= woe and C5_PAIR[1] in C4_VERSES and C5_PAIR[0] in diff):
        raise SystemExit("ERROR: C5's 23:13-14 is not a WOE pair with 23:14 SBLGNT-absent and 23:13 a difference verse")
    signs = {cvk(r) for r in pm["sbl_variant_sites"]}
    # §6: the vocabulary, the type ranges, the largest parents
    s6 = section(strat, 6)
    m = re.search(r"^unit_type values \(one per row\): (.*)$", s6, re.M)
    if not m:
        raise SystemExit("ERROR: §6 carries no 'unit_type values (one per row):' line")
    UNIT_TYPES = set(re.findall(r"(?:^|; )([a-z_]+)(?= \()", m.group(1)))
    if not {"genealogy", "discourse_closure", "summary_statement", "antithesis"} <= UNIT_TYPES:
        raise SystemExit("ERROR: §6 vocabulary parse lacks a name this tool relies on: %s" % sorted(UNIT_TYPES))
    UT_RANGE = {}
    for name, rng in re.findall(r"(?:^|; )([a-z_]+) \((?:a scene of )?(\d+:\d+-\d+(?::\d+)?)(?: only|, or part of "
                                r"it)?\)", m.group(1)):
        s_, e_ = rng.split("-")
        s_ = cv(s_)
        e_ = cv(e_) if ":" in e_ else (s_[0], int(e_))
        if s_ not in pos or e_ not in pos or name not in UNIT_TYPES:
            raise SystemExit("ERROR: §6 range %s %s names no real span" % (name, rng))
        UT_RANGE[name] = (s_, e_)
    gen = fam("biblos_geneseos") | fam("egennesen_any") | fam("geneai_dekatessares")
    if UT_RANGE.get("genealogy") != (min(gen), max(gen)) or (min(gen), max(gen)) != (parents[0][1], parents[0][2]):
        raise SystemExit("ERROR: §6 genealogy range, the inventory's GENEALOGY verses and P01 disagree")
    m = re.search(r"the largest parents \(((?:P\d\d(?:, )?)+)\)", s6)
    largest = set(m.group(1).split(", ")) if m else set()
    if not largest or not largest <= {pid for pid, _, _ in parents}:
        raise SystemExit("ERROR: §6 'largest parents' list is missing or names no plan parent")
    th, rs = sorted(fam("errethe_any"), key=pos.get), fam("ego_de_lego_hymin")
    ANTI = [(t, nxt[t]) for t in th]
    if not ANTI or {r for _, r in ANTI} != rs:
        raise SystemExit("ERROR: each ANTITHESIS thesis is not followed by its response verse (§6)")
    beat = {x for x in fam("makarioi") if "beatitude_series" in UT_RANGE
            and pos[UT_RANGE["beatitude_series"][0]] <= pos[x] <= pos[UT_RANGE["beatitude_series"][1]]}
    # §7 (c): the quotation extents
    s7 = section(strat, 7)
    m = re.search(r"the entry's list \(([^)]*)\) omits (\d+:\d+-\d+)", s7)
    if not m:
        raise SystemExit("ERROR: §7 (c) carries no quotation-extent list")
    EXTENTS = []
    for it in m.group(1).split("; ") + [m.group(2)]:
        s_ = cv(it.split("-")[0])
        e_ = (s_[0], int(it.split("-")[1])) if "-" in it else s_
        EXTENTS.append((s_, e_))
    if {s_ for s_, _ in EXTENTS} != FULFIL:
        raise SystemExit("ERROR: §7 (c)'s quotation extents do not open at the FULFILMENT verses")
    # §8 rule 7: the reception loci
    m = re.search(r"^7\. Reception neutrality\. The divided readings the hardness entry lists \(([^)]*)\)",
                  section(strat, 8), re.M)
    if not m:
        raise SystemExit("ERROR: §8 rule 7 carries no list of divided readings (C11)")
    LOCI = set()
    for it in re.findall(r"\d+:\d+(?:-\d+)?", m.group(1)):
        s_ = cv(it.split("-")[0])
        e_ = (s_[0], int(it.split("-")[1])) if "-" in it else s_
        LOCI |= set(vr(s_, e_))
    # §9: the part boundaries
    m = re.search(r"Every part boundary \(([^)]*)\)", section(strat, 9))
    bounds = ["%s/%s" % (plan["parts"][i]["end"], plan["parts"][i + 1]["start"]) for i in range(len(PARTS) - 1)]
    if not m or m.group(1).split(", ") != bounds:
        raise SystemExit("ERROR: §9's part boundaries disagree with the plan's parts (C12)")
    # §10: the twelve arms and C11's phrase list
    s10 = section(strat, 10)
    if [x for x in ["C%d " % i for i in range(1, 13)] if not re.search(r"^- %s" % x, s10, re.M)]:
        raise SystemExit("ERROR: §10 does not carry the twelve arms C1-C12")
    m = re.search(r"C11 reception neutrality:.*?\(pattern: ([^)]*)\)", s10)
    if not m:
        raise SystemExit("ERROR: §10 C11 carries no phrase pattern")
    ADJ = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(x.strip()) for x in m.group(1).split(",") + C11_EXTRA), re.I)
    FAMILY = re.compile(r"\b(?:%s)\b" % "|".join(sorted({re.escape(v.get("family", "")).upper() for v in
                                                          dinv["formulae"].values() if v.get("family")}
                                                         | {"FULFILMENT", "DISCOURSE_ENDING", "TURNING_POINT",
                                                            "TIME_MARKER", "PARABLE_INTRO", "REFRAIN"})))

    wit = R.load_witnesses()
    rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
    rp_all, sbl_all = "\n".join(rp.values()), "\n".join(sbl.values())
    sbl_unsigned = re.sub("[" + R.SIGLA + "]", "", sbl_all)

    def sbl_tokens(text):
        toks, inside, pending = [], False, False
        for raw in text.split():
            if any(c in OPEN_SIGN for c in raw):
                inside = True
            sk = R.skeleton(raw).split()
            signed = inside or pending or any(c in R.SIGLA for c in raw)
            pending = not sk and any(c in R.SIGLA and c not in CLOSE_SIGN for c in raw)
            toks += [(t, signed) for t in sk]
            if any(c in CLOSE_SIGN for c in raw):
                inside = False
        return toks

    def sbl_status(q, x):
        qt, st = R.skeleton(q).split(), sbl_tokens(sbl.get(x, ""))
        hits = [all(not f for _, f in st[i:i + len(qt)]) for i in range(len(st) - len(qt) + 1)
                if [t for t, _ in st[i:i + len(qt)]] == qt]
        return "not_contiguous" if not hits else ("contiguous_unsigned" if any(hits) else "on_sign")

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
    pidx = PARTS.index(a.part)
    seam_in = bounds[pidx - 1] if pidx > 0 else None
    seam_out = bounds[pidx] if pidx < len(PARTS) - 1 else None
    seen, spans, beat_rows = {}, [], 0
    for n, r in enumerate(rows, 1):
        did = r.get("decision_id")
        missing = [f for f in FIELDS if f not in r]
        extra = [f for f in r if f not in FIELDS]
        if missing:
            problems.append("%s: missing fields %s" % (did, missing))
        if extra:
            problems.append("%s: fields outside the 23 %s" % (did, extra))
        fixed = {"book": "Matt", "model_id": "M8_fable", "review_status": "pending", "writer_part": a.part,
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
            problems.append("%s: unit_type %r is not in §6's closed vocabulary of %d" % (did, ut, len(UNIT_TYPES)))
        if r.get("confidence") not in CONFIDENCE:
            problems.append("%s: confidence %r is not in the closed 4" % (did, r.get("confidence")))
        blob = json.dumps(r, ensure_ascii=False)
        rat = str(r.get("boundary_rationale") or "")
        wtxt = "\n".join(s for f in WARRANT for _, s in strings(r.get(f)))
        prose_items = [(p_, s_) for p_, s_ in strings(r) if p_.split("[")[0].split(".")[0] not in STRUCTURAL]
        m = SPAN.match(r.get("span") or "")
        vs = []
        if not m:
            problems.append("%s: unparseable span %r" % (did, r.get("span")))
        else:
            s, e = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
            if s not in pos or e not in pos or pos[s] > pos[e]:
                problems.append("%s: span %r is not a WEB range" % (did, r["span"]))
            else:
                vs = vr(s, e)
                spans.append((pos[s], did))
        for x in vs:
            if x in seen:
                problems.append("overlap at %d:%d (%s and %s)" % (x + (seen[x], did)))
            seen[x] = did
        row_runs = [q for _, s_ in strings(r) for q in (x.strip(STRIP) for x in GREEK_RUN.findall(s_))
                    if greek_letters(q) >= 2]
        displacement = any("SBLGNT" in sent and SHUT.search(sent) and C5_PAIR[0] in ends_named(sent)
                           for _, s_ in prose_items for sent in SENTENCE.split(s_))

        def sbl_disclosed(x):
            for t in SBL_TOK.finditer(blob):
                if x in R.expand_ref_token(t.group(0)):
                    return True
            if SBL_READS.search(blob) and re.search(r"(?<![\w.:])%d:%d(?!\d)" % x, blob):
                return True
            if x == C5_PAIR[0] and displacement:
                return True
            return any(q in sbl.get(x, "") and q not in rp.get(x, "") for q in row_runs)

        # C2 (voice extent), on the warrant fields
        for cl in CLAUSE.split(wtxt):
            hit = QUOTE_MARK.search(cl) or WEB_QUOTE.search(cl) or RED_LETTER.search(cl) or CURLY_LONE.search(cl)
            if hit and not any(greek_letters(q) >= 2 for q in GREEK_RUN.findall(cl)):
                problems.append("%s: boundary_rationale or boundary_evidence_refs justifies a boundary by %r with no "
                                "Greek speech signal in the clause (C2)" % (did, hit.group(0)))
        # C4 token arm
        for t in SBL_TOK.finditer(blob):
            if set(R.expand_ref_token(t.group(0))) & C4_VERSES:
                problems.append("%s: sbl token %s names or spans 17:21, 18:11 or 23:14, which SBLGNT does not print "
                                "(C4)" % (did, t.group(0)))
        # C8 (synoptic metadata), on the warrant fields only
        hit = SYNOPTIC.search(wtxt)
        if hit:
            problems.append("%s: boundary_rationale or boundary_evidence_refs names %r: a synoptic counterpart is "
                            "metadata in prose only (C8)" % (did, hit.group(0)))
        # C10 (tier words)
        dn_txt = unattr("\n".join(s_ for _, s_ in strings(r.get("device_notes"))))
        for f in REQ_TIER + (("device_notes",) if dn_txt.strip() else ()):
            txt = unattr("\n".join(s_ for _, s_ in strings(r.get(f))))
            if not TIER.search(txt):
                problems.append("%s: %s carries no tier word in the form (TIER) or (TIER: source) (C10)" % (did, f))
                continue
            for cl in CLAUSE.split(txt):
                if len(cl.split()) >= 4 and not TIER.search(cl):
                    warnings.append("%s: a clause of %s has no tier word (C10, each claim): %r" % (did, f, cl[:60]))
                    break
        for i, ent in enumerate(r.get("boundary_evidence_refs") or []):
            if isinstance(ent, str) and not TIER.search(ent):
                warnings.append("%s: boundary_evidence_refs[%d] has no tier word (C10): %r" % (did, i, ent[:60]))
        for p_, s_ in prose_items:
            for cl in CLAUSE.split(unattr(s_)):
                if "MEASURED" in TIER.findall(cl) and "(MEASURED)" in cl and not SCRIPT.search(cl):
                    warnings.append("%s %s: a (MEASURED) clause names no script (C10-MEASURED-SCRIPT, §8 rule 9): %r"
                                    % (did, p_, cl[:60]))
                    break
        ctx = []
        if vs:
            home = [pid for pid, ps, pe in parents if pos[ps] <= pos[vs[0]] <= pos[pe]][0]
            isx = bool(exc) and (vs[0], vs[-1]) == (cv(exc["from"]), cv(exc["to"])) and ut == exc["unit_type"] \
                and r.get("writer_decision_id") == exc["writer_decision_id"] \
                and str(r.get("parent_collection") or "")[:3] == exc["section"]
            for pid, ps, _ in parents:
                if ps != vs[0] and ps in vs and not (isx and ps == (13, 54)):
                    problems.append("%s: straddles the parent seam before %s (%d:%d)" % (did, pid, *ps))
            pc = str(r.get("parent_collection") or "")
            if re.match(r"P\d\d\b", pc) is None or pc[:3] != (exc["section"] if isx else home):
                problems.append("%s: parent_collection %r does not open with %s" % (did, pc[:30], home))
            # §6 unit rules
            if ut in UT_RANGE and not (pos[UT_RANGE[ut][0]] <= pos[vs[0]] and pos[vs[-1]] <= pos[UT_RANGE[ut][1]]):
                problems.append("%s: a %s row outside %d:%d-%d:%d, the range §6 gives the type (§6)"
                                % (did, ut, *UT_RANGE[ut][0], *UT_RANGE[ut][1]))
            if ut == "discourse_closure" and not any(set(vr(cs, ce)) <= set(vs) and vs[-1] == ce
                                                     for cs, ce in C7_CLOSURES):
                problems.append("%s: a discourse_closure row that does not hold a whole C7 closure ending at its last "
                                "verse (§6)" % did)
            for pid, ps, pe in parents:
                if pid in largest and vs[0] == ps and vs[-1] == pe:
                    problems.append("%s: one row covers all of %s %d:%d-%d:%d (§6 under-split defect)"
                                    % (did, pid, *ps, *pe))
            for t_, r_ in ANTI:
                if (t_ in vs) != (r_ in vs):
                    problems.append("%s: splits the antithesis %d:%d/%d:%d at its response (§6 antithesis)"
                                    % (did, *t_, *r_))
            if len(vs) == 1 and ut not in ONE_VERSE_OK:
                warnings.append("%s: one-verse row typed %r; §6 allows a one-verse row for a discourse closure or a "
                                "summary statement" % (did, ut))
            if len(vs) > 8:
                warnings.append("%s: %d verses; §6's working target is 2 to 8: confirm one unit" % (did, len(vs)))
            if set(vs) & beat:
                beat_rows += 1
            # C1
            if vs[0] in cal and not ((vs[0], vs[-1]) in ruled and ut == "discourse_closure") and not isx:
                problems.append("%s: opens at %d:%d, a cal_no_onset verse (D1, D3, D6), which never opens a row (C1)"
                                % (did, *vs[0]))
            for t_ in C1_TURNING:
                if t_ in vs and vs[0] != t_ and not (re.search(r"\brival\b", rat, re.I)
                                                     and re.search(r"\bgrade C\b", rat)):
                    problems.append("%s: holds the TURNING_POINT %d:%d without opening there, and its rationale names "
                                    "no rival and grade C (C1)" % (did, *t_))
            # C3
            for f_ in sorted(FULFIL & set(vs), key=pos.get):
                before = set(vs[:vs.index(f_)])
                if not before:
                    problems.append("%s: the FULFILMENT verse %d:%d opens the row; it holds no narrative verse before "
                                    "it (C3)" % (did, *f_))
                elif not any(f_ in ends_named(sent) and ends_named(sent) & before
                             for _, s_ in prose_items for sent in SENTENCE.split(s_)):
                    problems.append("%s: no sentence names the FULFILMENT verse %d:%d together with a narrative verse of "
                                    "the span before it (C3)" % (did, *f_))
            for fs, fe in EXTENTS:
                if pos[fs] < pos[vs[0]] <= pos[fe]:
                    problems.append("%s: opens at %d:%d, inside the formula quotation %d:%d-%d:%d, cut from its formula "
                                    "verse (C3)" % (did, *vs[0], *fs, *fe))
            # C4
            for z in sorted(set(vs) & C4_VERSES, key=pos.get):
                if not ("SBLGNT" in blob and ABSENCE.search(blob)):
                    problems.append("%s: holds %d:%d without the SBLGNT-absence disclosure (C4)" % (did, *z))
                if not any(z in ends_named(sent) and (SPEECH.search(sent) or any(greek_letters(q) >= 2 for q in
                                                                                 GREEK_RUN.findall(sent)))
                           for sent in SENTENCE.split(rat)):
                    problems.append("%s: boundary_rationale does not name %d:%d with the speech signal that places it "
                                    "(C4)" % (did, *z))
            # C5
            has = [x in vs for x in C5_PAIR]
            if any(has) and not all(has):
                problems.append("%s: holds %s of 23:13-14 but not both (C5)" % (did, "23:13" if has[0] else "23:14"))
            if all(has):
                allnamed = set().union(*(ends_named(s_) for _, s_ in strings(r))) if list(strings(r)) else set()
                if not set(C5_PAIR) <= allnamed:
                    problems.append("%s: holds 23:13-14 without naming both references (C5)" % did)
                if not displacement:
                    problems.append("%s: holds 23:13-14 without stating that SBLGNT prints the shut-the-kingdom woe "
                                    "under 23:13 (C5)" % did)
            for p_, s_ in prose_items:
                for cl in CLAUSE.split(s_):
                    if (C5_PAIR[0] in ends_named(cl) and ("SBL" in cl or SBL_TOK.search(cl)) and VARIANT.search(cl)
                            and not DISPLACE.search(cl)):
                        problems.append("%s: presents SBLGNT 23:13 as a variant of RP 23:13 (C5): %r" % (did, cl[:80]))
            # C6 (a): sign verses listed as bare locations
            listed = set().union(*(ends_named(s_) for _, s_ in strings(r))) if list(strings(r)) else set()
            unl = [x for x in vs if x in signs and x not in listed]
            if unl:
                problems.append("%s: sign verse(s) %s of the span are not listed as bare locations (C6, rule 3a)"
                                % (did, ", ".join("%d:%d" % x for x in unl)))
            # C6 (b): an RP quotation at a difference verse that SBLGNT does not print contiguously and unsigned
            for p_, s_ in prose_items:
                fverses = (set(vs) | {z for z in ends_named(s_) if z in pos}) & diff
                for run in GREEK_RUN.findall(s_):
                    q = run.strip(STRIP)
                    if greek_letters(q) < 2:
                        continue
                    for x in sorted(fverses, key=pos.get):
                        if x in C4_VERSES or q not in rp.get(x, ""):
                            continue
                        stt = sbl_status(q, x)
                        if stt != "contiguous_unsigned" and not sbl_disclosed(x):
                            problems.append("%s %s: an RP quotation at difference verse %d:%d is %s in SBLGNT and the "
                                            "row names no SBLGNT reading there (C6, rule 3b): %r"
                                            % (did, p_, *x, stt.replace("_", " "), q[:30]))
            # C7
            for cs, ce in C7_CLOSURES:
                if isx and cs == (13, 53):
                    continue
                if (cs, ce) in ruled and set(vr(cs, ce)) & set(vs) and (vs[0], vs[-1]) != (cs, ce):
                    problems.append("%s: holds the discourse closure %d:%d-%d:%d with other verses; a ruling made it a row "
                                    "of its own (C7)" % (did, *cs, *ce))
                cset = set(vr(cs, ce))
                if set(vs) & cset and not (cset <= set(vs) and vs[-1] == ce):
                    problems.append("%s: holds part of the discourse closure %d:%d-%d:%d but does not hold it whole and "
                                    "end there (C7)" % (did, *cs, *ce))
            # C11
            adj = [(p_, ADJ.search(s_).group(0)) for p_, s_ in prose_items if ADJ.search(s_)]
            locus = sorted(set(vs) & LOCI, key=pos.get)
            for p_, h in adj:
                (problems if locus else warnings).append(
                    "%s %s: adjudicating phrase %r%s (C11)" % (did, p_, h, " in a row touching a §8 rule 7 locus"
                                                               if locus else ""))
            if locus and not any(ATTRIB.search(s_) for _, s_ in prose_items):
                warnings.append("%s: touches §8 rule 7 locus %s and no prose field attributes a reading to a tradition, "
                                "says the readings are divided, or marks them (UNAVAILABLE) (C11-ATTRIBUTION)"
                                % (did, ", ".join("%d:%d" % x for x in locus)))
            # C12
            for edge, seam in (("first", seam_in if n == 1 else None), ("last", seam_out if n == len(rows) else None)):
                if not seam:
                    continue
                srx = re.compile(r"(?<![\w.:])%s(?![\d])" % re.escape(seam))
                if not srx.search(wtxt):
                    problems.append("%s: the %s row of %s does not name its part boundary as %s in boundary_rationale "
                                    "or boundary_evidence_refs (C12)" % (did, edge, a.part, seam))
                elif not any(srx.search(sent) and (SIGNAL.search(sent) or FAMILY.search(sent)
                                                   or any(greek_letters(q) >= 2 for q in GREEK_RUN.findall(sent)))
                             for sent in SENTENCE.split(wtxt)):
                    warnings.append("%s: the sentence naming the part boundary %s states no text signal (C12)"
                                    % (did, seam))
                if not (PILCROW.search(blob) and WEB_PARA.search(blob)):
                    problems.append("%s: the %s row of %s carries no mark disclosure (pilcrow and WEB paragraph) for the "
                                    "part boundary %s (C12)" % (did, edge, a.part, seam))
            ctx = list(vs)
        has_greek = False
        for path, s_ in strings(r):
            if path == "span":
                continue
            if HEBREW.search(s_):
                problems.append("%s %s: Hebrew character in a Matthew row" % (did, path))
            if FOREIGN_TOK.search(s_):
                problems.append("%s %s: oshb: or mt: token" % (did, path))
            if E65.search(s_):
                warnings.append("%s %s: names %s (E-65)" % (did, path, E65.search(s_).group(0)))
            for t in BARE_CV.finditer(s_):
                x = (int(t.group(1)), int(t.group(2)))
                if x not in pos:
                    warnings.append("%s %s: bare C:V %s is not a Matthew verse (another book's ref?)"
                                    % (did, path, t.group(0)))
            prose = path.split("[")[0].split(".")[0] not in STRUCTURAL
            fctx = set(ctx) | {z for z in ends_named(s_) if z in pos}
            ctx_grams = set()
            for x in fctx:
                ctx_grams |= grams(rp[x]) | grams(sbl.get(x, ""))
            unq = {u.strip(STRIP) for u in GREEK_RUN.findall(DQUOTED.sub(" ", s_))}
            for run in GREEK_RUN.findall(s_):
                run = run.strip(STRIP)
                if greek_letters(run) < 2:
                    continue
                has_greek = True
                if run in rp_all or run in sbl_all:
                    if prose and run in unq and grams(run) & ctx_grams:
                        problems.append("%s %s: a witness run of %d+ skeleton tokens stands outside quotation marks "
                                        "(C9): %r" % (did, path, GREEK_N, run[:30]))
                    continue
                if run in sbl_unsigned:
                    warnings.append("%s %s: Greek run stands in SBLGNT only without its signs; disclose the sign: %r"
                                    % (did, path, run[:30]))
                    continue
                if grams(run) & ctx_grams:
                    problems.append("%s %s: unquoted witness run of %d+ tokens, not byte-sliced (C9): %r"
                                    % (did, path, GREEK_N, run[:30]))
                else:
                    problems.append("%s %s: Greek run in neither witness byte-exact (never type Greek; E-01): %r"
                                    % (did, path, run[:30]))
            if prose and fctx:
                bare = SQUOTED.sub(" ", DQUOTED.sub(" ", R.norm_english(GREEK_RUN.sub(" ", s_))))
                eg = set()
                for x in fctx:
                    eg |= egrams(web.get(x, ""))
                hit = egrams(bare) & eg
                if hit:
                    problems.append("%s %s: unquoted WEB run of %d+ words (C9): %r"
                                    % (did, path, WEB_N, " ".join(sorted(hit)[0])))
        n_ag = sum(s_.count(AG) for _, s_ in strings(r))
        if has_greek and n_ag != 1:
            problems.append("%s: carries Greek and holds the inventory's attribution.greek line %d times, not exactly "
                            "once (A-1)" % (did, n_ag))
    if beat_rows > 2:
        warnings.append("%d rows hold beatitude verses; §6: the beatitudes are one or two rows, never nine" % beat_rows)
    for r in rows:
        alt = str(r.get("strongest_rejected_alternative") or "")
        if not (BARE_CV.search(alt) or REF_TOK.search(alt)):
            problems.append("%s: strongest_rejected_alternative names no verse, so the rival boundary cannot be found (K12)"
                            % r.get("decision_id"))
    def en(x):
        return " %s " % " ".join(re.findall(r"[a-z0-9]+", R.norm_english(x).lower()))

    printed = sorted(v for v, t in web.items() if t.strip())
    for r in rows:
        m = re.match(r"Matt\.(\d+)\.(\d+)-", str(r.get("span") or ""))
        before = [v for v in printed if m and v < (int(m[1]), int(m[2]))]
        if not before:
            continue
        b, why = before[-1], str(r.get("boundary_rationale") or "")
        eng = any(len(en(q).split()) > 1 and en(q) in en(web[b]) for q in QUOTED.findall(why))
        grk = any(len(g.strip(STRIP).split()) > 1 and (g.strip(STRIP) in rp.get(b, "") or g.strip(STRIP) in sbl.get(b, ""))
                  for g in GREEK_RUN.findall(why))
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
    rng = "Matt.%d.%d-Matt.%d.%d" % (cv(part["start"]) + cv(part["end"]))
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
        "part_boundaries": {"in": seam_in, "out": seam_out},
        "problems": problems, "warnings": warnings, "verdict": "GREEN" if not problems else "RED",
        "limit": "a deterministic pass is NOT semantic verification; it proves form, not judgment",
    }
    if a.book_index is not None:
        out["index_mode"] = {"mode": "book-index", "combined": str(a.book_index), "first_index": base}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
