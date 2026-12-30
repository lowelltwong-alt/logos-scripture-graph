#!/usr/bin/env python3
"""Shared library for the Luke verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B luke_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported by hand 2026-12-09 from Rom/tools/rom_lib.py (f7c1db160697), itself ported from John/tools/john_lib.py,
1Cor/tools/cor_lib.py and Dan/tools/dan_lib.py, so a Romans or John tool can be REBOUND to Luke rather than rewritten.
Changed from rom_lib: the book constants; the exact, MEASURED exception sets (SBL_ABSENT is 23:17, WEB_EMPTY is 17:36);
LAST_VERSE is the last verse NUMBER per chapter, with VERSES and VERSE_COUNT beside it, because Luke's empty marker
sits INSIDE chapter 17 (see NUMBERING); expand_ref_token() skips a WEB_EMPTY marker inside a range; load_web_clean()
folds WEB's one blank-poetry-line marker as no text; WJ_SPACE_VERSES is {8:45, 22:51} (john_lib's G6 class, brought
back); and every apparatus fact is re-measured on Luke. The Greek text functions (nfc, strip_accents, skeleton,
is_letter, is_mark, bounded_find, collate_greek, GREEK_RUN) are greek_lib's own, re-exported unchanged; there is
exactly one Greek normalization in the campaign, and it lives in greek_substrate/tools/greek_lib.py. It is loaded by its
exact path and sys.path is never changed, so no greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity. WEB and RP print the same 1150 verses in 24 chapters, verse for verse. SBLGNT
prints 1149: every one at the same ref, and no 23:17 (SBL_ABSENT). There is no renumbering, split verse or title
pseudo-verse (../web_greek_verse_check.json, ../web_greek_offset_map.json: identity_throughout false,
ref_offset_zero_throughout true, 2 zones). WEB also prints an EMPTY verse marker at 17:36, carrying only a footnote
(WEB_EMPTY); no witness prints a 17:36, and 17:37 follows it. So chapter 17 holds 36 verses numbered 1-35 and 37:
LAST_VERSE[17] is 37 while VERSE_COUNT[17] (the inventory count) is 36. Everywhere else LAST_VERSE equals the count.
A consumer that walks range(1, LAST_VERSE[c] + 1) MUST skip WEB_EMPTY, or walk VERSES / iter_verses(); a consumer that
takes the inventory count as the last verse loses 17:37. web_to_greek() and greek_to_web() map the WEB face to the RP
face; they are RANGE-GUARDED and return None outside the book and at 17:36. Whether SBLGNT prints a verse is
sbl_prints(), never assumed: an SBL lookup at 23:17 has nothing to compare, and a row spanning it discloses the
absence. web_to_mt, mt_to_web, mt_to_web_all, MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible
tools: "mt" means the RP face here, and every chapter's rule is "identity" between WEB and RP.

23:17 AND 17:36. WEB and RP print 23:17 inside the Pilate trial; the staged SBLGNT text does not, and no SBLGNT verse
carries its wording. 17:36 is not a verse here: web_to_greek(17, 36) is None, load_web_clean() has no key for it, a
range over it skips it, and a quote or citation against it finds nothing. How a row discloses either is a Phase 0
strategy decision; this library carries the facts and settles neither.

REFS. Bare refs are `Luke.C.V`; ranges `Luke.C.V-Luke.C.V`, `Luke.C.V-C.V` or `Luke.C.V-V`. A witness prefix (web:,
rp:, sbl:) may precede a ref and does not change its numbers. A token such as xLuke.1.1 or Luke.1 is not a ref.

APPARATUS (../pmarks_Luke.json, every ref WEB = RP numbering):
    RP paragraph starts (pilcrows)   144 at verse start, of which 124 are also WEB paragraph starts, plus 5 MID-VERSE
                                     pilcrows (character offset in the RP body before pilcrow removal): 6:20 at 70,
                                     6:21 at 47, 6:25 at 45 (the beatitudes and woes; each of these three verses also
                                     STARTS with a pilcrow), 9:43 at 53, 19:38 at 10. 149 pilcrows over 146 verses.
    WEB paragraph starts             394 (394 bare `\\p` lines; no `\\m`), plus 34 mid-verse breaks (the 34 `¶ `
                                     continuations, one per verse)
    SBLGNT variant-site verses       723 (inline critical signs U+2E00-U+2E05; 1463 signs in all, U+2E04/2E05 two
                                     each). Two signed spans cross a verse boundary: 22:19b-20 and 22:43-44. No double
                                     brackets in either Greek witness. SBLGNT square brackets (doubtful wording), four
                                     pairs over 22:19, 22:20, 24:40, 24:51 and 24:52; none in RP.
    RP/SBLGNT wording differs        733 verses, after greek_lib.skeleton, over the 1149 both print
    WEB footnote markers             49 over 46 verses in pmarks, one of them the empty 17:36 marker; 48 over 45 verses
                                     in load_web_clean(), which skips that marker
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone.

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs byte for byte. They are not Greek words. At the
byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a sign reaches only
the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits wholly inside or wholly
outside a signed span is unaffected. Square brackets are ASCII punctuation, removed by skeleton like any other. Quote RP
as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../Luke_web_clean.txt carries `[v] N text` lines under `===== LUKE C =====` headers, `¶` paragraph lines,
poetry continuation lines (` |q1 `, ` |q2 `; some carry no text), 34 mid-verse `¶ ` continuations, one blank-poetry-
line marker ` |b(blank poetry line)` after 6:23 (WEB's `\\b`) and one empty marker line `[v] 36 [fn]` in chapter 17.
load_web_clean() folds each continuation into its verse, adds nothing for the blank-poetry-line marker and skips the
empty marker; the result equals greek_lib.load_web()["Luke"] verse for verse under norm_english, except
WJ_SPACE_VERSES {8:45, 22:51}, where greek_lib keeps a space that the staged text does not (`me?'"` against `me?' "`,
`this"-and` against `this" -and`: john_lib's gap G6 class, a greek_lib question, routed to the Greek lane). Those two
differ by whitespace only. So do FN_SPACE_VERSES {12:6, 12:59, 14:24, 21:8}, where a footnote marker stands
directly before punctuation: greek_lib.load_web() puts a space there and norm_english deletes the marker (T1's
Luke 12:6 finding), so `coins?` against `coins ?`. Check WEB quotes with web_quote_found over load_web_clean().
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Luke
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Luke"
BANNER = "LUKE"
BLANK_POETRY_LINE = "|b(blank poetry line)"   # the staged form of WEB's \b (every stage script writes it so)


def _load_greek_lib():
    """Load greek_lib by its exact path. sys.path is never changed: inserting GREEK_TOOLS there let
    greek_substrate/tools/citation_sweep.py shadow a book's own citation_sweep.py (2026-10-15)."""
    path = (GREEK_TOOLS / "greek_lib.py").resolve()
    have = sys.modules.get("greek_lib")
    if have is not None:
        if Path(have.__file__).resolve() != path:
            raise ImportError("greek_lib is already bound to %s, not %s" % (have.__file__, path))
        return have
    spec = importlib.util.spec_from_file_location("greek_lib", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["greek_lib"] = mod
    spec.loader.exec_module(mod)
    return mod


g = _load_greek_lib()

from greek_lib import bounded_find, collate_greek, is_letter, is_mark, nfc, skeleton, strip_accents  # noqa: E402,F401


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_Luke.json").read_text(encoding="utf-8"))
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])            # {(23, 17)}
WEB_EMPTY = frozenset(_k(r) for r in _pm0["web_empty_verse_markers"])       # {(17, 36)}: a marker, not a verse
del _pm0


