#!/usr/bin/env python3
"""Shared library for the Acts verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B acts_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported by hand 2026-12-09 from Rom/tools/rom_lib.py (f7c1db160697), itself ported from John/tools/john_lib.py,
so a Romans or John tool can be REBOUND to Acts rather than rewritten. Changed from rom_lib: the book constants; the
exact, MEASURED exception sets; and, the one structural change, LAST_VERSE. rom_lib set LAST_VERSE to the per-chapter
verse COUNT from verse_inventory.json, which equals the last verse number only when a chapter has no interior gap.
Acts has three interior WEB empty markers (8:37, 15:34, 24:7), so here LAST_VERSE is the highest verse NUMBER, the
count is VERSE_COUNT, and the verses themselves are explicit sets (WEB_VERSES, RP_VERSES, SBL_VERSES). A ported tool
that does `range(1, LAST_VERSE[c] + 1)` meets 8:37, 15:34 and 24:7 and must ask web_prints(); one that does
`range(1, VERSE_COUNT[c] + 1)` drops 8:40, 15:41 and 24:27 and is wrong. The Greek text functions (nfc,
strip_accents, skeleton, is_letter, is_mark, bounded_find, collate_greek, GREEK_RUN) are greek_lib's own, re-exported
unchanged, loaded by exact path; sys.path is never changed.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity (../web_greek_offset_map.json: identity_throughout false,
ref_offset_zero_throughout true, 9 zones). Every ref is the WEB number, which is also the RP and SBLGNT number where
those print the verse. WEB prints 1004 verses in 28 chapters; RP 1005; SBLGNT 1002.
    8:37, 15:34   WEB prints an EMPTY marker carrying only a footnote; no witness prints a verse there.
    24:7          WEB prints an empty marker; RP prints it ONLY from its separate file ACT24.csv (greek_lib merges it
                  because ACT.csv lacks the verse); SBLGNT lacks it. ACT24.csv's own 24:6 and 24:8 differ from the
                  main file's (RP_SEPARATE_DIFFERS); greek_lib never substitutes them.
    19:41         WEB and RP print it; SBLGNT prints the same words at the END of its 19:40 (sbl_ref(19, 41) is
                  (19, 40)). sbl:Acts.19.41 names no SBLGNT verse.
    28:29         WEB and RP print it; SBLGNT lacks it.
web_to_greek() and greek_to_web() map between the WEB and RP faces and return None for anything that face does not
print (so web_to_greek(8, 37) and greek_to_web(24, 7) are None). web_prints, rp_prints and sbl_prints say which
witness prints a verse; sbl_ref says which SBLGNT verse carries its words. web_to_mt, mt_to_web, mt_to_web_all,
MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible tools: "mt" means the RP face here.

REFS. Bare refs are `Acts.C.V`; ranges `Acts.C.V-Acts.C.V`, `Acts.C.V-C.V` or `Acts.C.V-V`. A witness prefix (web:,
rp:, sbl:) may precede a ref and does not change its numbers. A token such as xActs.1.1 or Acts.1 is not a ref.
expand_ref_token expands a RANGE over the WEB face: it yields only WEB_VERSES (8:37, 15:34 and 24:7 are skipped, so a
range's verse list is what a WEB tiling counts); RP's 24:7 lies between WEB 24:6 and 24:8, and rp_prints says so.

APPARATUS (../pmarks_Acts.json, every ref WEB numbering):
    RP paragraph starts (pilcrows)   100 at verse start, of which 81 are also WEB paragraph starts, plus 10 MID-VERSE
                                     pilcrows (7:2, 9:19, 10:23, 10:34, 13:16, 15:7, 15:13, 20:18, 24:2, 24:10); 24:10
                                     carries one at its start AND one inside it (offset 59). ACT.csv has 110 pilcrows;
                                     ACT24.csv none.
    WEB paragraph starts             271, plus 22 mid-verse breaks (`¶ ` continuation lines)
    SBLGNT variant-site verses       677 (inline critical signs: 840 U+2E00, 5 U+2E01, 239 U+2E02, 239 U+2E03; no
                                     U+2E04/2E05 and no double brackets in either Greek witness)
    RP/SBLGNT wording differs        689 verses, after greek_lib.skeleton (19:40 compared as RP 19:40 + 19:41)
    WEB footnote verses              60 in pmarks
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone.

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs byte for byte. They are not Greek words. At the
byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a sign reaches only
the skeleton tier against SBLGNT (skeleton turns the signs into spaces). Quote RP as the primary; quote SBLGNT with
its signs, or claim skeleton.

WEB TEXT. ../Acts_web_clean.txt carries `[v] N text` lines under `===== ACTS C =====` headers, 271 `¶` paragraph
lines, poetry continuation lines (37 ` |q1 `, 39 ` |q2 `), 22 mid-verse `¶ ` continuations and three empty marker
lines (`[v] 37` in chapter 8, `[v] 34` in chapter 15, `[v] 7` in chapter 24), each carrying only `[fn]`.
load_web_clean() folds each continuation into its verse and skips the empty markers; the result equals
greek_lib.load_web()["Acts"] verse for verse under norm_english except WJ_SPACE_VERSES (MEASURED by _selftest). Check
WEB quotes with web_quote_found over load_web_clean().
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Acts
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Acts"
BANNER = "ACTS"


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
from greek_lib import GREEK_RUN  # noqa: E402,F401  (the counterpart of dan_lib.HEB_RUN)


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


def _read_tsv(name: str) -> dict[tuple[int, int], str]:
    out = {}
    for line in (SPBOOK / name).read_text(encoding="utf-8").splitlines():
        key, text = line.split("\t", 1)
        b, c, v = key.split(".")
        if b != BOOK:
            raise ValueError("foreign key %r in %s" % (key, name))
        out[(int(c), int(v))] = text
    return out


_pm0 = json.loads((SPBOOK / "pmarks_Acts.json").read_text(encoding="utf-8"))
WEB_EMPTY = frozenset(_k(r) for r in _pm0["web_empty_verse_markers"])          # {(8,37), (15,34), (24,7)}
NONE_PRINTS = frozenset(_k(r) for r in _pm0["none_prints_verses"])             # {(8,37), (15,34)}
RP_SEPARATE_ONLY = frozenset(_k(r) for r in _pm0["rp_separate_file"]["merged_verses"])     # {(24,7)}
RP_SEPARATE_DIFFERS = frozenset(_k(r) for r in _pm0["rp_separate_file"]["differing_verses"])  # {(24,6), (24,8)}
RP_SEPARATE_FILE = _pm0["rp_separate_file"]["file"]                            # "ACT24.csv"
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])               # {(24,7), (28,29)}
SBL_RENUMBERED = {_k(r): _k(e["sbl_ref"]) for r, e in _pm0["sbl_renumbered"].items()}   # {(19,41): (19,40)}
del _pm0

_inv = json.loads((SPBOOK / "verse_inventory.json").read_text(encoding="utf-8"))
VERSE_COUNT = {int(c): n for c, n in _inv["chapters"].items()}    # WEB verses per chapter (a COUNT)
TOTAL_VERSES = sum(VERSE_COUNT.values())                          # 1004
WEB_VERSES = frozenset(_read_tsv("Acts_rp.txt")) - RP_SEPARATE_ONLY   # the WEB face: every verse WEB prints
RP_VERSES = frozenset(_read_tsv("Acts_rp.txt"))                   # 1005
SBL_VERSES = frozenset(_read_tsv("Acts_sbl.txt"))                 # 1002
LAST_VERSE = {c: max(v for cc, v in WEB_VERSES if cc == c) for c in VERSE_COUNT}   # the highest WEB verse NUMBER
_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_VERSE_COUNT = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_VERSE_COUNT.values())              # 1005
GREEK_LAST_VERSE = {c: max(v for cc, v in RP_VERSES if cc == c) for c in GREEK_VERSE_COUNT}
del _check
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": VERSE_COUNT[c], "mt_verses": GREEK_VERSE_COUNT[c]}
               for c in sorted(VERSE_COUNT)}
SPLIT_MT = None
SPLIT_WEB: list = []
# Verses where greek_lib.load_web() and the staged clean text differ under norm_english (John's gap G6: a `\wj*`
# before punctuation). MEASURED 2026-12-09 by _selftest; the set is asserted exactly.
WJ_SPACE_VERSES = frozenset()

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Acts\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_prints(ch: int, v: int) -> bool:
    return (ch, v) in WEB_VERSES


def rp_prints(ch: int, v: int) -> bool:
    return (ch, v) in RP_VERSES


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints a verse at this ref; False outside the book, at 24:7 and 28:29 (absent) and at 19:41
    (its words are in SBLGNT 19:40; see sbl_ref)."""
    return (ch, v) in SBL_VERSES


