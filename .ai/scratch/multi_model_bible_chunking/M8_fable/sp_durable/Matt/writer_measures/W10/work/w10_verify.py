#!/usr/bin/env python3
"""W10 spot checks on RP Matthew for claims the rows make outside the part's range. Prints short slices only."""
import sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(SP / "Matt" / "tools"))
import matt_lib as R  # noqa: E402

W = R.load_witnesses()
RP = W["rp"]
lines = []


def around(c, v, key, width=5):
    toks = RP[(c, v)].split(" ")
    hits = [i for i, t in enumerate(toks) if key in R.skeleton(t)]
    for i in hits:
        lines.append("%d:%d [%d] %s" % (c, v, i, " ".join(toks[max(0, i - 2):i + width])))
    if not hits:
        lines.append("%d:%d no hit for %s" % (c, v, key))


for c, v in [(1, 17), (11, 16), (12, 39), (12, 41), (12, 42), (12, 45), (16, 4), (17, 17), (23, 36), (24, 34)]:
    around(c, v, R.skeleton("γενεα").strip()[:4])
for c, v in [(5, 18)]:
    around(c, v, R.skeleton("παρελθ").strip()[:5], 8)
for c, v in [(20, 6), (22, 31), (24, 36), (27, 46)]:
    lines.append("%d:%d opening: %s" % (c, v, " ".join(RP[(c, v)].split(" ")[:5])))
for c, v in [(7, 28), (11, 1), (13, 53), (19, 1), (26, 1)]:
    lines.append("%d:%d opening: %s" % (c, v, " ".join(RP[(c, v)].split(" ")[:10])))
(OUT / "w10_verify.out.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("\n".join(lines))
