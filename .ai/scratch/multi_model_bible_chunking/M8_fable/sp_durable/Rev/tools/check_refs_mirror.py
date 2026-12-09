#!/usr/bin/env python3
"""Refs-mirror checker: every Revelation verse argued in a row's prose must appear in
that row's boundary_evidence_refs (as web:, rp: or sbl:, ranges expanded).

REV NOTE (T2 port from Romans): WEB and RP share one verse numbering in Revelation
(404 verses: rev_lib LAST_VERSE and MT_LAST_VERSE), so mt_to_web_all() returns
the same numerals for an rp:-prefixed token. SBLGNT prints 405: every WEB verse
at the same ref, plus 12:18 (SBL_ONLY), which WEB and RP do not number; its
standing clause heads WEB's and RP's 13:1. A bare, web: or rp: token at 12:18 names
no verse; an sbl: token is read on SBLGNT's own face (SBL_LAST_VERSE), and its
12:18 is kept under its own key (12, 18), which only an sbl: refs entry covers (T2
logic change, token_pairs_web; the dotted continuation uses the same resolver).
Every OSIS pattern below refuses a token preceded by a word character or a dot, so
xRev.1.1 is never read as Revelation (and Revelation.1.1 is not the OSIS form). The
witness-prefix-aware matching (rev-round e) and the qualifier conversion below are
kept for parity with the source toolkit, where offset zones made them live.

All comparison happens in WEB space: rp:/sbl:-prefixed tokens and "MT n:m"
qualifiers are other-witness-numbered; both convert via mt_to_web (the same numerals here: offset zero);
bare Rev.C.V tokens and bare C:V colon cites are read as WEB numbering
(validated against WEB ranges; invalid readings are skipped, not flagged).

Prose fields scanned: every string field EXCEPT boundary_evidence_refs entries,
span fields, and id fields.

IN-CHAPTER "VERSE N" ARM (lesson j): bare "verse 7" / "v. 7" / "vv. 3-5"
mentions are resolved against the row's own span psalm (only when the span
sits in exactly ONE psalm — multi-psalm spans skip this arm) and must be
mirrored like any other argued verse. Bare numbers are read as WEB numbering.

REV-ROUND ARMS (attempt revround_tools_ps_r1):
 a) VERSE_WORD also captures conjunction/comma LISTS ("vv7 and 9", "vv1, 3",
    "vv. 1-3, 5") capturing every numeral. A DASH join is a RANGE; a comma or
    "and" join is a LIST — the peer-diagnosed "vv1, 3" over-capture (which
    charged the unargued middle verse) is fixed by construction.
 b) MT_COLON accepts chapter-qualified range ends ("MT 88:11-88:13"); the old
    single-end-number pattern read the trailing chapter as a verse.
 c) the no-space fix is retained (optional period, OPTIONAL space after the
    keyword): "vv.6-7" and "v.7" stay visible.
 d) ORPHAN-REFS ARM (WARN only, never a flag): a boundary_evidence_refs entry
    whose verses are argued nowhere in prose AND lie outside the row's own
    span is reported in orphan_ref_warns — refs that carry a claim the prose
    no longer makes are invisible to every other Tier-0 gate.
 e) WITNESS-PREFIX-AWARE matching: an unprefixed Rev.C.V token inside a refs
    entry inherits the entry's last explicit witness prefix instead of
    defaulting to WEB, so an rp:/sbl: (Greek-numbered) token can never mirror an
    argued web: verse of the same numerals in a NON-IDENTITY psalm.
Usage: check_refs_mirror.py rows.jsonl [more...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# #e13 R2: every arithmetic consumer ASSERTS the numbering face it expects. LAST_VERSE is built from
# verse_inventory.json, which previously carried a face and declared none - the silence broke four separate
# adjacency computations in a consumer and could not be detected from inside one.
def _assert_declared_face(expected="WEB"):
    import json as _json
    from pathlib import Path as _P
    inv = _json.loads((_P(__file__).resolve().parent.parent / "verse_inventory.json")
                      .read_text(encoding="utf-8"))
    got = inv.get("numbering_face")
    if got != expected:
        raise SystemExit("REFUSED: this tool does verse arithmetic on the %s face and verse_inventory.json "
                         "declares %r. A face mismatch is the wrong verse, not a rounding error." % (expected, got))


from rev_lib import (LAST_VERSE, MT_LAST_VERSE, PSALM_RULES, expand_ref_token,
                    mt_to_web_all, sbl_prints, SBL_LAST_VERSE, SBL_ONLY)  # Rev T2: SBLGNT's face and its extra verse

SKIP_KEYS = {"boundary_evidence_refs", "span", "osis_start", "osis_end",
             "decision_id", "chunk_id", "attempt_id",
             # Campaign schema (patch prov_tools_p1, 2026-08-18, P04 ablation
             # finding, carried to Jer at Phase 0 per lesson b, inherited by Ezek and then Dan):
             # parent_collection's MANDATED value is a range-shaped string
             # (e.g. "F1 Rev.1.1-Rev.1.20") — structural metadata, not an
             # argued citation; without this skip every row flags ~all of its
             # section's verses as unmirrored.
             "parent_collection", "writer_part", "writer_decision_id",
             "writer_attempt_id"}
RANGE = re.compile(r"(?<![\w.])((?:rp|sbl):)?Rev\.\d+\.\d+(?:-(?:Rev\.)?\d+(?:\.\d+)?)?")
# rev-round (e): witness prefixes with optional whitespace, so a token can be
# attributed to the witness that governs it even when written "rp: Rev.x.y"
PREFIXED = re.compile(r"\b(web|rp|sbl):\s*(?=Rev\.)|(?<![\w.])(Rev\.\d+\.\d+)")
COLON = re.compile(r"\b(\d{1,3}):(\d{1,3})(?:[-–](\d{1,3})(?::(\d{1,3}))?)?\b")
# rev-round (b): chapter-qualified range ends ("MT 88:11-88:13") — the old
# pattern read the "88" of the end ref as a VERSE and over-captured 11..18
MT_COLON = re.compile(r"\bMT\s+(\d{1,3})[:.](\d{1,3})"
                      r"(?:\s*[-–]\s*(?:(\d{1,3})[:.])?(\d{1,3}))?")
# OL-c16 fix: the previous pattern could not match the doubled "vv." form.
# rev-round (a): the keyword now governs a whole numeral EXPRESSION — dash
# joins are ranges, comma/"and" joins are lists.
VERSE_WORD = re.compile(
    r"\b(?:vv?|verses?)\.?\s*"
    r"(\d{1,3}(?:\s*(?:[-–]\s*\d{1,3}|,\s*\d{1,3}|\s+and\s+\d{1,3}))*)", re.I)
VERSE_PART = re.compile(r"\d{1,3}|[-–]|,|\band\b", re.I)
# a numeral followed by one of these is a COUNT/SIZE, not a verse number
COUNT_UNIT = re.compile(r"\s*(?:verses?|times|instances?|occurrences?|tokens?|"
                        r"marks?|words?|letters?|cola|colon|hemistichs?|"
                        r"paseq|selah|segs?)\b", re.I)


def rows_from(p: Path):
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".jsonl":
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        if "decisions" in data:
            return data["decisions"]
        return [v for v in data.values() if isinstance(v, dict)]
    return data


def colon_refs(s: str) -> set[tuple[int, int]]:
    """Bare C:V / C:V-V / C:V-C:V verse citations, WEB space (validated against
    WEB ranges). Colon cites inside an 'MT n:m' qualifier are handled by
    mt_colon_refs and skipped here."""
    mt_spans = [(m.start(), m.end()) for m in MT_COLON.finditer(s)]
    out = set()
    for m in COLON.finditer(s):
        if any(a <= m.start() < b for a, b in mt_spans):
            continue
        out.update(_colon_match_pairs(m))
    return out


def _colon_match_pairs(m) -> set[tuple[int, int]]:
    """The WEB verses ONE bare-cite match contributes. Extracted from colon_refs so the verse arm and the
    citation arm (string_citations) share one expansion and cannot drift apart."""
    out: set[tuple[int, int]] = set()
    c1, v1 = int(m.group(1)), int(m.group(2))
    if c1 not in LAST_VERSE or not (1 <= v1 <= LAST_VERSE[c1]):
        return out
    if m.group(3) is None:
        out.add((c1, v1))
        return out
    if m.group(4) is None:
        c2, v2 = c1, int(m.group(3))
    else:
        c2, v2 = int(m.group(3)), int(m.group(4))
    if c2 not in LAST_VERSE or not (1 <= v2 <= LAST_VERSE[c2]) or (c2, v2) < (c1, v1):
        out.add((c1, v1))                      # malformed range end: read the start only
        return out
    for c in range(c1, c2 + 1):
        lo = v1 if c == c1 else 1
        hi = v2 if c == c2 else LAST_VERSE[c]
        out.update((c, v) for v in range(lo, hi + 1))
    return out


def mt_colon_refs(s: str) -> set[tuple[int, int]]:
    """'MT n:m(-k)' / 'MT n:m-n:k' qualifiers -> WEB pairs via mt_to_web_all
    (exactly one WEB ref per RP verse in Revelation - the offset-zero crosswalk; RP prints no 12:18, so an RP-face qualifier at 12:18 names no verse)."""
    out = set()
    for m in MT_COLON.finditer(s):
        out.update(_mt_colon_match_pairs(m))
    return out


def _mt_colon_match_pairs(m) -> set[tuple[int, int]]:
    """The WEB verses ONE 'MT n:m' qualifier contributes. Extracted for the same reason as
    _colon_match_pairs: one expansion, two arms."""
    out: set[tuple[int, int]] = set()
    c, v1 = int(m.group(1)), int(m.group(2))
    c2 = int(m.group(3)) if m.group(3) else c
    v2 = int(m.group(4)) if m.group(4) else v1
    if (c2, v2) < (c, v1):
        c2, v2 = c, v1                         # malformed end: read start only
    for ch in range(c, c2 + 1):
        lo = v1 if ch == c else 1
        hi = v2 if ch == c2 else MT_LAST_VERSE.get(ch, 0)
        for v in range(lo, hi + 1):
            if ch in MT_LAST_VERSE and 1 <= v <= MT_LAST_VERSE[ch]:
                out.update(mt_to_web_all(ch, v))
    return out


def parse_verse_expr(expr: str) -> set[int]:
    """'6-7' -> {6,7} (RANGE); '1, 3' -> {1,3} and '7 and 9' -> {7,9} (LISTS —
    never the unargued middle verse); '1-3, 5' -> {1,2,3,5}.

    GUARDS (measured against rows_v1, which produced two false charges without
    them): a continuation numeral counts only when it ASCENDS ("2 at verse 13,
    3 at verse 14" — the 3 is a paseq COUNT, not verse 3; "verses 10-11, 2
    verses" — the 2 is a span SIZE), and a numeral immediately followed by a
    count-unit noun is dropped (see COUNT_UNIT)."""
    out: set[int] = set()
    prev = None
    pending_range = False
    for m in VERSE_PART.finditer(expr):
        tok = m.group(0)
        if tok.isdigit():
            n = int(tok)
            if COUNT_UNIT.match(expr[m.end():]):
                pending_range = False
                continue
            if prev is None:
                out.add(n)
            elif pending_range:
                if n > prev:
                    out.update(range(prev, n + 1))
                else:
                    pending_range = False
                    continue
            elif n > prev:
                out.add(n)
            else:
                continue                        # descending = not a verse list
            pending_range = False
            prev = n
        elif tok in ("-", "–"):
            pending_range = True
        else:                                   # comma or "and" — LIST join
            pending_range = False
    return out


# A DOTTED CONTINUATION of an OSIS-style list: the "4.10" in "rp:Rev.4.9, 4.10 and 4.11".
# DEF-A4-ARGUED clause 1's governing phrase is "any verse anchor a prose field carries" and clause 2 makes a
# comma/"and" list one citation PER MEMBER, so a three-verse list is three citations whatever the members'
# spelling. The member could see only the first, which cost 53 in-window unmirrored citations on 22 rows
# (ledger E-33). NARROW BY DESIGN: a dotted pair counts only where an OSIS token stands EARLIER IN THE SAME
# STRING, which is what distinguishes a list continuation from a decimal, a version number or a figure.
DOTTED_CONT = re.compile(r"(?<![\w.])(\d{1,3})\.(\d{1,3})(?![\d.])")
OSIS_EARLIER = re.compile(r"(?<![\w.])(?:rp:|sbl:|web:)?Rev\.\d+\.\d+")


def dotted_continuation_refs(s: str) -> set[tuple[int, int]]:
    """WEB-space verses named by dotted continuations of an OSIS list in this string.

    The witness prefix of the list's LAST explicit OSIS token governs the continuation, exactly as it does
    inside one entry (the OL-c18 rule): "rp:Rev.4.9, 4.10" means the Greek witnesses' 4:10. RP is offset zero in Revelation,
    so that is WEB 4:10 too; the witness check is kept for parity with the source toolkit, where it decided the verse.
    """
    out: set[tuple[int, int]] = set()
    for m in DOTTED_CONT.finditer(s):
        before = s[:m.start()]
        toks = list(OSIS_EARLIER.finditer(before))
        if not toks:
            continue
        if re.search(r"Rev\.\d+\.\d+\s*[-–]\s*$", before):   # Rev TB ruling (TA1 D3): the end of a short-form range (Rev.C.V-C.V) is that range's own verse, read once
            continue
        gm = re.search(r"(?<![A-Za-z])(rp|sbl):", before[max(0, toks[-1].start() - 6):toks[-1].end()])
        is_greek, sbl_face = gm is not None, gm is not None and gm.group(1) == "sbl"   # Rev T2: an sbl: list is read on SBLGNT's face
        c, v = int(m.group(1)), int(m.group(2))
        tp = token_pairs_web("Rev.%d.%d" % (c, v), is_greek, "sbl" if sbl_face else "")   # Rev T2: one resolver
        if not tp:
            continue
        out.update(tp)
    return out


def dotted_continuation_citations(s: str, field: str) -> list[dict]:
    """One citation per dotted continuation; each is its own list member under clause 2."""
    out = []
    for m in DOTTED_CONT.finditer(s):
        before = s[:m.start()]
        toks = list(OSIS_EARLIER.finditer(before))
        if not toks:
            continue
        if re.search(r"Rev\.\d+\.\d+\s*[-–]\s*$", before):   # Rev TB ruling (TA1 D3): the end of a short-form range (Rev.C.V-C.V) is that range's own verse, read once
            continue
        gm = re.search(r"(?<![A-Za-z])(rp|sbl):", before[max(0, toks[-1].start() - 6):toks[-1].end()])
        is_greek, sbl_face = gm is not None, gm is not None and gm.group(1) == "sbl"   # Rev T2: an sbl: list is read on SBLGNT's face
        c, v = int(m.group(1)), int(m.group(2))
        tp = token_pairs_web("Rev.%d.%d" % (c, v), is_greek, "sbl" if sbl_face else "")   # Rev T2: one resolver
        if not tp:
            continue
        pairs = list(tp)
        cit = _cite(pairs, m.group(0), field, "dotted_continuation")
        if cit:
            out.append(cit)
    return out


def parse_verse_expr_groups(expr: str) -> list[tuple[frozenset, str]]:
    """The SAME state machine as parse_verse_expr, returning the expression's CITATION GROUPS instead of a flat
    verse set: a dash join extends the current group (a range), a comma or "and" join STARTS A NEW ONE
    (DEF-A4-ARGUED clause 2). 'vv. 1-3, 5' -> [({1,2,3}, "range"), ({5}, "single")].

    The invariant that makes this safe to introduce: the UNION of the groups equals parse_verse_expr(expr)
    exactly. Citation granularity regroups what is argued; it must never change WHICH verses are argued. The
    selftest asserts it on vectors and analyze_row asserts it on every row of every run.

    Every guard of the original is preserved and for the same measured reasons: a non-ascending continuation
    numeral is a count, not a verse, and a numeral followed by a count-unit noun is a size.
    """
    groups: list[list[int]] = []
    prev = None
    pending_range = False
    for m in VERSE_PART.finditer(expr):
        tok = m.group(0)
        if tok.isdigit():
            n = int(tok)
            if COUNT_UNIT.match(expr[m.end():]):
                pending_range = False
                continue
            if prev is None:
                groups.append([n])
            elif pending_range:
                if n > prev and groups:
                    groups[-1].extend(range(prev, n + 1))
                else:
                    pending_range = False
                    continue
            elif n > prev:
                groups.append([n])
            else:
                continue                        # descending = not a verse list
            pending_range = False
            prev = n
        elif tok in ("-", "\u2013"):
            pending_range = True
        else:                                   # comma or "and" - LIST join, so a NEW citation
            pending_range = False
    return [(frozenset(g), "range" if len(set(g)) > 1 else "single") for g in groups]


def verse_word_refs(s: str, span_chapters: set[int]) -> set[tuple[int, int]]:
    """Lesson-j arm: bare 'verse N' / 'vv. N-M' / 'vv7 and 9' / 'vv1, 3'
    resolved against the row's single span psalm (WEB numbering; skipped for
    multi-psalm spans)."""
    if len(span_chapters) != 1:
        return set()
    (c,) = span_chapters
    out = set()
    for m in VERSE_WORD.finditer(s):
        for v in parse_verse_expr(m.group(1)):
            if c in LAST_VERSE and 1 <= v <= LAST_VERSE[c]:
                out.add((c, v))
    return out


def token_pairs_web(tok: str, is_greek: bool, face: str = "") -> list[tuple[int, int]]:
    if not is_greek:
        # Rev T2 (the predecessor port's logic, re-justified): a verse WEB does not print (12:18, SBLGNT's alone) names no verse
        return [p for p in expand_ref_token(tok) if 1 <= p[1] <= LAST_VERSE.get(p[0], 0)]
    # Rev T2 logic change: an sbl: token is expanded and clamped on SBLGNT's own face (SBL_LAST_VERSE), an rp: token on
    # the RP face; a verse its face does not print names no verse
    pairs = [p for p in expand_ref_token(tok, SBL_LAST_VERSE if face == "sbl" else MT_LAST_VERSE)
             if face != "sbl" or sbl_prints(*p)]
    # mt_to_web_all: exactly one WEB ref per Greek verse (offset zero). SBLGNT's 12:18 (SBL_ONLY) has no WEB verse: it
    # keeps its own key (12, 18), which no WEB or RP token can produce, so only an sbl: refs entry mirrors it
    return [w for c, v in pairs for w in (mt_to_web_all(c, v) or ([(c, v)] if face == "sbl" and (c, v) in SBL_ONLY else []))]


def prose_refs(row, span_chapters: set[int]) -> set[tuple[int, int]]:
    out = set()

    def walk(o, key=None):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in SKIP_KEYS:
                    continue
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                walk(v, key)
        elif isinstance(o, str):
            for m in RANGE.finditer(o):
                tok = m.group(0)
                is_greek = tok.startswith(("rp:", "sbl:"))
                out.update(token_pairs_web(re.sub(r"^(?:rp|sbl):", "", tok), is_greek, "sbl" if tok.startswith("sbl:") else ""))
            out.update(colon_refs(o))
            out.update(mt_colon_refs(o))
            out.update(verse_word_refs(o, span_chapters))
            out.update(dotted_continuation_refs(o))
    walk(row)
    return out


# --------------------------------------------------- CITATION granularity (#e14 Q1, DEF-A4-ARGUED)
# #e14 OVERRULED the framing that produced this section's need - "444 verses or the peers' 47" - as a false
# dichotomy produced by an INCOMPLETE P2. #e13 R1(i) had already ordered that a range counts as one citation;
# the orchestrator reported that clause applied when it was never implemented (queue E13-59, ledger E-31), and
# about 300 of the 444 verses were interior verses of argued ranges. Nothing in the corpus had to be chosen
# between; a clause had to be executed.
#
# DEF-A4-ARGUED, written by the controlling agent in #e14, binding for Ezekiel and proposed to method section 17:
#   1. an argued citation is any verse anchor a prose field carries, together with the assertion it anchors
#   2. a dash-range is ONE citation; a comma / "and" list is one citation PER MEMBER; the same verse-set cited
#      more than once in one row is ONE citation
#   3. mirrored = a refs entry covers its verse, or - for a range - either endpoint or the whole range,
#      compared in WEB space after witness conversion
#   4. an unmirrored citation with at least one verse inside the A4 window is a worklist item; one wholly
#      outside the window is far-side: recorded, never a defect (#e12 A4)
#   5. "argued" is NOT narrowed to "argued as evidence". The member judges MIRRORING; it never judges WEIGHT.
#
# ROLE tokens are not assigned here, and that is clause 6's point, not an omission: the evidentiary/narrative
# distinction peer_11 identified is real but is a distinction of ROLE, and it belongs in the entry a person
# writes and a reviewer reads. The vocabulary lives in this module because A4 is its home, so the worklist
# builder and the spot wave validate against ONE list.
ROLE_VOCABULARY = ("WARRANT-onset", "WARRANT-close", "WARRANT-rival", "WARRANT-absence-over-range",
                   "DISCLOSURE-kq", "DISCLOSURE-mark", "DISCLOSURE-paseq", "DISCLOSURE-note",
                   "DISCLOSURE-device", "QUOTE", "ANCHOR")
ROLE_UNASSIGNED = ("UNASSIGNED - the author assigns exactly one ROLE_VOCABULARY token; the member judges "
                   "mirroring, never weight (DEF-A4-ARGUED clause 5/6)")


def _cite(verses, raw, field, source):
    """One citation record. kind is a function of the VERSE SET and not of the surface form, so "vv. 4 and 5"
    and "4-5" are both ranges with the same endpoints - which is what clause 3's endpoint test needs. Endpoints
    are the min and max in WEB space; a witness conversion in the chs 3-6 divergence zones can make the
    expansion non-contiguous, and min/max remain the claim's two ends."""
    vs = frozenset(verses)
    if not vs:
        return None
    return {"verses": vs, "kind": "range" if len(vs) > 1 else "single",
            "endpoints": (min(vs), max(vs)), "raw": raw.strip()[:80], "field": field, "source": source}