def sbl_ref(ch: int, v: int) -> tuple[int, int] | None:
    """The SBLGNT verse that carries this WEB/RP verse's words: (19, 40) for (19, 41); the same ref where SBLGNT prints
    it; None where SBLGNT lacks it or it is no verse."""
    if (ch, v) in SBL_RENUMBERED:
        return SBL_RENUMBERED[(ch, v)]
    return (ch, v) if (ch, v) in SBL_VERSES else None


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero; None for anything WEB does not print (outside the book, 8:37, 15:34,
    24:7). SBLGNT: see sbl_prints and sbl_ref."""
    return (ch, v) if (ch, v) in WEB_VERSES else None


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero; None outside the RP face and at 24:7 (RP prints it from its separate
    file; WEB prints only an empty marker)."""
    return (ch, v) if (ch, v) in RP_VERSES and (ch, v) in WEB_VERSES else None


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: one everywhere it maps, none at 24:7 (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every WEB verse of the book, None otherwise (API parity; Acts has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Acts.2.38', 'Acts.1.26-Acts.2.4', 'Acts.7.60-8.3', 'Acts.28.30-40', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...]. A RANGE yields the WEB verses inside it (WEB_VERSES; 8:37, 15:34 and 24:7 skipped), with its
    ends CLAMPED to real verses as in dan_lib (28:30-40 stops at 28:31); [] for a token that is not an Acts ref. A
    single token is returned as written; web_to_greek() says whether it is a WEB verse. last_verse, if given,
    replaces LAST_VERSE as the clamp (API parity)."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?Acts\.(\d+)\.(\d+)(?:-(?:Acts\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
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
        out.extend((c, v) for v in range(lo, hi + 1) if (c, v) in WEB_VERSES)
    return out


def ref(ch: int, v: int) -> str:
    return "Acts.%d.%d" % (ch, v)


def load_web_clean() -> dict[tuple[int, int], str]:
    """{(c, v): WEB text} from ../Acts_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    A WEB_EMPTY marker line is skipped: it opens no verse and takes no continuation (one following it would be a
    defect and raises). [fn] markers are KEPT; norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== %s " % BANNER):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            n, text = (line[4:].split(" ", 1) + [""])[:2]
            if (ch, int(n)) in WEB_EMPTY:
                last = None
                continue
            last = (ch, int(n))
            out[last] = text.strip()
        elif line in ("", "¶"):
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
    substrate; asserted by _selftest). 'rp' has 24:7 (from ACT24.csv); 'sbl' has no 19:41, 24:7 or 28:29; 'web' has
    no WEB_EMPTY key."""
    return {"web": load_web_clean(), "rp": _read_tsv("Acts_rp.txt"), "sbl": _read_tsv("Acts_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Acts.json as stored. Every key is a WEB ref."""
    return json.loads((SPBOOK / "pmarks_Acts.json").read_text(encoding="utf-8"))


def norm_english(s: str) -> str:
    """Normalize English for quote comparison: typographic quotes, apostrophes and dashes to ASCII, footnote markers
    ([fn] and [fn ...]) removed, whitespace collapsed."""
    s = re.sub(r"\[fn(?: [^\]]*)?\]", " ", s)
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


def load_verse_maps():
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Acts.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text); rp values carry "text" and "web" (the offset-zero WEB ref, or None at
    24:7)."""
    web = {f"{BOOK}.{c}.{v}": {"text": t, "clean": t} for (c, v), t in load_web_clean().items()}
    rp = {f"{BOOK}.{c}.{v}": {"text": t, "web": (f"{BOOK}.{c}.{v}" if (c, v) in WEB_VERSES else None)}
          for (c, v), t in _read_tsv(f"{BOOK}_rp.txt").items()}
    return web, rp


def _selftest() -> int:
    fails, n = [], [0]

    def check(cond, label):
        n[0] += 1
        if not cond:
            fails.append(label)

    w = load_witnesses()
    web, rp, sbl = w["web"], w["rp"], w["sbl"]
    lw, lr, ls = g.load_web()[BOOK], g.load_rp()[BOOK], g.load_sbl()[BOOK]   # fills g.WEB_EMPTY and g.RP_MERGED
    check(len(VERSE_COUNT) == 28 and TOTAL_VERSES == 1004, "28 chapters, 1004 WEB verses")
    check((len(WEB_VERSES), len(RP_VERSES), len(SBL_VERSES)) == (1004, 1005, 1002), "1004/1005/1002")
    check(GREEK_TOTAL_VERSES == 1005, "RP 1005 by the verse check")
    check(set(web) == WEB_VERSES and set(rp) == RP_VERSES and set(sbl) == SBL_VERSES, "witness key sets")
    check(all(sum(1 for c, _ in WEB_VERSES if c == ch) == VERSE_COUNT[ch] for ch in VERSE_COUNT),
          "VERSE_COUNT is the WEB count per chapter")
    check({c: LAST_VERSE[c] for c in (8, 15, 24)} == {8: 40, 15: 41, 24: 27}
          and {c: VERSE_COUNT[c] for c in (8, 15, 24)} == {8: 39, 15: 40, 24: 26},
          "LAST_VERSE is the highest number; it differs from the count exactly in chapters 8, 15, 24")
    check([c for c in VERSE_COUNT if LAST_VERSE[c] != VERSE_COUNT[c]] == [8, 15, 24], "only 8, 15, 24 have gaps")
    check(GREEK_LAST_VERSE[24] == 27 and GREEK_VERSE_COUNT[24] == 27, "RP prints 24:1-27")
    check(WEB_EMPTY == {(8, 37), (15, 34), (24, 7)} and NONE_PRINTS == {(8, 37), (15, 34)}, "empty markers")
    check(WEB_EMPTY == {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK}, "WEB_EMPTY equals greek_lib's")
    check(RP_SEPARATE_ONLY == {(24, 7)} and RP_SEPARATE_DIFFERS == {(24, 6), (24, 8)} and RP_SEPARATE_FILE == "ACT24.csv",
          "RP separate file")
    check({(c, v) for (b, c, v) in g.RP_MERGED if b == BOOK} == RP_SEPARATE_ONLY
          and {(c, v) for (b, c, v) in g.RP_SEPARATE_DIFFERS if b == BOOK} == RP_SEPARATE_DIFFERS,
          "separate-file sets equal greek_lib's")
    check(SBL_ABSENT == {(24, 7), (28, 29)} and SBL_RENUMBERED == {(19, 41): (19, 40)}, "SBL absent and renumbered")
    check(RP_VERSES - SBL_VERSES == {(19, 41), (24, 7), (28, 29)} and not SBL_VERSES - RP_VERSES, "RP minus SBL")
    check(RP_VERSES - WEB_VERSES == {(24, 7)} and WEB_VERSES <= RP_VERSES, "RP minus WEB")
    check(not any(k in d for k in NONE_PRINTS for d in (web, rp, sbl)), "8:37 and 15:34 printed by none")
    check(skeleton(sbl[(19, 40)]).endswith(skeleton(rp[(19, 41)])) and len(rp[(19, 41)].split()) == 6,
          "SBLGNT 19:40 ends with RP 19:41's six words")
    check(sbl_ref(19, 41) == (19, 40) and sbl_ref(28, 29) is None and sbl_ref(24, 7) is None and sbl_ref(1, 1) == (1, 1),
          "sbl_ref")
    check(web_to_greek(8, 37) is None and web_to_greek(8, 40) == (8, 40) and web_to_greek(29, 1) is None
          and greek_to_web(24, 7) is None and greek_to_web(24, 27) == (24, 27) and greek_to_web(0, 1) is None,
          "range guards")
    check(rp_prints(24, 7) and not web_prints(24, 7) and not sbl_prints(24, 7) and not sbl_prints(19, 41)
          and sbl_prints(19, 40) and web_prints(28, 29) and not sbl_prints(28, 29), "who prints")
    check(expand_ref_token("Acts.8.36-38") == [(8, 36), (8, 38)] and expand_ref_token("Acts.24.6-8") == [(24, 6), (24, 8)]
          and expand_ref_token("rp:Acts.28.30-40") == [(28, 30), (28, 31)]
          and expand_ref_token("Acts.7.60-8.1") == [(7, 60), (8, 1)] and expand_ref_token("Acts.8.37") == [(8, 37)]
          and expand_ref_token("xActs.1.1") == [] and expand_ref_token("Acts.1") == [], "expand_ref_token")
    check(len([x for c in VERSE_COUNT for x in expand_ref_token("Acts.%d.1-%d" % (c, LAST_VERSE[c]))]) == 1004,
          "whole-book expansion counts 1004")
    check(REF.findall("see rp:Acts.24.7 and Acts.19.41, not xActs.1.1") == [("rp", "24", "7"), ("", "19", "41")], "REF")
    # staged witnesses are byte-faithful to greek_lib
    check(rp == {k: t for k, t in lr.items() if t} and sbl == {k: t for k, t in ls.items() if t}, "staged = greek_lib")
    diff = {k for k in set(web) | set(lw) if norm_english(web.get(k, "")) != norm_english(lw.get(k, ""))}
    check(diff == set(WJ_SPACE_VERSES), "load_web_clean = greek_lib.load_web except WJ_SPACE_VERSES: %s" % sorted(diff))
    pm = load_pmarks()
    t = pm["tally"]
    check((t["rp_paragraph_starts"], t["rp_paragraph_midverse"], t["web_paragraph_starts"], t["web_paragraph_midverse"],
           t["sbl_variant_site_verses"], t["rp_sbl_difference_verses"], t["web_footnote_verses"],
           t["rp_and_web_agree_on_start"]) == (100, 10, 271, 22, 677, 689, 60, 81), "pmarks tally")
    check(sorted(pm["rp_paragraph_midverse"]) == sorted("Acts.%s" % r for r in
          ("7.2", "9.19", "10.23", "10.34", "13.16", "15.7", "15.13", "20.18", "24.2", "24.10"))
          and pm["rp_paragraph_midverse"]["Acts.24.10"] == 59 and "Acts.24.10" in pm["rp_paragraph_starts"],
          "RP mid-verse pilcrows; 24:10 in both lists")
    signs = {}
    for t_ in sbl.values():
        for ch_ in t_:
            if ch_ in SIGLA:
                signs[ch_] = signs.get(ch_, 0) + 1
    check(signs == {"⸀": 840, "⸁": 5, "⸂": 239, "⸃": 239}, "SBLGNT sign counts: %s" % signs)
    check(not any(c in t_ for t_ in list(rp.values()) + list(sbl.values()) for c in DOUBLE_BRACKETS), "no double brackets")
    raw = (SPBOOK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")
    check(sum(1 for ln in raw if ln == "¶") == 271 and sum(1 for ln in raw if ln.startswith("¶ ")) == 22
          and sum(1 for ln in raw if ln.lstrip().startswith("|q1")) == 37
          and sum(1 for ln in raw if ln.lstrip().startswith("|q2")) == 39, "clean-text line kinds")
    om = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    check(om["identity_throughout"] is False and om["ref_offset_zero_throughout"] is True and len(om["zones"]) == 9,
          "offset map: 9 zones at offset zero")
    check(web_quote_found("We must obey God rather than men.", [web[(5, 29)]]), "WEB quote found (5:29)")
    check(collate(rp[(1, 1)], rp[(1, 1)]) == "byte", "collate byte tier on RP 1:1")
    print(json.dumps({"selftest": "GREEN" if not fails else "RED", "checks": n[0], "fails": fails}, ensure_ascii=False))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(_selftest())
