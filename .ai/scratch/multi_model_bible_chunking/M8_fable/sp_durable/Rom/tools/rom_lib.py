#!/usr/bin/env python3
"""Shared library for the Romans verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B rom_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported 2026-12-09 from John/tools/john_lib.py (56fe64e65cd6), itself ported from 1Cor/tools/cor_lib.py, whose
interface follows Dan/tools/dan_lib.py, so a John tool can be REBOUND to Romans rather than rewritten. Changed from
john_lib: the book constants; the exact, MEASURED exception sets (SBL_ABSENT is three verses, WEB_EMPTY is new, there
is no PA_ALTERNATE); load_web_clean() skips a WEB empty marker; WJ_SPACE_VERSES is empty; and every apparatus fact is
re-measured on Romans. The Greek text functions (nfc, strip_accents, skeleton, is_letter, is_mark, bounded_find,
collate_greek, GREEK_RUN) are greek_lib's own, re-exported unchanged; there is exactly one Greek normalization in the
campaign, and it lives in greek_substrate/tools/greek_lib.py. It is loaded by its exact path and sys.path is never
changed, so no greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity. WEB and RP print the same 433 verses in 16 chapters, verse for verse. SBLGNT
prints 430: every one at the same ref, and no 14:24, 14:25 or 14:26 (SBL_ABSENT). There is no renumbering, split
verse or title pseudo-verse (../web_greek_verse_check.json, ../web_greek_offset_map.json: identity_throughout false,
ref_offset_zero_throughout true, 4 zones). web_to_greek() and greek_to_web() map the WEB face to the RP face; they are
RANGE-GUARDED and return None outside the book. Whether SBLGNT prints a verse is sbl_prints(), never assumed: an SBL
lookup at 14:24-26 has nothing to compare, and a row spanning them discloses the absence. web_to_mt, mt_to_web,
mt_to_web_all, MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible tools: "mt" means the RP face
here, and every chapter's rule is "identity" between WEB and RP.

THE DOXOLOGY (14:24-26 on the WEB = RP face). WEB and RP print it after 14:23. The staged SBLGNT text prints it
nowhere: its chapter 14 ends at 14:23 and its chapter 16 at 16:24. WEB also prints an EMPTY verse marker at 16:25,
carrying only a footnote (WEB_EMPTY). No witness prints a 16:25, and none prints a 16:26 or 16:27. 16:25 is not a verse
here: web_to_greek(16, 25) is None, load_web_clean() has no key for it, and a quote or citation against it finds
nothing. Where a row places the doxology, and how it discloses the SBLGNT absence and the other placement, is a
Phase 0 strategy decision; this library carries the facts and settles neither.

REFS. Bare refs are `Rom.C.V`; ranges `Rom.C.V-Rom.C.V`, `Rom.C.V-C.V` or `Rom.C.V-V`. A witness prefix (web:, rp:,
sbl:) may precede a ref and does not change its numbers. A token such as xRom.1.1 or Rom.1 is not a ref.

APPARATUS (../pmarks_Rom.json, every ref WEB = RP numbering):
    RP paragraph starts (pilcrows)   34 at verse start, of which 31 are also WEB paragraph starts, plus 1 MID-VERSE
                                     pilcrow (16:20; character offset 74, before the grace benediction)
    WEB paragraph starts             97 (96 bare `\\p` lines plus the `\\m` with no text before 8:37), plus 1 mid-verse
                                     break (the `¶ ` continuation in 16:20)
    SBLGNT variant-site verses       163 (inline critical signs U+2E00-U+2E03; 282 signs in all; no U+2E04/2E05 and no
                                     double brackets in either Greek witness)
    RP/SBLGNT wording differs        166 verses, after greek_lib.skeleton, over the 430 both print
    WEB footnote markers             19 over 19 verses in pmarks, one of them the empty 16:25 marker; 18 over 18 verses
                                     in load_web_clean(), which skips that marker
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone. The WEB
`\\m` before 8:37 is a margin continuation after the 8:36 quotation, yet pmarks counts it as a start (gap G5, routed
to review, as John's `\\nb` was).

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs byte for byte. They are not Greek words. At the
byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a sign reaches only
the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits wholly inside or wholly
outside a signed span is unaffected. Quote RP as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../Rom_web_clean.txt carries `[v] N text` lines under `===== ROMANS C =====` headers, `¶` paragraph lines,
poetry continuation lines (` |q1 `, ` |q2 `), one ` |m ` line with no text (before 8:37), one mid-verse `¶ `
continuation (16:20) and one empty marker line `[v] 25 [fn]` in chapter 16. load_web_clean() folds each continuation
into its verse and skips the empty marker; the result equals greek_lib.load_web()["Rom"] verse for verse under
norm_english, with no exception (WJ_SPACE_VERSES is empty: Romans has no `\\wj*` before punctuation). Check WEB quotes
with web_quote_found over load_web_clean().
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Rom
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Rom"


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
TOTAL_VERSES = sum(LAST_VERSE.values())          # 433

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_LAST_VERSE = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_LAST_VERSE.values())
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": LAST_VERSE[c], "mt_verses": GREEK_LAST_VERSE[c]}
               for c in sorted(LAST_VERSE)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-12-09: greek_lib.load_web() and the staged clean text agree in every Romans verse (John's gap G6 has
# no Romans site). Kept as a name for API parity.
WJ_SPACE_VERSES = frozenset()


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_Rom.json").read_text(encoding="utf-8"))
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])            # {(14, 24), (14, 25), (14, 26)}
WEB_EMPTY = frozenset(_k(r) for r in _pm0["web_empty_verse_markers"])       # {(16, 25)}: a marker, not a verse
del _pm0

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Rom\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero in Romans; range-guarded: None outside the book and at 16:25 (an empty
    WEB marker, not a verse). SBLGNT: see sbl_prints."""
    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero in Romans; range-guarded."""
    if ch not in GREEK_LAST_VERSE or not (1 <= v <= GREEK_LAST_VERSE[ch]):
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints this verse at this ref; False outside the book and at every SBL_ABSENT verse."""
    return web_to_greek(ch, v) is not None and (ch, v) not in SBL_ABSENT


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in Romans (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every verse of the book, None outside it (API parity; Romans has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Rom.3.28', 'Rom.1.32-Rom.2.2', 'Rom.14.23-15.2', 'Rom.16.20-27', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...] in WEB = RP numbering (a span over 14:24-26 includes them; sbl_prints says SBLGNT lacks them).
    Range ends are CLAMPED to real verses, as in dan_lib (so 16:20-27 stops at 16:24); [] for a token that is not a
    Romans ref. A single token is returned as written; web_to_greek() says whether it is a verse."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?Rom\.(\d+)\.(\d+)(?:-(?:Rom\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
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
    return "Rom.%d.%d" % (ch, v)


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
    """{(c, v): WEB text} from ../Rom_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    A WEB_EMPTY marker line is skipped: it opens no verse and takes no continuation (one following it would be a
    defect and raises). [fn] markers are KEPT; norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Rom_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== ROMANS "):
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
    substrate; asserted by _selftest). 'sbl' has no key at an SBL_ABSENT verse; no witness has a key at WEB_EMPTY."""
    return {"web": load_web_clean(), "rp": _read_tsv("Rom_rp.txt"), "sbl": _read_tsv("Rom_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Rom.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_Rom.json").read_text(encoding="utf-8"))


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
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Rom.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: Romans has no separate raw WEB layer here); rp values carry "text" and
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
    stage = json.loads((SPBOOK / "rom_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]
    sbl_keys = [x for x in keys if x not in SBL_ABSENT]
    doxology = {(14, 24), (14, 25), (14, 26)}

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("16 chapters; 433 verses on WEB and RP, 430 on SBLGNT",
                   len(LAST_VERSE) == 16 and TOTAL_VERSES == 433 and GREEK_TOTAL_VERSES == 433
                   and len(w["web"]) == len(w["rp"]) == 433 and len(w["sbl"]) == 430))
    checks.append(("SBL_ABSENT is exactly 14:24-26 and WEB_EMPTY exactly 16:25",
                   SBL_ABSENT == doxology and WEB_EMPTY == {(16, 25)}))
    checks.append(("WEB and RP print the same verses; SBLGNT the same less SBL_ABSENT; only chapter 14 diverges",
                   all(p["web"] == p["rp"] == LAST_VERSE[int(c)]
                       and p["sbl"] == LAST_VERSE[int(c)] - sum(1 for x in SBL_ABSENT if x[0] == int(c))
                       for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [14]
                   and [e["ref"] for e in _check["verses_not_in_all_three"]]
                   == ["Rom.14.24", "Rom.14.25", "Rom.14.26", "Rom.16.25"]
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == sbl_keys))
    zones = omap["zones"]
    checks.append(("the offset map is offset zero, not identity, with exactly the 4 MEASURED zones",
                   omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
                   and len(zones) == 4 and all(z["offset"] == 0 for z in zones)
                   and {k(z["ref"]) for z in zones if z["kind"] == "absent_in_sbl"} == SBL_ABSENT
                   and {k(z["ref"]) for z in zones if z["kind"] == "web_empty_marker"} == WEB_EMPTY
                   and {z["kind"] for z in zones} == {"absent_in_sbl", "web_empty_marker"}))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values())))
    checks.append(("crosswalk round-trips every verse; sbl_prints is false only at 14:24-26",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x] for x in keys)
                   and {x for x in keys if not sbl_prints(*x)} == doxology))
    checks.append(("out-of-range refs and the empty marker return None",
                   web_to_greek(17, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 33) is None
                   and web_to_greek(16, 25) is None and web_to_greek(16, 27) is None and greek_to_web(16, 25) is None
                   and language_of(16, 25) is None and language_of(13, 1) == "Greek"
                   and sbl_prints(16, 25) is False and sbl_prints(17, 1) is False and sbl_prints(14, 23) is True))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(Rom): 434 entries; 433 in WEB and RP; SBLGNT lacking only 14:24-26; "
                   "one web_empty_marker entry at 16:25 printed by none",
                   len(xw) == 434
                   and {k(e["ref"]) for e in xw if e["web"] and e["rp"]} == set(keys)
                   and {k(e["ref"]) for e in xw if e["web"] and not e["sbl"]} == SBL_ABSENT
                   and [e for e in xw if e.get("web_empty_marker")]
                   == [{"ref": "Rom.16.25", "web": False, "rp": False, "sbl": False, "web_empty_marker": True}]
                   and all(set(e) <= {"ref", "web", "rp", "sbl", "web_empty_marker"} for e in xw)))
    checks.append(("greek_lib.WEB_EMPTY holds Rom 16:25 and no other Romans verse",
                   {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK} == {(16, 25)}))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"][x]) != norm_english(gw[x])}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english in every verse",
                   sorted(gw) == keys and differ == set() == WJ_SPACE_VERSES))
    raw_web = (SPBOOK / "Rom_web_clean.txt").read_text(encoding="utf-8").split("\n")
    empty_lines = [x for x in raw_web if x.startswith("[v] ") and not x[4:].split(" ", 1)[1].replace("[fn]", "").strip()]
    checks.append(("the clean text carries exactly one empty marker line, `[v] 25 [fn]`, and load_web_clean skips it",
                   empty_lines == ["[v] 25 [fn]"] and (16, 25) not in w["web"]
                   and stage["web"]["empty_verse_markers"] == ["Rom.16.25"]))

    # ---- the doxology ----
    checks.append(("RP prints 14:24-26 and SBLGNT ends chapter 14 at 14:23 and chapter 16 at 16:24",
                   all(x in w["rp"] and x in w["web"] and x not in w["sbl"] for x in doxology)
                   and max(v for c, v in w["sbl"] if c == 14) == 23 and max(v for c, v in w["sbl"] if c == 16) == 24
                   and w["rp"][(14, 24)].startswith("Τῷ δὲ δυναμένῳ")
                   and not any("δυναμένῳ" in t_ for t_ in w["sbl"].values())))
    checks.append(("no double brackets in either Greek witness", not any(
        c in t_ for sp in ("rp", "sbl") for t_ in w[sp].values() for c in DOUBLE_BRACKETS)))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    checks.append(("RP pilcrows: 34 at verse start (31 also WEB starts) and 1 mid-verse at 16:20, offset 74",
                   len(starts) == 34 == t["rp_paragraph_starts"]
                   and mid == {"Rom.16.20": 74} and t["rp_paragraph_midverse"] == 1
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 31 == t["rp_and_web_agree_on_start"]
                   and not set(starts) & set(mid)
                   and len(stage["rp"]["pilcrow_verses"]) == 35
                   and set(stage["rp"]["pilcrow_verses"]) == set(starts) | set(mid)))
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 97 starts (96 bare ¶ + the |m before 8:37); 1 mid-verse site (the `¶ ` in 16:20)",
                   len(pm["web_paragraph_starts"]) == 97 == t["web_paragraph_starts"] and raw_web.count("¶") == 96
                   and sum(1 for x in raw_web if x.strip() == "|m") == 1 and "Rom.8.37" in pm["web_paragraph_starts"]
                   and wmid == ["Rom.16.20"] and t["web_paragraph_midverse"] == 1
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 1))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla U+2E00-U+2E05: 282 signs over 163 verses (none U+2E04/2E05), as the stage report measured",
                   sum(signs.values()) == 282 and signs["⸄"] == 0 and signs["⸅"] == 0
                   and {"U+%04X" % ord(c): n for c, n in signs.items() if n}
                   == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 163 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if x in w["sbl"] and skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 166 verses after skeleton, none of them SBL_ABSENT",
                   len(diff) == 166 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff
                   and not diff & SBL_ABSENT))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"][x]}
    checks.append(("WEB [fn]: pmarks 19 over 19 verses incl. the 16:25 marker; load_web_clean 18 over 18; "
                   "norm_english removes every one",
                   sum(fn.values()) == 18 and len(fn) == 18 and t["web_footnote_verses"] == 19
                   and pm["web_footnote_verses"] == dict({"Rom.%d.%d" % x: n for x, n in fn.items()}, **{"Rom.16.25": 1})
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, prefixed, clamped, foreign",
                   expand_ref_token("Rom.3.28") == [(3, 28)]
                   and expand_ref_token("Rom.1.32-Rom.2.2") == [(1, 32), (2, 1), (2, 2)]
                   and expand_ref_token("Rom.14.23-15.2") == [(14, 23), (14, 24), (14, 25), (14, 26), (15, 1), (15, 2)]
                   and expand_ref_token("sbl:Rom.14.22-26") == [(14, v) for v in range(22, 27)]
                   and expand_ref_token("Rom.16.20-27") == [(16, v) for v in range(20, 25)]
                   and expand_ref_token("Dan.1.1") == [] and expand_ref_token("Rom.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses a ref glued to a word or a dot",
                   [m.group(0) for m in REF.finditer("sbl:Rom.14.24 and Rom.3.28; xRom.1.1 a.Rom.1.1 rp:Rom.16.20")]
                   == ["sbl:Rom.14.24", "Rom.3.28", "rp:Rom.16.20"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp11, sbl11, rp117 = w["rp"][(1, 1)], w["sbl"][(1, 1)], w["rp"][(1, 17)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp11, rp11) == collate_greek(rp11, rp11) == "byte"))
    checks.append(("a quote inside an SBLGNT signed span is byte; one across a sign reaches only skeleton; "
                   "the RP reading at 1:1 does not carry it",
                   "⸂Χριστοῦ Ἰησοῦ⸃" in sbl11
                   and collate("Χριστοῦ Ἰησοῦ", sbl11) == "byte"
                   and collate("δοῦλος Χριστοῦ", sbl11) == "skeleton"
                   and collate("Χριστοῦ Ἰησοῦ", rp11) == "none"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("ῦλος Ἰησοῦ", rp11) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Δικαιοσύνη γὰρ … ζήσεται", rp117) == "byte"
                   and collate("ζήσεται … Δικαιοσύνη γὰρ", rp117) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("ἀπόστολος"), rp11) == "accent_stripped"))
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis; the empty marker finds nothing",
                   web_quote_found("For I am not ashamed of the Good News of Christ", [w["web"][(1, 16)]])
                   and web_quote_found("For I am not ashamed … for salvation", [w["web"][(1, 16)]])
                   and not web_quote_found("for salvation … For I am not ashamed", [w["web"][(1, 16)]])
                   and not web_quote_found("", [w["web"][(1, 16)]])
                   and not web_quote_found("TR places", [w["web"].get((16, 25), "")])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "rom_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