def _fmt_cit(c) -> str:
    lo, hi = c["endpoints"]
    a = ("sbl:" if c["verses"] & SBL_ONLY else "") + "Rev.%d.%d" % lo   # Rev T2: SBLGNT's 12:18 is named on its own face
    return a if c["kind"] == "single" else "%s-Rev.%d.%d" % (a, hi[0], hi[1])


def string_citations(s: str, span_chapters: set[int], field: str) -> list[dict]:
    """Every citation ONE prose string carries, through the same four parsers prose_refs uses, in the same
    order and with the same skips."""
    out = []
    for m in RANGE.finditer(s):
        tok = m.group(0)
        c = _cite(token_pairs_web(re.sub(r"^(?:rp|sbl):", "", tok), tok.startswith(("rp:", "sbl:")), "sbl" if tok.startswith("sbl:") else ""),
                  tok, field, "osis_token")
        if c:
            out.append(c)
    mt_spans = [(mm.start(), mm.end()) for mm in MT_COLON.finditer(s)]
    for m in COLON.finditer(s):
        if any(a <= m.start() < b for a, b in mt_spans):
            continue                            # an 'MT n:m' qualifier - the MT arm owns it
        c = _cite(_colon_match_pairs(m), m.group(0), field, "colon")
        if c:
            out.append(c)
    for m in MT_COLON.finditer(s):
        c = _cite(_mt_colon_match_pairs(m), m.group(0), field, "mt_colon")
        if c:
            out.append(c)
    out.extend(dotted_continuation_citations(s, field))
    if len(span_chapters) == 1:
        (ch,) = span_chapters
        for m in VERSE_WORD.finditer(s):
            for vs, _k in parse_verse_expr_groups(m.group(1)):
                c = _cite([(ch, v) for v in sorted(vs)
                           if ch in LAST_VERSE and 1 <= v <= LAST_VERSE[ch]],
                          m.group(0), field, "verse_word")
                if c:
                    out.append(c)
    return out


