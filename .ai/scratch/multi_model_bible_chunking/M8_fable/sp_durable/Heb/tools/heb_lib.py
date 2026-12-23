#!/usr/bin/env python3
"""Shared library for the Hebrews verification toolkit (Tier-0, deterministic). Orchestrator-written; PROTECTED.

Every agent brief points here. USE these tools; do NOT rebuild them.

EVERY FACT IN THIS DOCSTRING IS ASSERTED BY _selftest() BELOW against the staged Phase-0 artifacts and the Greek
substrate. Run `python -B heb_lib.py`: it exits non-zero if any statement here has drifted from the data.

LINEAGE. Ported 2026-12-09 from Rom/tools/rom_lib.py (f7c1db160697), itself ported from John/tools/john_lib.py and
1Cor/tools/cor_lib.py, whose interface follows Dan/tools/dan_lib.py, so a Romans tool can be REBOUND to Hebrews rather
than rewritten. Changed from rom_lib: the book constants; the exception sets (SBL_ABSENT and WEB_EMPTY are both EMPTY in
Hebrews, MEASURED, and kept as names for API parity); the doxology facts removed; the 1:1/1:2 verse-seam fact added;
and every apparatus fact re-measured on Hebrews. The Greek text functions (nfc, strip_accents, skeleton, is_letter,
is_mark, bounded_find, collate_greek, GREEK_RUN) are greek_lib's own, re-exported unchanged; there is exactly one Greek
normalization in the campaign, and it lives in greek_substrate/tools/greek_lib.py. It is loaded by its exact path and
sys.path is never changed, so no greek_substrate tool can shadow a book tool.

WITNESSES (OW-31): Byzantine Robinson-Pierpont (rp) is PRIMARY, SBLGNT (sbl) is SECONDARY, WEB is the English face.
Swete's LXX is reference-only and is never loaded here.

NUMBERING - identity. WEB, RP and SBLGNT print the same 303 verses in 13 chapters, verse for verse; there is no
renumbering, split verse, title pseudo-verse, absent verse or empty marker (../web_greek_verse_check.json,
../web_greek_offset_map.json: identity_throughout true, no zones). web_to_greek() and greek_to_web() map the WEB face to
the RP face; they are RANGE-GUARDED and return None outside the book. sbl_prints() is true for every verse of the book.
web_to_mt, mt_to_web, mt_to_web_all, MT_LAST_VERSE and PSALM_RULES exist for API parity with the Hebrew Bible tools:
"mt" means the RP face here, and every chapter's rule is "identity" between WEB and RP.

THE 1:1/1:2 VERSE SEAM. The refs agree, but the witnesses allocate words across this seam differently: SBLGNT ends 1:1
at the word before RP's last nine skeleton words of 1:1, and opens its 1:2 with those nine words. A row boundary at
1:1|1:2 would therefore cut different Greek in RP and SBLGNT. The device-inventory lane measured all 302 seams
exhaustively (heb_device_inventory.json gaps.G3): three allocation seams, 1:1|1:2 (9 words), 3:9|3:10 (ἔτη, with the
spelling variant τεσσαράκοντα/τεσσεράκοντα) and 12:22|12:23 (πανηγύρει, which SBLGNT ends 12:22 with); 7:21|7:22 is an
alignment tie, not a move. Quote RP as the primary.

REFS. Bare refs are `Heb.C.V`; ranges `Heb.C.V-Heb.C.V`, `Heb.C.V-C.V` or `Heb.C.V-V`. A witness prefix (web:, rp:,
sbl:) may precede a ref and does not change its numbers. A token such as xHeb.1.1 or Heb.1 is not a ref.

APPARATUS (../pmarks_Heb.json, every ref WEB = RP = SBLGNT numbering):
    RP paragraph starts (pilcrows)   23, all at verse start, all 23 also WEB paragraph starts; no mid-verse pilcrow
    WEB paragraph starts             83 (83 bare `\\p` lines), plus 3 mid-verse breaks: the `\\m` continuation in 1:5
                                     and the `\\p` continuations with text in 2:8 and 10:16
    SBLGNT variant-site verses       115 (inline critical signs: U+2E00 117, U+2E02 33, U+2E03 33; 183 in all; no
                                     U+2E01/2E04/2E05 and no double brackets in either Greek witness)
    RP/SBLGNT wording differs        119 verses, after greek_lib.skeleton, over the 303 both print
    WEB footnote markers             11 over 11 verses, in pmarks and in load_web_clean() alike
Edition paragraphing is evidence, never a driver; a variant site is disclosed, never argued from alone. The three WEB
mid-verse breaks sit inside or after Old Testament quotations (gap G1, routed to the device-inventory lane).

SBLGNT SIGLA. The staged SBLGNT text keeps its inline critical signs byte for byte. They are not Greek words. At the
byte, nfc and accent_stripped tiers they stay in the haystack, so a quotation that runs ACROSS a sign reaches only
the skeleton tier against SBLGNT (skeleton turns the signs into spaces). A quotation that sits wholly inside or wholly
outside a signed span is unaffected. Quote RP as the primary; quote SBLGNT with its signs, or claim skeleton.

WEB TEXT. ../Heb_web_clean.txt carries `[v] N text` lines under `===== HEBREWS C =====` headers, 83 `¶` paragraph
lines, poetry continuation lines (` |q1 ` 38, ` |q2 ` 50), one ` |m ` continuation with text (1:5), two mid-verse `¶ `
continuations (2:8, 10:16) and no empty marker line. load_web_clean() folds each continuation into its verse; the result
equals greek_lib.load_web()["Heb"] verse for verse under norm_english, with no exception (WJ_SPACE_VERSES is empty: the
Hebrews member carries no `\\wj`). Check WEB quotes with web_quote_found over load_web_clean().
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
SPBOOK = TOOLS.parent                       # SP/Heb
SP = SPBOOK.parent                          # sp_durable
GREEK_TOOLS = SP.parent / "greek_substrate" / "tools"
BOOK = "Heb"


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
TOTAL_VERSES = sum(LAST_VERSE.values())          # 303

_check = json.loads((SPBOOK / "web_greek_verse_check.json").read_text(encoding="utf-8"))
GREEK_LAST_VERSE = {int(c): p["rp"] for c, p in _check["per_chapter"].items()}
GREEK_TOTAL_VERSES = sum(GREEK_LAST_VERSE.values())
MT_LAST_VERSE = GREEK_LAST_VERSE                 # API parity: the RP face
MT_TOTAL_VERSES = GREEK_TOTAL_VERSES
PSALM_RULES = {c: {"rule": "identity", "web_verses": LAST_VERSE[c], "mt_verses": GREEK_LAST_VERSE[c]}
               for c in sorted(LAST_VERSE)}
SPLIT_MT = None
SPLIT_WEB: list = []
# MEASURED 2026-12-09: greek_lib.load_web() and the staged clean text agree in every Hebrews verse (the member has no
# \wj). Kept as a name for API parity.
WJ_SPACE_VERSES = frozenset()


def _k(r: str) -> tuple[int, int]:
    _, c, v = r.split(".")
    return (int(c), int(v))


_pm0 = json.loads((SPBOOK / "pmarks_Heb.json").read_text(encoding="utf-8"))
SBL_ABSENT = frozenset(_k(r) for r in _pm0["sbl_absent_verses"])            # empty in Hebrews (MEASURED); API parity
WEB_EMPTY = frozenset(_k(r) for r in _pm0["web_empty_verse_markers"])       # empty in Hebrews (MEASURED); API parity
del _pm0

REF = re.compile(r"(?<![\w.])(?:(web|rp|sbl):)?Heb\.(\d+)\.(\d+)\b")
SIGLA = "⸀⸁⸂⸃⸄⸅"
DOUBLE_BRACKETS = "⟦⟧"
SPACES = ("web", "rp", "sbl")


def web_to_greek(ch: int, v: int) -> tuple[int, int] | None:
    """WEB (ch, v) -> RP (ch, v). Identity in Hebrews; range-guarded: None outside the book. SBLGNT: see
    sbl_prints."""
    if ch not in LAST_VERSE or not (1 <= v <= LAST_VERSE[ch]):
        return None
    return (ch, v)


def greek_to_web(ch: int, v: int) -> tuple[int, int] | None:
    """RP (ch, v) -> WEB (ch, v). Identity in Hebrews; range-guarded."""
    if ch not in GREEK_LAST_VERSE or not (1 <= v <= GREEK_LAST_VERSE[ch]):
        return None
    return (ch, v)


def sbl_prints(ch: int, v: int) -> bool:
    """True when SBLGNT prints this verse at this ref; False outside the book (SBL_ABSENT is empty in Hebrews)."""
    return web_to_greek(ch, v) is not None and (ch, v) not in SBL_ABSENT


web_to_mt = web_to_greek                         # API parity with the Hebrew Bible tools
mt_to_web = greek_to_web


def mt_to_web_all(ch: int, v: int) -> list[tuple[int, int]]:
    """Every WEB verse an RP verse maps to: exactly one everywhere in Hebrews (API parity)."""
    w = greek_to_web(ch, v)
    return [w] if w else []


def language_of(ch: int, v: int) -> str:
    """'Greek' for every verse of the book, None outside it (API parity; Hebrews has no language zone)."""
    return "Greek" if web_to_greek(ch, v) else None


def bounded_in(needle: str, hay: str, marks: bool = True) -> bool:
    return bounded_find(hay, needle, 0, marks) != -1


def collate(quoted: str, source_text: str) -> str:
    """greek_lib.collate_greek, unchanged: 'byte' | 'nfc' | 'accent_stripped' | 'skeleton' | 'none'. Ellipsis-aware,
    fragments in order, word-bounded. Against SBLGNT read the SIGLA note in the module docstring."""
    return collate_greek(quoted, source_text)


def expand_ref_token(tok: str, last_verse: dict[int, int] | None = None) -> list[tuple[int, int]]:
    """'Heb.4.14', 'Heb.4.16-Heb.5.2', 'Heb.4.15-5.2', 'Heb.13.20-27', each optionally prefixed web:/rp:/sbl:
    -> [(c, v), ...] in WEB = RP = SBLGNT numbering.
    Range ends are CLAMPED to real verses, as in dan_lib (so 13:20-27 stops at 13:25); [] for a token that is not a
    Hebrews ref. A single token is returned as written; web_to_greek() says whether it is a verse."""
    lv = last_verse or LAST_VERSE
    m = re.match(r"^(?:(?:web|rp|sbl):)?Heb\.(\d+)\.(\d+)(?:-(?:Heb\.)?(\d+)(?:\.(\d+))?)?$", tok.strip())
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
    return "Heb.%d.%d" % (ch, v)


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
    """{(c, v): WEB text} from ../Heb_web_clean.txt, continuation lines folded into their verse with one space and
    their markers (`|q1`, `|q2`, `|nb`, `|m`, a leading `¶ `) removed; a marker line with no text adds nothing.
    A WEB_EMPTY marker line (none in Hebrews) is skipped: it opens no verse and takes no continuation (one following it would be a
    defect and raises). [fn] markers are KEPT; norm_english() removes them."""
    out, ch, last = {}, None, None
    for line in (SPBOOK / "Heb_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        if line.startswith("===== HEBREWS "):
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
    substrate; asserted by _selftest). Both exception sets are empty in Hebrews: every witness has every key."""
    return {"web": load_web_clean(), "rp": _read_tsv("Heb_rp.txt"), "sbl": _read_tsv("Heb_sbl.txt")}


