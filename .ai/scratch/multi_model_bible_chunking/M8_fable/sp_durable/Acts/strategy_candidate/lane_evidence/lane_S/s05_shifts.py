"""s05: verse-division shifts between RP and SBLGNT across every adjacent WEB pair (chapter turns included), with
slices; and the quotation-edge slices for the five long quotations. Writes s05_out.json; prints a digest."""
import json
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Acts" / "tools"))
import acts_lib as L  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
W = L.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
ORDER = sorted(L.WEB_VERSES)
sk = lambda t: L.skeleton(t).split()  # noqa: E731


def head(t, n):
    s = " ".join(t.split()[:n])
    assert s in t
    return s


def tail(t, n):
    s = " ".join(t.split()[-n:])
    assert s in t
    return s


shifts = []
for a, b in zip(ORDER, ORDER[1:]):
    if a not in SBL or b not in SBL:
        continue
    ra, rb, sa, sb = Counter(sk(RP[a])), Counter(sk(RP[b])), Counter(sk(SBL[a])), Counter(sk(SBL[b]))
    m1 = sum(((ra - sa) & (sb - rb)).values())
    m2 = sum(((sa - ra) & (rb - sb)).values())
    if m1 >= 2 or m2 >= 2:
        shifts.append({"pair": "%d:%d/%d:%d" % (a + b), "rp_end_in_sbl_next": m1, "sbl_end_in_rp_next": m2,
                       "rp_tail": tail(RP[a], 7), "rp_head": head(RP[b], 6), "sbl_tail": tail(SBL[a], 7),
                       "sbl_head": head(SBL[b], 6), "web_tail": tail(WEB[a], 8), "web_head": head(WEB[b], 8)})
quot = {}
P = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
for v, n in (("2:16", 12), ("15:15", 12), ("28:25", 14)):
    quot[v + " tail"] = tail(RP[P(v)], n)
for v in ("2:17", "2:25", "15:16", "28:26", "13:34", "13:35"):
    quot[v + " head"] = head(RP[P(v)], 6)
for v in ("2:21", "2:28", "13:35", "15:17", "28:27"):
    quot[v + " tail"] = tail(RP[P(v)], 6)
quot["15:18 rp"] = RP[(15, 18)]
quot["15:18 sbl"] = SBL[(15, 18)]
quot["15:17 sbl tail"] = tail(SBL[(15, 17)], 6)
quot["13:33 rp"] = RP[(13, 33)]
quot["23:30 rp tail"] = tail(RP[(23, 30)], 6)
quot["23:30 sbl tail"] = tail(SBL[(23, 30)], 6)
quot["15:29 rp tail"] = tail(RP[(15, 29)], 6)
quot["7:1 rp"] = RP[(7, 1)]
quot["7:2 rp head"] = head(RP[(7, 2)], 8)
quot["7:53 rp tail"] = tail(RP[(7, 53)], 6)
quot["7:54 rp head"] = head(RP[(7, 54)], 6)
quot["26:24 rp head"] = head(RP[(26, 24)], 6)
quot["22:22 rp head"] = head(RP[(22, 22)], 8)
quot["17:32 rp head"] = head(RP[(17, 32)], 6)
quot["1:5 rp tail"] = tail(RP[(1, 5)], 6)
quot["1:6 rp head"] = head(RP[(1, 6)], 6)
quot["1:12 rp head"] = head(RP[(1, 12)], 6)
quot["8:1 rp"] = RP[(8, 1)][:110]
quot["13:1 rp head"] = head(RP[(13, 1)], 8)
quot["13:4 rp head"] = head(RP[(13, 4)], 6)
quot["18:22 rp tail"] = tail(RP[(18, 22)], 6)
quot["18:23 rp head"] = head(RP[(18, 23)], 6)
quot["24:27 rp head"] = head(RP[(24, 27)], 8)
quot["25:1 rp head"] = head(RP[(25, 1)], 6)
(OUT / "s05_out.json").write_text(json.dumps({"shifts": shifts, "quotation_edges": quot}, ensure_ascii=False,
                                             indent=1), encoding="utf-8", newline="\n")
for s in shifts:
    print(json.dumps(s, ensure_ascii=False))
for kk, vv in quot.items():
    print(kk, "|", vv)