def _tsv_keys(name: str) -> set[tuple[int, int]]:
    out = set()
    for line in (SPBOOK / name).read_text(encoding="utf-8").splitlines():
        b, c, v = line.split("\t", 1)[0].split(".")
        out.add((int(c), int(v)))
    return out


def _web_keys() -> set[tuple[int, int]]:
    """Every `[v] N` line of the staged WEB clean text, less the WEB_EMPTY markers."""
    keys, ch = set(), None
    for line in (SPBOOK / "Luke_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== %s " % BANNER):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            keys.add((ch, int(line[4:].split(" ", 1)[0])))
    return keys - WEB_EMPTY


_inv = json.loads((SPBOOK / "verse_inventory.json").read_text(encoding="utf-8"))
VERSE_COUNT = {int(c): n for c, n in _inv["chapters"].items()}      # the inventory count (WEB face)
VERSES = frozenset(_web_keys())                                     # the 1150 WEB verses
LAST_VERSE = {c: max(v for c2, v in VERSES if c2 == c) for c in sorted({c for c, _ in VERSES})}   # last NUMBER
TOTAL_VERSES = len(VERSES)                                          # 1150

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_VERSES = frozenset(_tsv_keys("Luke_rp.txt"))                  # the RP face
GREEK_VERSE_COUNT = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_LAST_VERSE = {c: max(v for c2, v in GREEK_VERSES if c2 == c) for c in sorted({c for c, _ in GREEK_VERSES})}
GREEK_TOTAL_VERSES = len(GREEK_VERSES)
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": VERSE_COUNT[c], "mt_verses": GREEK_VERSE_COUNT[c]}
               for c in sorted(VERSE_COUNT)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-12-09: greek_lib.load_web() keeps a space before punctuation after a closing quote that the staged
