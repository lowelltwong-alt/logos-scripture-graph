#!/usr/bin/env python3
"""Shared library for the Mark verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B mark_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported 2026-12-09 from Rom/tools/rom_lib.py (f7c1db160697), itself ported from John/tools/john_lib.py, whose
interface follows 1Cor/tools/cor_lib.py and Dan/tools/dan_lib.py, so a Romans or John tool can be REBOUND to Mark
rather than rewritten. Changed from rom_lib: the book constants; the exact, MEASURED exception sets (SBL_ABSENT is five
verses, WEB_EMPTY is empty, there is no PA_ALTERNATE); WJ_SPACE_VERSES holds one verse (2:10, John's gap G6 class);
the double-bracket facts come back from john_lib in Mark's shape (16:8, 16:9, 16:20); and every apparatus fact is
re-measured on Mark. The Greek text functions (nfc, strip_accents, skeleton, is_letter, is_mark, bounded_find,
collate_greek, GREEK_RUN) are greek_lib's own, re-exported unchanged; there is exactly one Greek normalization in the
campaign, and it lives in greek_substrate/tools/greek_lib.py. It is loaded by its exact path and sys.path is never
changed, so no greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity. WEB and RP print the same 678 verses in 16 chapters, verse for verse. SBLGNT
prints 673: every one at the same ref, and no 7:16, 9:44, 9:46, 11:26 or 15:28 (SBL_ABSENT). There is no
renumbering, split verse, title pseudo-verse or empty WEB marker (../web_greek_verse_check.json,
../web_greek_offset_map.json: identity_throughout false, ref_offset_zero_throughout true, 5 zones, all absent_in_sbl).
web_to_greek() and greek_to_web() map the WEB face to the RP face; they are RANGE-GUARDED and return None outside the
book. Whether SBLGNT prints a verse is sbl_prints(), never assumed: an SBL lookup at an SBL_ABSENT verse has nothing to
compare, and a row spanning one discloses the absence. web_to_mt, mt_to_web, mt_to_web_all, MT_LAST_VERSE and
PSALM_RULES exist for API parity with the Hebrew Bible tools: "mt" means the RP face here, and every chapter's rule is
"identity" between WEB and RP.

THE ENDING (16:8-20 on the WEB = RP face). RP prints 16:9-20 in its running text (16:20 ends with Amen) and no shorter
ending. SBLGNT prints all twenty verses of chapter 16, but encloses (a) the shorter ending in a double bracket pair
appended to 16:8's own text, after ephobounto gar, and (b) 16:9-20 between a double bracket opening at the head of
16:9 and one closing at the end of 16:20. The shorter ending's wording occurs in no RP verse. WEB prints 16:9-20, with
a footnote at 16:9, and gives the shorter ending only inside a 16:8 footnote. The brackets are disclosure, never a
boundary driver. How rows on 16:8 and 16:9-20 disclose them is a Phase 0 strategy decision; this library carries the
facts and settles neither.

REFS. Bare refs are `Mark.C.V`; ranges `Mark.C.V-Mark.C.V`, `Mark.C.V-C.V` or `Mark.C.V-V`. A witness prefix (web:,
rp:, sbl:) may precede a ref and does not change its numbers. A token such as xMark.1.1 or Mark.1 is not a ref.

APPARATUS (../pmarks_Mark.json, every ref WEB = RP numbering):
    RP paragraph starts (pilcrows)   84 at verse start, of which 71 are also WEB paragraph starts, plus 2 MID-VERSE
                                     pilcrows (3:19 at character offset 47; 6:6 at offset 38)
    WEB paragraph starts             255 (255 bare `\\p` lines), plus 25 mid-verse breaks over 24 verses (the `¶ `
                                     continuations; 12:16 carries two)
    SBLGNT variant-site verses       508 (inline critical signs U+2E00-U+2E05; 1245 signs in all; one U+2E04/2E05
                                     pair, at 8:35); double brackets in SBLGNT only, at 16:8, 16:9 and 16:20
    RP/SBLGNT wording differs        501 verses, after greek_lib.skeleton, over the 673 both print
    WEB footnote markers             41 over 38 verses, in pmarks and in load_web_clean() alike
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone.

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs and double brackets byte for byte. They are not
Greek words. At the byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a
sign reaches only the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits wholly
inside or wholly outside a signed span is unaffected, and a quotation that starts just after the 16:9 bracket collates
at byte with or without it. Quote RP as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../Mark_web_clean.txt carries `[v] N text` lines under `===== MARK C =====` headers, 255 bare `¶` paragraph
lines, 25 mid-verse `¶ ` continuations, and poetry lines (` |q1 ` 7, three of them with no text; ` |q2 ` 9).
load_web_clean() folds each continuation into its verse; the result equals greek_lib.load_web()["Mark"] verse for
verse under norm_english, except in the one WJ_SPACE_VERSES verse (2:10). There the staged text prints `sins"-he`
where greek_lib's text has `sins" -he`; removing that one space before punctuation makes them equal (John's gap G6
class, a greek_lib question for the Greek lane). Check WEB quotes with web_quote_found over load_web_clean().
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Mark
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Mark"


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

_inv = json.loads((SPBOOK / "verse_inventory.json").read_text(encoding="utf-8"))
LAST_VERSE = {int(c): n for c, n in _inv["chapters"].items()}
TOTAL_VERSES = sum(LAST_VERSE.values())          # 678

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_LAST_VERSE = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_LAST_VERSE.values())
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": LAST_VERSE[c], "mt_verses": GREEK_LAST_VERSE[c]}
               for c in sorted(LAST_VERSE)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-12-09: the staged clean text and greek_lib.load_web() differ under norm_english in this one verse only,
# by a space greek_lib leaves before the dash after the words of Jesus (John's gap G6 class).
WJ_SPACE_VERSES = frozenset({(2, 10)})


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_Mark.json").read_text(encoding="utf-8"))
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])     # {(7, 16), (9, 44), (9, 46), (11, 26), (15, 28)}
WEB_EMPTY = frozenset(_k(r) for r in _pm0["web_empty_verse_markers"])  # empty in Mark; kept for API parity
SBL_BRACKET_VERSES = frozenset(_k(r) for r in _pm0["sbl_double_brackets"])  # {(16, 8), (16, 9), (16, 20)}
del _pm0

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Mark\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero in Mark; range-guarded: None outside the book. SBLGNT: see sbl_prints."""
    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero in Mark; range-guarded."""
    if ch not in GREEK_LAST_VERSE or not (1 <= v <= GREEK_LAST_VERSE[ch]):
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints this verse at this ref; False outside the book and at every SBL_ABSENT verse."""
    return web_to_greek(ch, v) is not None and (ch, v) not in SBL_ABSENT


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in Mark (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every verse of the book, None outside it (API parity; Mark has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Mark.1.15', 'Mark.1.45-Mark.2.2', 'Mark.8.38-9.1', 'Mark.16.8-30', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...] in WEB = RP numbering (a span over 7:16 includes it; sbl_prints says SBLGNT lacks it).
    Range ends are CLAMPED to real verses, as in dan_lib (so 16:8-30 stops at 16:20); [] for a token that is not a
    Mark ref. A single token is returned as written; web_to_greek() says whether it is a verse."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?Mark\.(\d+)\.(\d+)(?:-(?:Mark\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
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
        out.extend((c, v) for v in range(lo, hi + 1))
    return out


def ref(ch: int, v: int) -> str:
    return "Mark.%d.%d" % (ch, v)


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
    """{(c, v): WEB text} from ../Mark_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    A WEB_EMPTY marker line would be skipped (Mark has none; kept for parity with rom_lib). [fn] markers are KEPT;
    norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Mark_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== MARK "):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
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
    substrate; asserted by _selftest). 'sbl' has no key at an SBL_ABSENT verse."""
    return {"web": load_web_clean(), "rp": _read_tsv("Mark_rp.txt"), "sbl": _read_tsv("Mark_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Mark.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_Mark.json").read_text(encoding="utf-8"))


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


# API parity names a ported tool imports (cor_lib amendment 2026-10-14, proposed by lane T2, cor_p0_toolport_t2_a1).
# GREEK_RUN is greek_lib's; it also matches U+2019, so a tool that masks Greek runs in English prose must spare a lone
# apostrophe itself (the ported tools do; a library-level change is a Greek-lane question).
from greek_lib import GREEK_RUN  # noqa: E402,F401  (the counterpart of dan_lib.HEB_RUN)


def load_verse_maps():
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Mark.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: Mark has no separate raw WEB layer here); rp values carry "text" and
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
    stage = json.loads((SPBOOK / "mark_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]
    sbl_keys = [x for x in keys if x not in SBL_ABSENT]
    absent = {(7, 16), (9, 44), (9, 46), (11, 26), (15, 28)}

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("16 chapters; 678 verses on WEB and RP, 673 on SBLGNT",
                   len(LAST_VERSE) == 16 and TOTAL_VERSES == 678 and GREEK_TOTAL_VERSES == 678
                   and len(w["web"]) == len(w["rp"]) == 678 and len(w["sbl"]) == 673))
    checks.append(("SBL_ABSENT is exactly 7:16, 9:44, 9:46, 11:26, 15:28 and WEB_EMPTY is empty",
                   SBL_ABSENT == absent and WEB_EMPTY == frozenset()))
    checks.append(("WEB and RP print the same verses; SBLGNT the same less SBL_ABSENT; chapters 7, 9, 11, 15 diverge",
                   all(p["web"] == p["rp"] == LAST_VERSE[int(c)]
                       and p["sbl"] == LAST_VERSE[int(c)] - sum(1 for x in SBL_ABSENT if x[0] == int(c))
                       for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [7, 9, 11, 15]
                   and [e["ref"] for e in _check["verses_not_in_all_three"]]
                   == ["Mark.7.16", "Mark.9.44", "Mark.9.46", "Mark.11.26", "Mark.15.28"]
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == sbl_keys))
    zones = omap["zones"]
    checks.append(("the offset map is offset zero, not identity, with exactly the 5 MEASURED absent_in_sbl zones",
                   omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
                   and len(zones) == 5 and all(z["offset"] == 0 for z in zones)
                   and {k(z["ref"]) for z in zones if z["kind"] == "absent_in_sbl"} == SBL_ABSENT
                   and {z["kind"] for z in zones} == {"absent_in_sbl"}))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values())))
    checks.append(("crosswalk round-trips every verse; sbl_prints is false only at the five absent verses",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x] for x in keys)
                   and {x for x in keys if not sbl_prints(*x)} == absent))
    checks.append(("out-of-range refs return None",
                   web_to_greek(17, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 46) is None
                   and web_to_greek(16, 21) is None and greek_to_web(16, 21) is None
                   and language_of(16, 21) is None and language_of(16, 20) == "Greek"
                   and sbl_prints(16, 21) is False and sbl_prints(17, 1) is False and sbl_prints(7, 15) is True
                   and sbl_prints(16, 20) is True and sbl_prints(7, 16) is False))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(Mark): 678 entries, all in WEB and RP; SBLGNT lacking only the five; no flag",
                   len(xw) == 678
                   and {k(e["ref"]) for e in xw if e["web"] and e["rp"]} == set(keys)
                   and {k(e["ref"]) for e in xw if not e["sbl"]} == SBL_ABSENT
                   and all(set(e) == {"ref", "web", "rp", "sbl"} for e in xw)))
    checks.append(("greek_lib.WEB_EMPTY holds no Mark verse",
                   not {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK}))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"].get(x, "")) != norm_english(gw[x])}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english except 2:10 (WJ_SPACE_VERSES), "
                   "which equals it once greek_lib's space before punctuation is removed",
                   sorted(gw) == keys and differ == WJ_SPACE_VERSES == {(2, 10)}
                   and all(norm_english(w["web"][x]) == re.sub(r" (?=[?.,;:!\-])", "", norm_english(gw[x]))
                           for x in differ)
                   and '"-he said' in norm_english(w["web"][(2, 10)])))
    raw_web = (SPBOOK / "Mark_web_clean.txt").read_text(encoding="utf-8").split("\n")
    checks.append(("the clean text has no empty verse marker line",
                   not [x for x in raw_web if x.startswith("[v] ") and not x[4:].split(" ", 1)[1].replace("[fn]", "").strip()]
                   and stage["web"]["empty_verse_markers"] == []))

    # ---- the ending ----
    sbl_br = {x: (t_.count("⟦"), t_.count("⟧")) for x, t_ in w["sbl"].items() if any(c in t_ for c in DOUBLE_BRACKETS)}
    s168, s169, s1620 = w["sbl"][(16, 8)], w["sbl"][(16, 9)], w["sbl"][(16, 20)]
    checks.append(("SBLGNT double brackets: a pair inside 16:8 closing its text, one opening at the head of 16:9, one "
                   "closing at the end of 16:20; none in RP; pmarks agrees",
                   sbl_br == {(16, 8): (1, 1), (16, 9): (1, 0), (16, 20): (0, 1)} == {
                       k(r): (len(d["open"]), len(d["close"])) for r, d in pm["sbl_double_brackets"].items()}
                   and SBL_BRACKET_VERSES == {(16, 8), (16, 9), (16, 20)}
                   and s169.startswith("⟦") and s1620.endswith("⟧") and s168.endswith("⟧")
                   and s168.index("⟦") > s168.index("ἐφοβοῦντο")
                   and not any(c in t_ for t_ in w["rp"].values() for c in DOUBLE_BRACKETS)))
    checks.append(("RP prints 16:9-20 without brackets, 16:20 ending with Amen; the shorter ending's wording occurs in "
                   "no RP verse; WEB prints 16:9-20",
                   all((16, v) in w["rp"] and (16, v) in w["web"] for v in range(9, 21))
                   and w["rp"][(16, 9)].startswith("Ἀναστὰς δὲ") and w["rp"][(16, 20)].endswith("Ἀμήν.")
                   and "παρηγγελμένα" in s168
                   and not any("παρηγγελμένα" in t_ for t_ in w["rp"].values())
                   and stage["sbl"]["apparatus_sigla_MEASURED"]["double_brackets_MEASURED"]["in_rp"] == 0))
    checks.append(("WEB footnotes at 16:8 and 16:9; the shorter ending is in no WEB verse text",
                   "[fn]" in w["web"][(16, 8)] and "[fn]" in w["web"][(16, 9)]
                   and not any("imperishable" in t_ for t_ in w["web"].values())))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    checks.append(("RP pilcrows: 84 at verse start (71 also WEB starts) and 2 mid-verse, 3:19 offset 47 and 6:6 offset 38",
                   len(starts) == 84 == t["rp_paragraph_starts"]
                   and mid == {"Mark.3.19": 47, "Mark.6.6": 38} and t["rp_paragraph_midverse"] == 2
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 71 == t["rp_and_web_agree_on_start"]
                   and not set(starts) & set(mid)
                   and len(stage["rp"]["pilcrow_verses"]) == 86
                   and set(stage["rp"]["pilcrow_verses"]) == set(starts) | set(mid)))
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 255 starts (255 bare ¶); 25 mid-verse `¶ ` continuations over 24 verses (12:16 twice)",
                   len(pm["web_paragraph_starts"]) == 255 == t["web_paragraph_starts"] and raw_web.count("¶") == 255
                   and len(wmid) == 25 == t["web_paragraph_midverse"] and len(set(wmid)) == 24
                   and wmid.count("Mark.12.16") == 2
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 25
                   and sum(1 for x in raw_web if x.startswith(" |q1")) == 7
                   and sum(1 for x in raw_web if x.strip() == "|q1") == 3
                   and sum(1 for x in raw_web if x.startswith(" |q2")) == 9))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla U+2E00-U+2E05: 1245 signs over 508 verses, one U+2E04/2E05 pair at 8:35, as the stage "
                   "report measured",
                   sum(signs.values()) == 1245 and signs["⸄"] == 1 and signs["⸅"] == 1
                   and {x for x, t_ in w["sbl"].items() if "⸄" in t_ or "⸅" in t_} == {(8, 35)}
                   and {"U+%04X" % ord(c): n for c, n in signs.items() if n}
                   == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 508 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if x in w["sbl"] and skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 501 verses after skeleton, none of them SBL_ABSENT",
                   len(diff) == 501 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff
                   and not diff & SBL_ABSENT))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"].get(x, "")}
    checks.append(("WEB [fn]: 41 over 38 verses in load_web_clean and in pmarks alike; norm_english removes every one",
                   sum(fn.values()) == 41 and len(fn) == 38 and t["web_footnote_verses"] == 38
                   and pm["web_footnote_verses"] == {"Mark.%d.%d" % x: n for x, n in fn.items()}
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, prefixed, clamped, foreign",
                   expand_ref_token("Mark.1.15") == [(1, 15)]
                   and expand_ref_token("Mark.1.45-Mark.2.2") == [(1, 45), (2, 1), (2, 2)]
                   and expand_ref_token("Mark.8.37-9.1") == [(8, 37), (8, 38), (9, 1)]
                   and expand_ref_token("sbl:Mark.7.14-17") == [(7, v) for v in range(14, 18)]
                   and expand_ref_token("Mark.16.8-30") == [(16, v) for v in range(8, 21)]
                   and expand_ref_token("Rom.1.1") == [] and expand_ref_token("Mark.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses a ref glued to a word or a dot",
                   [m.group(0) for m in REF.finditer("sbl:Mark.7.16 and Mark.1.15; xMark.1.1 a.Mark.1.1 rp:Mark.16.9")]
                   == ["sbl:Mark.7.16", "Mark.1.15", "rp:Mark.16.9"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp11, rp12, sbl12, rp115 = w["rp"][(1, 1)], w["rp"][(1, 2)], w["sbl"][(1, 2)], w["rp"][(1, 15)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp11, rp11) == collate_greek(rp11, rp11) == "byte"))
    checks.append(("a quote inside an SBLGNT signed span is byte; one across a sign reaches only skeleton; "
                   "the RP reading at 1:2 does not carry it",
                   "⸂τῷ Ἠσαΐᾳ τῷ προφήτῃ⸃" in sbl12
                   and collate("τῷ Ἠσαΐᾳ τῷ προφήτῃ", sbl12) == "byte"
                   and collate("ἐν τῷ Ἠσαΐᾳ", sbl12) == "skeleton"
                   and collate("τῷ Ἠσαΐᾳ τῷ προφήτῃ", rp12) == "none"))
    checks.append(("a quote that starts just after the 16:9 double bracket collates at byte, with or without it",
                   collate("Ἀναστὰς δὲ πρωῒ", s169) == "byte" and collate("⟦Ἀναστὰς δὲ πρωῒ", s169) == "byte"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("ρχὴ τοῦ εὐαγγελίου", rp11) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Πεπλήρωται ὁ καιρός … εὐαγγελίῳ", rp115) == "byte"
                   and collate("εὐαγγελίῳ … Πεπλήρωται ὁ καιρός", rp115) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("εὐαγγελίου"), rp11) == "accent_stripped"))
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis",
                   web_quote_found("The time is fulfilled, and God's Kingdom is at hand!", [w["web"][(1, 15)]])
                   and web_quote_found("The time is fulfilled … believe in the Good News", [w["web"][(1, 15)]])
                   and not web_quote_found("believe in the Good News … The time is fulfilled", [w["web"][(1, 15)]])
                   and not web_quote_found("", [w["web"][(1, 15)]])
                   and web_quote_found("They went out, and fled from the tomb", [w["web"][(16, 8)]])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "mark_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
