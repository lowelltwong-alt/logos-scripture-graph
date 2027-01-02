#!/usr/bin/env python3
"""Blind calibration briefs (T1320). Original-language text only: no English, no M8 or M9 spans.

Writes calibration/briefs/{hebrew,greek}.md. The project's rule on Scripture stands first. Each token is shown with its address so a writer can
place a boundary inside a verse. Hebrew lines carry OSHB morphology codes; Greek (RP2018) has none
staged, which the brief says. Text is reproduced from the governed source views under their licences
(OSHB CC BY 4.0; Robinson-Pierpont public domain).
Usage: python -I tools/make_calibration_briefs.py
"""
from __future__ import annotations

import csv
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ol_lib as L  # noqa: E402

PILOT = Path(__file__).resolve().parents[1]
OUT = PILOT / "calibration" / "briefs"

HEB = [("Gen", (1, 1), (2, 25)), ("Ps", (51, 1), (51, 21)), ("Dan", (2, 1), (2, 49)), ("Joel", (3, 1), (4, 21))]
GRK = [("Rom", (14, 23), (16, 24)), ("Phlm", (1, 1), (1, 25))]

RULE = (L.ROOT / "docs/bible-chunking-campaign/SCRIPTURE_IS_TRUE_RULE_TOP.md").read_text(encoding="utf-8")

COMMON = """You are an independent original-language reader. Divide each passage below into reading units
(coherent units of discourse a reader would study together) using ONLY the {lang} text given here.

Rules:
- Do not use or recall any English or other translation, any published paragraphing or pericope
  headings, chapter or verse divisions as evidence, or any other project's divisions. Verse labels
  are addresses only. Boundaries may fall inside a verse: name the exact token address.
- Judge from the text's own signals: syntax and clause structure, discourse markers, speech frames,
  participant/time/place change, poetic structure (cola, parallelism, refrain), inclusio, genre shift.
- Say how you know each claim: EXTRACTED (you quote the form), INFERRED (your reading). No invented
  scholarship. If evidence is thin, say so and lower confidence.
- Units must tile each passage exactly: every token in exactly one unit, in order.

Output: write one JSON object per line (JSONL) to the file path you are given, with fields:
  unit_id, passage, first (token address), last (token address), languages (list of "hbo"/"arc"/"grc"),
  rationale (quote the forms that open and close the unit), rejected_alternative (the strongest
  rival boundary and why it loses), confidence (high/medium/low), evidence (list of token addresses).
Then reply with a short summary: number of units per passage and any boundary you placed inside a verse.
"""


def heb_lines(book, a, b):
    path = L.VIEWS / "openscriptures_oshb/files" / f"{book}.xml"
    root = ET.parse(path).getroot()
    ns = L.OSIS_NS
    out = []
    for verse in root.iter(f"{ns}verse"):
        _, c, v = verse.get("osisID").split(".")
        cv = (int(c), int(v))
        if not (a <= cv <= b):
            continue
        parts, n = [], 0
        for el in verse:
            if el.tag == f"{ns}w":
                n += 1
                parts.append(f"{n:02d} {''.join(el.itertext()).replace('/', '')} [{el.get('morph', '')}]")
            elif el.tag == f"{ns}seg" and el.get("type") in ("x-pe", "x-samekh"):
                parts.append({"x-pe": "<פ>", "x-samekh": "<ס>"}[el.get("type")])
        out.append(f"oshb:{book}.{c}.{v} | " + " ".join(parts))
    return out


def grk_lines(book, a, b):
    out = []
    with open(L.RP_DIR / L.RP_FILE[book], encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            cv = (int(row["chapter"]), int(row["verse"]))
            if not (a <= cv <= b):
                continue
            words = [w for w in L.GREEK_PUNCT.split(row["text"]) if w]
            out.append(f"rp:{book}.{cv[0]}.{cv[1]} | " + " ".join(f"{i + 1:02d} {w}" for i, w in enumerate(words)))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    h = [RULE, COMMON.format(lang="Hebrew and Aramaic"),
         "Text: OSHB (Westminster Leningrad Codex 4.20), CC BY 4.0. Each token: number, form, OSHB morphology "
         "code (H = Hebrew, A = Aramaic). <פ>/<ס> are received Masoretic paragraph marks: an ancient scribal "
         "layer you may weigh, but not a binding authority. Ketiv forms are shown as printed.\n"]
    for book, a, b in HEB:
        h.append(f"\n## Passage {book} {a[0]}:{a[1]} to {b[0]}:{b[1]} (MT numbering)\n")
        h += heb_lines(book, a, b)
    g = [RULE, COMMON.format(lang="Greek"),
         "Text: Robinson-Pierpont Byzantine Textform 2018, public domain. Each token: number, form. No "
         "morphology layer is staged: any grammatical label is your reading (INFERRED). In this edition "
         "Rom 14:24-26 is printed after 14:23; another edition omits it there.\n"]
    for book, a, b in GRK:
        g.append(f"\n## Passage {book} {a[0]}:{a[1]} to {b[0]}:{b[1]}\n")
        g += grk_lines(book, a, b)
    (OUT / "hebrew.md").write_text("\n".join(h) + "\n", encoding="utf-8", newline="\n")
    (OUT / "greek.md").write_text("\n".join(g) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"status": "GREEN", "briefs": 2,
                      "sha256": {p.name: L.file_sha(p) for p in sorted(OUT.glob('*.md'))}}))


if __name__ == "__main__":
    main()