def prose_citations(row, span_chapters: set[int]) -> list[dict]:
    """Every argued citation in the row's prose, deduped by VERSE SET (clause 2: the same verse-set cited more
    than once in one row is one citation). The first occurrence keeps the record and counts its repeats, so the
    field the worklist points at is the one that names the citation first."""
    seen: dict[frozenset, dict] = {}
    order: list[frozenset] = []

    def walk(o, key=None):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in SKIP_KEYS:
                    continue
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                walk(v, key)
        elif isinstance(o, str):
            for c in string_citations(o, span_chapters, key or "?"):
                vs = c["verses"]
                if vs in seen:
                    seen[vs]["repeats"] += 1
                    continue
                c["repeats"] = 0
                seen[vs] = c
                order.append(vs)
    walk(row)
    return [seen[vs] for vs in order]


def citation_mirrored(cit: dict, cov: set) -> bool:
    """Clause 3. A single is mirrored when its verse is covered. A RANGE is mirrored when either endpoint or
    the whole range is covered - an endpoint suffices because a refs entry naming one end indexes the claim the
    range makes. This is the clause whose absence produced one flag per interior verse."""
    if cit["kind"] == "single":
        return next(iter(cit["verses"])) in cov
    lo, hi = cit["endpoints"]
    return lo in cov or hi in cov or cit["verses"] <= cov


