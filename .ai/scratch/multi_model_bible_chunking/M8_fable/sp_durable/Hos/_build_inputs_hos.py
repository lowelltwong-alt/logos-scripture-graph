#!/usr/bin/env python3
"""Build Hosea working inputs (read-only over data/raw and the OSHB view). Deterministic.

Writes Hos_work.txt next to this file: one block per WEB verse with
  - the WEB layout marks that precede/occur in it (p, q1, q2, b, ...),
  - WEB text (Strong's tags and footnotes stripped; footnote text kept in [fn ...]),
  - the MT (OSHB/WLC) reference and Hebrew text, plus a petuha (פ) or setuma (ס) mark after it.
WEB->MT map for Hosea: WEB 1:10-11 = MT 2:1-2; WEB 2:1-23 = MT 2:3-25; WEB 11:12 = MT 12:1;
WEB 12:1-14 = MT 12:2-15; WEB 13:16 = MT 14:1; WEB 14:1-9 = MT 14:2-10.
"""
import re, sys, zipfile, xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
WEB_ZIP = ROOT / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
OSHB = ROOT / "data/candidate/original_language_evidence/canonical_source_views/openscriptures_oshb/files/Hos.xml"
NS = {"o": "http://www.bibletechnologies.net/2003/OSIS/namespace"}


def web_to_mt(c, v):
    if c == 1 and v >= 10: return (2, v - 9)
    if c == 2: return (2, v + 2)
    if c == 11 and v == 12: return (12, 1)
    if c == 12: return (12, v + 1)
    if c == 13 and v == 16: return (14, 1)
    if c == 14: return (14, v + 1)
    return (c, v)


def web():
    z = zipfile.ZipFile(WEB_ZIP)
    name = [n for n in z.namelist() if Path(n).name[3:6] == "HOS"][0]
    t = z.read(name).decode("utf-8")
    t = re.sub(r"\\f \+ .*?\\ft (.*?)\\f\*", lambda m: " [fn " + re.sub(r"\\\+?[a-z]+\*? ?", "", m.group(1)).strip() + "]", t, flags=re.S)
    t = re.sub(r"\\x .*?\\x\*", "", t, flags=re.S)
    t = re.sub(r"\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*", r"\1", t)
    verses, order, ch, cur, pending = {}, [], 0, None, []
    for line in t.split("\n"):
        line = line.rstrip()
        m = re.match(r"\\c (\d+)", line)
        if m:
            ch, cur = int(m.group(1)), None; pending.append(f"[chapter {ch}]"); continue
        m = re.match(r"\\(id|ide|h|toc\d|mt\d?)\b", line)
        if m: continue
        m = re.match(r"\\([a-z]+\d?)\s*(.*)$", line)
        if not m: continue
        mk, rest = m.group(1), m.group(2)
        if mk != "v":
            if mk in ("s1", "d", "sp"):
                pending.append(f"[{mk}: {rest}]"); continue
            rest_line = rest
            if not rest_line.strip():
                pending.append(f"¶{mk}"); continue
            # text continuing the current verse on a new layout line
            if cur: verses[cur] += f" /{mk}/ " + rest_line
            continue
        for part in re.split(r"(\\v \d+\s)", "\\" + line[1:] if False else line):
            mv = re.match(r"\\v (\d+)", part)
            if mv:
                cur = (ch, int(mv.group(1))); order.append(cur)
                verses[cur] = ("{" + " ".join(pending) + "} ") if pending else ""
                pending = []
                continue
            if cur and part.strip():
                verses[cur] += part
    for k in verses:
        verses[k] = " ".join(re.sub(r"\\[a-z0-9]+\*?", "", verses[k]).split())
    return order, verses


def mt():
    root = ET.parse(OSHB).getroot()
    out, marks = {}, {}
    for v in root.iter("{%s}verse" % NS["o"]):
        _, c, n = v.get("osisID").split(".")
        words, mark = [], ""
        for el in v:
            tag = el.tag.split("}")[1]
            if tag == "w": words.append("".join(el.itertext()).replace("/", ""))
            elif tag == "seg":
                ty = el.get("type")
                if ty == "x-maqqef" and words: words[-1] += "־"
                elif ty == "x-sof-pasuq" and words: words[-1] += "׃"
                elif ty == "x-paseq": words.append("׀")
            elif tag == "note": pass
        segs = [el.get("type") for el in v if el.tag.endswith("seg")]
        if "x-pe" in segs: marks[(int(c), int(n))] = "PETUHA פ"
        elif "x-samekh" in segs: marks[(int(c), int(n))] = "SETUMA ס"
        # paragraph marks sit after the verse element in OSHB
        out[(int(c), int(n))] = " ".join(w for w in words if w).replace("־ ", "־")
    return out, marks


def main():
    order, wv = web()
    hv, marks = mt()
    lines = ["# Hosea working input (WEB verse order; MT = OSHB/WLC 4.20). Derived, read-only view.", ""]
    used = set()
    for c, v in order:
        m = web_to_mt(c, v); used.add(m)
        lines.append(f"Hos.{c}.{v}  [MT {m[0]}:{m[1]}]  WEB: {wv[(c, v)]}")
        lines.append(f"    MT: {hv.get(m, '<<MISSING>>')}" + (f"   <<{marks[m]}>>" if m in marks else ""))
    missing = sorted(set(hv) - used)
    assert not missing, missing
    assert len(order) == len(hv), (len(order), len(hv))
    (HERE / "Hos_work.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"WEB verses {len(order)}, MT verses {len(hv)}, paragraph marks {len(marks)}")


if __name__ == "__main__":
    main()