# clean text does not (john_lib's gap G6 class). Whitespace only.
WJ_SPACE_VERSES = frozenset({(8, 45), (22, 51)})
# MEASURED: the verses whose load_web_clean() text has a footnote marker between two non-space characters (a
# marker that opens a verse, as at 7:31, makes no difference: greek_lib's leading space is stripped)
FN_SPACE_VERSES = frozenset({(12, 6), (12, 59), (14, 24), (21, 8)})

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Luke\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SQUARE_BRACKETS = "[]"
SPACES = ("web", "rp", "sbl")


def iter_verses():
    """The WEB verses in order (17:36 is not one). Use this, not range(1, LAST_VERSE[c] + 1)."""
    return iter(sorted(VERSES))


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero in Luke; range-guarded: None outside the book and at 17:36 (an empty
    WEB marker, not a verse). SBLGNT: see sbl_prints."""
    if (ch, v) not in VERSES:
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero in Luke; range-guarded."""
    if (ch, v) not in GREEK_VERSES:
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints this verse at this ref; False outside the book, at 17:36 and at every SBL_ABSENT verse."""
    return web_to_greek(ch, v) is not None and (ch, v) not in SBL_ABSENT


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in Luke (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every verse of the book, None outside it and at 17:36 (API parity; Luke has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Luke.2.14', 'Luke.1.80-Luke.2.2', 'Luke.17.35-37', 'Luke.24.50-60', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...] in WEB = RP numbering (a span over 23:17 includes it; sbl_prints says SBLGNT lacks it). Range
    ends are CLAMPED to real verse numbers, as in dan_lib (so 24:50-60 stops at 24:53), and a WEB_EMPTY marker inside
    a range is SKIPPED (17:35-37 is 17:35 and 17:37); [] for a token that is not a Luke ref. A single token is returned
    as written; web_to_greek() says whether it is a verse."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?Luke\.(\d+)\.(\d+)(?:-(?:Luke\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
    if not m:
        return []
    c1, v1 = int(m.group(1)), int(m.group(2))
    if m.group(3) is None:
        return [(c1, v1)]
    if m.group(4) is None:
        c2, v2 = c1, int(m.group(3))
    else:
        c2, v2 = int(m.group(3)), int(m.group(4))
    out = []
    for c in range(c1, c2 + 1):
        lo = max(v1 if c == c1 else 1, 1)
        hi = min(v2 if c == c2 else lv.get(c, 0), lv.get(c, 0))
        out.extend((c, v) for v in range(lo, hi + 1) if (c, v) not in WEB_EMPTY)
    return out


def ref(ch: int, v: int) -> str:
    return "Luke.%d.%d" % (ch, v)


def _read_tsv(name: str) -> dict[tuple[int, int], str]:
    out = {}
    for line in (SPBOOK / name).read_text(encoding="utf-8").splitlines():
        key, text = line.split("\t", 1)
        b, c, v = key.split(".")
        if b != BOOK:
            raise ValueError("foreign key %r in %s" % (key, name))
        out[(int(c), int(v))] = text
    return out


def load_web_clean() -> dict[tuple[int, int], str]:
    """{(c, v): WEB text} from ../Luke_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing, and
    the blank-poetry-line marker (BLANK_POETRY_LINE) adds nothing. A WEB_EMPTY marker line is skipped: it opens no
    verse and takes no continuation (one following it would be a defect and raises). [fn] markers are KEPT;
    norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Luke_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== %s " % BANNER):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
            if (ch, int(n)) in WEB_EMPTY:
                last = None
                continue
            last = (ch, int(n))
            out[last] = text.strip()
        elif line in ("", "¶") or line.strip() == BLANK_POETRY_LINE:
            continue
        else:
            text = line.strip()
            for mark in ("|q1", "|q2", "|nb", "|m", "¶"):
                if text.startswith(mark):
                    text = text[len(mark):].strip()
            if text:
                if last is None:
                    raise ValueError("continuation text with no open verse: %r" % line[:60])
                out[last] = out[last] + " " + text
    return out