def citation_mirrored_per_entry(cit: dict, row) -> bool:
    """Clause 3 read STRICTLY - ONE entry must do the covering by itself.

    Computed only to MEASURE whether the two readings differ on this corpus. The ruling's singular "a
    boundary_evidence_refs entry covers ... either endpoint" admits the strict reading; the union of entries
    admits the looser one; they differ only where two DIFFERENT entries cover the two endpoints of one range.
    The member reports every disagreement rather than letting the orchestrator pick a reading in silence."""
    for ref in row.get("boundary_evidence_refs", []):
        if citation_mirrored(cit, set(entry_pairs(ref))):
            return True
    return False


def classify_citation(cit: dict, window: set, own_span: set) -> str:
    """Clause 4 plus the ruling's three in-window classes. A citation whose in-window verses are ONLY seam
    verses is AT_SEAM even when its other verses lie far outside the window - those are the ruling's
    seam-touching ranges, and they are worklist items because a verse of theirs is in the window."""
    in_win = cit["verses"] & window
    if not in_win:
        return "FAR_SIDE"
    in_span = cit["verses"] & own_span
    return "MIXED" if (in_span and (in_win - own_span)) else ("IN_SPAN" if in_span else "AT_SEAM")


def analyze_row(row, fname="-") -> dict:
    """One row's A4 analysis at CITATION granularity. main and the selftest share this ONE path, so a fixture
    exercises exactly what a run does - the fixtures of the previous P2 could not have caught its omission
    because nothing tested the classification end to end."""
    own_span = set(expand_ref_token(str(row.get("span", "")).replace("web:", "")))
    span_chapters = {c for c, _ in own_span}
    cits = prose_citations(row, span_chapters)
    cov = covered(row)
    window, win_diag = a4_window(own_span)

    argued = prose_refs(row, span_chapters)
    union = set().union(*[c["verses"] for c in cits]) if cits else set()
    if union != argued:
        raise SystemExit("REFUSED: citation regrouping changed the ARGUED VERSE SET on %s - %d citation verses "
                         "against %d verse-arm verses; symmetric difference %r. Regrouping may change how "
                         "claims are counted and never which verses are argued."
                         % (row.get("decision_id", "?"), len(union), len(argued),
                            sorted(union ^ argued)[:8]))

    items, far, disagree = [], [], []
    for c in cits:
        union_m = citation_mirrored(c, cov)
        entry_m = citation_mirrored_per_entry(c, row)
        if union_m != entry_m:
            disagree.append({"decision_id": row.get("decision_id", "?"), "citation": _fmt_cit(c),
                             "union_reading": union_m, "strict_per_entry_reading": entry_m})
        if union_m:
            continue
        cls = classify_citation(c, window, own_span)
        rec = {"file": fname, "decision_id": row.get("decision_id", "?"),
               "citation": _fmt_cit(c), "kind": c["kind"], "class": cls,
               "verse_count": len(c["verses"]),
               # per-verse list KEPT AS A DIAGNOSTIC (O1) - it is what makes the citation auditable.
               # NOT TRUNCATED. The first version of this field capped at 16 entries for readability, and the
               # O3 distinct check then reported 7 spurious differences against the controlling agent's recount
               # - every one of them a citation longer than the cap, two of which truncated to the SAME prefix
               # and collapsed into one. A diagnostic that elides its own content cannot be audited, which is
               # the whole reason the ruling asked for it.
               "verses_web": [("sbl:" if p in SBL_ONLY else "") + "Rev.%d.%d" % p for p in sorted(c["verses"])],
               "field": c["field"], "raw": c["raw"], "source": c["source"],
               "repeats_in_row": c["repeats"], "role_token": ROLE_UNASSIGNED}
        (far if cls == "FAR_SIDE" else items).append(rec)

    # LEGACY VERSE-LEVEL AGGREGATE, carried over from the predecessor book's tool, where it kept the
    # citation figures comparable with that book's shipped figures. This book has none to compare it with.
    # Diagnostic only; never a flag.
    missing = sorted(argued - cov)
    legacy = {"missing_verses": len(missing),
              "in_window_verses": len([p for p in missing if p in window]),
              "in_span_verses": len([p for p in missing if p in window and p in own_span]),
              "at_seam_verses": len([p for p in missing if p in window and p not in own_span]),
              "far_side_verses": len([p for p in missing if p not in window])}
    return {"decision_id": row.get("decision_id", "?"), "items": items, "far_side": far,
            "mirror_reading_disagreements": disagree,
            "orphan_refs": orphan_refs(row, argued, own_span),
            "citations_read": len(cits), "argued_verses": len(argued),
            "window": win_diag, "legacy_verse_level": legacy}


