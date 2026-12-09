#!/usr/bin/env python3
"""Shared library for the John verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B john_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported 2026-11-04 from 1Cor/tools/cor_lib.py (8eaa84982d57), whose interface follows Dan/tools/dan_lib.py,
so a 1Cor tool can be REBOUND to John rather than rewritten. Changed from cor_lib: the book constants; identity
numbering is replaced by an exact, MEASURED exception set (SBL_ABSENT, PA_ALTERNATE, sbl_prints()); the WEB fold
admits `|nb` and `|m`; and every apparatus fact is re-measured on John. The Greek text functions (nfc, strip_accents,
skeleton, is_letter, is_mark, bounded_find, collate_greek, GREEK_RUN) are greek_lib's own, re-exported unchanged;
there is exactly one Greek normalization in the campaign, and it lives in greek_substrate/tools/greek_lib.py. It is
loaded by its exact path and sys.path is never changed, so no greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - offset zero, NOT identity. WEB and RP print the same 879 verses in 21 chapters, verse for verse. SBLGNT
prints 878: every one at the same ref, and no 5:4 (SBL_ABSENT). There is no renumbering, split verse or title
pseudo-verse (../web_greek_verse_check.json, ../web_greek_offset_map.json: identity_throughout false,
ref_offset_zero_throughout true, 12 zones). web_to_greek() and greek_to_web() map the WEB face to the RP face; they
are RANGE-GUARDED and return None outside the book. Whether SBLGNT prints a verse is sbl_prints(), never assumed:
an SBL lookup at 5:4 has nothing to compare, and a row spanning 5:4 discloses the absence. web_to_mt, mt_to_web,
mt_to_web_all, MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible tools: "mt" means the RP face
here, and every chapter's rule is "identity" between WEB and RP.

7:53-8:11 (the pericope adulterae). All three witnesses print it. SBLGNT encloses it in double brackets, U+27E6 at
the head of 7:53 and U+27E7 at the end of 8:11; no other verse of either Greek witness carries one. RP prints it in
its running text (staged) and also ships PA.csv, whose wording differs on 11 verses (PA_ALTERNATE: 7:53, 8:1-7,
8:9-11; not 8:8). Which RP text a row quotes, and how a row discloses the contested passage, is a Phase 0 strategy
decision; this library carries the facts and settles neither.

REFS. Bare refs are `John.C.V`; ranges `John.C.V-John.C.V`, `John.C.V-C.V` or `John.C.V-V`. A witness prefix (web:,
rp:, sbl:) may precede a ref and does not change its numbers. 1John, 2John and 3John refs are refused.

APPARATUS (../pmarks_John.json, every ref WEB = RP numbering):
    RP paragraph starts (pilcrows)   72 at verse start, of which 54 are also WEB paragraph starts, plus 3 MID-VERSE
                                     pilcrows (12:36, 18:38, 19:16; character offsets 64, 40, 46)
    WEB paragraph starts             319 (318 `\\p` lines plus the `\\nb` at 8:1), plus 53 mid-verse breaks over 46
                                     verses (52 `¶ ` continuations plus the `\\m` in 19:24)
    SBLGNT variant-site verses       509 (inline critical signs U+2E00-U+2E05; 977 signs in all). The double brackets
                                     are NOT counted as sites (gap G1)
    RP/SBLGNT wording differs        503 verses, after greek_lib.skeleton, over the 878 both print
    WEB footnote markers             46 over 44 verses
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone. The WEB
`\\nb` at 8:1 means "no break" in USFM yet is counted as a start (gap G5, routed to review).

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs and double brackets byte for byte. They are not
Greek words. At the byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a
sign reaches only the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits
wholly inside or wholly outside a signed span is unaffected, and a quotation that starts just after the 7:53 bracket
collates at byte. Quote RP as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../John_web_clean.txt carries `[v] N text` lines under `===== JOHN C =====` headers, `¶` paragraph lines,
poetry continuation lines (` |q1 `, ` |q2 `), one ` |nb ` line with no text (8:1), one ` |m ` continuation (19:24) and
52 mid-verse `¶ ` continuations. load_web_clean() folds each continuation into its verse; the result equals
greek_lib.load_web()["John"] verse for verse under norm_english, except in the 7 WJ_SPACE_VERSES. There the USFM
closes the words of Jesus (`\\wj*`) directly before a `?`, and greek_lib turns the marker into a space ("walk' ?")
where the staged text keeps the print ("walk'?"). Removing that one space makes them equal (gap G6, a greek_lib
question for the Greek lane). Check WEB quotes with web_quote_found over load_web_clean(), not over greek_lib's text.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/John
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "John"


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
TOTAL_VERSES = sum(LAST_VERSE.values())          # 879

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_LAST_VERSE = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_LAST_VERSE.values())
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": LAST_VERSE[c], "mt_verses": GREEK_LAST_VERSE[c]}
               for c in sorted(LAST_VERSE)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-11-04: the verses where greek_lib.load_web() leaves a space at a `\wj*` before punctuation (gap G6).
WJ_SPACE_VERSES = frozenset({(5, 12), (7, 36), (8, 22), (8, 33), (12, 34), (16, 17), (16, 18)})


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_John.json").read_text(encoding="utf-8"))
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])            # {(5, 4)}
PA_ALTERNATE = frozenset(_k(r) for r in _pm0["rp_pa_alternate_verses"])     # 11 of the 12 verses 7:53-8:11, all but 8:8
del _pm0

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?John\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Offset zero in John; range-guarded: None outside the book. SBLGNT: see sbl_prints."""
    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Offset zero in John; range-guarded."""
    if ch not in GREEK_LAST_VERSE or not (1 <= v <= GREEK_LAST_VERSE[ch]):
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints this verse at this ref; False outside the book and at every SBL_ABSENT verse."""
    return web_to_greek(ch, v) is not None and (ch, v) not in SBL_ABSENT


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in John (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every verse of the book, None outside it (API parity; John has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'John.3.16', 'John.1.50-John.2.2', 'John.7.53-8.11', 'John.21.20-25', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...] in WEB = RP numbering (a span over 5:4 includes it; sbl_prints says SBLGNT lacks it). Range ends
    are CLAMPED to real verses, as in dan_lib; [] for a token that is not a John ref."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?John\.(\d+)\.(\d+)(?:-(?:John\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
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
    return "John.%d.%d" % (ch, v)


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
    """{(c, v): WEB text} from ../John_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    [fn] markers are KEPT; norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "John_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== JOHN "):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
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
                out[last] = out[last] + " " + text
    return out


def load_witnesses() -> dict[str, dict[tuple[int, int], str]]:
    """{'web': ..., 'rp': ..., 'sbl': ...}, each {(c, v): text} from the staged Phase-0 files (byte-faithful to the
    substrate; asserted by _selftest). 'sbl' has no key at an SBL_ABSENT verse."""
    return {"web": load_web_clean(), "rp": _read_tsv("John_rp.txt"), "sbl": _read_tsv("John_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_John.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_John.json").read_text(encoding="utf-8"))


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
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "John.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: John has no separate raw WEB layer here); rp values carry "text" and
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
    stage = json.loads((SPBOOK / "john_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]
    sbl_keys = [x for x in keys if x not in SBL_ABSENT]
    pa = {(7, 53)} | {(8, v) for v in (1, 2, 3, 4, 5, 6, 7, 9, 10, 11)}

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("21 chapters; 879 verses on WEB and RP, 878 on SBLGNT",
                   len(LAST_VERSE) == 21 and TOTAL_VERSES == 879 and GREEK_TOTAL_VERSES == 879
                   and len(w["web"]) == len(w["rp"]) == 879 and len(w["sbl"]) == 878))
    checks.append(("SBL_ABSENT is exactly 5:4 and PA_ALTERNATE exactly 7:53, 8:1-7, 8:9-11",
                   SBL_ABSENT == {(5, 4)} and PA_ALTERNATE == pa))
    checks.append(("WEB and RP print the same verses; SBLGNT the same less SBL_ABSENT; only chapter 5 diverges",
                   all(p["web"] == p["rp"] == LAST_VERSE[int(c)]
                       and p["sbl"] == LAST_VERSE[int(c)] - sum(1 for x in SBL_ABSENT if x[0] == int(c))
                       for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [5]
                   and [e["ref"] for e in _check["verses_not_in_all_three"]] == ["John.5.4"]
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == sbl_keys))
    zones = omap["zones"]
    checks.append(("the offset map is offset zero, not identity, with exactly the 12 MEASURED zones",
                   omap["identity_throughout"] is False and omap["ref_offset_zero_throughout"] is True
                   and len(zones) == 12 and all(z["offset"] == 0 for z in zones)
                   and {k(z["ref"]) for z in zones if z["kind"] == "absent_in_sbl"} == SBL_ABSENT
                   and {k(z["ref"]) for z in zones if z["kind"] == "rp_alternate_file_differs"
                        and z["file"] == "PA.csv"} == PA_ALTERNATE
                   and {z["kind"] for z in zones} == {"absent_in_sbl", "rp_alternate_file_differs"}))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values())))
    checks.append(("crosswalk round-trips every verse; sbl_prints is false only at 5:4",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x] for x in keys)
                   and [x for x in keys if not sbl_prints(*x)] == [(5, 4)]))
    checks.append(("out-of-range refs return None",
                   web_to_greek(22, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 52) is None
                   and greek_to_web(21, 26) is None and language_of(21, 26) is None and language_of(13, 1) == "Greek"
                   and sbl_prints(22, 1) is False))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(John): 879 verses, all in WEB and RP, SBLGNT lacking only 5:4, PA.csv flags only",
                   len(xw) == 879 and all(e["web"] and e["rp"] for e in xw)
                   and {k(e["ref"]) for e in xw if not e["sbl"]} == SBL_ABSENT
                   and {k(e["ref"]) for e in xw if e.get("rp_separate_file_differs") == "PA.csv"} == PA_ALTERNATE
                   and all(set(e) <= {"ref", "web", "rp", "sbl", "rp_separate_file_differs"} for e in xw)))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"][x]) != norm_english(gw[x])}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english except the 7 WJ_SPACE_VERSES, "
                   "which equal it once greek_lib's space before punctuation is removed",
                   sorted(gw) == keys and differ == WJ_SPACE_VERSES
                   and all(norm_english(w["web"][x]) == re.sub(r" (?=[?.,;:!])", "", norm_english(gw[x]))
                           for x in differ)
                   and all("' ?" in norm_english(gw[x]) for x in differ)))

    # ---- 7:53-8:11 ----
    sbl_br = {x: (t_.count("⟦"), t_.count("⟧")) for x, t_ in w["sbl"].items() if any(c in t_ for c in DOUBLE_BRACKETS)}
    checks.append(("SBLGNT double brackets: one U+27E6 at the head of 7:53, one U+27E7 at the end of 8:11, none in RP",
                   sbl_br == {(7, 53): (1, 0), (8, 11): (0, 1)} and w["sbl"][(7, 53)].startswith("⟦")
                   and w["sbl"][(8, 11)].rstrip().endswith("⟧")
                   and not any(c in t_ for t_ in w["rp"].values() for c in DOUBLE_BRACKETS)))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    checks.append(("RP pilcrows: 72 at verse start (54 also WEB starts) and 3 mid-verse at the MEASURED offsets",
                   len(starts) == 72 == t["rp_paragraph_starts"]
                   and mid == {"John.12.36": 64, "John.18.38": 40, "John.19.16": 46} and t["rp_paragraph_midverse"] == 3
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 54 == t["rp_and_web_agree_on_start"]
                   and not set(starts) & set(mid)
                   and len(stage["rp"]["pilcrow_verses"]) == 75
                   and set(stage["rp"]["pilcrow_verses"]) == set(starts) | set(mid)))
    raw_web = (SPBOOK / "John_web_clean.txt").read_text(encoding="utf-8").split("\n")
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 319 starts (318 bare ¶ + |nb at 8:1); 53 mid-verse sites over 46 verses (52 `¶ ` + |m 19:24)",
                   len(pm["web_paragraph_starts"]) == 319 == t["web_paragraph_starts"] and raw_web.count("¶") == 318
                   and sum(1 for x in raw_web if x.strip() == "|nb") == 1 and "John.8.1" in pm["web_paragraph_starts"]
                   and len(wmid) == 53 == t["web_paragraph_midverse"] and len(set(wmid)) == 46
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 52
                   and sum(1 for x in raw_web if x.strip().startswith("|m ")) == 1 and "John.19.24" in wmid))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla U+2E00-U+2E05: 977 signs over 509 verses, as the stage report measured",
                   sum(signs.values()) == 977
                   and {"U+%04X" % ord(c): n for c, n in signs.items()} == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 509 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if x in w["sbl"] and skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 503 verses after skeleton, none of them SBL_ABSENT",
                   len(diff) == 503 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff
                   and not diff & SBL_ABSENT))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"][x]}
    checks.append(("WEB [fn] 46 markers over 44 verses, and norm_english removes every one",
                   sum(fn.values()) == 46 and len(fn) == 44 == t["web_footnote_verses"]
                   and {"John.%d.%d" % x: n for x, n in fn.items()} == pm["web_footnote_verses"]
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, prefixed, clamped, foreign",
                   expand_ref_token("John.3.16") == [(3, 16)]
                   and expand_ref_token("John.1.50-John.2.2") == [(1, 50), (1, 51), (2, 1), (2, 2)]
                   and expand_ref_token("John.7.53-8.11") == [(7, 53)] + [(8, v) for v in range(1, 12)]
                   and expand_ref_token("sbl:John.5.3-5") == [(5, 3), (5, 4), (5, 5)]
                   and expand_ref_token("John.21.20-40") == [(21, v) for v in range(20, 26)]
                   and expand_ref_token("1John.1.1") == [] and expand_ref_token("3John.1.1") == []
                   and expand_ref_token("Dan.1.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses 1John/2John/3John, prefixed or not",
                   [m.group(0) for m in REF.finditer("sbl:John.5.4 and John.7.53; 1John.1.1 2John.1.1 3John.1.1 "
                                                     "rp:1John.1.1 xJohn.1.1")]
                   == ["sbl:John.5.4", "John.7.53"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp11, rp118, sbl118, sbl753 = w["rp"][(1, 1)], w["rp"][(1, 18)], w["sbl"][(1, 18)], w["sbl"][(7, 53)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp11, rp11) == collate_greek(rp11, rp11) == "byte"))
    checks.append(("a quote inside an SBLGNT signed span is byte; one across a sign reaches only skeleton; "
                   "the RP reading at 1:18 does not carry it",
                   "⸂μονογενὴς θεὸς⸃" in sbl118
                   and collate("μονογενὴς θεὸς", sbl118) == "byte"
                   and collate("θεὸς ὁ ὢν", sbl118) == "skeleton"
                   and collate("μονογενὴς θεὸς", rp118) == "none"))
    checks.append(("a quote that starts just after the 7:53 double bracket collates at byte, with or without it",
                   collate("καὶ ἐπορεύθη", sbl753) == "byte" and collate("⟦καὶ ἐπορεύθη", sbl753) == "byte"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("ρχῇ ἦν", rp11) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Ἐν ἀρχῇ … θεὸς", rp11) == "byte" and collate("θεὸς … Ἐν ἀρχῇ", rp11) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("λόγος"), rp11) == "accent_stripped"))
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis",
                   web_quote_found("In the beginning was the Word, and the Word was with God", [w["web"][(1, 1)]])
                   and web_quote_found("In the beginning … was God", [w["web"][(1, 1)]])
                   and not web_quote_found("was God … In the beginning", [w["web"][(1, 1)]])
                   and not web_quote_found("", [w["web"][(1, 1)]])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "john_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