def load_witnesses() -> dict[str, dict[tuple[int, int], str]]:
    """{'web': ..., 'rp': ..., 'sbl': ...}, each {(c, v): text} from the staged Phase-0 files (byte-faithful to the
    substrate; asserted by _selftest). 'sbl' has no key at an SBL_ABSENT verse; no witness has a key at WEB_EMPTY."""
    return {"web": load_web_clean(), "rp": _read_tsv("Luke_rp.txt"), "sbl": _read_tsv("Luke_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Luke.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_Luke.json").read_text(encoding="utf-8"))


def norm_english(s: str) -> str:
    """Normalize English for quote comparison: typographic quotes, apostrophes and dashes to ASCII, footnote markers
    ([fn] and [fn ...]) removed, whitespace collapsed."""
    # T1 finding (Luke 12:6): delete the marker, never space it, so a quote running across it is found. Measured on
    # Luke_web_clean.txt: 49 markers, none between two word characters, so deleting one never joins two words.
    s = re.sub(r"\[fn(?: [^\]]*)?\]", "", s)
    s = (s.replace("“", '"').replace("”", '"')
          .replace("‘", "'").replace("’", "'")
          .replace("—", "-").replace("–", "-"))
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def web_quote_found(quoted: str, verse_texts: list[str]) -> bool:
    """Ellipsis-aware verbatim membership of an English quote in folded WEB text."""
    hay = norm_english(" ".join(verse_texts))
    frags = [norm_english(f) for f in re.split(r"…|\.\.\.", quoted)]
    frags = [f for f in frags if f]
    pos = 0
    for f in frags:
        i = hay.find(f, pos)
        if i < 0:
            return False
        pos = i + len(f)
    return bool(frags)


# API parity names a ported tool imports (cor_lib amendment 2026-10-14, proposed by lane T2, cor_p0_toolport_t2_a1).
# GREEK_RUN is greek_lib's; it also matches U+2019, so a tool that masks Greek runs in English prose must spare a lone
# apostrophe itself (the ported tools do; a library-level change is a Greek-lane question).
from greek_lib import GREEK_RUN  # noqa: E402,F401  (the counterpart of dan_lib.HEB_RUN)