ENTRY_SCAN = re.compile(r"\b(web|rp|sbl):\s*|(?<![\w.])Rev\.\d+\.\d+(?:-(?:Rev\.)?\d+(?:\.\d+)?)?")


def entry_pairs(ref: str) -> list[tuple[int, int]]:
    """WEB-space verses one refs ENTRY contributes.

    OL-c18 fix retained: the witness prefix is read PER TOKEN, so a dual-cite
    entry ("web:Rev.4.1 = rp:Rev.4.1") never lets its Greek token stand as WEB
    coverage. REV-ROUND (e): a token written WITHOUT a prefix inherits the
    entry's last explicit prefix (covers "rp: Rev.4.6" and continuation
    tokens) instead of defaulting to WEB — that default is what let an
    Greek-numbered token mirror an argued WEB verse of the same numerals in a
    non-identity psalm ("mirror satisfied lexically, not semantically")."""
    out: list[tuple[int, int]] = []
    cur_greek, cur_face = False, ""
    for m in ENTRY_SCAN.finditer(ref):
        if m.group(1):
            cur_greek, cur_face = m.group(1) in ("rp", "sbl"), m.group(1)
            continue
        out.extend(token_pairs_web(m.group(0), cur_greek, cur_face))
    return out


def covered(row) -> set[tuple[int, int]]:
    out = set()
    for ref in row.get("boundary_evidence_refs", []):
        out.update(entry_pairs(ref))
    return out


def seam_pairs(own_span: set[tuple[int, int]]) -> set[tuple[int, int]]:
    """The structurally-mandated seam verses of a span (front seam, rear seam,
    and the title pseudo-verses on either side). These are boundary evidence by
    construction, so they are NEVER orphans even when prose never numbers
    them; without this exclusion the arm reports 81 hits, 69 of them seams."""
    if not own_span:
        return set()
    so = sorted(own_span)
    c0, v0 = so[0]
    c1, v1 = so[-1]
    out = {(c0, 0), (c1 + 1, 0)}
    out.add((c0, v0 - 1) if v0 > 1 else (c0 - 1, LAST_VERSE.get(c0 - 1, 0)))
    out.add((c1, v1 + 1) if v1 < LAST_VERSE.get(c1, 0) else (c1 + 1, 1))
    return out


def orphan_refs(row, argued: set[tuple[int, int]],
                own_span: set[tuple[int, int]]) -> list[dict]:
    """WARN-only arm: refs entries with no prose function. An entry whose
    verses are argued nowhere in prose, lie outside the row's own span AND are
    not its seam verses is carrying a claim the prose does not make (the
    M8-Jer-404 class (a Jeremiah row): refs that exist only to support a sweep-failed claim are
    invisible to every other Tier-0 gate). NEVER a flag — author triage."""
    out = []
    skip = own_span | seam_pairs(own_span)
    for ref in row.get("boundary_evidence_refs", []):
        pairs = set(entry_pairs(ref))
        if not pairs or pairs & argued or pairs & skip:
            continue
        out.append({"ref": ref,
                    "verses_web": [("sbl:" if (c, v) in SBL_ONLY else "") + f"Rev.{c}.{v}" for c, v in sorted(pairs)][:12]})
    return out


# ---------------------------------------------------------------- A4 window (ruling #e12)
def _prev_verse(ch, vs):
    """The verse immediately BEFORE (ch, vs), crossing a chapter boundary correctly."""
    if vs > 1:
        return (ch, vs - 1)
    return (ch - 1, LAST_VERSE[ch - 1]) if (ch - 1) in LAST_VERSE else None


def _next_verse(ch, vs):
    """The verse immediately AFTER (ch, vs), crossing a chapter boundary correctly."""
    if vs < LAST_VERSE.get(ch, 0):
        return (ch, vs + 1)
    return (ch + 1, 1) if (ch + 1) in LAST_VERSE else None


def a4_window(own_span):
    """A4's window: the row's whole span PLUS the onset-seam verse and the close-seam verse.

    #e13 R1 removed the own_span subtraction upstream, so the window is no longer reducible to the two
    seam verses - it CONTAINS the span, which is what makes an in-span argued-but-unmirrored verse a
    defect the member can see. Four peers measured that class by hand while the member could not reach it.

    Returns (window, diagnostics). A boundary that does not exist - the book's first or last verse has no
    neighbour - is reported in the diagnostics and NEVER silently collapses the window: the previous guard
    binned every reference out-of-window whenever either boundary was unresolvable, which cost the one row
    whose span ends at the book's final verse all of its references.
    """
    if not own_span:
        return set(), {"resolved": False, "why": "the row has no resolvable span"}
    ordered = sorted(own_span)
    lo, hi = _prev_verse(*ordered[0]), _next_verse(*ordered[-1])
    win = set(ordered)
    diag = {"resolved": True, "span_verses": len(ordered),
            "onset_seam": ("Rev.%d.%d" % lo) if lo else "NONE - the span opens the book",
            "close_seam": ("Rev.%d.%d" % hi) if hi else "NONE - the span closes the book"}
    if lo is not None:
        win.add(lo)
    if hi is not None:
        win.add(hi)
    # Rev TB ruling (TA1 D4): a verse SBLGNT alone prints stands between two WEB verses; it is in the window when
    # either of them is, so a citation of it is mirror-checked at that seam like any other seam verse
    win |= {p for p in SBL_ONLY if (p[0], p[1] - 1) in win or (p[0] + 1, 1) in win}
    if lo is None or hi is None:
        diag["boundary_at_the_book_edge"] = True
    return win, diag


