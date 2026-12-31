#!/usr/bin/env python3
"""check_marks.py - Acts (T3 port of Romans' check_marks.py, itself the T3 port of John's, which came by way of the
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
are kept.

Usage: check_marks.py rows.jsonl [...] | --marks3d-selftest
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from acts_lib import (NONE_PRINTS, RP_VERSES, WEB_EMPTY, WEB_VERSES, expand_ref_token,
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

PARAMARK = re.compile(r"\b(petuchah|setumah)\b", re.I)
# bare pe/samekh flag only in mark-talk context (they are also letter names)
PARAMARK_LETTER = re.compile(r"\b(pe|samekh)\b(?!\w)", re.I)
MARKISH_CTX = re.compile(r"\b(?:mark|paragraph|division|petuchah|setumah|"
                         r"seg\b|layout|parashah)", re.I)
SELAH = re.compile(r"\bselah\b", re.I)
FABRICATED_SEGS = re.compile(r"\b(?:inverted|reversed)[\s-]?nun\b|"
                             r"\bsuspended\s+(?:letter|ayin|nun)\b", re.I)
# patch i1 lineage (p06 finding): the claim words are restricted to LETTER
# NAMES so mandatory verbatim WEB quotes cannot false-positive.
_LETTER_NAMES = (r"letter|nun|ayin|mem|yod|waw|vav|kaf|kaph|pe|tsadi|tzadi|"
                 r"qof|qoph|resh|shin|tav|taw|aleph|alef|bet|beth|gimel|"
                 r"dalet|daleth|he|het|chet|heth|tet|teth|lamed|samekh|zayin")
LARGE_LETTER = re.compile(rf"\b(?:large|x-large)\s+(?:{_LETTER_NAMES})\b|"
                          r"\bmajuscule\b", re.I)
SMALL_LETTER = re.compile(rf"\b(?:small|x-small)\s+(?:{_LETTER_NAMES})\b|"
                          r"\bnun\s+ze[i']?ira\b|\bze[i']?ira\b|\bminuscule\b", re.I)
PUNCTA = re.compile(r"\bpuncta\b|\bextraordinar(?:y|ia)\s+(?:points?|dots?)\b|\bupper\s+dots?\b|U\+05C4", re.I)
PUNCTA_NEG = re.compile(r"\b(?:no|not|nor|never|without|absent|lacks?|lacking|none)\b(?:\s+[\w/-]+){0,2}\s*$", re.I)   # adjacent negation only
NEG_WORD = re.compile(r"\b(?:no|not|nor|never|without|absent|lacks?|lacking|none)\b", re.I)
PUNCTA_NUM = re.compile(r"(?<![A-Za-z\d])(\d{1,2})[:.](\d{1,2})(?!\d)")
SINGLE_WITNESS = re.compile(r"\bsingle[-\s]+witness", re.I)   # T4-04: the disclosure, hyphenated or spaced

# T3 (Acts, unchanged from the predecessor ports): the three claim types of pmarks_Acts.json, never conflated (module docstring). The WEB arm is tried at the
# qualifier, so 'WEB pilcrow' is a WEB claim; a bare pilcrow, ¶ or paragraph mark is RP; a bare 'paragraph' is no claim.
MARK_CLAIM = re.compile(
    r"(?P<WEB>\b(?-i:WEB)(?:'s)?\s+(?:paragraph|pilcrow|¶|section\s+break)s?(?!\w))"
    r"|(?P<RP>\b(?:(?-i:RP)|Robinson[-\s]Pierpont|Byzantine)(?:'s)?\s+(?:paragraph|pilcrow|¶)s?(?!\w)"
    r"|¶|\bpilcrows?\b|\bparagraph\s+marks?\b)"
    r"|(?P<SBL>\b(?-i:SBL(?:GNT)?)(?:'s)?\s+(?:critical\s+|variant\s+)?(?:signs?|sigla|siglum|variant\s+sites?)\b"
    r"|\b(?:critical|variant)\s+(?:signs?|sigla|siglum)\b|[⸀-⸅])", re.I)
SIGN_GLYPH = re.compile(r"[⸀-⸅]")
# T3: where each type is keyed. 'start': a start keyed at N begins verse N (RP, WEB). 'verse': a sign keyed at N stands
# inside N (SBL). 'after': a mark keyed at N stands after N (the predecessor's PE/SAMEKH; empty in Acts).
KEYING = {"RP": "start", "WEB": "start", "SBL": "verse", "PE": "after", "SAMEKH": "after"}


def build_marks(pm):
    """{key: [types]} from pmarks_Acts.json: RP from rp_paragraph_starts plus the keys of rp_paragraph_midverse (T3,
    re-measured for Acts and kept: each of the 10 mid-verse pilcrows stands strictly inside its RP body and is keyed at
    its own verse like a start, so a claim at that verse binds to it; 24:10, a start too, is keyed once; no mid-verse
    verse is followed by an RP start), WEB from web_paragraph_starts plus web_paragraph_midverse (the start keyed at the
    empty marker 8:37 included, as pmarks_Acts.json holds it), SBL from the keys of sbl_variant_sites."""
    out = {}

    def add(k, t):
        ts = out.setdefault(k, [])
        if t not in ts:
            ts.append(t)
    for k in pm.get("rp_paragraph_starts", []):
        add(k, "RP")
    for k in pm.get("rp_paragraph_midverse", []):
        add(k, "RP")
    for k in list(pm.get("web_paragraph_starts", [])) + list(pm.get("web_paragraph_midverse", [])):
        add(k, "WEB")
    for k in pm.get("sbl_variant_sites", {}):
        add(k, "SBL")
    return out


def _sign_in_run(text, i, j):
    """A sign glyph touching a letter or a combining mark is part of a quoted SBLGNT run, not a claim about a sign."""
    near = (text[i - 1] if i > 0 else "") + (text[j] if j < len(text) else "")
    return any(unicodedata.category(ch)[0] in "LM" for ch in near)


def mark_claims(text):
    """[(type, match)] in text order: the RP, WEB and SBL claims (MARK_CLAIM) and the PE/SAMEKH claims (PARAMARK, and a
    bare pe or samekh only in mark talk, PARAMARK_LETTER's gate)."""
    out = []
    for m in MARK_CLAIM.finditer(text):
        if SIGN_GLYPH.fullmatch(m.group(0)) and _sign_in_run(text, m.start(), m.end()):
            continue
        out.append((m.lastgroup, m))
    for m in PARAMARK.finditer(text):
        out.append(("PE" if m.group(1).lower() == "petuchah" else "SAMEKH", m))
    for m in PARAMARK_LETTER.finditer(text):
        if MARKISH_CTX.search(text[max(0, m.start() - 60):m.start() + 60]):
            out.append(("PE" if m.group(1).lower() == "pe" else "SAMEKH", m))
    return sorted(out, key=lambda x: x[1].start())


def field_bounds(text, start, end):
    """The span of the one field a match sits in: check_marks joins every row field with newlines, so a window that
    crossed a newline would read another field - the span string included - as part of the claim."""
    nl = text.find("\n", end)
    return text.rfind("\n", 0, start) + 1, (nl if nl != -1 else len(text))


# Clause and sentence marks. A period ends a clause only before whitespace or the end (so Acts.4.20 and 4.20 never
# split); a colon only when no digit follows (so 4:20 never splits); ';', ',', '(' and ')' always - including right
# after a digit, as in '4:20;' (the first version's digit lookbehind let a decoy number leak across that semicolon).
NEG_CLAUSE_END = re.compile(r"\.(?=\s|$)|:(?!\d)|[;,()]")   # a negation's scope ends at any clause mark
NUM_CLAUSE_END = re.compile(r"\.(?=\s|$)|[;()]")            # a claim's numbers stay together across commas
# T4-01: digits that follow a letter directly ('R4.5', a ruling or row id) are an id, never a verse number
RANGE_NUM = re.compile(r"(?<![A-Za-z\d])(\d{1,2})[:.](\d{1,2})(?:\s*[-–]\s*(?:(\d{1,2})[:.])?(\d{1,2}))?(?!\d)")
SENT_END = re.compile(r"\.(?=\s|$)|;|\n")
PUNCTA_SITE_PAIRS = set()   # Acts: no Hebrew code point stands in Acts_rp.txt, Acts_sbl.txt or Acts_web_clean.txt (MEASURED; _test_marks_tools_acts.py asserts it)


def clause_bounds(text, start, end, ends):
    f_lo, f_hi = field_bounds(text, start, end)
    lo = max([m.end() for m in ends.finditer(text, f_lo, start)] or [f_lo])
    nxt = ends.search(text, end, f_hi)
    return lo, (nxt.start() if nxt else f_hi)


def sentence_bounds(text, start, end):
    """The sentence holding [start, end), bounded by a period or semicolon that is not inside a dotted number (T2-04)."""
    lo = max([m.end() for m in SENT_END.finditer(text, 0, start)] or [0])
    nxt = SENT_END.search(text, end)
    return lo, (nxt.start() if nxt else len(text))


def puncta_negated(text, start, end=None):
    """Negation anywhere EARLIER in the mention's own comma-delimited clause (T2-03: an adjacency-only test dropped a
    distant 'not'). Two negators standing next to each other cancel ('not without', 'never lacking': T1-03). Given the
    mention's end, a denial LATER in the clause also counts, but only one DENIAL_AFTER reads (T4-03: '45:18, where a
    dateline would be expected but none stands'); a bare later 'no' or 'not' does not."""
    if end is not None and denied_after(text, end):
        return True
    lo, _ = clause_bounds(text, start, start, NEG_CLAUSE_END)
    negs = list(NEG_WORD.finditer(text, lo, start))
    if not negs:
        return False
    if len(negs) >= 2 and not text[negs[-2].end():negs[-1].start()].strip():
        return False
    return True


PAREN_AFTER = re.compile(r"\s*\(")
# T4-03: the closed set of denials that may FOLLOW a mention inside its clause. 'none of' is a partitive, and 'is absent',
# 'is lacking' or 'is missing' deny only at the clause end ('the dateline at 45:18 is missing its year word' still names
# a dateline). #e4 amendments: A1 - the clause end may be a newline (check_marks joins fields with newlines); A2 - a
# COORDINATED denial with a verse number and no expectation modal between the mention and the denial does not deny: the
# mention is a positive claim over the numbers before the denial ('stand at 41:5 but none is present in ch 46' claims 41:5).
DENIAL_COORD = re.compile(r"\b(?:but|though|although|yet)\s+(?:there\s+(?:is|are)\s+)?none\b(?!\s+of\b)"
                          r"|\bnone\s+(?:stands?|is\s+(?:present|written|there|found)|appears?|exists?)\b", re.I)
DENIAL_COPULAR = re.compile(r"\b(?:is|are)\s+(?:absent|lacking|missing)\s*(?=[.;,()\n]|$)", re.I)
EXPECT_MODAL = re.compile(r"\b(?:would|should|could|might|may|expected|anticipated)\b", re.I)


def _denial_window_end(text, end):
    """The end of the mention's clause, reading through a parenthetical that opens directly after it."""
    f_hi = field_bounds(text, end, end)[1]
    _, hi = clause_bounds(text, end, end, NEG_CLAUSE_END)
    p = PAREN_AFTER.match(text, hi)
    if p and p.end() <= f_hi:
        close = text.find(")", p.end(), f_hi)
        if close != -1:
            nxt = NEG_CLAUSE_END.search(text, close + 1, f_hi)
            hi = nxt.start() if nxt else f_hi
    return hi


def denial_after(text, end):
    """(kind, start) of the first closed-set denial after a mention inside its clause. 'copular' always denies;
    'coordinated' denies because the words between the mention and the denial name no verse number or carry an expectation
    modal; 'positive' is a coordinated form that does NOT deny (A2), and start bounds the mention's own numbers.
    (None, None) when the clause carries no closed-set denial."""
    hi = _denial_window_end(text, end)
    found = [m for m in (DENIAL_COPULAR.search(text, end, hi), DENIAL_COORD.search(text, end, hi)) if m]
    if not found:
        return None, None
    first = min(found, key=lambda m: m.start())
    if first.re is DENIAL_COPULAR:
        return "copular", first.start()
    between = text[end:first.start()]
    if not RANGE_NUM.search(between) or EXPECT_MODAL.search(between):
        return "coordinated", first.start()
    return "positive", first.start()


def denied_after(text, end):
    return denial_after(text, end)[0] in ("copular", "coordinated")


def claim_upper(text, end):
    """A2: where a mention's own number window stops - the start of a coordinated denial that does not deny - or None."""
    kind, start = denial_after(text, end)
    return start if kind == "positive" else None
# check_marks' PROSE arm keeps a 60-character reach inside the clause. Read without a limit, the real row P10-008 ("the
# word carrying the book's puncta extraordinaria -- ... -- a natural summary line before 41:21 returns to ...") binds its
# TRUE claim to the next verse, 41:21, and flags; the regression vector cm_real_row_distant_next_verse_number_ok pins that.
# citation_sweep's REF arm reads the whole clause, which is one short annotation per ref. The split is an implementation
# deviation from R4(ii) order (2), recorded for the distinct review (T4) and the controlling agent.
PROSE_REACH = 60


def _range_items(text, lo, hi):
    """Each C:V or C.V number in text[lo:hi] as a list of (chapter, verse) pairs; a written range counts as all its verses."""
    items = []
    for m in RANGE_NUM.finditer(text, lo, hi):
        c1, v1 = int(m.group(1)), int(m.group(2))
        if m.group(4):
            c2, v2 = (int(m.group(3)) if m.group(3) else c1), int(m.group(4))
            # Acts T3 logic change: a written range counts as the RP verses inside it (8:37 and 15:34, which no witness
            # prints, are skipped; RP's 24:7 counts), not every number up to a chapter's highest
            pairs = [p for p in _RP_ORDER if (c1, v1) <= p <= (c2, v2)][:80]
            if pairs:
                items.append(pairs)
                continue
        items.append([(c1, v1)])
    return items


def puncta_claim_numbers(text, start, end, reach=None, ends=NUM_CLAUSE_END, with_paren=True, upper=None):
    """The verse numbers a claim names (T2-01/02; ruling R4(ii) of ezek_controlling_rulings_a1#e3). That is EVERY C:V or
    C.V number in the mention's own clause, at any distance (a 60-character reach let a distant number go unseen), and
    every number in a parenthetical that opens directly after that clause ('puncta extraordinaria (41:5)'), all inside
    the same field. Each is a list of (chapter, verse) pairs; a written range counts as all its verses. `ends` names the
    clause marks (the calendar-date arm passes the comma-delimited set); `reach`, when given, narrows the clause window
    to that many characters either side of the mention. citation_sweep's ref arm passes none; check_marks' prose arm
    passes PROSE_REACH."""
    lo, hi = clause_bounds(text, start, end, ends)
    if upper is not None:   # A2: numbers after a coordinated denial belong to the denial; no parenthetical past it
        hi, with_paren = min(hi, upper), False
    items = _range_items(text, lo if reach is None else max(lo, start - reach), hi if reach is None else min(hi, end + reach))
    if with_paren:
        f_hi = field_bounds(text, start, end)[1]
        p = PAREN_AFTER.match(text, hi)
        if p and p.end() <= f_hi:
            close = text.find(")", p.end(), f_hi)
            if close != -1:
                items += _range_items(text, p.end(), close)
    return items


def puncta_verdict(items):
    """None when no number is written; True when every written verse is a site and every written range holds one;
    False when none does; 'ambiguous' when one clause mixes site and non-site numbers (T2-01/02)."""
    if not items:
        return None
    ok = [any(p in PUNCTA_SITE_PAIRS or web_to_mt(*p) in PUNCTA_SITE_PAIRS for p in pairs) for pairs in items]
    return True if all(ok) else (False if not any(ok) else "ambiguous")
KQ_NOTE = re.compile(r"\bketi[bv]\b|\bqere\b|\bK/Q\b", re.I)   # lineage: the predecessor's note route; closed in Acts (kq_note_keys is empty)
NOTE_WORD = re.compile(r"\bnotes?\b|\beditorial\b", re.I)
PUNCTA_SITES = set()   # EMPTY in Acts: no Hebrew code point in any Acts witness (MEASURED; the T3 test asserts it)
CHAPTER_NAMED = re.compile(r"\bch(?:apter|\.)?\s+(\d{1,2})\b", re.I)   # S1-22: 'chapter 10', 'ch 46'
# W1, W2, W5 and W6 (ezek_controlling_rulings_a1#e5 ruling FLAGS-TF2-1), check_marks only; the PUNCTA arm is untouched.
KQ_EXCLUSIVE = re.compile(r"other|further|additional|second|more", re.I)   # W2: an exclusivity word keeps the negation
# W6: the letter-name absence form, admitted only in mark talk (a MARKISH_CTX word within 60 characters, PARAMARK_LETTER's gate)
ABSENCE_LETTER = re.compile(r"\b(?:no|without)\s+(?:(?:a|any)\s+)?(?:pe|samekh)\b(?:\s+(?:or|and|nor)\s+(?:pe|samekh)\b)?", re.I)
EDGE_PUNCT = "()[]{},;:!?\u201c\u201d\u2018\u2019" + chr(34) + chr(39)


def before_readings(c, v, mtype=None):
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
    return out


def letter_absences(text, lo=0, hi=None):
    # W6: every letter-name absence phrase in text[lo:hi] that stands in mark talk
    return [m for m in ABSENCE_LETTER.finditer(text, lo, len(text) if hi is None else hi)
            if MARKISH_CTX.search(text[max(0, m.start() - 60):m.start() + 60])]


def kq_negation(text, start):
    # W2 and W5, rule 4 only. Returns None, "plain" or "exclusive".
    # W2: inside the token's comma-delimited clause, a negator (NEG_WORD) with at most one word between it and the token negates
    # it. Two negators standing together cancel (T1-03). An exclusivity word as that one word returns "exclusive".
    # W5: a negator distributes across a comma list when its own comma-delimited segment is the negator plus at most two words,
    # every intervening segment is at most two words and names no verse, and the token's segment begins with the token
    # (optionally after and/or/nor).
    lo, _ = clause_bounds(text, start, start, NEG_CLAUSE_END)
    words = [w for w in (x.strip(EDGE_PUNCT) for x in text[lo:start].split()) if w]
    for gap in (0, 1):
        k = len(words) - 1 - gap
        if k >= 0 and NEG_WORD.fullmatch(words[k]):
            if k >= 1 and NEG_WORD.fullmatch(words[k - 1]):
                return None
            return "exclusive" if gap == 1 and KQ_EXCLUSIVE.fullmatch(words[-1]) else "plain"
    if [w.lower() for w in words] not in ([], ["and"], ["or"], ["nor"]):
        return None
    f_lo = field_bounds(text, start, start)[0]
    cut = lo
    while cut - 1 >= f_lo and text[cut - 1] == ",":
        seg_lo, _ = clause_bounds(text, cut - 1, cut - 1, NEG_CLAUSE_END)
        seg = text[seg_lo:cut - 1]
        seg_words = [w for w in (x.strip(EDGE_PUNCT) for x in seg.split()) if w]
        if seg_words and NEG_WORD.fullmatch(seg_words[0]) and len(seg_words) <= 3:
            return "plain"
        if len(seg_words) > 2 or RANGE_NUM.search(seg):
            return None
        cut = seg_lo
    return None


def row_named_mt_keys(text):
    # W2's exclusivity scope: the MT keys, under both readings, of every verse number written anywhere in the row. That means
    # C:V, C.V, MT C:V or dotted, in any field, the refs included; a written range names its two ends.
    keys = set()
    for m in RANGE_NUM.finditer(text):
        ends = [(int(m.group(1)), int(m.group(2)))]
        if m.group(4):
            ends.append((int(m.group(3)) if m.group(3) else int(m.group(1)), int(m.group(4))))
        for c0, v0 in ends:
            keys |= {f"Acts.{rc}.{rv}" for rc, rv in readings(c0, v0)}
    return keys
KQ = re.compile(r"\b(?:ketiv|qere|K/Q)\b", re.I)
VERSE_NEAR = re.compile(r"Acts\.(\d+)\.(\d+)")
RANGE = re.compile(r"Acts\.\d+\.\d+(?:-(?:Acts\.)?\d+(?:\.\d+)?)?")
# T3: the absence vocabulary covers the three Greek-book claim types and the predecessor's Hebrew mark words; each
# phrase is typed by absence_types and judged only against its own type (rule 3)
_MW = (r"(?:petuchah|setumah|parashah|pilcrows?|¶|paragraph\s+(?:marks?|starts?|breaks?)"
       r"|(?-i:RP|WEB)(?:'s)?\s+(?:paragraph|pilcrow)(?:\s+(?:start|break|mark))?s?"
       r"|(?:(?-i:SBL(?:GNT)?)(?:'s)?\s+)?(?:critical|variant)\s+(?:signs?|sigla|siglum)"
       r"|(?-i:SBL(?:GNT)?)(?:'s)?\s+(?:signs?|sigla|siglum))")
ABSENCE = re.compile(
    rf"(?<!\w)no\s+{_MW}(?!\w)|"
    rf"(?<!\w)without\s+(?:a\s+|any\s+)?{_MW}(?!\w)|"
    rf"(?<!\w)lacks?\s+(?:a\s+|any\s+)?{_MW}(?!\w)|"
    rf"(?<!\w){_MW}[^.;]{{0,40}}?(?<!\w)(?:is|are)?\s*(?:absent|lacking)(?!\w)|"
    rf"(?<!\w)(?:absent|absence)(?!\w)[^.;]{{0,40}}?{_MW}(?!\w)|"
    rf"(?<!\w){_MW}[^.;]{{0,25}}?(?<!\w)absent\s+from(?!\w)", re.I)
_HEB_MARK_WORD = re.compile(r"petuchah|setumah|parashah|(?<!\w)(?:pe|samekh)(?!\w)", re.I)
_SBL_WORD = re.compile(r"(?-i:SBL)|critical|variant", re.I)
_WEB_WORD = re.compile(r"(?<!\w)WEB(?!\w)")
AFTER_WORD = re.compile(r"\b(?:after|follows?|following)\b", re.I)


def absence_types(phrase):
    """T3: the one claim type an absence phrase denies. An unqualified pilcrow, ¶ or paragraph mark denies an RP start
    (RP is the primary witness); a WEB paragraph a WEB start; an SBL, critical or variant sign an SBLGNT sign; a
    Masoretic mark word the empty PE/SAMEKH layer."""
    if _HEB_MARK_WORD.search(phrase):
        return {"PE", "SAMEKH"}
    if _SBL_WORD.search(phrase):
        return {"SBL"}
    if _WEB_WORD.search(phrase):
        return {"WEB"}
    return {"RP"}


PASEQ_POS = re.compile(
    r"\bpaseq\b[^.;]{0,60}?\b(?:after|before|between|precedes|follows|divides|"
    r"separates|splits|mid[\s-]?verse|caesura|colon|cola|hemistich|atnach|"
    r"athnach|first\s+half|second\s+half|word[\s-]?index|offset|midpoint)\b|"
    r"\b(?:after|before|between|mid[\s-]?verse|caesura|colon|cola|hemistich|"
    r"atnach|athnach|word[\s-]?index|offset|midpoint)\b[^.;]{0,60}?\bpaseq\b|"
    r"\b(?:mid[\s-]?verse|verse[\s-](?:initial|final|medial)|first|second|"
    r"third)\s+paseq\b|"
    r"\bpaseq\b[^.;]{0,40}?\b(?:position|placement|located|location|stands\s+"
    r"(?:after|before|between|at))\b", re.I)
PASEQ_PRESENCE = re.compile(r"\bpaseq\s+(?:(?:at|in)\s+)?(?:MT\s+)?(\d{1,2})[:.](\d{1,3})\b", re.I)   # S1-08 (c)
PASEQ_ABSENT_BEFORE = re.compile(r"\b(?:no|not|nor|without|lacks?|lacking|absent)\b[^.;\n]*$", re.I)
PASEQ_POS_NEG = re.compile(
    r"\bnot\s+a\s+positional\b|\bno\s+(?:offset|placement|position|word[\s-]?index)\b|"
    r"\brecords?\s+no\b|\bcount[\s-]only\b|\bbare\s+count\b", re.I)


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        return data.get("decisions", [v for v in data.values() if isinstance(v, dict)])
    return data


def span_pairs(row):
    """Row span pairs in WEB numbering."""
    span = row.get("span") or ""
    m = RANGE.search(span if isinstance(span, str) else "")
    if not m:
        refs = row.get("boundary_evidence_refs", [])
        allp = []
        for r in refs:
            # T3 (Acts): no Hebrew-witness ref space; web:/rp:/sbl: refs share one numbering at offset zero, and a range yields WEB verses only
            for mm in RANGE.finditer(r):
                allp.extend(expand_ref_token(mm.group(0)))
        return sorted(set(allp))
    return expand_ref_token(m.group(0))


# ------------------------------------------------- MARKS-3D (#e12 ruling): label each mark's direction
#
# The ruled vocabulary, which is what makes the three duties separable:
#   onset_seam  the verse BEFORE the row's first verse - a mark there stands at the onset
#   interior    first verse through LAST-BUT-ONE - a mark there is weighed and never cuts alone
#   close_seam  the row's LAST verse - a mark there stands at the close, NOT inside the span
#
# Before this, an absence claim scoped to "the span" was tested against all three, so a row that truly had no
# interior mark was flagged for a mark sitting at its close seam. That is a false positive by construction.
DIRECTION_VOCABULARY = {
    "onset_seam": "the verse before the row's first verse; a mark there stands at the onset seam",
    "interior": "first verse through last-but-one; a mark there is weighed and never cuts alone",
    "close_seam": "the row's last verse; a mark there stands at the close seam and is NOT inside the span",
}


DIRECTION_VOCABULARY_START = {
    "onset_seam": "the row's first verse; a start there opens the row at the onset seam",
    "interior": "second verse through last; a start there is a break inside the row, weighed and never cutting alone",
    "close_seam": "the verse after the row's last; a start there opens the next row and is NOT inside the span",
}


def relevant_by_direction(pairs, inv, keying="after"):
    """Same set as relevant(), with each key tagged by its direction. Returns {ref: (types, direction)}.
    T3 keying: 'after' is the predecessor's (a mark keyed at N stands after N: onset = the verse before the first,
    interior = first..last-but-one, close = last); 'start' is RP/WEB (a start keyed at N begins N: onset = first,
    interior = second..last, close = the verse after the last, across a chapter end); 'verse' is SBL (a sign keyed at
    N stands inside N: every span verse is interior and there is no seam)."""
    if not pairs:
        return {}
    out = {}
    if keying == "start":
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
            continue
        mt = web_to_mt(c, v)
        if mt is None:
            continue
        ref = "Acts.%d.%d" % mt
        types = inv.get(ref)
        if types:
            out[ref] = (types, direction)
    return out


def interior_only(pairs, inv, keying="after"):
    """The marks a span-scoped ABSENCE claim is judged against, under the ruled vocabulary and the type's keying."""
    return {r: t for r, (t, d) in relevant_by_direction(pairs, inv, keying).items() if d == "interior"}


def _marks3d_selftest():
    cases = []
    inv = {}
    # lineage cases (the predecessor's after-keyed vocabulary, keying 'after'): a fabricated inventory over a 5-verse
    # span in one chapter, with a mark at each direction
    span = [(9, 10), (9, 11), (9, 12), (9, 13), (9, 14)]
    for c, v in [(9, 9)] + span:
        inv["Acts.%d.%d" % (c, v)] = ["setumah"]
    tagged = relevant_by_direction(span, inv)
    cases.append(("the verse before the first is the onset seam",
                  tagged.get("Acts.9.9", (None, None))[1] == "onset_seam"))
    cases.append(("the last verse is the close seam, not interior",
                  tagged.get("Acts.9.14", (None, None))[1] == "close_seam"))
    cases.append(("the first verse is interior",
                  tagged.get("Acts.9.10", (None, None))[1] == "interior"))
    cases.append(("last-but-one is interior",
                  tagged.get("Acts.9.13", (None, None))[1] == "interior"))
    io = interior_only(span, inv)
    cases.append(("an interior-only view excludes the close seam", "Acts.9.14" not in io))
    cases.append(("an interior-only view excludes the onset seam", "Acts.9.9" not in io))
    cases.append(("an interior-only view keeps the four interior verses", len(io) == 4))
    inv2 = {"Acts.9.14": ["setumah"]}
    cases.append(("a row whose only mark is at its close seam has NO interior mark - "
                  "this is the false positive the ruling found",
                  interior_only(span, inv2) == {}))
    cases.append(("and that mark is still reported, as the close seam",
                  relevant_by_direction(span, inv2)["Acts.9.14"][1] == "close_seam"))
    one = [(9, 20)]
    inv3 = {"Acts.9.19": ["pe"], "Acts.9.20": ["setumah"]}
    t1 = relevant_by_direction(one, inv3)
    cases.append(("a one-verse row has an onset seam and a close seam and no interior",
                  t1["Acts.9.19"][1] == "onset_seam" and t1["Acts.9.20"][1] == "close_seam"
                  and interior_only(one, inv3) == {}))
    # T3 Acts (re-pointed from Romans' zone case): web_greek_offset_map.json has 9 zones of five kinds, every one at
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
                  and before_readings(24, 7, "RP") == [(24, 7), (24, 8)]))
    width = max(len(n) for n, _ in cases)
    for n, ok in cases:
        print("  %s  %s" % ("PASS" if ok else "FAIL", n.ljust(width)))
    bad = [n for n, ok in cases if not ok]
    print("\nMARKS-3D selftest: %d/%d passed" % (len(cases) - len(bad), len(cases)))
    return 1 if bad else 0


