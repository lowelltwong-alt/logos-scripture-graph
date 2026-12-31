"""Lane T1 pre-check: choose and verify the Acts fixtures before staging (read-only over the mirror)."""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T1")
AT = OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools"
sys.path.insert(0, str(AT))
import acts_lib as L  # noqa: E402

W = L.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
col = L.collate
SIG = re.compile("[%s]" % re.escape(L.SIGLA))
pm = L.load_pmarks()
DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in pm["rp_sbl_differences"]}
FN = {tuple(int(x) for x in k.split(".")[1:]) for k in pm["web_footnote_verses"]}


def fold(t):
    out = []
    for ch in t:
        if "\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff":
            b = unicodedata.normalize("NFD", ch)[0].lower()
            ch = "σ" if b == "ς" else b
        out.append(ch)
    return "".join(out)


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


def fx(p):
    rp, sb = RP[p], SBL[p]
    sw = sb.split(" ")
    k = next((i for i, w in enumerate(sw) if SIG.search(w)), None)
    if k is None:
        return None
    RP_Q = " ".join(rp.split()[k:k + 3]).rstrip(",.;·")
    SBL_Q = " ".join(sw[k:k + 2]).rstrip(",.;·")
    SIG_Q = " ".join(sw[k:k + 4]).rstrip(",.;·")
    NOSIG_Q = SIG.sub("", SIG_Q)
    NFD_Q = unicodedata.normalize("NFD", RP_Q)
    ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "\u0300\u0301\u0342"))
    SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
    w = RP_Q.split(" ")
    if len(w) < 3 or len(w[1]) < 2 or len(w[2]) < 2:
        return None
    CUT_END = " ".join(w[:2] + [w[2][:-1]]); CUT_START = w[1][1:] + " " + w[2]; ROOT_IN = max(w, key=len)[1:-1]
    got = [col(RP_Q, rp), col(RP_Q, sb), col(SBL_Q, sb), col(SBL_Q, rp), col(SIG_Q, sb), col(NOSIG_Q, sb),
           col(NFD_Q, rp), col(ACC_Q, rp), col(SKEL_Q, rp), col(CUT_END, rp), col(CUT_START, rp), col(ROOT_IN, rp)]
    return got, dict(RP_Q=RP_Q, SBL_Q=SBL_Q, SIG_Q=SIG_Q, NOSIG_Q=NOSIG_Q, ROOT_IN=ROOT_IN, CUT_END=CUT_END, CUT_START=CUT_START)


WANT = ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"]
chosen = None
for p in sorted(DIFFS):
    c, v = p
    if v < 2 or p not in SBL or not all((c, v + d) in RP and (c, v + d) in SBL and (c, v + d) in L.WEB_VERSES for d in (-1, 1, 2)):
        continue
    r = fx(p)
    if not r or r[0] != WANT:
        continue
    q = r[1]
    nxt = first3(RP[(c, v + 1)])
    ok = (sum(ch.isalpha() for ch in q["ROOT_IN"]) >= 3 and col(q["RP_Q"], RP[(c, v + 1)]) == "none"
          and col(nxt, RP[(c, v + 2)]) == "none" and col(nxt, RP[p]) == "none" and col(nxt, RP[(c, v + 1)]) == "byte"
          and "[fn]" not in " ".join(WEB[p].split()[:4]))
    if ok:
        chosen = (p, q, nxt)
        break
print("TIER_VERSE", chosen[0], json.dumps(chosen[1], ensure_ascii=False), "NEXT3", chosen[2])
print("WEB4", " ".join(WEB[chosen[0]].split()[:4]))
# differing-verse fixtures
def dv(a):
    rpd, sbd = first3(RP[a]), first3(SBL[a])
    return [col(rpd, RP[a]), col(rpd, SBL[a]), col(sbd, SBL[a]), col(sbd, RP[a])]