def _a4_selftest():
    """Vectors for the window, including the chapter-boundary cases naive arithmetic gets wrong."""
    cases = []
    # mid-chapter span
    span = {(11, 4), (11, 5), (11, 13)}
    w, d = a4_window(span)
    cases.append(("the window CONTAINS the span", span <= w))
    cases.append(("and adds both seam verses", {(11, 3), (11, 14)} <= w))
    cases.append(("a verse two away from the span is outside the window", (9, 3) not in w))
    # a span opening a chapter reaches back across the boundary
    w, d = a4_window({(11, 1), (11, 2)})
    cases.append(("a span opening a chapter finds its onset seam in the previous chapter",
                  (10, LAST_VERSE[10]) in w))
    # a span closing a chapter reaches forward across the boundary
    w, d = a4_window({(10, LAST_VERSE[10] - 1), (10, LAST_VERSE[10])})
    cases.append(("a span closing a chapter finds its close seam in the next chapter", (11, 1) in w))
    # BOOK EDGES: the boundary is reported, and the span is NEVER swallowed. This is the regression for the
    # guard that binned every reference out-of-window whenever a boundary could not be resolved - it cost the
    # one row whose span ends at the book's final verse all of its references.
    w, d = a4_window({(1, 1)})
    cases.append(("a span opening the book keeps its own verse in the window", (1, 1) in w))
    cases.append(("and reports that it has no onset seam rather than collapsing",
                  d["onset_seam"].startswith("NONE") and d.get("boundary_at_the_book_edge") is True))
    last_ch = max(LAST_VERSE)
    w, d = a4_window({(last_ch, LAST_VERSE[last_ch])})
    cases.append(("a span closing the book keeps its own verse in the window",
                  (last_ch, LAST_VERSE[last_ch]) in w))
    cases.append(("and reports that it has no close seam rather than collapsing",
                  d["close_seam"].startswith("NONE") and d.get("boundary_at_the_book_edge") is True))
    w, d = a4_window(set())
    cases.append(("an unresolvable span reports unresolved rather than returning a silent empty window",
                  w == set() and d["resolved"] is False))
    # ---- #e14 O2: the two RANGE fixtures. These are the regression for the clause that was reported applied
    # and never implemented. Fixture (a) is the one that matters: per-verse comparison produced one flag for
    # every interior verse of a range whose endpoint the refs list already named.
    SPAN = "Rev.11.10-Rev.11.19"
    row_a = {"decision_id": "FIXTURE-A", "span": SPAN,
             "boundary_evidence_refs": ["web:Rev.11.16"],
             "rationale": "the unit runs 11:14-11:16 and closes there"}
    ra = analyze_row(row_a, "fixture")
    cases.append(("O2(a) a range with only its SECOND endpoint in refs yields ZERO flags",
                  not ra["items"] and not ra["far_side"]))
    cases.append(("O2(a) and the range was still READ as one citation over three verses",
                  ra["citations_read"] == 1 and ra["argued_verses"] == 3))
    cases.append(("O2(a) the legacy verse-level arm would have flagged the interior - which is the defect",
                  ra["legacy_verse_level"]["in_span_verses"] == 2))
    row_a1 = dict(row_a, decision_id="FIXTURE-A1", boundary_evidence_refs=["web:Rev.11.14"])
    cases.append(("O2(a) the FIRST endpoint mirrors the range just as well",
                  not analyze_row(row_a1, "fixture")["items"]))

    row_b = dict(row_a, decision_id="FIXTURE-B", boundary_evidence_refs=["web:Rev.11.10"])
    rb = analyze_row(row_b, "fixture")
    cases.append(("O2(b) a range with NEITHER endpoint in refs yields exactly ONE flag",
                  len(rb["items"]) == 1))
    cases.append(("O2(b) and the flag NAMES THE RANGE rather than its interior verses",
                  bool(rb["items"]) and rb["items"][0]["citation"] == "Rev.11.14-Rev.11.16"
                  and rb["items"][0]["kind"] == "range" and rb["items"][0]["verse_count"] == 3))
    cases.append(("O2(b) the flagged citation carries an UNASSIGNED role token, never a guessed one",
                  bool(rb["items"]) and rb["items"][0]["role_token"].startswith("UNASSIGNED")))

    # ---- clause 2: a comma / "and" list is one citation PER MEMBER, so a mirrored member discharges alone
    row_c = {"decision_id": "FIXTURE-C", "span": SPAN,
             "boundary_evidence_refs": ["web:Rev.11.14"],
             "rationale": "see vv. 14 and 16 for the pair"}
    rc = analyze_row(row_c, "fixture")
    cases.append(("clause 2 a list is one citation per member: the mirrored member discharges, the other flags",
                  len(rc["items"]) == 1 and rc["items"][0]["citation"] == "Rev.11.16"
                  and rc["citations_read"] == 2))

    # ---- clause 2: the same verse-set cited twice in one row is ONE citation
    row_d = {"decision_id": "FIXTURE-D", "span": SPAN,
             "boundary_evidence_refs": ["web:Rev.11.10"],
             "rationale": "the unit runs 11:14-11:16",
             "strongest_rejected_alternative": "a cut at 11:14-11:16 was weighed and rejected"}
    rd = analyze_row(row_d, "fixture")
    cases.append(("clause 2 the same verse-set cited twice in one row is ONE citation, with repeats recorded",
                  rd["citations_read"] == 1 and len(rd["items"]) == 1
                  and rd["items"][0]["repeats_in_row"] == 1))

    # ---- clause 4: a citation wholly outside the window is far-side and never a defect; a range that reaches
    # the seam from outside IS a worklist item, because a verse of it is in the window
    row_e = {"decision_id": "FIXTURE-E", "span": SPAN, "boundary_evidence_refs": ["web:Rev.11.10"],
             "rationale": "compare 11:5-11:8 elsewhere"}
    re_ = analyze_row(row_e, "fixture")
    cases.append(("clause 4 a citation wholly outside the window is FAR_SIDE, never a defect",
                  not re_["items"] and len(re_["far_side"]) == 1))
    row_f = {"decision_id": "FIXTURE-F", "span": SPAN, "boundary_evidence_refs": ["web:Rev.11.10"],
             "rationale": "the material of 11:4-11:9 leads in"}
    rf = analyze_row(row_f, "fixture")
    cases.append(("clause 4 a range reaching the onset seam from outside IS a worklist item, class AT_SEAM",
                  len(rf["items"]) == 1 and rf["items"][0]["class"] == "AT_SEAM"))

    # ---- the dotted continuation (ledger E-33), both sides. Rev (ported from Romans, re-pointed; RP offset zero), so the list is
    # Greek-numbered (rp:) and its first member is mirrored by the WEB verse of the same numerals (rp 4:9 = web 4:9)
    row_g = {"decision_id": "FIXTURE-G", "span": "Rev.4.1-Rev.4.11",
             "boundary_evidence_refs": ["web:Rev.4.9"],
             "rationale": "the three clauses at rp:Rev.4.9, 4.10 and 4.11"}
    rg = analyze_row(row_g, "fixture")
    cases.append(("E-33 a dotted continuation of an OSIS list is read as its own citation",
                  rg["citations_read"] == 3))
    cases.append(("E-33 and the two unmirrored members reach the worklist",
                  len([i for i in rg["items"] if i["kind"] == "single"]) >= 2))
    cases.append(("Rev offset zero (ported, re-pointed): rp:Rev.4.9 is mirrored by web:Rev.4.9, so exactly two flag",
                  len([i for i in rg["items"] if i["kind"] == "single"]) == 2))
    row_h = {"decision_id": "FIXTURE-H", "span": "Rev.4.1-Rev.4.11",
             "boundary_evidence_refs": [],
             "rationale": "the ratio is 4.14 percent and no verse is named here"}
    cases.append(("E-33 a bare decimal with NO OSIS token earlier in the string is NOT a citation",
                  analyze_row(row_h, "fixture")["citations_read"] == 0))

    # ---- Rev (ported from Romans' T2 fixtures, re-pointed): a token preceded by a word character (xRev) and the
    # non-OSIS Revelation.C.V are never read as Revelation refs, on the prose side or the refs side
    row_j = {"decision_id": "FIXTURE-J", "span": "Rev.4.1-Rev.4.11", "boundary_evidence_refs": [],
             "rationale": "compare Revelation.1.1 and xRev.1.1 and web:xRev.4.8, 4.9"}
    cases.append(("T2: a Revelation.C.V or xRev.C.V token, plain or prefixed, and its dotted continuation are not Rev citations",
                  analyze_row(row_j, "fixture")["citations_read"] == 0))
    row_k = {"decision_id": "FIXTURE-K", "span": "Rev.4.1-Rev.4.11", "boundary_evidence_refs": ["web:xRev.4.9"],
             "rationale": "the turn at web:Rev.4.9"}
    cases.append(("T2: a web:xRev refs entry does not mirror the Rev verse of the same numerals",
                  len(analyze_row(row_k, "fixture")["items"]) == 1))
    cases.append(("T2 control: web:Rev.4.9 does mirror it",
                  len(analyze_row(dict(row_k, boundary_evidence_refs=["web:Rev.4.9"]), "fixture")["items"]) == 0))
    # ---- Rev T2 (created; replaces the predecessor's zone cases): SBLGNT alone prints 12:18. A bare, web: or rp:
    # token at 12:18 names no verse and is refused on both sides; sbl:Rev.12.18 is a real verse, kept under its own key,
    # so only an sbl: refs entry mirrors it. 13:1 is a verse on every face; 22:22 and SBLGNT's 12:19 are on none.
    NOT_VERSES = ("Rev.12.18", "web:Rev.12.18", "rp:Rev.12.18", "sbl:Rev.12.19", "Rev.22.22", "web:Rev.22.22", "rp:Rev.22.22", "sbl:Rev.22.22")
    row_s = {"decision_id": "FIXTURE-S", "span": "Rev.12.13-Rev.12.17", "boundary_evidence_refs": ["sbl:Rev.12.18"],
             "rationale": "the standing clause, read on its own face at sbl:Rev.12.18"}
    rs_ = analyze_row(row_s, "fixture")
    cases.append(("Rev T2: sbl:Rev.12.18 is read as a citation and an sbl:Rev.12.18 refs entry mirrors it",
                  rs_["citations_read"] == 1 and not rs_["items"] and not rs_["far_side"]))
    for bad_entry in NOT_VERSES[:4] + ("sbl:Rev.13.1",):
        r_ = analyze_row(dict(row_s, boundary_evidence_refs=[bad_entry]), "fixture")
        cases.append(("Rev T2: a %s refs entry does not mirror sbl:Rev.12.18" % bad_entry,
                      r_["citations_read"] == 1 and len(r_["items"]) + len(r_["far_side"]) == 1))
    for bad_tok in NOT_VERSES:
        r_ = analyze_row(dict(row_s, boundary_evidence_refs=[], rationale="the argued verse %s here" % bad_tok), "fixture")
        cases.append(("Rev T2: a prose token %s names no verse on its face, so it is not a citation" % bad_tok,
                      r_["citations_read"] == 0))
    row_t = {"decision_id": "FIXTURE-T", "span": "Rev.13.1-Rev.13.4", "boundary_evidence_refs": [],
             "rationale": "the standing clause at Rev.13.1"}
    for good in ("Rev.13.1", "web:Rev.13.1", "rp:Rev.13.1", "sbl:Rev.13.1"):
        r_ = analyze_row(dict(row_t, boundary_evidence_refs=[good]), "fixture")
        cases.append(("Rev T2: a %s refs entry mirrors the argued Rev.13.1" % good,
                      r_["citations_read"] == 1 and not r_["items"]))
        r_ = analyze_row(dict(row_t, rationale="the clause at %s here" % good, boundary_evidence_refs=["web:Rev.13.1"]), "fixture")
        cases.append(("Rev T2: a prose token %s is read as the WEB verse 13:1 and mirrored" % good,
                      r_["citations_read"] == 1 and not r_["items"]))
    row_r = dict(row_s, decision_id="FIXTURE-R", boundary_evidence_refs=["sbl:Rev.12.17-13.1"])
    rr_ = analyze_row(row_r, "fixture")
    cases.append(("Rev T2: an sbl: range across the zone (sbl:Rev.12.17-13.1) holds 12:18 and mirrors it",
                  not rr_["items"] and not rr_["far_side"]))
    row_q = dict(row_s, decision_id="FIXTURE-Q", boundary_evidence_refs=["rp:Rev.12.17-13.1"])
    rq_ = analyze_row(row_q, "fixture")
    cases.append(("Rev T2: an rp: range across the zone holds no 12:18, so it does not mirror sbl:Rev.12.18",
                  len(rq_["items"]) + len(rq_["far_side"]) == 1))
    row_c2 = dict(row_s, decision_id="FIXTURE-SC", boundary_evidence_refs=[], rationale="the clause at rp:Rev.12.17, 12.18")
    cases.append(("Rev T2: a dotted continuation 12.18 after an rp: token names no verse (RP prints none)",
                  analyze_row(row_c2, "fixture")["citations_read"] == 1))
    row_c3 = dict(row_s, decision_id="FIXTURE-SD", rationale="the clause at sbl:Rev.12.17, 12.18",
                  boundary_evidence_refs=["sbl:Rev.12.18", "web:Rev.12.17"])
    rc3 = analyze_row(row_c3, "fixture")
    cases.append(("Rev T2: a dotted continuation 12.18 after an sbl: token is SBLGNT's 12:18, and it is mirrored",
                  rc3["citations_read"] == 2 and not rc3["items"] and not rc3["far_side"]))
    rlab = analyze_row(dict(row_s, decision_id="FIXTURE-SL", boundary_evidence_refs=["web:Rev.12.17"]), "fixture")
    cases.append(("Rev T2: an unmirrored SBLGNT 12:18 is reported on its own face, never as a WEB verse",
                  [i["citation"] for i in rlab["items"] + rlab["far_side"]] == ["sbl:Rev.12.18"]))
    cases.append(("Rev TB ruling (TA1 D4): an unmirrored sbl:Rev.12.18 is a worklist item on the row that ends at 12:17",
                  len(rlab["items"]) == 1 and not rlab["far_side"]))
    row_m = {"decision_id": "FIXTURE-SM", "span": "Rev.13.1-Rev.13.4", "boundary_evidence_refs": ["web:Rev.13.1"],
             "rationale": "the standing clause, read on its own face at sbl:Rev.12.18"}
    rm_ = analyze_row(row_m, "fixture")
    cases.append(("Rev TB ruling (TA1 D4): and on the row that opens at 13:1",
                  len(rm_["items"]) == 1 and not rm_["far_side"]))
    rf_ = analyze_row(dict(row_m, decision_id="FIXTURE-SF", span="Rev.13.5-Rev.13.10", boundary_evidence_refs=["web:Rev.13.5"]), "fixture")
    cases.append(("Rev TB ruling (TA1 D4): a row that touches neither 12:17 nor 13:1 keeps it far side",
                  not rf_["items"] and len(rf_["far_side"]) == 1))
    rh_ = analyze_row(dict(row_s, decision_id="FIXTURE-SH", boundary_evidence_refs=["web:Rev.12.17"], rationale="the hinge Rev.12.17-13.1"), "fixture")
    cases.append(("Rev TB ruling (TA1 D3): the end of a short-form range is not read again as a dotted list member",
                  rh_["citations_read"] == 1 and not rh_["items"]))

    # ---- the regrouping invariant, on the expression parser directly
    for expr in ("1-3, 5", "24 and 26", "7-9", "10-11, 2 verses", "2 at verse 13, 3 at verse 14", "4"):
        g = parse_verse_expr_groups(expr)
        u = set().union(*[set(v) for v, _ in g]) if g else set()
        cases.append(("regrouping %r preserves the argued verse set exactly" % expr,
                      u == parse_verse_expr(expr)))
    cases.append(("a dash join is ONE group and a comma join is TWO",
                  [k for _, k in parse_verse_expr_groups("1-3, 5")] == ["range", "single"]))

    width = max(len(n) for n, _ in cases)
    for n, ok in cases:
        print("  %s  %s" % ("PASS" if ok else "FAIL", n.ljust(width)))
    bad = [n for n, ok in cases if not ok]
    print("\na4 window selftest: %d/%d passed" % (len(cases) - len(bad), len(cases)))
    return 1 if bad else 0


