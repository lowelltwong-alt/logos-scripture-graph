#!/usr/bin/env python3
"""W10 measurement script (lane W10, matt_writer_W10_a1). Read-only on SP; writes only under OUT/work.

Produces:
  work/w10_view.txt        per verse 23:39..26:17: marks, RP words with indices, SBL text at difference verses, WEB text
  work/w10_measure.out.txt the MEASURED facts the rows cite (row-edge marks, sign/difference lists, phrase searches)
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_w\lane_W10\work")
sys.path.insert(0, str(SP / "Matt" / "tools"))
import matt_lib as R  # noqa: E402

W = R.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = R.load_pmarks()


def keyset(obj):
    out = set()
    items = obj.keys() if isinstance(obj, dict) else obj
    for k in items:
        if isinstance(k, str):
            m = re.match(r"(?:Matt\.)?(\d+)[.:](\d+)$", k)
            if m:
                out.add((int(m.group(1)), int(m.group(2))))
        elif isinstance(k, (list, tuple)) and len(k) >= 2:
            out.add((int(k[0]), int(k[1])))
    return out


RPP = keyset(PM.get("rp_paragraph_starts", []))
WEBP = keyset(PM.get("web_paragraph_starts", []))
WEBM = keyset(PM.get("web_paragraph_midverse", []))
SIGN = keyset(PM.get("sbl_variant_sites", []))
DIFF = keyset(PM.get("rp_sbl_differences", []))
FN = keyset(PM.get("web_footnote_verses", []))

ORDER = sorted(RP.keys())
POS = {k: i for i, k in enumerate(ORDER)}


def vr(a, b):
    return ORDER[POS[a]:POS[b] + 1]


def nxt(x):
    return ORDER[POS[x] + 1]


def prv(x):
    return ORDER[POS[x] - 1]


def marks(x):
    m = []
    if x in RPP:
        m.append("RPP")
    if x in WEBP:
        m.append("WEBP")
    if x in WEBM:
        m.append("WEBmid")
    if x in SIGN:
        m.append("SIGN")
    if x in DIFF:
        m.append("DIFF")
    if x in FN:
        m.append("FN")
    return m


ROWS = [((24, 1), (24, 3)), ((24, 4), (24, 8)), ((24, 9), (24, 14)), ((24, 15), (24, 22)), ((24, 23), (24, 28)),
        ((24, 29), (24, 31)), ((24, 32), (24, 35)), ((24, 36), (24, 42)), ((24, 43), (24, 44)), ((24, 45), (24, 51)),
        ((25, 1), (25, 5)), ((25, 6), (25, 13)), ((25, 14), (25, 18)), ((25, 19), (25, 23)), ((25, 24), (25, 30)),
        ((25, 31), (25, 33)), ((25, 34), (25, 40)), ((25, 41), (25, 45)), ((25, 46), (26, 2)), ((26, 3), (26, 5)),
        ((26, 6), (26, 13)), ((26, 14), (26, 16))]


def f(x):
    return "%d:%d" % x


def main():
    # tiling arithmetic
    covered = [v for a, b in ROWS for v in vr(a, b)]
    want = vr((24, 1), (26, 16))
    lines = ["TILING rows=%d verses=%d want=%d exact=%s" % (len(ROWS), len(covered), len(want), covered == want)]
    # view
    view = []
    for x in vr((23, 37), (26, 18)):
        view.append("== %s [%s]" % (f(x), " ".join(marks(x))))
        view.append("RP: " + " ".join("%d|%s" % (i, w) for i, w in enumerate(RP[x].split(" "))))
        if x in DIFF or x in SIGN:
            view.append("SB: " + " ".join("%d|%s" % (i, w) for i, w in enumerate(SBL.get(x, "").split(" "))))
        view.append("WE: " + WEB[x])
    (OUT / "w10_view.txt").write_text("\n".join(view) + "\n", encoding="utf-8", newline="\n")
    # per-row edge facts
    for a, b in ROWS:
        vs = vr(a, b)
        after = nxt(b)
        before = prv(a)
        lines.append("ROW %s-%s n=%d | before %s [%s] | first [%s] | after %s [%s]" % (
            f(a), f(b), len(vs), f(before), " ".join(marks(before)), " ".join(marks(a)), f(after), " ".join(marks(after))))
        lines.append("   RP starts inside (2nd..last): %s" % [f(v) for v in vs[1:] if v in RPP])
        lines.append("   WEB starts inside (2nd..last): %s ; WEB mid-verse: %s" % (
            [f(v) for v in vs[1:] if v in WEBP], [f(v) for v in vs if v in WEBM]))
        lines.append("   sign verses: %s" % [f(v) for v in vs if v in SIGN])
        lines.append("   difference verses: %s" % [f(v) for v in vs if v in DIFF])
        lines.append("   WEB footnote verses: %s" % [f(v) for v in vs if v in FN])
        endch = WEB[b].rstrip().rstrip("\u201d\u2019\"')]").rstrip()
        lines.append("   WEB last verse ends sentence: %s (%r)" % (endch[-1:] in ".?!", WEB[b][-30:]))
    # phrase searches over the whole book, RP and SBLGNT
    def find_all(text_map, needle):
        return [f(k) for k in ORDER if k in text_map and needle in text_map[k]]

    def first_words(x, n):
        return " ".join(RP[x].split(" ")[:n])

    searches = {}
    # watch refrain of 24:42, opening four words, searched book-wide
    w42 = " ".join(RP[(24, 42)].split(" ")[:4]).rstrip(",")
    searches["24:42 opening four words (RP)"] = (w42, find_all(RP, w42), find_all(SBL, w42))
    peri = " ".join(RP[(24, 36)].split(" ")[:2])
    searches["24:36 opening two words (RP)"] = (peri, find_all(RP, peri), find_all(SBL, peri))
    # verse-initial Peri de
    searches["verse-initial 24:36 pair (RP)"] = (peri, [f(k) for k in ORDER if RP[k].startswith(peri)], [])
    tote = RP[(24, 9)].split(" ")[0]
    searches["verse-initial %s (RP), 24:1-26:16" % tote] = (tote, [f(k) for k in want if RP[k].startswith(tote)], [])
    tote_l = RP[(24, 9)].split(" ")[0]
    searches["verse-initial Tote any case in range"] = (
        tote_l, [f(k) for k in want if RP[k].split(" ")[0].lower() == tote_l.lower()], [])
    for label, (needle, rp_hits, sbl_hits) in searches.items():
        lines.append("SEARCH %s: %r rp=%s sbl=%s" % (label, needle, rp_hits, sbl_hits))
    # witness comparisons at key verses
    for x in [(24, 1), (24, 2), (24, 3), (24, 15), (24, 31), (24, 34), (24, 35), (24, 36), (24, 42), (25, 1),
              (25, 13), (25, 14), (25, 31), (26, 3), (26, 7), (26, 9)]:
        lines.append("CMP %s RP=%s" % (f(x), RP[x]))
        lines.append("    %s SB=%s" % (f(x), SBL.get(x, "")))
        lines.append("    skeleton equal=%s" % (R.skeleton(RP[x]) == R.skeleton(SBL.get(x, ""))))
    # web text check for bracket footnote markers
    lines.append("WEB [fn] marker in range text: %s" % [f(k) for k in vr((23, 37), (26, 18)) if "[" in WEB[k]])
    lines.append("RP double-space in range: %s" % [f(k) for k in vr((23, 37), (26, 18)) if "  " in RP[k]])
    lines.append("SBL double-space in range: %s" % [f(k) for k in vr((23, 37), (26, 18)) if "  " in SBL.get(k, "")])
    lines.append("U+037E in range RP/SBL: %s" % [f(k) for k in vr((23, 37), (26, 18))
                                              if "\u037e" in RP[k] or "\u037e" in SBL.get(k, "")])
    (OUT / "w10_measure.out.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("wrote w10_view.txt and w10_measure.out.txt; lines=%d" % len(lines))


if __name__ == "__main__":
    main()