def load_pmarks() -> dict:
    """../pmarks_Heb.json as stored. Every key is a WEB ref, which is also the RP ref."""
    return json.loads((SPBOOK / "pmarks_Heb.json").read_text(encoding="utf-8"))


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
    """API parity with dan_lib.load_verse_maps: (web, rp), each keyed "Heb.C.V". web values carry "text" and
    "clean" (both the load_web_clean() text: Hebrews has no separate raw WEB layer here); rp values carry "text" and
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
    stage = json.loads((SPBOOK / "heb_stage_report.json").read_text(encoding="utf-8"))
    omap = json.loads((SPBOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
    keys = [(c, v) for c in sorted(LAST_VERSE) for v in range(1, LAST_VERSE[c] + 1)]

    def k(r):
        return tuple(int(x) for x in r.split(".")[1:])

    # ---- staged bytes and numbering ----
    checks.append(("staged outputs match the stage report's digests",
                   all(hashlib.sha256((SPBOOK / n).read_bytes()).hexdigest() == o["sha256"]
                       for n, o in stage["outputs"].items())))
    checks.append(("13 chapters; 303 verses on WEB, RP and SBLGNT",
                   len(LAST_VERSE) == 13 and TOTAL_VERSES == 303 and GREEK_TOTAL_VERSES == 303
                   and len(w["web"]) == len(w["rp"]) == len(w["sbl"]) == 303))
    checks.append(("SBL_ABSENT and WEB_EMPTY are both empty", SBL_ABSENT == frozenset() and WEB_EMPTY == frozenset()))
    checks.append(("WEB, RP and SBLGNT print the same verses in every chapter; no chapter diverges",
                   all(p["web"] == p["rp"] == p["sbl"] == LAST_VERSE[int(c)] for c, p in _check["per_chapter"].items())
                   and _check["divergent_chapters"] == [] and _check["verses_not_in_all_three"] == []
                   and _check["crosswalk_flags"] == []
                   and sorted(w["web"]) == keys and sorted(w["rp"]) == keys and sorted(w["sbl"]) == keys))
    checks.append(("the offset map is identity with no zones",
                   omap["identity_throughout"] is True and omap["ref_offset_zero_throughout"] is True
                   and omap["zones"] == []))
    checks.append(("every chapter's rule is identity (WEB to RP)",
                   all(r["rule"] == "identity" for r in PSALM_RULES.values())))
    checks.append(("crosswalk round-trips every verse; sbl_prints is true for every verse",
                   all(web_to_greek(*x) == x and greek_to_web(*x) == x and mt_to_web_all(*x) == [x]
                       and sbl_prints(*x) for x in keys)))
    checks.append(("out-of-range refs return None",
                   web_to_greek(14, 1) is None and web_to_greek(1, 0) is None and web_to_greek(1, 15) is None
                   and web_to_greek(13, 26) is None and greek_to_web(13, 26) is None
                   and language_of(13, 26) is None and language_of(13, 1) == "Greek"
                   and sbl_prints(13, 26) is False and sbl_prints(14, 1) is False and sbl_prints(13, 25) is True))
    xw = g.crosswalk(BOOK)
    checks.append(("greek_lib.crosswalk(Heb): 303 entries, each printed by all three, none flagged",
                   len(xw) == 303 and {k(e["ref"]) for e in xw} == set(keys)
                   and all(e["web"] and e["rp"] and e["sbl"] for e in xw)
                   and all(set(e) == {"ref", "web", "rp", "sbl"} for e in xw)))
    checks.append(("greek_lib.WEB_EMPTY holds no Hebrews verse",
                   {(c, v) for b, c, v in g.WEB_EMPTY if b == BOOK} == set()))
    checks.append(("staged RP equals greek_lib.load_rp() byte for byte", w["rp"] == g.load_rp()[BOOK]))
    checks.append(("staged SBLGNT equals greek_lib.load_sbl() byte for byte (empty entries excluded)",
                   w["sbl"] == {x: t_ for x, t_ in g.load_sbl()[BOOK].items() if t_}))
    gw = g.load_web()[BOOK]
    differ = {x for x in keys if norm_english(w["web"].get(x, "")) != norm_english(gw.get(x, ""))}
    checks.append(("load_web_clean() equals greek_lib.load_web() under norm_english in every verse",
                   sorted(gw) == keys and differ == set() == WJ_SPACE_VERSES))
    raw_web = (SPBOOK / "Heb_web_clean.txt").read_text(encoding="utf-8").split("\n")
    empty_lines = [x for x in raw_web if x.startswith("[v] ") and not x[4:].split(" ", 1)[1].replace("[fn]", "").strip()]
    checks.append(("the clean text carries no empty marker line", empty_lines == []
                   and stage["web"]["empty_verse_markers"] == []))

    # ---- the 1:1/1:2 seam ----
    s = {sp: [skeleton(w[sp][(1, 1)]).split(), skeleton(w[sp][(1, 2)]).split()] for sp in ("rp", "sbl")}
    n_rp, n_sbl = len(s["rp"][0]), len(s["sbl"][0])
    checks.append(("SBLGNT 1:1 is RP 1:1 less its last nine skeleton words, which open SBLGNT 1:2",
                   n_rp - n_sbl == 9 and s["sbl"][0] == s["rp"][0][:n_sbl]
                   and s["sbl"][1][:9] == s["rp"][0][n_sbl:]))
    # the docstring's other two allocation seams, and the device inventory's measured list (lane D, gaps.G3)
    sk = lambda sp, c, v: skeleton(w[sp][(c, v)]).split()
    ete, pan = skeleton("\u1f14\u03c4\u03b7"), skeleton("\u03c0\u03b1\u03bd\u03b7\u03b3\u03cd\u03c1\u03b5\u03b9")
    checks.append(("3:9|3:10: RP ends 3:9 with the word SBLGNT opens 3:10 with (second word, after the numeral)",
                   sk("rp", 3, 9)[-1] == ete == sk("sbl", 3, 10)[1] and ete not in sk("sbl", 3, 9)
                   and ete not in sk("rp", 3, 10)))
    checks.append(("12:22|12:23: SBLGNT ends 12:22 with the word RP opens 12:23 with",
                   sk("sbl", 12, 22)[-1] == pan == sk("rp", 12, 23)[0] and pan not in sk("rp", 12, 22)
                   and pan not in sk("sbl", 12, 23)))
    dinv = json.loads((SPBOOK / "heb_device_inventory.json").read_text(encoding="utf-8"))
    checks.append(("heb_device_inventory.json lists exactly three allocation seams",
                   dinv["totals"]["allocation_seams"] == ["1:1|1:2", "3:9|3:10", "12:22|12:23"]))
    checks.append(("no double brackets in either Greek witness", not any(
        c in t_ for sp in ("rp", "sbl") for t_ in w[sp].values() for c in DOUBLE_BRACKETS)))

    # ---- apparatus ----
    t = pm["tally"]
    starts, mid = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
    checks.append(("RP pilcrows: 23 at verse start, all 23 also WEB starts, none mid-verse",
                   len(starts) == 23 == t["rp_paragraph_starts"]
                   and mid == {} and t["rp_paragraph_midverse"] == 0
                   and len(set(starts) & set(pm["web_paragraph_starts"])) == 23 == t["rp_and_web_agree_on_start"]
                   and len(stage["rp"]["pilcrow_verses"]) == 23 and set(stage["rp"]["pilcrow_verses"]) == set(starts)))
    wmid = pm["web_paragraph_midverse"]
    checks.append(("WEB 83 starts (83 bare ¶); 3 mid-verse sites (|m in 1:5, `¶ ` in 2:8 and 10:16); |q1 38, |q2 50",
                   len(pm["web_paragraph_starts"]) == 83 == t["web_paragraph_starts"] and raw_web.count("¶") == 83
                   and wmid == ["Heb.1.5", "Heb.2.8", "Heb.10.16"] and t["web_paragraph_midverse"] == 3
                   and sum(1 for x in raw_web if x.startswith("¶ ")) == 2
                   and sum(1 for x in raw_web if x.strip().startswith("|m ")) == 1
                   and sum(1 for x in raw_web if x.strip().startswith("|q1")) == 38
                   and sum(1 for x in raw_web if x.strip().startswith("|q2")) == 50))
    signs = {c: sum(t_.count(c) for t_ in w["sbl"].values()) for c in SIGLA}
    carrying = {x for x, t_ in w["sbl"].items() if any(c in t_ for c in SIGLA)}
    checks.append(("SBLGNT sigla: 183 signs over 115 verses (U+2E00 117, U+2E02 33, U+2E03 33), as the stage report measured",
                   sum(signs.values()) == 183 and signs["⸁"] == 0 and signs["⸄"] == 0 and signs["⸅"] == 0
                   and {"U+%04X" % ord(c): n for c, n in signs.items() if n}
                   == stage["sbl"]["apparatus_sigla_MEASURED"]["chars"]
                   and len(carrying) == 115 == len(pm["sbl_variant_sites"]) == t["sbl_variant_site_verses"]
                   and {k(r) for r in pm["sbl_variant_sites"]} == carrying))
    diff = {x for x in keys if skeleton(w["rp"][x]) != skeleton(w["sbl"][x])}
    checks.append(("RP and SBLGNT wording differ in 119 verses after skeleton",
                   len(diff) == 119 == t["rp_sbl_difference_verses"] and {k(r) for r in pm["rp_sbl_differences"]} == diff))
    fn = {x: w["web"][x].count("[fn]") for x in keys if "[fn]" in w["web"].get(x, "")}
    checks.append(("WEB [fn]: 11 over 11 verses in pmarks and load_web_clean alike; norm_english removes every one",
                   sum(fn.values()) == 11 and len(fn) == 11 and t["web_footnote_verses"] == 11
                   and pm["web_footnote_verses"] == {"Heb.%d.%d" % x: n for x, n in fn.items()}
                   and not any("[fn" in norm_english(t_) for t_ in w["web"].values())))

    # ---- refs ----
    checks.append(("expand_ref_token: single, cross-chapter, C.V-C.V, same-chapter, prefixed, clamped, foreign",
                   expand_ref_token("Heb.4.14") == [(4, 14)]
                   and expand_ref_token("Heb.4.16-Heb.5.2") == [(4, 16), (5, 1), (5, 2)]
                   and expand_ref_token("Heb.4.15-5.2") == [(4, 15), (4, 16), (5, 1), (5, 2)]
                   and expand_ref_token("sbl:Heb.13.22-25") == [(13, v) for v in range(22, 26)]
                   and expand_ref_token("Heb.13.20-27") == [(13, v) for v in range(20, 26)]
                   and expand_ref_token("Dan.1.1") == [] and expand_ref_token("Heb.1") == []))
    checks.append(("REF reads prefixed and bare refs and refuses a ref glued to a word or a dot",
                   [m.group(0) for m in REF.finditer("sbl:Heb.4.12 and Heb.11.1; xHeb.1.1 a.Heb.1.1 rp:Heb.13.25")]
                   == ["sbl:Heb.4.12", "Heb.11.1", "rp:Heb.13.25"]))

    checks.append(("greek_lib is bound from greek_substrate/tools by path; GREEK_TOOLS is not on sys.path",
                   Path(g.__file__).resolve() == (GREEK_TOOLS / "greek_lib.py").resolve()
                   and sys.modules.get("greek_lib") is g
                   and all(Path(p or ".").resolve() != GREEK_TOOLS.resolve() for p in sys.path)))

    # ---- collation (greek_lib's, re-exported) ----
    rp11, rp12, sbl12 = w["rp"][(1, 1)], w["rp"][(1, 2)], w["sbl"][(1, 2)]
    checks.append(("collate is a thin wrapper that delegates to greek_lib.collate_greek",
                   collate is not collate_greek and collate_greek is g.collate_greek and
                   collate(rp11, rp11) == collate_greek(rp11, rp11) == "byte"))
    checks.append(("a quote inside an SBLGNT signed span is byte; one across a sign reaches only skeleton; "
                   "the RP reading at 1:2 has the other word order",
                   "⸂ἐποίησεν τοὺς αἰῶνας⸃" in sbl12
                   and collate("ἐποίησεν τοὺς αἰῶνας", sbl12) == "byte"
                   and collate("καὶ ἐποίησεν", sbl12) == "skeleton"
                   and collate("ἐποίησεν τοὺς αἰῶνας", rp12) == "none"))
    checks.append(("a fragment that starts inside a word does not collate at any tier",
                   collate("λυμερῶς καὶ", rp11) == "none"))
    checks.append(("an ellipsis of whole words collates in order, and not out of order",
                   collate("Πολυμερῶς καὶ … ἐν υἱῷ", rp11) == "byte"
                   and collate("ἐν υἱῷ … Πολυμερῶς καὶ", rp11) == "none"))
    checks.append(("an unaccented whole word collates at accent_stripped",
                   collate(strip_accents("πολυτρόπως"), rp11) == "accent_stripped"))
    w412 = w["web"][(4, 12)]
    checks.append(("web_quote_found: verbatim, footnote-insensitive, ordered ellipsis; absent wording finds nothing",
                   web_quote_found("For the word of God is living and active", [w412])
                   and web_quote_found("For the word of God … sharper than any two-edged sword", [w412])
                   and not web_quote_found("sharper than any two-edged sword … For the word of God", [w412])
                   and not web_quote_found("", [w412])
                   and not web_quote_found("quick, and powerful", [w412])))

    failed = [n for n, ok in checks if not ok]
    print(json.dumps({"module": "heb_lib", "checks": len(checks), "passed": len(checks) - len(failed),
                      "failed": failed, "verdict": "GREEN" if not failed else "RED"}, ensure_ascii=False, indent=1))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(_selftest())
