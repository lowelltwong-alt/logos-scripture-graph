"""s04: seam slices, notice and citation slices, the 24:6-8 note, verse-boundary shifts between RP and SBLGNT, the
chapter-initial pilcrow census, and first-person plural in SBLGNT at the we-section edges. Prints a compact digest."""
import json
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Acts" / "tools"))
import acts_lib as L  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
R = json.loads((OUT / "s03_out.json").read_text(encoding="utf-8"))
W = L.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = L.load_pmarks()
ORDER = sorted(L.WEB_VERSES)


def p(s):
    c, v = s.split(":")
    return (int(c), int(v))


print("== SEAMS")
for s in R["seams"]:
    print("%s %s-%s | prev %s ..%s | RP %s | WEB %s | pil=%d web=%d" % (
        s["id"], s["start"], s["end"], s["prev"], s["rp_prev_tail"], s["rp_open"], s["web_open"],
        s["rp_pilcrow_at_start"], s["web_start_at_start"]))
print("== NOTICES")
for v in ("2:41", "2:47", "4:4", "5:14", "6:7", "9:31", "10:48", "11:21", "11:24", "12:24", "13:36", "16:5", "19:20",
          "28:31"):
    print(v, "RP:", RP[p(v)][:120])
print("== CITATION HEADS", json.dumps(R["citation_heads"], ensure_ascii=False))
print("== RESUME HEADS", json.dumps(R["resume_heads"], ensure_ascii=False))
print("== AFTER NOTICE HEADS", json.dumps(R["after_notice_heads"], ensure_ascii=False))
print("== RP SEPARATE NOTE", R["rp_separate_note"])
print("== 12:25 RP:", RP[(12, 25)], "| SBL:", SBL[(12, 25)])
print("== 9:7 RP:", RP[(9, 7)][:150])
print("== 22:9 RP:", RP[(22, 9)][:150])
print("== 20:7 RP:", RP[(20, 7)][:90], "| SBL:", SBL[(20, 7)][:90])
print("== 16:10 RP:", RP[(16, 10)][:90])
print("== 20:5 RP:", RP[(20, 5)][:90])
print("== 28:30-31 RP:", RP[(28, 30)][:80], "||", RP[(28, 31)])

# verse-boundary shifts: words one witness prints at the end of verse v and the other at the head of verse v+1
sk = lambda t: L.skeleton(t).split()  # noqa: E731
shifts = []
for a, b in zip(ORDER, ORDER[1:]):
    if a not in SBL or b not in SBL or a[0] != b[0]:
        continue
    ra, rb, sa, sb = Counter(sk(RP[a])), Counter(sk(RP[b])), Counter(sk(SBL[a])), Counter(sk(SBL[b]))
    m1 = sum(((ra - sa) & (sb - rb)).values())   # RP has at end of a what SBL has in b
    m2 = sum(((sa - ra) & (rb - sb)).values())   # SBL has in a what RP has in b
    if m1 >= 2 or m2 >= 2:
        shifts.append(("%d:%d/%d:%d" % (a + b), m1, m2))
print("== BOUNDARY SHIFTS (>=2 words)", shifts)
vstart = [r for r in PM["rp_paragraph_starts"] if r.endswith(".1")]
print("== RP pilcrows on a chapter's first verse:", len(vstart), vstart[:5])
webv1 = [r for r in PM["web_paragraph_starts"] if r.endswith(".1")]
print("== WEB paragraph starts on a chapter's first verse:", len(webv1))
PRON = {"ημεισ", "ημων", "ημιν", "ημασ"}
for v in ("16:9", "16:10", "16:17", "16:18", "20:4", "20:5", "20:7", "20:15", "20:16", "21:18", "21:19", "27:1",
          "28:16", "28:17"):
    cv = p(v)
    h = lambda t: [x for x in sk(t) if x in PRON or (len(x) > 3 and (x.endswith("μεν") or x.endswith("μεθα")))]  # noqa
    print("1PL", v, "rp", h(RP[cv]), "sbl", h(SBL.get(cv, "")))
