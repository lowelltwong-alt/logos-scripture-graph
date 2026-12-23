#!/usr/bin/env python3
"""Hebrews citation sweep + dual-cite arithmetic checker (deterministic Tier-0).

Port lineage: ported from Romans' citation_sweep.py (itself from John's) by _adapt_tools_heb.py with the extra spec of
lane T1 (heb_p0_toolport_t1_a1#e1, claude-opus-5-5, grader_fallback (OW-25)). Every Hebrews fact below was MEASURED
on the pinned Phase-0 files and is asserted by _test_tools_heb.py.

NUMBERING. Three ref spaces: web: (Heb_web_clean.txt), rp: (Robinson-Pierpont, Heb_rp.txt) and sbl: (SBLGNT,
Heb_sbl.txt), each printing the same 303 verses in 13 chapters. web_greek_offset_map.json records
ref_offset_zero_throughout: true with 0 zones; Hebrews numbering is IDENTITY (identity_throughout: true), so a WEB
ref is the RP ref and the SBLGNT ref. heb_lib keeps SBL_ABSENT and WEB_EMPTY for parity with the predecessor; both
are empty, so the zone predicates web_pairs_in_offset_zone and greek_pairs_in_offset_zone (set membership in
heb_lib SBL_ABSENT | WEB_EMPTY, computed at import, never a constant, never a crosswalk call) are False at every
verse, and their one caller, the zone-disclosure arm (WARN, zone_ref_warns), lists no ref. Each space is range-guarded
against its own witness: a ref to 13:26 is out of range on every face, a ref to chapter 14 is a chapter out of range
on every face, and 13:25 is good on every face. The sbl: face arm (heb_lib.sbl_prints) stays and adds nothing past the
range guard here.
DUAL CITES. No dual is written in Hebrews (the book strategy). A dual cite - `web:Heb.a.b = rp:Heb.c.d` (or sbl:),
`rp:Heb.a.b = web:Heb.c.d`, the qualifiers `(RP n:m)` / `(SBL n:m)` on a web: ref and `(WEB n:m)` on an rp:/sbl: ref -
is still checked through the range-guarded crosswalk, which returns the same numerals: an unequal pairing is RED, and
so is any pairing naming 13:26 or chapter 14 (the crosswalk maps no verse to them). An equal pairing restates the same
numbers and passes (whether the strategy should make it RED is a question for the Fable end review).
ALLOCATION SEAMS. The refs agree at every seam, but at the seams heb_device_inventory.json lists under
totals.allocation_seams (read at run time: 1:1|1:2, 3:9|3:10, 12:22|12:23) RP and SBLGNT put some words on different
sides of the verse boundary: RP ends 1:1 with nine words that open SBLGNT's 1:2.

ARMS (RED unless marked WARN):
- REFS: the grammar `(web|rp|sbl):Heb.C.V[-...]`, the X-X span form, chapter and verse range per space, verse 0, the
  range end, the sbl: face arm, the dual arithmetic and the zone-disclosure arm (WARN; no zone, so it lists nothing).
- CROSS (E-23): every witness other than RP and SBLGNT is cross-tradition metadata - the papyri (P46, P13 and the
  other papyri of the letter by number, any papyrus by the word or by the papyrus symbol), the uncials by name, symbol
  or Gregory-Aland number, the minuscules, Marcion's text and the fathers' citations (Origen, Rufinus), the versions,
  other critical editions (NA28, Westcott-Hort, the Textus Receptus), and the texts the letter quotes: the Septuagint
  (Swete is reference-only, OW-35) and the Hebrew Bible (named as such, or as its Masoretic text and editions). They
  may stand in prose, never in boundary_evidence_refs. RP and SBLGNT never match; nor does any Hebrews verse text, any
  dotted Heb.C.V ref, or the book's own name.
- GREEK QUOTE BINDING: every Greek run of three or more letters binds to the nearest rp:/sbl: ref in its own field
  (in a ref entry: to that entry's own ref) and is collated with heb_lib.collate against THAT ref's own witness. A web:
  ref never binds a Greek quote, and a Greek run with no rp:/sbl: ref in its field is RED. THE TIER RULE: byte is
  required. An nfc-tier match is an NFD copy of the witness bytes (nfd_degraded, listed). accent_stripped, skeleton and
  none are RED: a quote may not stand for a stronger tier than it collates at. Against sbl: a quote may carry the SBLGNT
  critical signs (it then collates at byte) or omit them; a sign-free quote that is byte-true against the verse with its
  signs removed is accepted and listed under sbl_sigla_stripped. RP prints the elision mark as U+2019 and SBLGNT as
  U+02BC, so a quote copied from one witness and bound to the other reaches skeleton tier at best and is RED. A quote
  bound to a ref past its chapter's end names no verse and cannot bind (RED). At an allocation seam a quote bound to
  the verse that does not hold its words is RED, and the problem names the seam and the verse of that witness that
  does. No Hebrews witness carries a double bracket; GREEK_QUOTE still leaves the brackets out of a run (lineage).
- HEBREW CLAIM ARMS are fabrication classes. No Hebrews witness carries a Hebrew letter (0 in Heb_rp.txt and
  Heb_sbl.txt) or any Masoretic device, so the inherited site sets and inventories are EMPTY and every positive claim in
  a ref annotation is RED, while every denial (the inherited negation logic, unchanged) passes. A Hebrew run inside a
  ref entry is RED. A Semitic name in Greek letters (Salem at 7:2, Zion at 12:22) or in English, and the book's own
  name, trigger no arm.
- DEVICE arm: every <FAMILY>_PAIRS and <FAMILY>_SBL_ONLY_PAIRS set and DEVICE_NO_ONSET are read at run time from
  ../heb_device_inventory.json citation_sweep_constants (face WEB, equal to RP and to SBLGNT verse for verse).
  DEVICE_NO_ONSET is empty, so the onset arm never fires. Seven families carry a claim arm (DEVICE_CLAIM_FAMILIES),
  each keyed on its closed Greek formula (ECHONTES_OUN also on its transliteration), never on an English word: a claim
  naming a verse outside that family's _PAIRS is RED, in a ref annotation and in prose; a denial passes. The
  predecessor's arms with no Hebrews family (ME_GENOITO, APOSTROPHE, OU_MONON_DE, PRESCRIPT, COMMENDATION) are removed,
  as the double-amen arm was. NYNI_DE_SBL_ONLY_PAIRS (9:26) is read and exposed, and widens no arm.
- WEB FOOTNOTE QUOTE (WARN): a curly-quoted WEB span near a web: ref that falls in a WEB footnote verse
  (pmarks_Heb.json web_footnote_verses, 11 keys, each a WEB verse), in a row that discloses no footnote anywhere.
- PROSE dual-pair arithmetic (reported apart from problems, as inherited).
Usage: citation_sweep.py ROWS (.jsonl, a JSON array or {"decisions": [...]}).
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from heb_lib import (GREEK_LAST_VERSE, LAST_VERSE, SBL_ABSENT, SIGLA, WEB_EMPTY, collate, expand_ref_token,
                     greek_to_web, load_pmarks, load_witnesses, sbl_prints, web_quote_found, web_to_greek)

TOOLS = Path(__file__).resolve().parent
SP = TOOLS.parent

REF_RE = re.compile(
    r"^(web|rp|sbl):Heb\.(\d+)\.(\d+)(?:-(?:Heb\.)?(\d+)(?:\.(\d+))?)?(.*)$")
# E-23 / OW-35: cross-tradition witnesses are prose-only metadata. For Hebrews (T1 logic change, re-pointed from the
# predecessor's set): every witness other than RP and SBLGNT. Added: the papyri of the letter not yet listed (P12, P13,
# P17, P79, P89, P114, P116, P126), the uncial Coislinianus and the Gregory-Aland numbers 015, 016, 0121, 0122, 0227,
# 0228, 0243 and 0252, and the Hebrew Bible whose wording the letter quotes, named as such or as the Hebrew text or
# Scriptures, or by its editions' sigla MT, BHS and WLC (the Masoretic name, the Targums, DSS and Qumran were already
# listed). Dropped: the predecessor's placement patterns for its closing passage and its fourteen- and fifteen-chapter
# forms, which have no Hebrews instance. Kept: the other papyri, uncials, minuscules, Marcion's text, the fathers, the
# versions, the editions and the Septuagint (Swete is reference-only). RP (Byzantine Textform) and SBLGNT never match;
# nor does a Hebrews verse text, a dotted Heb.C.V ref or the book's own name ('Hebrews' is not 'Hebrew Bible').
CROSS = re.compile(
    r"\bLXX\b|\bSeptuagint\b|\bOld Greek\b|\bSwete\b|\bRahlfs\b|\bG(?:ö|oe?)ttingen\b"
    r"|\bpapyr(?:us|i)\b|\U0001d513\s?\d|\bP(?:2|5|6|10|12|13|17|22|26|27|28|31|36|39|40|44|45|46|52|55|59|60|61|63|66"
    r"|75|76|79|80|84|89|90|93|94|95|99|106|107|108|109|113|114|116|118|119|120|121|122|126)\b(?!-\d)"
    r"|\b(?:majuscules?|minuscules?|uncials?|codex|codices)\b"
    r"|\b(?:Sinaiticus|Alexandrinus|Vaticanus|Ephraemi|Bezae|Claromontanus|Coislinianus|Augiensis|Boernerianus"
    r"|Mosquensis|Angelicus|Porphyrianus|Lavrensis|Washingtonianus|Freer|Koridethi|Regius|Borgianus|Sangallensis|Cyprius"
    r"|Basilensis|Chester\s+Beatty)\b|ℵ|א|(?<![\w.:-])[ΘΨ](?!\w)"
    r"|(?<![\w.:-])0(?:1|2|3|4|5|6|10|12|15|16|18|19|20|25|29|32|38|44|48|70|83|86|91|109|121|122|141|162|172|209|210"
    r"|219|220|221|227|228|233|243|250|252|260|285|290)\b"
    r"|\bf\s?(?:1|13)\b|ƒ\s?(?:1|13)\b|\bfamil(?:y|ies)\s+(?:1|13)\b|\bFerrar\b"
    r"|\b(?:Vulgate|Old Latin|Itala|Peshitta|Syriac|Harklean|Curetonian|Coptic|Sahidic|Bohairic|Achmimic|Gothic"
    r"|Armenian|Ethiopic|Georgian|Diatessaron)\b"
    r"|\bMarcion(?:'s|ite)?\b|\bOrigen(?:'s)?\b|\bRufinus\b"
    r"|\bNA2[5-8]\b|\bUBS[345]?\b|\bTHGNT\b|\bTyndale House\b|\bECM\b|\bWestcott\b|\bHort\b|\bTischendorf\b"
    r"|\bTregelles\b|\bTextus Receptus\b|\bTR\b|\bScrivener\b|\bStephanus\b|\bNestle\b|\bvon Soden\b|\bHodges\b"
    r"|\bFarstad\b|\bMasoretic\b|\bMT\b|\bBHS\b|\bWLC\b|\bHebrew\s+(?:Bible|text|Scriptures?)\b"
    r"|\bTargums?\b|\bDSS\b|\bQumran\b",
    re.I)
HEB_RUN = re.compile(r"[\u0591-\u05f4]{2,}(?:[ \u05be][\u0591-\u05f4]+)*")
HEB_LETTER = re.compile(r"[\u05d0-\u05ea]")
_GL = "Ͱ-Ͽἀ-῿"                       # Greek and Greek Extended
_GW = _GL + "̀-ͯʼ’"                  # a word: letters, combining marks, the elision marks
_SG = re.escape(SIGLA)                                   # the SBLGNT critical signs
SIGLA_RE = re.compile("[%s]" % _SG)
# a Greek run: words joined by spaces, punctuation and critical signs; a sign may open the run
GREEK_QUOTE = re.compile("[%s]*[%s][%s]*(?:[ ,.·;%s]+[%s][%s]*)*" % (_SG, _GL, _GW, _SG, _GL, _GW))
GREEK_REF = re.compile(r"(?<![\w.])(rp|sbl):Heb\.(\d+)\.(\d+)(?:-(?:Heb\.)?(\d+)(?:\.(\d+))?)?")
PROSE_PAIR = re.compile(
    r"web:Heb\.(\d+)\.(\d+)(?:\s*[-–]\s*(?:Heb\.)?(?:(\d+)\.)?(\d+))?"
    r"\s*[=(]+\s*(?:=\s*)?"
    r"(?:rp|sbl):Heb\.(\d+)\.(\d+)(?:\s*[-–]\s*(?:Heb\.)?(?:(\d+)\.)?(\d+))?")
QUOTE = re.compile(r"“([^”]+)”")
WREF = re.compile(r"web:Heb\.\d+\.\d+(?:-(?:Heb\.)?\d+(?:\.\d+)?)?")
KQ_WORD = re.compile(r"\b(?:ketiv|qere|K/Q)\b", re.I)
MARK_WORD = re.compile(r"\b(petuchah|setumah)\b|\b(pe|samekh)\b(?!\w)", re.I)
PUNCTA = re.compile(r"\bpuncta\b|\bextraordinar(?:y|ia)\s+(?:points?|dots?)\b|\bupper\s+dots?\b|U\+05C4", re.I)
PUNCTA_NEG = re.compile(r"\b(?:no|not|nor|never|without|absent|lacks?|lacking|none)\b(?:\s+[\w/-]+){0,2}\s*$", re.I)   # adjacent negation only
NEG_WORD = re.compile(r"\b(?:no|not|nor|never|without|absent|lacks?|lacking|none)\b", re.I)
PUNCTA_NUM = re.compile(r"(?<![A-Za-z\d])(\d{1,2})[:.](\d{1,2})(?!\d)")
SINGLE_WITNESS = re.compile(r"\bsingle[-\s]+witness", re.I)   # T4-04: the disclosure, hyphenated or spaced
SELAH = re.compile(r"\bselah\b", re.I)
REVERSED_NUN = re.compile(r"\b(?:inverted|reversed)[\s-]*nun\b|\bsuspended\b", re.I)
# patch i1 letter-name whitelist. 'majuscule' and 'minuscule' left these two arms: in a Greek book they name
# manuscript classes, which CROSS now refuses in a ref.
_LETTERS = (r"(?:letter|nun|ayin|mem|yod|waw|vav|kaf|pe|tsadi|qof|resh|shin|tav|aleph|alef|bet|gimel|dalet|he|het|tet|"
            r"lamed|samekh|zayin)\b")
LARGE_LETTER = re.compile(r"\b(?:large|x-large)\s+" + _LETTERS, re.I)
SMALL_LETTER = re.compile(r"\b(?:small|x-small)\s+" + _LETTERS + r"|\bze[i']?ira\b", re.I)
PASEQ_WORD = re.compile(r"\bpaseq\b", re.I)
# #e15 Q6(b): a ROLE token carries its own device name ("[DISCLOSURE-paseq]"), so the token must be stripped
# before any device-word match or the token fires its own arm. Measured cause of one false defect.
ROLE_TOKEN = re.compile(r"\[(?:WARRANT|DISCLOSURE|QUOTE|ANCHOR)[A-Za-z:-]*\]")
# #e15 Q6(a): each quoted run is collated against the reference governing ITS OWN clause. Sentence bounds are
# terminal punctuation; a clause is the run of text between them.
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+")


def _sentence_bounds(text, pos):
    """The (start, end) of the sentence containing `pos`."""
    start = 0
    for m in SENT_SPLIT.finditer(text):
        if m.end() <= pos:
            start = m.end()
        else:
            break
    end = len(text)
    m = SENT_SPLIT.search(text, pos)
    if m:
        end = m.start()
    return start, end


def field_bounds(text, start, end):
    """The span of the one field a match sits in: check_marks joins every row field with newlines, so a window that
    crossed a newline would read another field - the span string included - as part of the claim."""
    nl = text.find("\n", end)
    return text.rfind("\n", 0, start) + 1, (nl if nl != -1 else len(text))


# Clause and sentence marks. A period ends a clause only before whitespace or the end (so Heb.7.25 and 7.25 never
# split); a colon only when no digit follows (so 7:25 never splits); ';', ',', '(' and ')' always - including right
# after a digit, as in '7:25;' (the first version's digit lookbehind let a decoy number leak across that semicolon).
NEG_CLAUSE_END = re.compile(r"\.(?=\s|$)|:(?!\d)|[;,()]")   # a negation's scope ends at any clause mark
NUM_CLAUSE_END = re.compile(r"\.(?=\s|$)|[;()]")            # a claim's numbers stay together across commas
# T4-01: digits that follow a letter directly ('R4.5', a ruling or row id) are an id, never a verse number
RANGE_NUM = re.compile(r"(?<![A-Za-z\d])(\d{1,2})[:.](\d{1,2})(?:\s*[-–]\s*(?:(\d{1,2})[:.])?(\d{1,2}))?(?!\d)")
SENT_END = re.compile(r"\.(?=\s|$)|;|\n")
PUNCTA_SITE_PAIRS = set()   # EMPTY in Hebrews: no Hebrews witness carries U+05C4 or U+05C5 (0 Hebrew letters in Heb_rp.txt and Heb_sbl.txt)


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
    mention's end, a denial LATER in the clause also counts, but only one DENIAL_AFTER reads (T4-03: '10:4, where a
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
# 'is lacking' or 'is missing' deny only at the clause end ('the dateline at 10:4 is missing its year word' still names
# a dateline). #e4 amendments: A1 - the clause end may be a newline (check_marks joins fields with newlines); A2 - a
# COORDINATED denial with a verse number and no expectation modal between the mention and the denial does not deny: the
# mention is a positive claim over the numbers before the denial ('stand at 8:5 but none is present in ch 9' claims 8:5).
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
# check_marks' PROSE arm keeps a 60-character reach inside the clause. Read without a limit, the source book's real row P10-008 ("the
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
            pairs, cc, vv = [], c1, v1
            while (cc, vv) <= (c2, v2) and len(pairs) < 80 and LAST_VERSE.get(cc):
                pairs.append((cc, vv))
                cc, vv = (cc, vv + 1) if vv < LAST_VERSE[cc] else (cc + 1, 1)
            if pairs:
                items.append(pairs)
                continue
        items.append([(c1, v1)])
    return items


def puncta_claim_numbers(text, start, end, reach=None, ends=NUM_CLAUSE_END, with_paren=True, upper=None):
    """The verse numbers a claim names (T2-01/02; ruling R4(ii) of ezek_controlling_rulings_a1#e3). That is EVERY C:V or
    C.V number in the mention's own clause, at any distance (a 60-character reach let a distant number go unseen), and
    every number in a parenthetical that opens directly after that clause ('puncta extraordinaria (8:5)'), all inside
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
    ok = [any(p in PUNCTA_SITE_PAIRS or web_to_greek(*p) in PUNCTA_SITE_PAIRS for p in pairs) for pairs in items]
    return True if all(ok) else (False if not any(ok) else "ambiguous")
PUNCTA_KEYS = set()   # verse keys; EMPTY in Hebrews (no Hebrews witness carries a Hebrew letter)
# DEVICE arm. Every constant is READ AT RUN TIME from the pinned inventory ../heb_device_inventory.json,
# citation_sweep_constants (face WEB, equal to RP and to SBLGNT verse for verse), and section 7 of _test_tools_heb.py
# asserts each against that file. One set serves web:, rp: and sbl: (the same numerals on every face). The allocation
# seams are read from the same file (totals.allocation_seams); no armed family has a pair at a seam verse (the
# inventory's claim_arm_evidence, asserted in section 7).
INVENTORY = TOOLS.parent / "heb_device_inventory.json"
_INV = json.loads(INVENTORY.read_text(encoding="utf-8"))
_CSC = _INV["citation_sweep_constants"]
# Heb T1 (created): the allocation seams as ((c, v), (c, v)) pairs, and each seam verse's neighbour across its seam
ALLOCATION_SEAMS = tuple(tuple(tuple(int(x) for x in side.split(":")) for side in s.split("|"))
                         for s in _INV["totals"]["allocation_seams"])
SEAM_NEIGHBOUR = {**{a: b for a, b in ALLOCATION_SEAMS}, **{b: a for a, b in ALLOCATION_SEAMS}}


def _pairset(key):
    return frozenset(tuple(p) for p in _CSC[key])


# The families: every *_PAIRS key that is not an _SBL_ONLY_PAIRS or a _PA_PAIRS companion (section 7 reads their
# number from the inventory).
DEVICE_FAMILIES = tuple(sorted(k[:-6] for k in _CSC if k.endswith("_PAIRS")
                               and not k.endswith("_SBL_ONLY_PAIRS") and not k.endswith("_PA_PAIRS")))
PAIRSETS = {k: _pairset(k) for k in _CSC if k.endswith("_PAIRS")}   # every *_PAIRS key, read at run time
DEVICE_PAIRS = {fam: _pairset(fam + "_PAIRS") for fam in DEVICE_FAMILIES}
# The companions. <FAMILY>_SBL_ONLY_PAIRS (the form stands in SBLGNT only) is read and exposed for the test and for
# consumers, and never widens a claim arm: a claim is judged against <FAMILY>_PAIRS alone. The Hebrews inventory holds
# one non-empty set, NYNI_DE_SBL_ONLY_PAIRS (9:26, where RP and SBLGNT disagree), and NYNI_DE carries no claim arm;
# section 7 asserts every set exactly and that no armed family has one, so a change to the inventory re-opens the
# decision instead of silently widening an arm. <FAMILY>_PA_PAIRS is read when present; Hebrews has no such set
# (consumer_keys_absent_in_heb).
DEVICE_SBL_ONLY_PAIRS = {fam: _pairset(fam + "_SBL_ONLY_PAIRS") for fam in DEVICE_FAMILIES
                         if fam + "_SBL_ONLY_PAIRS" in _CSC}
DEVICE_PA_PAIRS = {fam: _pairset(fam + "_PA_PAIRS") for fam in DEVICE_FAMILIES if fam + "_PA_PAIRS" in _CSC}
DEVICE_NO_ONSET = _pairset("DEVICE_NO_ONSET")   # EMPTY: no Hebrews ruling restricts onsets (DEVICE_NO_ONSET_statement)


def fold_greek(text):
    """Length-preserving fold for the device triggers (T1, created): each precomposed Greek letter becomes its
    lower-case base letter (accents, breathings and the iota subscript dropped; final sigma read as sigma); every other
    character is unchanged, so a match's offsets index the original text. A decomposed (NFD) copy keeps its combining
    marks and so meets no trigger; the quote binding lists such a copy as copy degradation."""
    out = []
    for ch in text:
        if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff":
            base = unicodedata.normalize("NFD", ch)[0].lower()
            ch = "σ" if base == "ς" else base
        out.append(ch)
    return "".join(out)


class FoldRx:
    """A device trigger: a case-insensitive regex run over fold_greek(text), with the search/finditer interface the
    claim arms call. Match offsets index the original text; slice the original to get witness bytes."""

    def __init__(self, pattern):
        self.pattern = pattern
        self.rx = re.compile(pattern, re.I)

    def search(self, text):
        return self.rx.search(fold_greek(text))

    def finditer(self, text):
        return self.rx.finditer(fold_greek(text))


def _formula(*words):
    """A closed Greek formula over fold_greek text: whole words, joined by any run of non-word characters (spaces,
    punctuation, the SBLGNT critical signs)."""
    return r"(?<!\w)" + r"\W+".join(words) + r"(?!\w)"


# Which families carry a claim arm (Heb T1 logic change), decided per family on the inventory's claim_arm_evidence and
# on this port's own measurement, which section 7 asserts: a family is armed when its closed Greek formula stands, in
# RP and in SBLGNT alike, at exactly its _PAIRS verses and WEB (English) carries none of it. Seven of the eight
# claim_arm_candidates_measured_clean pass: ECHONTES_OUN, APPEAL (the predecessor's formula, measured unchanged),
# TRAVEL, GREETING, GRACE_BENEDICTION (re-keyed on this letter's form; the predecessor's form stands in no verse here),
# PEACE_BENEDICTION (the predecessor's formula, measured unchanged) and DOXOLOGY. PISTEI is left unarmed: its formula
# is one ordinary word, the dative of 'faith', which also stands outside its pairs (4:2), and its English rendering
# 'by faith' is ordinary prose. No arm is keyed on an English word ('Having then', 'I exhort', 'Greet', 'Grace be with
# you all', 'God of peace', 'glory forever', 'therefore', 'let us'): each is ordinary English and would fire on prose
# that makes no device claim. ECHONTES_OUN also matches its scholarly transliteration, a closed foreign phrase English
# prose does not use otherwise. The other seven families stay constants only: CITATION, HORTATORY, NYNI_DE and
# DOXOLOGY_AMEN carry an RP/SBLGNT disagreement or an SBLGNT-only pair; INFERENTIAL has a pair at an allocation-seam
# verse (3:10) and WEB trigger verses outside its pairs; VOCATIVE and WARNING have WEB trigger verses outside their
# pairs. No armed family has a pair at an allocation-seam verse, so a claim naming a seam verse is judged as any other
# verse (RED unless the verse is a member), on the one face all three witnesses share. Removed by substitution, with no
# Hebrews family (consumer_keys_absent_in_heb): the predecessor's ME_GENOITO, APOSTROPHE, OU_MONON_DE, PRESCRIPT and
# COMMENDATION arms, so a 'me genoito' claim meets no arm; the double-amen arm stays removed (0 RP and 0 SBLGNT verses).
DEVICE_CLAIM_RX = {
    "ECHONTES_OUN": (FoldRx(r"(?<!non-)(?<!non )(?:" + _formula("εχοντεσ", "ουν") + r"|\bechontes[\s-]+oun\b)"),
                     "echontes oun"),
    "APPEAL": (FoldRx(_formula("παρακαλω", "(?:ουν|δε)", "υμασ")), "parakalo hymas"),
    "TRAVEL": (FoldRx(_formula("οψομαι", "υμασ") + "|" + _formula("αποκατασταθω", "υμιν")), "travel formula"),
    "GREETING": (FoldRx(_formula("ασπασασθε") + "|" + _formula("ασπαζονται")), "greeting formula"),
    "GRACE_BENEDICTION": (FoldRx(_formula("η", "χαρισ", "μετα", "παντων", "υμων")), "he charis meta panton hymon"),
    "PEACE_BENEDICTION": (FoldRx(_formula("ο", r"(?:δε\W+)?θεοσ", "τησ", "ειρηνησ")), "ho theos tes eirenes"),
    "DOXOLOGY": (FoldRx(_formula("ω", "η", "δοξα", "εισ", "τουσ", "αιωνασ")), "ho he doxa"),
}
DEVICE_CLAIM_FAMILIES = tuple(DEVICE_CLAIM_RX)
LIST_NEXT = re.compile(r"\s*(?:,\s*(?:and\s+)?|\s+and\s+)(?=\d{1,2}[:.]\d)")
APPOSITION_NUM = re.compile(r"(?<![A-Za-z\d])(\d{1,2})[:.](\d{1,2})(?:\s*[-–]\s*(?:(\d{1,2})[:.])?(\d{1,2}))?\s*$")

def dateline_claim_numbers(text, start, end, reach=60, upper=None):
    """The verse numbers a dateline claim names:
      - those in its own COMMA-delimited clause within `reach` characters ('unlike the dateline at 10:1, the date at
        10:4 ...' names 10:1 only);
      - a parenthetical opening directly after that clause ('the dateline (10:4)');
      - a list written straight on from the last of them ('datelines at 9:1, 9:2 and 10:4' names all three);
      - only when none of those names a number, the number that ENDS the immediately preceding comma clause (the
        apposition '10:4, a dateline-grade onset').
    The last two readings follow CAL-1 of ezek_controlling_rulings_a1#e3."""
    lo, hi = clause_bounds(text, start, end, NEG_CLAUSE_END)
    if upper is not None:   # A2
        hi = min(hi, upper)
    items = puncta_claim_numbers(text, start, end, reach, NEG_CLAUSE_END, upper=upper)
    found = list(RANGE_NUM.finditer(text, max(lo, start - reach), min(hi, end + reach)))
    j = found[-1].end() if found else None
    while j is not None:
        nx = LIST_NEXT.match(text, j)
        m = RANGE_NUM.match(text, nx.end()) if nx else None
        if not m or (upper is not None and m.end() > upper):
            break
        items += puncta_claim_numbers(text, m.start(), m.end(), 0, NEG_CLAUSE_END, with_paren=False)
        j = m.end()
    if not items and lo > 0 and text[lo - 1] == ",":
        m = APPOSITION_NUM.search(text, field_bounds(text, start, end)[0], lo - 1)
        if m:
            items += _range_items(text, m.start(), m.end())
    return items


def rows_from(p: Path):
    """Sibling-tool input contract: .jsonl one row per line, or a
    pretty-printed JSON array / {"decisions": [...]} object."""
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        if "decisions" in data:
            return data["decisions"]
        return [v for v in data.values() if isinstance(v, dict)]
    return data


def pair_ok_web_to_greek(wc: int, wv: int, gc: int, gv: int) -> bool:
    """A WEB/Greek pairing is right iff the crosswalk maps it (in Hebrews each of the 303 WEB verses is the RP verse and
    the SBLGNT verse of the same number; the crosswalk is range-guarded and maps no verse to or from 13:26 or any verse
    of chapter 14)."""
    return web_to_greek(wc, wv) == (gc, gv)


ZONE_PAIRS = frozenset(SBL_ABSENT) | frozenset(WEB_EMPTY)   # Heb T1: EMPTY (0 zones), computed from heb_lib, never typed


def web_pairs_in_offset_zone(pairs) -> bool:
    """True when a web: ref's start or end is a zone verse of heb_lib (SBL_ABSENT | WEB_EMPTY). Set membership only, no
    crosswalk call. Both sets are empty in Hebrews (0 zones in web_greek_offset_map.json), so this is False at every
    verse and its caller, the zone-disclosure arm, lists no ref; kept for parity, so a zone added to heb_lib is seen."""
    return any(tuple(p) in ZONE_PAIRS for p in pairs)


def greek_pairs_in_offset_zone(pairs) -> bool:
    """True when an rp:/sbl: ref's start or end is a zone verse of heb_lib. Set membership only; False at every verse
    in Hebrews, as for the web: predicate."""
    return any(tuple(p) in ZONE_PAIRS for p in pairs)


VERSES = frozenset((c, v) for c in LAST_VERSE for v in range(1, LAST_VERSE[c] + 1))


def positive_claim(text, rx):
    """The first mention of rx that the inherited negation logic does not deny, or None. These arms have no site in
    Hebrews, so a denied mention is a TRUE absence claim and passes, and any other mention is RED."""
    for m in rx.finditer(text):
        if not puncta_negated(text, m.start(), m.end()):
            return m
    return None


def greek_runs(text):
    """(run, start, end) for every Greek run of three or more letters."""
    return [(m.group(0), m.start(), m.end()) for m in GREEK_QUOTE.finditer(text)
            if sum(ch.isalpha() for ch in m.group(0)) >= 3]


def ref_pairs(token):
    """Every (chapter, verse) a written ref token names inside the book, or [] when it names none."""
    try:
        return [p for p in expand_ref_token(token) if p in VERSES]
    except Exception:
        return []


def bind(run, kind, text):
    """(verdict, tier) of a Greek run against the joined text of its bound ref, in that ref's own witness. THE TIER
    RULE: byte is required -> 'ok'; a sign-free run that is byte-true against the sbl: text with its critical signs
    removed -> 'sigla_stripped' (listed); nfc -> 'nfd' (an NFD copy: copy degradation, listed); accent_stripped,
    skeleton or none -> 'red'. The joined text holds only verses the witness prints (every verse, in Hebrews)."""
    tier = collate(run, text) if text else "none"
    if tier == "byte":
        return "ok", tier
    if kind == "sbl" and text and not SIGLA_RE.search(run):
        if collate(run, re.sub(" {2,}", " ", SIGLA_RE.sub("", text))) == "byte":
            return "sigla_stripped", "byte"
    if tier == "nfc":
        return "nfd", tier
    return "red", tier


def main() -> int:
    rows_path = Path(sys.argv[1]) if len(sys.argv) > 1 else SP / "freeze" / "frozen_rows_final.jsonl"
    pm = load_pmarks()
    # The predecessor's Hebrew inventories (marks, paseq, kq, other_segs, notes_other) have no Hebrews counterpart:
    # pmarks_Heb.json carries none of those keys. They are EMPTY, so each Hebrew claim arm below is a fabrication class.
    marks, paseq, kq, small_letter_keys = {}, {}, {}, {}
    fn_verses = {tuple(int(x) for x in k.split(".")[1:]) for k in pm.get("web_footnote_verses", {})}
    wit = load_witnesses()
    problems: list[str] = []
    prose_pair_problems: list[str] = []
    nfd_degraded: list[str] = []
    sbl_sigla_stripped: list[str] = []
    web_footnote_quote_warns: list[str] = []
    zone_ref_warns: list[str] = []
    rows = rows_from(rows_path)

    def seam_hint(run, kind, printed):
        """Heb T1 (created): at an allocation seam (ALLOCATION_SEAMS) the witnesses put some words on different sides of
        one verse boundary. When a run that fails at its bound verse collates against that verse's seam neighbour in
        the same witness, name the seam and the verse that holds the words; the verdict stays RED."""
        for p_ in printed:
            q_ = SEAM_NEIGHBOUR.get(p_)
            if q_ is None or q_ in printed or not wit[kind].get(q_):
                continue
            t_ = collate(run, wit[kind][q_])
            if t_ != "none":
                a_, b_ = sorted((p_, q_))
                return (f"; allocation seam {a_[0]}:{a_[1]}|{b_[0]}:{b_[1]}: {kind.upper()} prints these words at "
                        f"{q_[0]}:{q_[1]} (tier {t_}), so cite {kind}:Heb.{q_[0]}.{q_[1]} and copy its own bytes")
        return ""

    def judge(did, run, kind, pairs, where, label, own):
        if not pairs:   # Heb T1: a ref past its chapter's end (13:26, 14:1) names no verse of the book
            problems.append(f"{did}: Greek {run[:25]!r}… in {where} is bound to {label}, which names no verse of Heb "
                            f"(past its chapter's end): it cannot bind")
            return
        printed = [p for p in pairs if kind != "sbl" or sbl_prints(*p)]   # SBL_ABSENT is empty in Hebrews
        if not printed:
            problems.append(f"{did}: Greek {run[:25]!r}… in {where} is bound to {label}, which SBLGNT does not print "
                            f"(heb_lib.sbl_prints): it cannot bind")
            return
        verdict, tier = bind(run, kind, " | ".join(wit[kind].get(p, "") for p in printed))
        if verdict == "ok":
            return
        if verdict == "sigla_stripped":
            sbl_sigla_stripped.append(f"{did}: Greek quote {run[:25]!r}… in {where} is byte-true against {label} "
                                      f"with the SBLGNT critical signs removed")
        elif verdict == "nfd":
            nfd_degraded.append(f"{did}: Greek quote {run[:25]!r}… in {where} collates against {label} at nfc tier "
                                f"only (an NFD copy: copy degradation - re-copy the witness bytes)")
        elif own:
            problems.append(f"{did}: Greek {run[:25]!r}… in ref entry {where} does not collate against its own ref "
                            f"at byte tier ({label}, tier {tier}; the required tier is byte"
                            + seam_hint(run, kind, printed) + ")")
        else:
            problems.append(f"{did}: Greek quote {run[:25]!r}… in {where} does not collate against any nearby cited "
                            f"ref at byte tier (bound to {label}, tier {tier}; the required tier is byte"
                            + seam_hint(run, kind, printed) + ")")

    for row in rows:
        did = row.get("decision_id", "?")
        # DEVICE arm, onset (the predecessor's calendar onset arm): no row may open at a DEVICE_NO_ONSET verse. The set
        # is EMPTY in Hebrews (the inventory's DEVICE_NO_ONSET_statement), so this arm never fires here.
        dev_on = re.match(r"^(?:(?:web|rp|sbl):)?Heb\.(\d+)\.(\d+)-", str(row.get("span") or "").strip())
        dev_pair = web_to_greek(int(dev_on.group(1)), int(dev_on.group(2))) if dev_on else None
        if dev_pair in DEVICE_NO_ONSET:
            problems.append(f"{did}: row opens at {dev_pair[0]}:{dev_pair[1]} - DEVICE_NO_ONSET names the device "
                            f"verses at which no Heb unit opens")
        # X-X span-form arm: row spans use the full Heb.a.b-Heb.c.d form
        span = row.get("span")
        if isinstance(span, str) and span.strip():
            s = span.strip().replace("web:", "")
            if not re.match(r"^Heb\.\d+\.\d+-Heb\.\d+\.\d+$", s):
                problems.append(f"{did}: span not in full X-X form "
                                f"(Heb.a.b-Heb.c.d, single verses included): {span!r}")
        for ref in row.get("boundary_evidence_refs", []):
            if CROSS.search(ref):
                problems.append(f"{did}: cross-tradition material in "
                                f"boundary_evidence_refs: {ref!r}")
                continue
            m = REF_RE.match(ref)
            if not m:
                problems.append(f"{did}: non-Heb or malformed ref {ref!r}")
                continue
            kind = m.group(1)
            ch, v = int(m.group(2)), int(m.group(3))
            e1, e2, tail = m.group(4), m.group(5), m.group(6)
            space = LAST_VERSE if kind == "web" else GREEK_LAST_VERSE
            last = space.get(ch)
            if last is None:
                problems.append(f"{did}: {ref!r} chapter out of range")
                continue
            if v == 0:
                problems.append(f"{did}: {ref!r} - Heb.{ch}.0 is always invalid "
                                f"(no title pseudo-verses exist in Heb)")
                continue
            if not (1 <= v <= last):
                problems.append(f"{did}: {ref!r} out of range for {kind.upper()} numbering")
                continue
            # range-END arm
            end_pair = (ch, v)
            if e1 is not None:
                ec, ev = (ch, int(e1)) if e2 is None else (int(e1), int(e2))
                elast = space.get(ec)
                if elast is None or not (1 <= ev <= elast):
                    problems.append(f"{did}: range END out of range: {ref!r}")
                elif (ec, ev) < (ch, v):
                    problems.append(f"{did}: range END precedes start: {ref!r}")
                else:
                    end_pair = (ec, ev)

            # SBLGNT FACE arm: an sbl: ref that starts or ends at a verse SBLGNT does not print names no SBLGNT verse.
            # SBL_ABSENT is empty in Hebrews, so past the range guard this never fires; kept for parity.
            if kind == "sbl" and not (sbl_prints(ch, v) and sbl_prints(*end_pair)):
                bad_ = (ch, v) if not sbl_prints(ch, v) else end_pair
                problems.append(f"{did}: {ref!r} - SBLGNT prints no {bad_[0]}:{bad_[1]} (heb_lib.sbl_prints)")
                continue

            # dual/qualifier arithmetic via the crosswalk (offset zero, range-guarded)
            has_disclosure = False
            pair = re.search(r"=\s*(rp|sbl):Heb\.(\d+)\.(\d+)", tail)
            if kind == "web" and pair:
                has_disclosure = True
                got = (int(pair.group(2)), int(pair.group(3)))
                want = web_to_greek(ch, v)
                if got != want:
                    problems.append(f"{did}: dual-cite arithmetic wrong (crosswalk - expected "
                                    f"{pair.group(1)}:Heb.{want[0]}.{want[1]}): {ref!r}")
                elif pair.group(1) == "sbl" and not sbl_prints(*got):
                    problems.append(f"{did}: dual cite names sbl: {got[0]}:{got[1]}, which SBLGNT does not print "
                                    f"(heb_lib.sbl_prints): {ref!r}")
            wpair = re.search(r"=\s*web:Heb\.(\d+)\.(\d+)", tail)
            if kind != "web" and wpair:
                has_disclosure = True
                got = (int(wpair.group(1)), int(wpair.group(2)))
                want = greek_to_web(ch, v)
                if got != want:
                    problems.append(f"{did}: dual-cite arithmetic wrong (crosswalk - "
                                    f"expected web:Heb.{want[0]}.{want[1]}): {ref!r}")
            off = re.search(r"\((RP|SBL)\s+(\d+)[:.](\d+)\)", tail)
            if off:
                if kind != "web":
                    problems.append(f"{did}: Greek qualifier on a non-web ref: {ref!r}")
                else:
                    has_disclosure = True
                    want = web_to_greek(ch, v)
                    if (int(off.group(2)), int(off.group(3))) != want:
                        problems.append(f"{did}: Greek qualifier wrong (crosswalk - "
                                        f"expected {off.group(1)} {want[0]}:{want[1]}): {ref!r}")
                    elif off.group(1) == "SBL" and not sbl_prints(*want):
                        problems.append(f"{did}: SBL qualifier names {want[0]}:{want[1]}, which SBLGNT does not print "
                                        f"(heb_lib.sbl_prints): {ref!r}")
            woff = re.search(r"\(WEB\s+(\d+)[:.](\d+)\)", tail)
            if woff:
                if kind == "web":
                    problems.append(f"{did}: WEB qualifier on a web ref: {ref!r}")
                else:
                    has_disclosure = True
                    want = greek_to_web(ch, v)
                    if (int(woff.group(1)), int(woff.group(2))) != want:
                        problems.append(f"{did}: WEB qualifier wrong (crosswalk - "
                                        f"expected WEB {want[0]}:{want[1]}): {ref!r}")

            # OFFSET-ZONE DISCLOSURE arm (WARN). heb_lib's zone set is empty in Hebrews (0 zones), so the predicates are
            # False and this arm lists no ref; kept for parity.
            zone_pairs = [(ch, v), end_pair]
            in_zone = (web_pairs_in_offset_zone(zone_pairs) if kind == "web"
                       else greek_pairs_in_offset_zone(zone_pairs))
            if in_zone and not has_disclosure:
                zone_ref_warns.append(f"{did}: zone ref (a verse of heb_lib SBL_ABSENT | WEB_EMPTY) with no "
                                      f"dual-cite/qualifier disclosure: {ref!r}")

            key = f"Heb.{ch}.{v}"   # one numbering: the web: key is the Greek key
            covered, (c_, v_) = [], (ch, v)
            while (c_, v_) <= end_pair and c_ in space:
                covered.append((c_, v_))
                c_, v_ = (c_, v_ + 1) if v_ < space[c_] else (c_ + 1, 1)

            # HEBREW CLAIM ARMS (inherited, fabrication classes). The role token is stripped first (#e15 Q6(b)). Each
            # arm keeps its trigger words; the inherited negation logic decides, so a denial passes and any other
            # mention is RED, because each inventory is EMPTY in Hebrews. A Semitic name in Greek letters or in
            # English (Salem, Zion) and the book's own name carry none of the trigger words.
            tail_nt = ROLE_TOKEN.sub(" ", tail)
            mm = positive_claim(tail_nt, MARK_WORD)
            if mm:
                word = (mm.group(1) or mm.group(2)).lower()
                want_type = "PE" if word in ("petuchah", "pe") else "SAMEKH"
                if want_type not in marks.get(key, []):
                    problems.append(f"{did}: {ref!r} claims {word} but no Heb witness carries a Masoretic paragraph "
                                    f"mark (nothing at {key}; fabrication)")
            if positive_claim(tail_nt, SELAH):
                problems.append(f"{did}: {ref!r} claims selah - NO selah exists "
                                f"in Heb (Psalter device; fabrication)")
            if positive_claim(tail_nt, REVERSED_NUN):
                problems.append(f"{did}: {ref!r} claims a reversed-nun/suspended "
                                f"seg - no Heb witness carries either")
            if positive_claim(tail_nt, LARGE_LETTER):
                problems.append(f"{did}: {ref!r} claims a large letter - Heb "
                                f"carries NO special-letter segs of any class")
            if positive_claim(tail_nt, SMALL_LETTER) and not small_letter_keys.get(key):
                problems.append(f"{did}: {ref!r} claims a small letter but Heb "
                                f"carries NO special-letter segs of any class (nothing at {key})")
            if positive_claim(tail_nt, PASEQ_WORD) and not paseq.get(key):
                problems.append(f"{did}: {ref!r} claims paseq but no Heb witness carries one (nothing at {key})")
            if positive_claim(tail_nt, KQ_WORD) and not kq.get(key):
                problems.append(f"{did}: {ref!r} claims ketiv/qere but no Heb witness carries one (nothing at {key})")
            # PUNCTA arm (inherited, logic unchanged): U+05C4 stands in no Hebrews verse, so PUNCTA_KEYS and
            # PUNCTA_SITE_PAIRS are EMPTY and every positive claim is RED. A claim is judged on every verse number in its
            # own clause of the annotation, at any distance, and in a parenthetical opening directly after that clause
            # (R4(ii); a range counts as its verses): all sites -> true, none -> false, a mix -> ambiguous, RED
            # (T2-01/02). Only a claim naming no number falls back to whether the ref's range covers a site (T1-01). A
            # negation earlier in the same comma-delimited clause makes it an absence claim; adjacent negators cancel
            # (T1-03, T2-03); so does a closed-set denial later in the clause (T4-03). A true claim needs single-witness
            # disclosure in the annotation (T4-04).
            pm_ = PUNCTA.search(tail)
            if pm_:
                sites = {f"Heb.{c_}.{v_}" for c_, v_ in covered} & PUNCTA_KEYS
                verdict = puncta_verdict(puncta_claim_numbers(tail, pm_.start(), pm_.end(), upper=claim_upper(tail, pm_.end())))
                at_site = bool(sites) if verdict is None else verdict
                if puncta_negated(tail, pm_.start(), pm_.end()):
                    if at_site is True or at_site == "ambiguous":
                        problems.append(f"{did}: {ref!r} denies puncta extraordinaria at a verse that carries them")
                elif at_site == "ambiguous":
                    problems.append(f"{did}: {ref!r} puncta claim is ambiguous: its clause names both a site and "
                                    f"another verse")
                elif not at_site:
                    problems.append(f"{did}: {ref!r} claims puncta extraordinaria but U+05C4 stands in no Heb verse "
                                    f"({'no verse number is named and the ref covers no site' if verdict is None else 'the claim names a verse that carries none'})")
                elif not SINGLE_WITNESS.search(tail):
                    problems.append(f"{did}: puncta ref lacks single-witness disclosure: {ref!r}")
            # DEVICE arm, refs: a claim of a DEVICE_CLAIM_FAMILIES device in the annotation is RED when it names a
            # verse outside that family's <FAMILY>_PAIRS (dateline_claim_numbers: its clause, a parenthetical, a list,
            # an apposition), or, naming no number, when the ref covers no member verse. A denial ('not an echontes
            # oun', 'non-echontes-oun') passes.
            for fam_ in DEVICE_CLAIM_FAMILIES:
                rx_, label_ = DEVICE_CLAIM_RX[fam_]
                members_ = DEVICE_PAIRS[fam_]
                for dm_ in rx_.finditer(tail):
                    if puncta_negated(tail, dm_.start(), dm_.end()):
                        continue
                    named_ = {p for pairs in dateline_claim_numbers(tail, dm_.start(), dm_.end(), upper=claim_upper(tail, dm_.end())) for p in pairs}
                    if not named_:
                        named_ = set() if set(covered) & members_ else set(covered)
                    off_ = sorted(named_ - members_)
                    if off_:
                        problems.append(f"{did}: {ref!r} claims a {label_} at " + ", ".join("%d:%d" % p for p in off_[:5])
                                        + f" - not a {fam_}_PAIRS verse (heb_device_inventory.json)")
                        break
            # REF QUOTE arm (the predecessor's REF HEBREW arm, S1-06, re-pointed): every Greek run inside a ref entry binds
            # to that entry's OWN ref - every verse of its range - in that ref's own witness. A web: ref never binds Greek.
            if [r_ for r_ in HEB_RUN.findall(tail) if len(HEB_LETTER.findall(r_)) >= 3]:
                problems.append(f"{did}: Hebrew run in ref entry {ref!r} - no Heb witness carries Hebrew")
            for r_, _p0, _p1 in greek_runs(tail):
                if kind == "web":
                    problems.append(f"{did}: Greek {r_[:25]!r}… in ref entry {ref!r} - a web: ref never binds a Greek "
                                    f"quote; cite rp: or sbl:")
                    continue
                judge(did, r_, kind, covered, repr(ref), f"{kind}:{key}" + ("" if end_pair == (ch, v) else "-%d.%d" % end_pair), True)

        # ---- prose EXPLICIT-PAIR arithmetic arm: a written "web:Heb.a.b = rp:Heb.c.d" (or sbl:) asserts arithmetic
        # wherever it appears; validated per endpoint for ranges.
        def prose_pair_check(o, path="row"):
            if isinstance(o, dict):
                for k2, v2 in o.items():
                    if k2 != "boundary_evidence_refs":
                        prose_pair_check(v2, f"{path}.{k2}")
            elif isinstance(o, list):
                for i, v2 in enumerate(o):
                    prose_pair_check(v2, f"{path}[{i}]")
            elif isinstance(o, str):
                for m in PROSE_PAIR.finditer(o):
                    g = m.groups()
                    wc, wv1 = int(g[0]), int(g[1])
                    wc2 = int(g[2]) if g[2] else wc
                    wv2 = int(g[3]) if g[3] else None
                    oc, ov1 = int(g[4]), int(g[5])
                    oc2 = int(g[6]) if g[6] else oc
                    ov2 = int(g[7]) if g[7] else None
                    ok = pair_ok_web_to_greek(wc, wv1, oc, ov1)
                    if wv2 is not None or ov2 is not None:
                        we = (wc2, wv2) if wv2 is not None else (wc, wv1)
                        oe = (oc2, ov2) if ov2 is not None else (oc, ov1)
                        ok = ok and pair_ok_web_to_greek(we[0], we[1], oe[0], oe[1])
                    if not ok:
                        prose_pair_problems.append(
                            f"{did}: prose dual-cite arithmetic wrong in {path} "
                            f"(offset-zero crosswalk: each WEB verse is the Greek verse of the same number): {m.group(0)!r}")
        prose_pair_check(row)

        # ---- DEVICE arm, prose: a claim of a DEVICE_CLAIM_FAMILIES device that names a verse outside that family's
        # <FAMILY>_PAIRS in its own comma-delimited clause, or in a list running straight on from it, is RED. A claim
        # naming no number is not judged here (the ref arm judges refs by their coverage).
        def prose_device_check(o, path="row"):
            if isinstance(o, dict):
                for k2, v2 in o.items():
                    if k2 != "boundary_evidence_refs":
                        prose_device_check(v2, f"{path}.{k2}")
            elif isinstance(o, list):
                for i, v2 in enumerate(o):
                    prose_device_check(v2, f"{path}[{i}]")
            elif isinstance(o, str):
                for fam in DEVICE_CLAIM_FAMILIES:
                    rx, label = DEVICE_CLAIM_RX[fam]
                    for m in rx.finditer(o):
                        if puncta_negated(o, m.start(), m.end()):
                            continue
                        bad = sorted({p for pairs in dateline_claim_numbers(o, m.start(), m.end(), upper=claim_upper(o, m.end())) for p in pairs}
                                     - DEVICE_PAIRS[fam])
                        if bad:
                            problems.append(f"{did}: {path} claims a {label} at " + ", ".join("%d:%d" % p for p in bad[:5])
                                            + f" - not a {fam}_PAIRS verse (heb_device_inventory.json)")
        prose_device_check(row)

        # ---- GREEK-QUOTE binding arm over every prose field (the predecessor's Hebrew-quote binding, re-pointed) ----
        def walk(o, path="row"):
            if isinstance(o, dict):
                for k2, v2 in o.items():
                    if k2 != "boundary_evidence_refs":
                        walk(v2, f"{path}.{k2}")
            elif isinstance(o, list):
                for i, v2 in enumerate(o):
                    walk(v2, f"{path}[{i}]")
            elif isinstance(o, str):
                runs = greek_runs(o)
                if not runs:
                    return
                refs = list(GREEK_REF.finditer(o))
                # #e15 Q6(a): EVERY occurrence is judged at ITS OWN position, against the ref that governs its own
                # sentence; this tool binds to that ONE nearest ref (an earlier book's port tried the three nearest).
                for run, pos, end in runs:
                    if not refs:
                        problems.append(f"{did}: Greek quote {run[:25]!r}… in {path} has NO rp:/sbl: ref in its field "
                                        f"(a web: ref never binds a Greek quote)")
                        continue
                    _s, _e = _sentence_bounds(o, pos)
                    in_sentence = [mm for mm in refs if _s <= mm.start() < _e]
                    scope = in_sentence or refs

                    def keyf(mm):
                        follows = 0 <= mm.start() - end <= 40
                        precedes_in_sentence = bool(in_sentence) and mm.start() < pos
                        dist = min(abs(mm.start() - pos), abs(mm.start() - end))
                        return (not (follows or precedes_in_sentence), dist)
                    near = sorted(scope, key=keyf)[0]
                    judge(did, run, near.group(1), ref_pairs(near.group(0)), path, near.group(0), False)
        walk(row)

        # ---- WEB FOOTNOTE quote arm (WARN; the predecessor's note-layer WEB-quote warn, re-pointed): a curly-quoted WEB span
        # that stands in a WEB footnote verse, in a row that names no footnote anywhere.
        if not re.search(r"\bfootnotes?\b|\[fn\]", json.dumps(row, ensure_ascii=False), re.I):
            covered_fn: dict[tuple, str] = {}

            def fn_web_walk(o, path="row"):
                if isinstance(o, dict):
                    for k2, v2 in o.items():
                        if k2 != "boundary_evidence_refs":
                            fn_web_walk(v2, f"{path}.{k2}")
                elif isinstance(o, list):
                    for i, v2 in enumerate(o):
                        fn_web_walk(v2, f"{path}[{i}]")
                elif isinstance(o, str):
                    refs = [(m.start(), m.group(0)) for m in WREF.finditer(o)]
                    if not refs:
                        return
                    for qm in QUOTE.finditer(o):
                        qspan = qm.group(1).strip()
                        if len(qspan.split()) < 2 or greek_runs(qspan):
                            continue
                        near = [r for pos, r in refs if abs(pos - qm.start()) <= 200 or abs(pos - qm.end()) <= 200]
                        for r in near:
                            for p in ref_pairs(r):
                                t = wit["web"].get(p, "")
                                if p in fn_verses and t and web_quote_found(qspan, [t]):
                                    covered_fn.setdefault(p, f"{path} {qspan[:60]!r} via {r}")
            fn_web_walk(row)
            for p, where in covered_fn.items():
                web_footnote_quote_warns.append(f"{did}: WEB quote covers WEB footnote verse web:Heb.{p[0]}.{p[1]} "
                                                f"with no footnote disclosure anywhere in the row ({where})")

    print(json.dumps({"rows": len(rows), "rows_file": rows_path.name, "problems": problems,
                      "prose_pair_problem_count": len(prose_pair_problems),
                      "prose_pair_problems": prose_pair_problems[:20],
                      "nfd_degraded_count": len(nfd_degraded),
                      "nfd_degraded": nfd_degraded[:20],
                      "sbl_sigla_stripped_count": len(sbl_sigla_stripped),
                      "sbl_sigla_stripped": sbl_sigla_stripped[:20],
                      "web_footnote_quote_warn_count": len(web_footnote_quote_warns),
                      "web_footnote_quote_warns": web_footnote_quote_warns[:20],
                      "zone_ref_warn_count": len(zone_ref_warns),
                      "zone_ref_warns": zone_ref_warns[:20],
                      "status": "GREEN" if not problems else "RED"}, ensure_ascii=False, indent=1))
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