dc = [p for p in sorted(DIFFS) if p in SBL and p != chosen[0] and dv(p) == ["byte", "skeleton", "byte", "skeleton"]]
print("DIFF", dc[:4])
# zone fixtures
RP1941 = RP[(19, 41)].rstrip(".")
SBL1941 = " ".join(SBL[(19, 40)].split()[-len(RP[(19, 41)].split()):]).rstrip(".")
print("19:41", RP1941, "|", SBL1941, [col(RP1941, SBL[(19, 40)]), col(SBL1941, SBL[(19, 40)]), col(RP1941, RP[(19, 41)]),
      col(SBL1941, RP[(19, 41)]), col(SBL1941, RP[(19, 40)])])
RP247, RP2829 = first3(RP[(24, 7)]), first3(RP[(28, 29)])
print("24:7", RP247, col(RP247, RP[(24, 7)]), col(RP247, " | ".join(RP[(24, x)] for x in (6, 7, 8))), "28:29", RP2829,
      col(RP2829, RP[(28, 29)]))
print("24:6 rp_vs_sbl", col(first3(RP[(24, 6)]), SBL[(24, 6)]), "24:8", col(first3(RP[(24, 8)]), SBL[(24, 8)]))
# Semitic words
AKEL = next(w for w in RP[(1, 19)].split() if fold(w).startswith("ακελδαμα")).rstrip(",.;·")
TAB = [w for w in RP[(9, 36)].split() if fold(w).startswith("ταβ")]
print("AKEL", AKEL, col(AKEL, RP[(1, 19)]), "TAB", TAB, "WEB Tabitha", "Tabitha" in WEB[(9, 36)], "WEB Akeldama", "Akeldama" in WEB[(1, 19)])
# device arms from the inventory's own patterns
inv = json.loads((AT.parent / "acts_device_inventory.json").read_text(encoding="utf-8"))
csc, fo = inv["citation_sweep_constants"], inv["formulae"]
for fam in ("RESURRECTION_KERYGMA", "VISION"):
    pats = [p for m in csc["family_members"][fam] for p in fo[m]["pattern"]]
    cons = [fo[m]["constraints"] for m in csc["family_members"][fam]]
    rx = re.compile("|".join(r"(?<!\w)" + r"\W+".join(p.split()) + r"(?!\w)" for p in pats), re.I)
    hit = {n: sorted(p for p, t in s.items() if rx.search(fold(t))) for n, s in (("rp", RP), ("sbl", SBL), ("web", WEB))}
    pairs = sorted(tuple(p) for p in csc[fam + "_PAIRS"])
    print("ARM", fam, pats, "constraints", cons, "rp==pairs", hit["rp"] == pairs, "sbl==pairs", hit["sbl"] == pairs, "web", hit["web"])
    pin = pairs[0]
    m = rx.search(fold(RP[pin]))
    print("  slice", RP[pin][m.start():m.end()], "pin", pin)
tr = re.compile(r"\ben[\s-]+horamati\b", re.I)
print("translit en horamati in WEB", [p for p, t in WEB.items() if tr.search(t)])
AA = re.compile(r"(?<!\w)αμην\W+αμην(?!\w)"); PD = re.compile(r"(?<!\w)περι\W+δε(?!\w)")
print("amen amen", [p for s in (RP, SBL) for p, t in s.items() if AA.search(fold(t))], "peri de",
      sorted({p for s in (RP, SBL) for p, t in s.items() if PD.search(fold(t))}))
print("FN has empty markers", [(8, 37) in FN, (15, 34) in FN, (24, 7) in FN], "FN 1:1", (1, 1) in FN, "len", len(FN))
WL = {c: max(v for cc, v in L.WEB_VERSES if cc == c) for c in range(1, 29)}
SL = {c: max(v for cc, v in L.SBL_VERSES if cc == c) for c in range(1, 29)}
print("WLAST!=SLAST", {c: (WL[c], SL[c]) for c in WL if WL[c] != SL[c]})
print("2:23 in FN", chosen[0] in FN)