def main() -> int:
    _assert_declared_face("WEB")
    items, far_side, orphan_warns, disagree = [], [], [], []
    legacy = {"missing_verses": 0, "in_window_verses": 0, "in_span_verses": 0,
              "at_seam_verses": 0, "far_side_verses": 0}
    n = 0
    for f in sys.argv[1:]:
        for row in rows_from(Path(f)):
            if not isinstance(row, dict) or "boundary_evidence_refs" not in row:
                continue
            n += 1
            a = analyze_row(row, Path(f).name)
            items.extend(a["items"])
            far_side.extend(a["far_side"])
            disagree.extend(a["mirror_reading_disagreements"])
            for k in legacy:
                legacy[k] += a["legacy_verse_level"][k]
            if a["orphan_refs"]:
                orphan_warns.append({"file": Path(f).name, "decision_id": a["decision_id"],
                                     "orphan_refs": a["orphan_refs"]})

    def cnt(cls, kind=None):
        return len([i for i in items if i["class"] == cls and (kind is None or i["kind"] == kind)])

    def rows_with(*classes):
        return len({i["decision_id"] for i in items if i["class"] in classes})

    counts = {
        "in_span_citations": cnt("IN_SPAN"),
        "in_span_single_citations": cnt("IN_SPAN", "single"),
        "in_span_range_citations": cnt("IN_SPAN", "range"),
        "mixed_span_and_seam_citations": cnt("MIXED"),
        "at_seam_single_citations": cnt("AT_SEAM", "single"),
        "seam_touching_range_citations": cnt("AT_SEAM", "range"),
        "rows_with_an_in_span_or_mixed_citation": rows_with("IN_SPAN", "MIXED"),
        "rows_with_any_worklist_citation": rows_with("IN_SPAN", "MIXED", "AT_SEAM"),
        "worklist_citations_total": len(items),
        "far_side_citations": len(far_side),
        "far_side_citation_verses": sum(i["verse_count"] for i in far_side),
    }
    print(json.dumps({
        "rows_checked": n,
        "granularity": "CITATION (#e14 O1). The unit of every flag and every count is the argued citation: a "
                       "single verse is one, a dash-range is one, a comma/'and' list is one per member, and a "
                       "verse-set cited twice in a row is one.",
        "definition": "DEF-A4-ARGUED as written in ruling #e14; 'argued' is NOT narrowed to 'argued as "
                      "evidence' - this member judges mirroring and never weight",
        "role_vocabulary": list(ROLE_VOCABULARY),
        "role_assignment": ROLE_UNASSIGNED,
        "counts": counts,
        "a4_window_rule": "a citation is a worklist item when at least one of its verses lies in "
                          "[first-1, last+1]; a citation wholly outside that window is far-side and never a "
                          "defect (#e12 A4)",
        "mirror_reading": {
            "applied": "UNION of all boundary_evidence_refs entries",
            "why_reported": "DEF-A4-ARGUED clause 3's singular 'entry' also admits a strict per-entry reading; "
                            "the two differ only where two different entries cover the two endpoints of one "
                            "range. Both are computed on every citation and every disagreement is listed, so "
                            "the reading is settled by measurement rather than by the orchestrator's choice.",
            "disagreement_count": len(disagree),
            "disagreements": disagree,
        },
        "legacy_verse_level_aggregate": dict(
            legacy, note="DIAGNOSTIC ONLY, never a flag. A legacy aggregate carried over from the predecessor book's tool; "
                         "this book has no shipped figures to compare it with. The citation counts above are the "
                         "worklist basis."),
        "worklist_citations": items,
        "far_side_citations_detail": far_side,
        "orphan_ref_warn_rows": len(orphan_warns),
        "orphan_ref_warn_count": sum(len(o["orphan_refs"]) for o in orphan_warns),
        "orphan_ref_warns": orphan_warns,
        "status": "GREEN" if not items else "FLAGS",
    }, ensure_ascii=False, indent=1))
    return 1 if items else 0


if __name__ == "__main__":
    if "--a4-selftest" in sys.argv:
        raise SystemExit(_a4_selftest())
    raise SystemExit(main())