def load_verse_maps():
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Luke.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: Luke has no separate raw WEB layer here); rp values carry "text" and
    "web" (the offset-zero WEB ref)."""
    web = {f"{BOOK}.{c}.{v}": {"text": t, "clean": t} for (c, v), t in load_web_clean().items()}
    rp = {f"{BOOK}.{c}.{v}": {"text": t, "web": f"{BOOK}.{c}.{v}"} for (c, v), t in _read_tsv(f"{BOOK}_rp.txt").items()}
    return web, rp


def _selftest() -> int:
    """Assert every fact in the module docstring. Exit non-zero on any drift."""
    sys.stdout.reconfigure(encoding="utf-8")
    checks = []
    w = load_witnesses()
    pm = load_pmarks()
    stage = json.loads((SPBOOK / "luke_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = sorted(VERSES)
    sbl_keys = [x for x in keys if x not in SBL_ABSENT]

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("24 chapters; 1150 verses on WEB and RP, 1149 on SBLGNT",
                   len(LAST_VERSE) == 24 == len(VERSE_COUNT) and TOTAL_VERSES == 1150 and GREEK_TOTAL_VERSES == 1150
                   and sum(VERSE_COUNT.values()) == 1150 == _inv["total_verses"]
                   and len(w["web"]) == len(w["rp"]) == 1150 and len(w["sbl"]) == 1149))
    checks.append(("LAST_VERSE is the last verse NUMBER: 37 in chapter 17 (36 verses, 17:36 not one); elsewhere it "
                   "equals the inventory count; the RP face is the same",
                   LAST_VERSE[17] == 37 and VERSE_COUNT[17] == 36 and (17, 36) not in VERSES and (17, 37) in VERSES
                   and all(LAST_VERSE[c] == VERSE_COUNT[c] for c in VERSE_COUNT if c != 17)
                   and all(sum(1 for c2, _ in VERSES if c2 == c) == VERSE_COUNT[c] for c in VERSE_COUNT)
                   and GREEK_LAST_VERSE == LAST_VERSE and GREEK_VERSES == VERSES and GREEK_VERSE_COUNT == VERSE_COUNT
                   and list(iter_verses()) == keys and LAST_VERSE[1] == 80 and LAST_VERSE[24] == 53))
    checks.append(("SBL_ABSENT is exactly 23:17 and WEB_EMPTY exactly 17:36",
                   SBL_ABSENT == {(23, 17)} and WEB_EMPTY == {(17, 36)}))
    checks.append(("WEB and RP print the same verses; SBLGNT the same less SBL_ABSENT; only chapter 23 diverges",
                   all(p["web"] == p["rp"] == VERSE_COUNT[int(c)]
                       and p["sbl"] == VERSE_COUNT[int(c)] - sum(1 for x in SBL_ABSENT if x[0] == int(c))
                       for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [23]
                   and [e["ref"] for e in _check["verses_not_in_all_three"]] == ["Luke.17.36", "Luke.23.17"]
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == sbl_keys))
    zones = omap["zones"]
    checks.append(("the offset map is offset zero, not identity, with exactly the 2 MEASURED zones",
                   omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
                   and len(zones) == 2 and all(z["offset"] == 0 for z in zones)
                   and {k(z["ref"]) for z in zones if z["kind"] == "absent_in_sbl"} == SBL_ABSENT
                   and {k(z["ref"]) for z in zones if z["kind"] == "web_empty_marker"} == WEB_EMPTY
                   and {z["kind"] for z in zones} == {"absent_in_sbl", "web_empty_marker"}))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values()) and len(PSALM_RULES) == 24))
    checks.append(("crosswalk round-trips every verse; sbl_prints is false only at 23:17",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x] for x in keys)
                   and {x for x in keys if not sbl_prints(*x)} == {(23, 17)}))
    checks.append(("out-of-range refs and the empty marker return None; 17:37 is a verse",
                   web_to_greek(25, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 81) is None
                   and web_to_greek(17, 36) is None and web_to_greek(24, 54) is None and greek_to_web(17, 36) is None
                   and web_to_greek(17, 37) == (17, 37) and greek_to_web(17, 37) == (17, 37)
                   and language_of(17, 36) is None and language_of(17, 37) == "Greek"
                   and sbl_prints(17, 36) is False and sbl_prints(23, 17) is False and sbl_prints(23, 18) is True
                   and sbl_prints(25, 1) is False))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(Luke): 1151 entries; 1150 in WEB and RP; SBLGNT lacking only 23:17; "
                   "one web_empty_marker entry at 17:36 printed by none",
                   len(xw) == 1151
                   and {k(e["ref"]) for e in xw if e["web"] and e["rp"]} == set(keys)
                   and {k(e["ref"]) for e in xw if e["web"] and not e["sbl"]} == SBL_ABSENT
                   and [e for e in xw if e.get("web_empty_marker")]
                   == [{"ref": "Luke.17.36", "web": False, "rp": False, "sbl": False, "web_empty_marker": True}]
                   and all(set(e) <= {"ref", "web", "rp", "sbl", "web_empty_marker"} for e in xw)))
    checks.append(("greek_lib.WEB_EMPTY holds Luke 17:36 and no other Luke verse",
                   {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK} == {(17, 36)}))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"][x]) != norm_english(gw.get(x, ""))}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english in every verse but "
                   "WJ_SPACE_VERSES {8:45, 22:51} and FN_SPACE_VERSES {12:6, 12:59, 14:24, 21:8}, which differ by "
                   "whitespace only",
                   sorted(gw) == keys and differ == WJ_SPACE_VERSES | FN_SPACE_VERSES
                   and all(re.sub(r"\s", "", norm_english(w["web"][x])) == re.sub(r"\s", "", norm_english(gw[x]))
                           for x in WJ_SPACE_VERSES | FN_SPACE_VERSES)))
    checks.append(("FN_SPACE_VERSES is exactly the set of verses whose load_web_clean() text has a footnote marker "
                   "between two non-space characters",
                   {x for x in keys if re.search(r"(?<=\S)\[fn(?: [^\]]*)?\]\S", w["web"][x])} == FN_SPACE_VERSES))
    raw_web = (SPBOOK / "Luke_web_clean.txt").read_text(encoding="utf-8").split("\n")
    empty_lines = [x for x in raw_web if x.startswith("[v] ") and not x[4:].split(" ", 1)[1].replace("[fn]", "").strip()]
    checks.append(("the clean text carries exactly one empty marker line, `[v] 36 [fn]`, and load_web_clean skips it",
                   empty_lines == ["[v] 36 [fn]"] and (17, 36) not in w["web"]
                   and stage["web"]["empty_verse_markers"] == ["Luke.17.36"]))
    bl = [i for i, x in enumerate(raw_web) if x.strip() == BLANK_POETRY_LINE]
    bl_ch = [int(x.split()[2]) for x in raw_web[:bl[0]] if x.startswith("===== %s " % BANNER)][-1] if bl else None
    bl_v = [x for x in raw_web[:bl[0]] if x.startswith("[v] ")][-1].split(" ", 2)[1] if bl else None
    checks.append(("one blank-poetry-line marker, after 6:23; load_web_clean adds no text for it",
                   len(bl) == 1 and bl_ch == 6 and bl_v == "23"
                   and sum(1 for x in raw_web if "|b" in x) == 1
                   and not any("blank poetry line" in t_ for t_ in w["web"].values())))

    # ---- 23:17 ----
    checks.append(("RP and WEB print 23:17; SBLGNT does not, and no SBLGNT verse carries its wording",
                   (23, 17) in w["rp"] and (23, 17) in w["web"] and (23, 17) not in w["sbl"]
                   and w["rp"][(23, 17)].startswith("Ἀνάγκην δὲ εἶχεν ἀπολύειν")
                   and not any(skeleton("ἀπολύειν αὐτοῖς κατὰ ἑορτὴν") in skeleton(t_) for t_ in w["sbl"].values())
                   and max(v for c, v in w["sbl"] if c == 23) == 56))

    # ---- brackets and spans ----
    checks.append(("no double brackets in either Greek witness", not any(
        c in t_ for sp in ("rp", "sbl") for t_ in w[sp].values() for c in DOUBLE_BRACKETS)))
    sq = {x for x, t_ in w["sbl"].items() if "[" in t_ or "]" in t_}
    sqm = stage["sbl"]["apparatus_sigla_MEASURED"]["square_brackets_MEASURED"]
    checks.append(("SBLGNT square brackets: four pairs over 22:19, 22:20, 24:40, 24:51, 24:52; none in RP; as staged",
                   sum(t_.count("[") for t_ in w["sbl"].values()) == 4 == sum(t_.count("]") for t_ in w["sbl"].values())
                   and sq == {(22, 19), (22, 20), (24, 40), (24, 51), (24, 52)}
                   and not any("[" in t_ or "]" in t_ for t_ in w["rp"].values())
                   and sqm["U+005B"] == 4 == sqm["U+005D"] and sqm["in_rp"] == 0
                   and sqm["verses"] == ["Luke.%d.%d" % x for x in sorted(sq)]))
    cross = {x for x, t_ in w["sbl"].items() if t_.count("⸂") != t_.count("⸃")}
    checks.append(("two SBLGNT signed spans cross a verse boundary: 22:19b-20 and 22:43-44",
                   cross == {(22, 19), (22, 20), (22, 43), (22, 44)}
                   and w["sbl"][(22, 43)].startswith("⸂") and w["sbl"][(22, 44)].endswith("⸃")
                   and "⸂[" in w["sbl"][(22, 19)] and "]⸃" in w["sbl"][(22, 20)]))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    mid_want = {"Luke.6.20": 70, "Luke.6.21": 47, "Luke.6.25": 45, "Luke.9.43": 53, "Luke.19.38": 10}
    checks.append(("RP pilcrows: 144 at verse start (124 also WEB starts) and 5 mid-verse at their offsets; 6:20, 6:21 "
                   "and 6:25 are both; 149 pilcrows over 146 verses",
                   len(starts) == 144 == t["rp_paragraph_starts"]
                   and mid == mid_want and t["rp_paragraph_midverse"] == 5
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 124 == t["rp_and_web_agree_on_start"]
                   and set(starts) & set(mid) == {"Luke.6.20", "Luke.6.21", "Luke.6.25"}
                   and len(stage["rp"]["pilcrow_verses"]) == 146
                   and set(stage["rp"]["pilcrow_verses"]) == set(starts) | set(mid)
                   and len(starts) + len(mid) == 149))
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 394 starts (394 bare ¶ lines, no |m); 34 mid-verse sites, one per `¶ ` continuation",
                   len(pm["web_paragraph_starts"]) == 394 == t["web_paragraph_starts"] and raw_web.count("¶") == 394
                   and sum(1 for x in raw_web if x.strip() == "|m") == 0
                   and len(wmid) == 34 == len(set(wmid)) == t["web_paragraph_midverse"]
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 34))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla U+2E00-U+2E05: 1463 signs over 723 verses (U+2E04/2E05 two each), as staged",
                   sum(signs.values()) == 1463 and signs["⸄"] == 2 and signs["⸅"] == 2
                   and {"U+%04X" % ord(c): n for c, n in signs.items() if n}
                   == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 723 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if x in w["sbl"] and skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 733 verses after skeleton, none of them SBL_ABSENT",
                   len(diff) == 733 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff
                   and not diff & SBL_ABSENT))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"][x]}
    checks.append(("WEB [fn]: pmarks 49 over 46 verses incl. the 17:36 marker; load_web_clean 48 over 45; "
                   "norm_english removes every one",
                   sum(fn.values()) == 48 and len(fn) == 45 and t["web_footnote_verses"] == 46
                   and pm["web_footnote_verses"] == dict({"Luke.%d.%d" % x: n for x, n in fn.items()}, **{"Luke.17.36": 1})
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, prefixed, clamped, marker skipped, "
                   "foreign",
                   expand_ref_token("Luke.2.14") == [(2, 14)]
                   and expand_ref_token("Luke.1.79-Luke.2.2") == [(1, 79), (1, 80), (2, 1), (2, 2)]
                   and expand_ref_token("Luke.16.31-17.2") == [(16, 31), (17, 1), (17, 2)]
                   and expand_ref_token("sbl:Luke.23.16-18") == [(23, 16), (23, 17), (23, 18)]
                   and expand_ref_token("Luke.17.35-37") == [(17, 35), (17, 37)]
                   and expand_ref_token("Luke.17.34-18.1") == [(17, 34), (17, 35), (17, 37), (18, 1)]
                   and expand_ref_token("Luke.24.50-60") == [(24, v) for v in range(50, 54)]
                   and expand_ref_token("Luke.17.36") == [(17, 36)]
                   and expand_ref_token("Acts.1.1") == [] and expand_ref_token("Luke.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses a ref glued to a word or a dot",
                   [m.group(0) for m in REF.finditer("sbl:Luke.23.17 and Luke.2.14; xLuke.1.1 a.Luke.1.1 rp:Luke.6.20")]
                   == ["sbl:Luke.23.17", "Luke.2.14", "rp:Luke.6.20"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp11, sbl2334, rp2334 = w["rp"][(1, 1)], w["sbl"][(23, 34)], w["rp"][(23, 34)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp11, rp11) == collate_greek(rp11, rp11) == "byte"))
    checks.append(("a quote inside an SBLGNT signed span is byte; one across a sign reaches only skeleton; "
                   "the RP reading at 23:34 does not carry SBLGNT's klerous",
                   sbl2334.startswith("⸂ὁ δὲ Ἰησοῦς ἔλεγεν")
                   and collate("Πάτερ, ἄφες αὐτοῖς", sbl2334) == "byte"
                   and collate("ποιοῦσιν. διαμεριζόμενοι", sbl2334) == "skeleton"
                   and collate("ἔβαλον κλήρους", rp2334) == "none"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("ειδήπερ πολλοὶ", rp11) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Ἐπειδήπερ πολλοὶ … πραγμάτων", rp11) == "byte"
                   and collate("πραγμάτων … Ἐπειδήπερ πολλοὶ", rp11) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("διήγησιν"), rp11) == "accent_stripped"))
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis; the empty marker finds nothing",
                   web_quote_found("I bring you good news of great joy", [w["web"][(2, 10)]])
                   and web_quote_found("The angel said to them … good news of great joy", [w["web"][(2, 10)]])
                   and not web_quote_found("good news of great joy … The angel said to them", [w["web"][(2, 10)]])
                   and not web_quote_found("", [w["web"][(2, 10)]])
                   and not web_quote_found("Two will be", [w["web"].get((17, 36), "")])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "luke_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
