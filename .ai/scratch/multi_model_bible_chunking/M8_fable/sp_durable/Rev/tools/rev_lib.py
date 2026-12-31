#!/usr/bin/env python3
"""Shared library for the Revelation verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B rev_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported 2026-12-09 from Rom/tools/rom_lib.py (f7c1db160697), itself ported from John/tools/john_lib.py, whose
interface follows Dan/tools/dan_lib.py, so a Romans tool can be REBOUND to Revelation rather than rewritten. Changed
from rom_lib: the book constants; the exact, MEASURED exception sets (SBL_ONLY and SBL_SPLIT_REMAINDER are new;
SBL_ABSENT and WEB_EMPTY are kept as names for API parity and are EMPTY); SBL_LAST_VERSE is new, and an sbl:-prefixed
range expands on SBLGNT's numbering; sbl_prints() is true at the SBL-only verse; the RP pilcrow layer carries a verse
that both starts a paragraph and holds mid-verse pilcrows; and every apparatus fact is re-measured on Revelation. The
Greek text functions (nfc, strip_accents, skeleton, is_letter, is_mark, bounded_find, collate_greek, GREEK_RUN) are
greek_lib's own, re-exported unchanged; there is exactly one Greek normalization in the campaign, and it lives in
greek_substrate/tools/greek_lib.py. It is loaded by its exact path and sys.path is never changed, so no
greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity. WEB and RP print the same 404 verses in 22 chapters, verse for verse. SBLGNT
prints 405: every WEB verse at the same ref, plus 12:18 (SBL_ONLY), which WEB and RP do not number. There is no
renumbering of any WEB verse and no title pseudo-verse (../web_greek_verse_check.json, ../web_greek_offset_map.json:
identity_throughout false, ref_offset_zero_throughout true, 2 zones). web_to_greek() and greek_to_web() map the WEB
face to the RP face; they are RANGE-GUARDED and return None outside the book and at 12:18. Whether SBLGNT prints a
verse is sbl_prints(), never assumed: it is true at every WEB verse and at 12:18. web_to_mt, mt_to_web, mt_to_web_all,
MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible tools: "mt" means the RP face here, and every
chapter's rule is "identity" between WEB and RP.

THE 12:18 / 13:1 SPLIT. SBLGNT's 12:18 is "kai [U+2E00]estathe epi ten ammon tes thalasses" ("and he stood on the sand
of the sea"). WEB and RP print that clause at the head of 13:1, in the first person: RP "Kai estathen epi ten ammon tes
thalasses;", WEB "Then I stood[fn] on the sand of the sea", with WEB's footnote "NU reads he stood". SBLGNT's 13:1
therefore opens at "Kai eidon ek tes thalasses" and lacks the clause (SBL_SPLIT_REMAINDER). A web: or rp: citation of
12:18 cites no verse; an sbl: citation of 12:18 is real; an sbl: citation of 13:1 for the standing clause cites the
wrong verse. Where a row places the clause, and how it discloses the other numbering and the person difference, is a
Phase 0 strategy decision; this library carries the facts and settles neither.

REFS. Bare refs are `Rev.C.V`; ranges `Rev.C.V-Rev.C.V`, `Rev.C.V-C.V` or `Rev.C.V-V`. A witness prefix (web:, rp:,
sbl:) may precede a ref and does not change its numbers. A token such as xRev.1.1 or Rev.1 is not a ref. A range is
clamped to real verses on the WEB = RP face, except that an sbl:-prefixed range is clamped on SBLGNT's face
(SBL_LAST_VERSE), so sbl:Rev.12.17-13.1 holds 12:18 and Rev.12.17-13.1 does not.

APPARATUS (../pmarks_Rev.json, every ref WEB = RP numbering):
    RP paragraph starts (pilcrows)   65 verses begin with one, of which 56 are also WEB paragraph starts; 15 MID-VERSE
                                     pilcrows sit in 11 verses: one before "Tade legei" in each of the seven letters
                                     (2:1 2:8 2:12 2:18 3:1 3:7 3:14; 2:1 and 3:1 carry no verse-start pilcrow) and two
                                     in each of 7:5-8 (80 pilcrows over 67 verses in all)
    WEB paragraph starts             128 (128 bare `¶` lines; no `\\m`), plus 13 mid-verse breaks (the `¶ ` lines: 1:17,
                                     the seven letter openings with two in 3:1, 7:14, 10:9, 14:13, 22:20)
    SBLGNT variant-site verses       264 (inline critical signs U+2E00-U+2E03; 542 signs in all; no U+2E04/2E05 and no
                                     double brackets in either Greek witness)
    RP/SBLGNT wording differs        262 verses, after greek_lib.skeleton, over the 404 both print (13:1 among them)
    WEB footnote markers             55 over 49 verses, in pmarks and in load_web_clean() alike
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone.

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs byte for byte. They are not Greek words. At the
byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a sign reaches only
the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits wholly outside a signed
word is unaffected. Quote RP as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../Rev_web_clean.txt carries `[v] N text` lines under `===== REVELATION C =====` headers, `¶` paragraph
lines, poetry continuation lines (` |q1 ` 18, ` |q2 ` 8) and 13 mid-verse `¶ ` continuations. There is no empty
marker line. load_web_clean() folds each continuation into its verse; the result equals greek_lib.load_web()["Rev"]
verse for verse under norm_english, with no exception (WJ_SPACE_VERSES is empty, MEASURED). Check WEB quotes with
web_quote_found over load_web_clean().
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Rev
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Rev"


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
TOTAL_VERSES = sum(LAST_VERSE.values())          # 404

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_LAST_VERSE = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_LAST_VERSE.values())
SBL_LAST_VERSE = {int(c): p["sbl"] for c, p in _check["per_chapter"].items()}   # chapter 12: 18
SBL_TOTAL_VERSES = sum(SBL_LAST_VERSE.values())                                # 405
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": LAST_VERSE[c], "mt_verses": GREEK_LAST_VERSE[c]}
               for c in sorted(LAST_VERSE)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-12-09: greek_lib.load_web() and the staged clean text agree in every Revelation verse. Kept as a name
# for API parity.
WJ_SPACE_VERSES = frozenset()


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_Rev.json").read_text(encoding="utf-8"))
SBL_ONLY = frozenset(_k(r) for r in _pm0["sbl_only_verses"])                     # {(12, 18)}
SBL_SPLIT_REMAINDER = frozenset(_k(r) for r in _pm0["sbl_split_remainder"])      # {(13, 1)}
del _pm0
SBL_ABSENT = frozenset()        # API parity with rom_lib: SBLGNT prints every WEB verse of Revelation
WEB_EMPTY = frozenset()         # API parity with rom_lib: WEB prints no empty marker in Revelation

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Rev\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero in Revelation; range-guarded: None outside the book and at 12:18 (an
    SBLGNT-only verse, not a WEB or RP verse). SBLGNT: see sbl_prints."""
    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero in Revelation; range-guarded."""
    if ch not in GREEK_LAST_VERSE or not (1 <= v <= GREEK_LAST_VERSE[ch]):
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints a verse at this ref: every WEB verse, and 12:18; False outside the book."""
    return ch in SBL_LAST_VERSE and 1 <= v <= SBL_LAST_VERSE[ch]


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in Revelation (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every WEB verse of the book, None outside it (API parity; Revelation has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Rev.13.1', 'Rev.12.17-Rev.13.2', 'Rev.12.17-13.1', 'Rev.22.20-25', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...]. Range ends are CLAMPED to real verses, as in dan_lib: on the WEB = RP face by default, and on
    SBLGNT's face for an sbl:-prefixed token (so sbl:Rev.12.17-13.1 holds 12:18, and Rev.22.20-25 stops at 22:21).
    An explicit last_verse overrides both. [] for a token that is not a Revelation ref. A single token is returned as
    written; web_to_greek() and sbl_prints() say whether it is a verse on each face."""
    m = re.match(r"^(?:(web|rp|sbl):)?Rev\.(\d+)\.(\d+)(?:-(?:Rev\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
    if not m:
        return []
    lv = last_verse or (SBL_LAST_VERSE if m.group(1) == "sbl" else LAST_VERSE)
    c1, v1 = int(m.group(2)), int(m.group(3))
    if m.group(4) is None:
        return [(c1, v1)]
    if m.group(5) is None:
        c2, v2 = c1, int(m.group(4))
    else:
        c2, v2 = int(m.group(4)), int(m.group(5))
    out = []
    for c in range(c1, c2 + 1):
        lo = max(v1 if c == c1 else 1, 1)
        hi = min(v2 if c == c2 else lv.get(c, 0), lv.get(c, 0))
        out.extend((c, v) for v in range(lo, hi + 1))
    return out


def ref(ch: int, v: int) -> str:
    return "Rev.%d.%d" % (ch, v)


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
    """{(c, v): WEB text} from ../Rev_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    A WEB_EMPTY marker line would be skipped (Revelation has none). [fn] markers are KEPT; norm_english() removes
    them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Rev_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== REVELATION "):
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
    substrate; asserted by _selftest). Only 'sbl' has a key at 12:18 (SBL_ONLY)."""
    return {"web": load_web_clean(), "rp": _read_tsv("Rev_rp.txt"), "sbl": _read_tsv("Rev_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Rev.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_Rev.json").read_text(encoding="utf-8"))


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
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Rev.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: Revelation has no separate raw WEB layer here); rp values carry "text"
    and "web" (the offset-zero WEB ref)."""
    web = {f"{BOOK}.{c}.{v}": {"text": t, "clean": t} for (c, v), t in load_web_clean().items()}
    rp = {f"{BOOK}.{c}.{v}": {"text": t, "web": f"{BOOK}.{c}.{v}"} for (c, v), t in _read_tsv(f"{BOOK}_rp.txt").items()}
    return web, rp


def _selftest() -> int:
    """Assert every fact in the module docstring. Exit non-zero on any drift."""
    sys.stdout.reconfigure(encoding="utf-8")
    checks = []
    w = load_witnesses()
    pm = load_pmarks()
    stage = json.loads((SPBOOK / "rev_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]
    sbl_keys = sorted(keys + [(12, 18)])
    letters = ["Rev.2.1", "Rev.2.8", "Rev.2.12", "Rev.2.18", "Rev.3.1", "Rev.3.7", "Rev.3.14"]
    tribes = ["Rev.7.5", "Rev.7.6", "Rev.7.7", "Rev.7.8"]

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("22 chapters; 404 verses on WEB and RP, 405 on SBLGNT",
                   len(LAST_VERSE) == 22 and TOTAL_VERSES == 404 and GREEK_TOTAL_VERSES == 404
                   and SBL_TOTAL_VERSES == 405
                   and len(w["web"]) == len(w["rp"]) == 404 and len(w["sbl"]) == 405))
    checks.append(("SBL_ONLY is exactly 12:18, SBL_SPLIT_REMAINDER exactly 13:1; SBL_ABSENT and WEB_EMPTY are empty",
                   SBL_ONLY == {(12, 18)} and SBL_SPLIT_REMAINDER == {(13, 1)}
                   and SBL_ABSENT == frozenset() and WEB_EMPTY == frozenset()))
    checks.append(("WEB and RP print the same verses; SBLGNT the same plus 12:18; only chapter 12 diverges",
                   all(p["web"] == p["rp"] == LAST_VERSE[int(c)]
                       and p["sbl"] == LAST_VERSE[int(c)] + (1 if int(c) == 12 else 0)
                       for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [12]
                   and [e["ref"] for e in _check["verses_not_in_all_three"]] == ["Rev.12.18"]
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == sbl_keys))
    zones = omap["zones"]
    checks.append(("the offset map is offset zero, not identity, with exactly the 2 MEASURED zones",
                   omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
                   and len(zones) == 2 and all(z["offset"] == 0 for z in zones)
                   and {k(z["ref"]) for z in zones if z["kind"] == "sbl_only_verse"} == SBL_ONLY
                   and {k(z["ref"]) for z in zones if z["kind"] == "sbl_split_remainder"} == SBL_SPLIT_REMAINDER
                   and {z["kind"] for z in zones} == {"sbl_only_verse", "sbl_split_remainder"}))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values())))
    checks.append(("crosswalk round-trips every WEB verse; sbl_prints holds at every WEB verse and at 12:18",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x] for x in keys)
                   and all(sbl_prints(*x) for x in sbl_keys)))
    checks.append(("out-of-range refs and the SBL-only verse return None on the WEB = RP face",
                   web_to_greek(23, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 21) is None
                   and web_to_greek(12, 18) is None and greek_to_web(12, 18) is None
                   and language_of(12, 18) is None and language_of(13, 1) == "Greek"
                   and sbl_prints(12, 18) is True and sbl_prints(12, 19) is False and sbl_prints(23, 1) is False))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(Rev): 405 entries; 404 in WEB and RP; 12:18 in SBLGNT alone; no flags",
                   len(xw) == 405
                   and {k(e["ref"]) for e in xw if e["web"] and e["rp"]} == set(keys)
                   and [e for e in xw if not (e["web"] and e["rp"] and e["sbl"])]
                   == [{"ref": "Rev.12.18", "web": False, "rp": False, "sbl": True}]
                   and all(set(e) == {"ref", "web", "rp", "sbl"} for e in xw)))
    checks.append(("greek_lib.WEB_EMPTY holds no Revelation verse",
                   not {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK}
                   and stage["web"]["empty_verse_markers"] == []))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"][x]) != norm_english(gw[x])}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english in every verse",
                   sorted(gw) == keys and differ == set() == WJ_SPACE_VERSES))
    raw_web = (SPBOOK / "Rev_web_clean.txt").read_text(encoding="utf-8").split("\n")
    empty_lines = [x for x in raw_web if x.startswith("[v] ") and not x[4:].split(" ", 1)[1].replace("[fn]", "").strip()]
    checks.append(("the clean text carries no empty marker line; poetry lines |q1 18 and |q2 8",
                   empty_lines == [] and sum(1 for x in raw_web if x.strip().startswith("|q1")) == 18
                   and sum(1 for x in raw_web if x.strip().startswith("|q2")) == 8))

    # ---- the 12:18 / 13:1 split ----
    checks.append(("SBLGNT 12:18 is the standing clause in the third person; RP 13:1 opens with it in the first "
                   "person; SBLGNT 13:1 opens after it; WEB 13:1 is first person with a footnote",
                   w["sbl"][(12, 18)] == "καὶ ⸀ἐστάθη ἐπὶ τὴν ἄμμον τῆς θαλάσσης."
                   and w["rp"][(13, 1)].startswith("Καὶ ἐστάθην ἐπὶ τὴν ἄμμον τῆς θαλάσσης· καὶ εἶδον")
                   and w["sbl"][(13, 1)].startswith("Καὶ εἶδον ἐκ τῆς θαλάσσης")
                   and w["web"][(13, 1)].startswith("Then I stood[fn] on the sand of the sea.")
                   and (12, 18) not in w["rp"] and (12, 18) not in w["web"]))
    checks.append(("no double brackets in either Greek witness", not any(
        c in t_ for sp in ("rp", "sbl") for t_ in w[sp].values() for c in DOUBLE_BRACKETS)))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid, offs = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"], pm["rp_paragraph_midverse_offsets"]
    checks.append(("RP pilcrows: 65 verse starts (56 also WEB starts); 15 mid-verse in 11 verses (the 7 letters, two "
                   "in each of 7:5-8); 2:1 and 3:1 mid only; 80 over 67 verses",
                   len(starts) == 65 == t["rp_paragraph_starts"]
                   and sorted(mid, key=k) == sorted(letters + tribes, key=k) and t["rp_paragraph_midverse"] == 11
                   and sum(len(o) for o in offs.values()) == 15 == t["rp_paragraph_midverse_sites"]
                   and all(len(offs[r]) == 2 for r in tribes) and all(len(offs[r]) == 1 for r in letters)
                   and all(mid[r] == offs[r][0] for r in mid)
                   and pm["rp_paragraph_midverse_without_start"] == ["Rev.2.1", "Rev.3.1"]
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 56 == t["rp_and_web_agree_on_start"]
                   and len(stage["rp"]["pilcrow_verses"]) == 67
                   and set(stage["rp"]["pilcrow_verses"]) == set(starts) | set(mid)))
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 128 starts (128 bare ¶ lines, no |m); 13 mid-verse sites (the `¶ ` lines)",
                   len(pm["web_paragraph_starts"]) == 128 == t["web_paragraph_starts"] and raw_web.count("¶") == 128
                   and sum(1 for x in raw_web if x.strip() == "|m") == 0
                   and wmid == ["Rev.1.17"] + letters[:5] + ["Rev.3.1"] + letters[5:]
                   + ["Rev.7.14", "Rev.10.9", "Rev.14.13", "Rev.22.20"]
                   and t["web_paragraph_midverse"] == 13
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 13))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla U+2E00-U+2E05: 542 signs over 264 verses (none U+2E04/2E05), as the stage report measured",
                   sum(signs.values()) == 542 and signs["⸄"] == 0 and signs["⸅"] == 0
                   and {"U+%04X" % ord(c): n for c, n in signs.items() if n}
                   == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 264 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 262 verses after skeleton, 13:1 among them",
                   len(diff) == 262 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff
                   and (13, 1) in diff))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"][x]}
    checks.append(("WEB [fn]: 55 over 49 verses in load_web_clean and in pmarks; norm_english removes every one",
                   sum(fn.values()) == 55 and len(fn) == 49 and t["web_footnote_verses"] == 49
                   and pm["web_footnote_verses"] == {"Rev.%d.%d" % x: n for x, n in fn.items()}
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, clamped, sbl face, foreign",
                   expand_ref_token("Rev.13.1") == [(13, 1)]
                   and expand_ref_token("Rev.12.17-Rev.13.2") == [(12, 17), (13, 1), (13, 2)]
                   and expand_ref_token("Rev.12.17-13.1") == [(12, 17), (13, 1)]
                   and expand_ref_token("sbl:Rev.12.17-13.1") == [(12, 17), (12, 18), (13, 1)]
                   and expand_ref_token("rp:Rev.12.16-18") == [(12, 16), (12, 17)]
                   and expand_ref_token("sbl:Rev.12.16-18") == [(12, 16), (12, 17), (12, 18)]
                   and expand_ref_token("Rev.22.20-25") == [(22, 20), (22, 21)]
                   and expand_ref_token("Rev.12.18") == [(12, 18)]
                   and expand_ref_token("Rom.1.1") == [] and expand_ref_token("Rev.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses a ref glued to a word or a dot",
                   [m.group(0) for m in REF.finditer("sbl:Rev.12.18 and Rev.13.1; xRev.1.1 a.Rev.1.1 rp:Rev.2.1")]
                   == ["sbl:Rev.12.18", "Rev.13.1", "rp:Rev.2.1"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp2221, sbl2221, rp18, rp13 = w["rp"][(22, 21)], w["sbl"][(22, 21)], w["rp"][(1, 8)], w["rp"][(1, 3)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp2221, rp2221) == collate_greek(rp2221, rp2221) == "byte"))
    checks.append(("a quote outside SBLGNT's signed words is byte; one across a sign reaches only skeleton; "
                   "RP's longer close at 22:21 is not in SBLGNT",
                   "κυρίου ⸀Ἰησοῦ μετὰ ⸀πάντων" in sbl2221
                   and collate("Ἡ χάρις τοῦ κυρίου", sbl2221) == "byte"
                   and collate("κυρίου Ἰησοῦ", sbl2221) == "skeleton"
                   and collate("τῶν ἁγίων", sbl2221) == "none"
                   and collate("τῶν ἁγίων", rp2221) == "byte"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("ρίου Ἰησοῦ", rp2221) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Ἐγώ εἰμι … ὁ παντοκράτωρ", rp18) == "byte"
                   and collate("ὁ παντοκράτωρ … Ἐγώ εἰμι", rp18) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("ἀναγινώσκων"), rp13) == "accent_stripped"))
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis; no WEB text at 12:18",
                   web_quote_found("Blessed is he who reads", [w["web"][(1, 3)]])
                   and web_quote_found("Blessed is he who reads … the time is near", [w["web"][(1, 3)]])
                   and not web_quote_found("the time is near … Blessed is he who reads", [w["web"][(1, 3)]])
                   and not web_quote_found("", [w["web"][(1, 3)]])
                   and web_quote_found("Then I stood on the sand of the sea", [w["web"][(13, 1)]])
                   and not web_quote_found("he stood", [w["web"].get((12, 18), "")])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "rev_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