def relevant(pairs, inv):
    """Inventory entries relevant to a WEB span (front seam + interior + end),
    looked up at the CROSSWALK-MAPPED MT keys."""
    if not pairs:
        return {}
    want = {}
    prev = _prev_on(WEB_VERSES, *pairs[0])   # Acts T3 logic change: the previous WEB verse, past an empty marker
    for c, v in ([prev] if prev else []) + list(pairs):
        if (c, v) not in WEB_VERSES:   # Acts T3 logic change: a printed WEB verse
            continue
        mt = web_to_mt(c, v)
        if mt is None:
            continue
        k = f"Acts.{mt[0]}.{mt[1]}"
        if inv.get(k):
            want[k] = inv[k]
    return want


def prose_of(row) -> str:
    parts = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k != "boundary_evidence_refs":
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str):
            parts.append(o)
    walk(row)
    return "\n".join(parts)


def near_diag(inv, c, v):
    hits = [f"Acts.{c}.{x}" for x in (v - 1, v + 1) if inv.get(f"Acts.{c}.{x}")]
    return {"adjacent_mt_inventory_hits": hits} if hits else {}


def readings(c: int, v: int) -> list[tuple[int, int]]:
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
    return out


def main() -> int:
    pm = load_pmarks()
    # T3 (Acts): the three claim types of pmarks_Acts.json, never conflated - RP pilcrows (rp_paragraph_starts and the
    # 10 mid-verse ones), WEB paragraphs (web_paragraph_starts + web_paragraph_midverse) and SBLGNT critical signs
    # (sbl_variant_sites). The Hebrew-witness layers (PE/SAMEKH, K/Q, special letters, paseq, editorial notes) have no
    # Acts site: each inventory below is EMPTY, so a positive claim is RED and a denial passes.
    marks = build_marks(pm)
    by_type = {t: {k: [t] for k, ts in marks.items() if t in ts} for t in ("RP", "WEB", "SBL", "PE", "SAMEKH")}
    kq = {}
    small_inv = {}
    paseq_verses = set()
    # T3: the note route stays closed (re-measured for Acts). The predecessor accepted a numbered K/Q claim at a verse
    # whose editorial note spoke of ketib/qere; Acts' web_footnote_verses (60 verses carrying 62 [fn] markers, the empty
    # markers 8:37, 15:34 and 24:7 among them) are bare [fn] markers in Acts_web_clean.txt with no note text, and no Acts
    # witness carries a K/Q word (MEASURED: none in Acts_rp.txt, Acts_sbl.txt or Acts_web_clean.txt), so none qualifies
    kq_note_keys = set()
    flags = []
    warns = []
    n = cited = 0
    for f in sys.argv[1:]:
        for row in rows_from(Path(f)):
            if not isinstance(row, dict):
                continue
            n += 1
            did = row.get("decision_id", "?")
            text = prose_of(row) + " " + " ".join(row.get("boundary_evidence_refs", []))
            # Rule 0: fabrication classes for Acts (the rule ids are the predecessor toolkit's: lineage)
            for m in SELAH.finditer(text):
                flags.append({"decision_id": did, "rule": "selah_claim_in_jer",
                              "note": "NO selah exists in Acts (Psalter device)",
                              "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
            for m in FABRICATED_SEGS.finditer(text):
                flags.append({"decision_id": did, "rule": "nonexistent_seg_claim_in_jer",
                              "claim": m.group(0),
                              "note": "Acts is a Greek book: no witness (RP, SBLGNT, WEB) carries a reversed-nun or suspended-letter seg",
                              "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
            for m in LARGE_LETTER.finditer(text):
                flags.append({"decision_id": did, "rule": "large_letter_claim_in_jer",
                              "claim": m.group(0),
                              "note": "Acts is a Greek book: no witness carries a special-letter seg of any class",
                              "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
            # small-letter claims: valid ONLY when bound (window heuristic) to an
            # inventory site - Acts has none (small_inv is empty), so every small-letter claim flags
            for m in SMALL_LETTER.finditer(text):
                lo = max(0, m.start() - 120)
                ctx = text[lo:m.start() + 120]
                cands = list(VERSE_NEAR.finditer(ctx))
                ok = any(small_inv.get(f"Acts.{rc}.{rv}")
                         for vm in cands
                         for rc, rv in readings(int(vm.group(1)), int(vm.group(2))))
                if not ok:
                    flags.append({"decision_id": did, "rule": "small_letter_claim_in_jer",
                                  "claim": m.group(0),
                                  "note": ("Acts is a Greek book: no witness carries a special-letter seg of any class - "
                                           "every small-letter claim is a fabrication"),
                                  "claim_context": text[lo:m.start() + 80]})
            # PUNCTA arm (Acts): U+05C4 stands in no Acts witness (_test_marks_tools_acts.py asserts that no Hebrew
            # code point does); both site sets are empty. A claim is judged on the verse numbers in its own clause within
            # 60 characters of the word (PROSE_REACH, kept for prose) and every number in a parenthetical opening directly
            # after that clause, in the same field (R4(ii), ezek_controlling_rulings_a1#e3; a range counts as its
            # verses): all sites -> true, none -> false, a mix -> ambiguous, flagged (T2-01/02). A claim naming no
            # number is satisfied only when the row's span covers a site (T1-02). A negation earlier in the same
            # comma-delimited clause makes it an absence claim; adjacent negators cancel (T1-03, T2-03); so does a closed-set
            # denial later in the clause (T4-03).
            span_sites = sorted({web_to_mt(c, v) for c, v in span_pairs(row)} & PUNCTA_SITES)
            for m in PUNCTA.finditer(text):
                lo = max(0, m.start() - 120)
                verdict = puncta_verdict(puncta_claim_numbers(text, m.start(), m.end(), PROSE_REACH, upper=claim_upper(text, m.end())))
                at_site = bool(span_sites) if verdict is None else verdict
                if puncta_negated(text, m.start(), m.end()):
                    if at_site is True or at_site == "ambiguous":
                        flags.append({"decision_id": did, "rule": "false_puncta_absence_claim",
                                      "span_sites_mt": ["Acts.%d.%d" % s for s in span_sites],
                                      "numbers_in_clause": verdict is not None,
                                      "claim_context": text[lo:m.start() + 80]})
                    continue
                if at_site is not True:
                    flags.append({"decision_id": did, "rule": "puncta_claim_in_ezek",
                                  "claim": m.group(0), "ambiguous": at_site == "ambiguous",
                                  "note": ("Acts carries NO puncta extraordinaria (no Hebrew code point stands in either "
                                           "Greek witness) - every positive puncta claim in a Acts row is a fabrication"),
                                  "claim_context": text[lo:m.start() + 80]})
            # Rule 1 (T3): a mark claim binds to the verse numbers in its own clause under its OWN type - RP, WEB, SBL and
            # the empty PE/SAMEKH layer - and the types are never conflated
            claims = mark_claims(text)
            if claims:
                cited += 1
            for want_type, m in claims:
                c_lo_, c_hi_ = clause_bounds(text, m.start(), m.end(), NUM_CLAUSE_END)
                # S1-22 (ezek_controlling_rulings_a1#e4 ruling TOOLFIX-2 (b)): the claim binds to the verse numbers written in
                # its OWN clause - C:V, C.V or a dotted ref alike - plus a parenthetical opening directly after it
                named_ = [p for pairs in puncta_claim_numbers(text, m.start(), m.end()) for p in pairs]
                # W6 (#e5 FLAGS-TF2-1): the letter-name absence form is an absence phrase, so rule 1 skips its clause
                absent_ = bool(ABSENCE.search(text[c_lo_:c_hi_]) or letter_absences(text, c_lo_, c_hi_))
                if not named_:
                    # S1-22 kept for RP, WEB and SBL: a claim naming no number is left to rules 2 and 3. T3: the PE/SAMEKH
                    # layer is empty in Acts, so a positive Masoretic mark claim naming no verse is false wherever it stands
                    if want_type in ("PE", "SAMEKH") and not absent_ and not puncta_negated(text, m.start(), m.end()):
                        flags.append({"decision_id": did, "rule": "paragraph_mark_claim",
                                      "claimed": want_type, "verse_cited": None,
                                      "note": "Acts has no PE/SAMEKH layer: a positive Masoretic mark claim is false at every verse",
                                      "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
                    continue
                # W1 (ezek_controlling_rulings_a1#e5 ruling FLAGS-TF2-1), per keying (before_readings): a mark of the
                # claimed TYPE satisfies the claim; the type test is untouched, and an absence claim never takes W1
                if any(want_type in marks.get(f"Acts.{rc}.{rv}", [])
                       and (want_type != "SBL" or sbl_prints(rc, rv))
                       for c0, v0 in named_
                       for rc, rv in before_readings(c0, v0, want_type)):
                    continue
                if absent_:
                    continue
                c, v = named_[0]
                got = {f"Acts.{rc}.{rv}": marks.get(f"Acts.{rc}.{rv}", [])
                       for rc, rv in readings(c, v)}
                # Acts T3 logic change: 8:37 and 15:34 (acts_lib.NONE_PRINTS) are no verse on any face, so a claim of any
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
                             "19:41 close its 19:40): an SBL sign claim here is false")
                elif any(got.values()):
                    note_ = "mark TYPE mismatch - RP, WEB and SBL (and PE/SAMEKH) are never conflated"
                else:
                    note_ = "no mark at the cited verse under either reading"
                flags.append({"decision_id": did, "rule": "paragraph_mark_claim",
                              "claimed": want_type, "verse_cited": f"Acts.{c}.{v}",
                              "inventory_under_both_readings": got,
                              "note": note_,
                              **near_diag(by_type[want_type], c, v)})
            # Rule 3: absence arm, typed (T3: absence_types) and span-scoped
            # S1-22 (#e4 ruling TOOLFIX-2 (b)): an absence phrase is scoped to the verse, range or chapter its own clause
            # names; an absence phrase naming none keeps the span-scoped check
            for am in sorted(list(ABSENCE.finditer(text)) + letter_absences(text), key=lambda x: x.start()):   # W6 (#e5 FLAGS-TF2-1)
                types_ = absence_types(am.group(0))
                named_ = [p for pairs in puncta_claim_numbers(text, am.start(), am.end()) for p in pairs]
                c_lo_, c_hi_ = clause_bounds(text, am.start(), am.end(), NUM_CLAUSE_END)
                for chm_ in CHAPTER_NAMED.finditer(text, c_lo_, c_hi_):
                    ch_ = int(chm_.group(1))
                    named_ += [p for p in _RP_ORDER if p[0] == ch_]   # Acts T3 logic change: the chapter's RP verses (8:37, 15:34 skipped)
                if named_:
                    # MARKS-3D applies to a NAMED range too (peer_09 measured the false positive): the row's own seam verse
                    # is dropped - its LAST verse for an after-keyed mark (the predecessor's close seam), its FIRST verse
                    # for a start-keyed RP or WEB start (T3: a start there is the onset seam); a verse-keyed SBL sign has
                    # no seam. T3: 'after N' or 'follows N' also reads N+1 for a start-keyed type.
                    _sp = span_pairs(row)
                    _seam = {}
                    if _sp:
                        _seam = {"after": "Acts.%d.%d" % _sp[-1], "start": "Acts.%d.%d" % _sp[0]}   # Acts T3 logic change: offset zero; no crash on a span at 24:7 or 8:37
                    _after = bool(AFTER_WORD.search(text, c_lo_, c_hi_))
                    scope_ = "named_interior"
                    have = {}
                    for c0, v0 in named_:
                        for t_ in sorted(types_):
                            cand_ = list(readings(c0, v0))
                            if _after and KEYING[t_] == "start":
                                cand_ += [p for p in before_readings(c0, v0, t_) if p not in cand_]
                            for rc, rv in cand_:
                                k_ = f"Acts.{rc}.{rv}"
                                if t_ in marks.get(k_, []) and (k_ != _seam.get(KEYING[t_]) or k_ in MIDVERSE.get(t_, ())):   # Acts T3: a mid-verse mark at the first verse is inside the row
                                    have.setdefault(k_, [])
                                    if t_ not in have[k_]:
                                        have[k_].append(t_)
                else:
                    # MARKS-3D vocabulary: a span-scoped absence claim means the span interior, under the type's keying
                    scope_ = "span_interior"
                    have = {}
                    for t_ in sorted(types_):
                        for k_, ts_ in interior_only(span_pairs(row), by_type[t_], KEYING[t_]).items():
                            have.setdefault(k_, []).extend(ts_)
                if have:
                    flags.append({"decision_id": did, "rule": "false_mark_absence_claim", "scope": scope_,
                                  "absence_types": sorted(types_),
                                  "claim_context": text[max(0, am.start() - 60):am.start() + 80],
                                  "span_relevant_marks_mt_keys": have})
                    break
            # Rule 2 (T3, re-justified from Acts' own notes): symmetry over RP pilcrows only, start-keyed directions; the 10
            # mid-verse pilcrows are keyed at their verses, so a row holding one discloses it (at the row's first verse it is
            # interior). WEB paragraphs take no rule: pmarks_Acts.json web_paragraph_note calls them tier-4 translation
            # formatting that never drives a boundary (E-23). SBLGNT signs take no seam rule: pmarks_Acts.json
            # sbl_variant_note keys each sign to its verse and says a boundary is never argued from a variant alone; its
            # span-scoped duty ("a row spanning one discloses it") is not carried by this tool, nor by its predecessors',
            # and is named for the end review (T3 report)
            want_dir = relevant_by_direction(span_pairs(row), by_type["RP"], "start")
            rp_claims = [mm for t, mm in claims if t == "RP"]
            for ref, (types, direction) in want_dir.items():
                _, c, v = ref.split(".")
                near = re.compile(rf"{re.escape(ref)}|\b{c}[:.]{v}\b")
                disclosed = any(n_.start() - 160 <= r_.start() and r_.end() <= n_.end() + 160
                                for n_ in near.finditer(text) for r_ in rp_claims)
                if not disclosed:
                    flags.append({"decision_id": did, "rule": "mark_symmetry_gap",
                                  "undisclosed_mt_key": ref, "mark_types": types,
                                  "direction": direction,
                                  "direction_means": DIRECTION_VOCABULARY_START[direction],
                                  "row_cites_marks": bool(claims)})
            # WARN: paseq position assertions (inventory is count-only)
            # S1-08 (c) (dan_controlling_agent_rulings_E1): the scan runs over one string per line (refs included), and
            # a match that crosses a line joins a positional keyword from ANOTHER string (lineage: a PE claim on one string and a paseq claim on the next)
            # - not a position claim; a presence claim "paseq (at|in) C:V" is instead checked against the pmarks
            # paseq verse list (both MT readings) and FLAGGED when neither reading is on it
            ptext = prose_of(row) + "\n" + "\n".join(row.get("boundary_evidence_refs", []))
            for pp_ in PASEQ_PRESENCE.finditer(ptext):
                if PASEQ_ABSENT_BEFORE.search(ptext[max(0, pp_.start() - 30):pp_.start()]):
                    continue   # "no paseq at 8:27" is an absence statement, not a presence claim
                cv_ = readings(int(pp_.group(1)), int(pp_.group(2)))
                if not any(f"Acts.{c_}.{v_}" in paseq_verses for c_, v_ in cv_):
                    flags.append({"decision_id": did, "rule": "paseq_false_presence",
                                  "claim": pp_.group(0),
                                  "note": "no paseq on this verse in pmarks paseq (MT direct or WEB-mapped)",
                                  "claim_context": ptext[max(0, pp_.start() - 80):pp_.end() + 80]})
            # T3: pmarks_Acts.json has no paseq layer, so a paseq presence claim naming no verse is false too; a denial
            # (a negator just before it, or a negation in its clause) passes
            for pw_ in re.finditer(r"\bpaseq\b", ptext, re.I):
                if any(pp_.start() <= pw_.start() < pp_.end() for pp_ in PASEQ_PRESENCE.finditer(ptext)):
                    continue
                if (PASEQ_ABSENT_BEFORE.search(ptext[max(0, pw_.start() - 30):pw_.start()])
                        or puncta_negated(ptext, pw_.start(), pw_.end())):
                    continue
                flags.append({"decision_id": did, "rule": "paseq_false_presence",
                              "claim": pw_.group(0), "verse_cited": None,
                              "note": "Acts has no paseq layer: a positive paseq claim is false at every verse",
                              "claim_context": ptext[max(0, pw_.start() - 80):pw_.end() + 80]})
            for pm_ in PASEQ_POS.finditer(ptext):
                if "\n" in pm_.group(0):
                    continue
                lo = max(0, pm_.start() - 120)
                ctx = ptext[lo:pm_.end() + 120]
                if PASEQ_POS_NEG.search(ctx):
                    continue
                warns.append({"decision_id": did, "rule": "paseq_position_warn",
                              "claim": pm_.group(0)[:120],
                              "note": "pmarks paseq is COUNT-ONLY (no offsets/"
                                      "word indices) - position is unsourceable",
                              "claim_context": ptext[lo:pm_.end() + 80]})
            # Rule 4: K/Q prose claims bind to the NEAREST windowed ref,
            # dual-reading (MT direct + WEB-mapped)
            # S1-22 (#e4 ruling TOOLFIX-2 (b)): a K/Q claim binds to the verse numbers in its OWN clause (C:V, C.V, 'MT C:V'
            # or dotted); a NEGATED K/Q token is an absence claim, checked against the verses its clause names or, naming
            # none, the span's kq keys (rule false_kq_absence_claim)
            for m in KQ.finditer(text):
                lo = max(0, m.start() - 120)
                ctx = text[lo:m.start() + 120]
                named_ = [p for pairs in puncta_claim_numbers(text, m.start(), m.end()) for p in pairs]
                # W2 and W5 (ezek_controlling_rulings_a1#e5 ruling FLAGS-TF2-1): kq_negation reads the negation (a negator at most
                # one word before the token, or heading a short comma list); T4-03's closed-set denial after the token still
                # denies. An exclusivity word ('no other K/Q') narrows the scope to the span's kq keys the row names nowhere.
                neg_ = kq_negation(text, m.start()) or ("plain" if denied_after(text, m.end()) else None)
                if neg_:
                    if neg_ == "exclusive":
                        scope_ = "span_unnamed"
                        keys_ = {f"Acts.{mt_[0]}.{mt_[1]}" for c0, v0 in span_pairs(row) for mt_ in [web_to_mt(c0, v0)] if mt_} - row_named_mt_keys(text)
                    elif named_:
                        scope_ = "named"
                        keys_ = {f"Acts.{rc}.{rv}" for c0, v0 in named_ for rc, rv in readings(c0, v0)}
                    else:
                        scope_ = "span"
                        keys_ = {f"Acts.{mt_[0]}.{mt_[1]}" for c0, v0 in span_pairs(row) for mt_ in [web_to_mt(c0, v0)] if mt_}
                    present_ = sorted(k_ for k_ in keys_ if kq.get(k_))
                    if present_:
                        flags.append({"decision_id": did, "rule": "false_kq_absence_claim", "scope": scope_,
                                      "kq_mt_keys": present_, "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
                    continue
                if not named_:
                    # T3: pmarks_Acts.json has no K/Q layer, so a positive K/Q claim naming no verse is false wherever
                    # it stands (the predecessor left it to the span: S1-22)
                    if not kq:
                        flags.append({"decision_id": did, "rule": "kq_claim", "verse_cited": None,
                                      "note": "Acts has no K/Q layer: a positive K/Q claim is false at every verse",
                                      "claim_context": text[max(0, m.start() - 60):m.start() + 80]})
                    continue
                if any(kq.get(f"Acts.{rc}.{rv}") or (f"Acts.{rc}.{rv}" in kq_note_keys and NOTE_WORD.search(ctx))
                       for c0, v0 in named_
                       for rc, rv in readings(c0, v0)):
                    continue
                c, v = named_[0]
                flags.append({"decision_id": did, "rule": "kq_claim",
                              "verse_cited": f"Acts.{c}.{v}", **near_diag(kq, c, v)})
    print(json.dumps({"rows_checked": n, "rows_citing_marks": cited,
                      "flag_count": len(flags), "flags": flags,
                      "warn_count": len(warns), "warns": warns,
                      "status": "GREEN" if not flags else "FLAGS"},
                     ensure_ascii=False, indent=1))
    return 1 if flags else 0


if __name__ == "__main__":
    if "--marks3d-selftest" in sys.argv:
        raise SystemExit(_marks3d_selftest())
    raise SystemExit(main())
