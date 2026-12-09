#!/usr/bin/env python3
"""Build W2.jsonl (Colossians 2:6-4:18) for the M8 lean process (T740). Writer: claude-opus-5-5.

Every Greek word in a row is sliced from Col_rp.txt / Col_sbl.txt by word index (q / s below); no Greek is typed
here, and search keys are themselves cut from witness words. Every count stated in a row is computed here from the
witness and asserted. The script refuses to write unless every slice collates, the spans tile 2:6-4:18 of
Col_web.txt exactly once in order, and every row's last verse ends in . ? ! in WEB and in a full stop in RP (or the
row is a flagged continuation). Read-only on the witnesses. Writes only writer/W2.jsonl.
"""
import difflib, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
SIGNS = "⸀⸁⸂⸃"
PUNCT = ",.;·:-—"
nfc = lambda x: unicodedata.normalize("NFC", x)


def load(w):
    d = {}
    for line in (SRC / f"Col_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 95


def key(r):
    c, v = r.split("."); return (int(c), int(v))


def norm(w):
    w = unicodedata.normalize("NFD", w)
    return "".join(ch for ch in w if ch.isalpha() and unicodedata.category(ch) not in ("Mn", "Lm")).lower().replace("ς", "σ")


def sl(wit, r, a, b):
    words = wit[key(r)].split()
    assert 0 <= a <= b < len(words), (r, a, b, len(words))
    text = " ".join(words[a:b + 1]).rstrip(PUNCT)
    assert text and text in wit[key(r)], (r, a, b)
    return text


USED, NSL = [], {"rp": 0, "sbl": 0}


def q(r, a, b=None):
    b = a if b is None else b
    USED.append((r, a, b)); NSL["rp"] += 1
    return f"rp:Col.{r} {sl(RP, r, a, b)}"


def s(r, a, b=None):
    b = a if b is None else b
    NSL["sbl"] += 1
    return f"sbl:Col.{r} {sl(SBL, r, a, b)}"


def st(r, i, n=None, wit=RP):
    """search key: accent-stripped lower-case spelling of witness word i of verse r, cut to n letters"""
    return norm(wit[key(r)].split()[i])[:n]


def H(pred, a="1.1", b="4.18", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) for w in wit[k].split() if norm(w) and pred(norm(w))]


def vl(ks):
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in sorted(seen.items())) if seen else "none"


def seqhits(r, a, b, lo="1.1", hi="4.18", wit=RP):
    want = [norm(w) for w in RP[key(r)].split()[a:b + 1]]
    out = []
    for k in KEYS:
        if not key(lo) <= k <= key(hi): continue
        n = [norm(w) for w in wit[k].split()]
        out += [k for i in range(len(n) - len(want) + 1) if n[i:i + len(want)] == want]
    return out


def last(r, wit=RP):
    return wit[key(r)][-1]


def dots(a, b, wit=RP):
    """verses in a..b containing a full stop, one entry per full stop"""
    return [k for k in KEYS if key(a) <= k <= key(b) for _ in range(wit[k].count("."))]


# connectives, cut from witness words
DE, GAR, OUN, ALLA, ALL, KAI = st("2.17", 6), st("2.5", 1), st("2.6", 1), st("2.5", 6), st("3.22", 14), st("2.5", 2)
CONN = {DE, GAR, OUN, ALLA, ALL, KAI}
assert len(CONN) == 6


def noconn(r, wit=RP):
    w = [norm(x) for x in wit[key(r)].split()[:2]]
    return not (set(w) & CONN)


def second_is(word, a="1.1", b="4.18", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[1]) == word]


def first_is(word, a="1.1", b="4.18", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[0]) == word]


# ---------------------------------------------------------------- measured values (each asserted)
RANGE = "RP Colossians (all 95 verses)"
CLOSES = ("2.15", "2.23", "3.4", "3.11", "3.17", "4.1", "4.6", "4.9", "4.14", "4.18")
assert [last(r) for r in CLOSES] == ["."] * 10
assert [last(r, SBL) for r in CLOSES] == ["."] * 10
assert last("2.5") == "." and last("2.5", SBL) == "."
ONSETS = ("2.6", "2.16", "3.1", "3.5", "3.12", "3.18", "4.2", "4.7", "4.10", "4.15")
assert [noconn(r) for r in ONSETS] == [False, False, False, False, False, True, True, True, True, True]
assert [noconn(r, SBL) for r in ONSETS] == [noconn(r) for r in ONSETS]
oun2 = second_is(OUN); assert vl(oun2) == "2:6, 2:16, 3:1, 3:5, 3:12", vl(oun2)
assert vl(second_is(OUN, wit=SBL)) == vl(oun2)
assert noconn("2.8") and noconn("2.8", SBL) and noconn("2.18") and noconn("2.20") and noconn("4.5") and noconn("4.12")
assert not noconn("2.13") and not noconn("3.8") and not noconn("3.17") and not noconn("4.16") and not noconn("4.17")
assert noconn("2.23") and noconn("4.14") and noconn("4.18") and noconn("4.18", SBL)
gar2 = second_is(GAR); assert vl(gar2) == "2:1, 2:5, 3:3, 4:13", vl(gar2)
# full stops, RP and SBLGNT
assert vl(dots("2.6", "2.7")) == "2:7" and vl(dots("2.6", "2.7", SBL)) == "2:7"
assert vl(dots("2.8", "2.15")) == "2:12, 2:15" and vl(dots("2.8", "2.15", SBL)) == "2:15"
assert last("2.12") == "." and last("2.12", SBL) == "·" and [last(r) for r in ("2.8", "2.10")] == ["·", "·"]
assert [last(r) for r in ("2.9", "2.11", "2.13")] == [",", ",", ","] and last("2.14") == "·"
assert vl(dots("2.16", "2.23")) == "2:17, 2:19, 2:23" and vl(dots("2.16", "2.23", SBL)) == vl(dots("2.16", "2.23"))
assert last("2.22") == ";" and last("2.22", SBL) == ";" and last("2.20") == "," and last("2.21") == "-"
assert vl(dots("3.1", "3.4")) == "3:1, 3:2, 3:3, 3:4" and vl(dots("3.1", "3.4", SBL)) == "3:4"
assert vl(dots("3.5", "3.11")) == "3:7, 3:11" and vl(dots("3.5", "3.11", SBL)) == "3:11"
assert vl(dots("3.12", "3.17")) == "3:14, 3:15, 3:16, 3:17" and vl(dots("3.12", "3.17", SBL)) == "3:14, 3:15, 3:17"
assert vl(dots("3.18", "4.1")) == "3:18, 3:19, 3:20, 3:21, 3:24, 3:25, 4:1"
assert vl(dots("3.18", "4.1", SBL)) == "3:18, 3:19, 3:20, 3:21, 3:22, 3:25, 4:1"
assert vl(dots("4.2", "4.6")) == "4:4, 4:5, 4:6" and vl(dots("4.2", "4.6", SBL)) == vl(dots("4.2", "4.6"))
assert vl(dots("4.7", "4.9")) == "4:9 (2)" and vl(dots("4.7", "4.9", SBL)) == "4:9"
assert RP[(4, 9)].split()[10].endswith(".") and [last(r) for r in ("4.7", "4.8")] == ["·", "·"]
assert vl(dots("4.10", "4.14")) == "4:11, 4:12, 4:13, 4:14" and vl(dots("4.10", "4.14", SBL)) == vl(dots("4.10", "4.14"))
assert vl(dots("4.15", "4.18")) == "4:15, 4:16, 4:17, 4:18 (4)" and vl(dots("4.15", "4.18", SBL)) == "4:15, 4:16, 4:17, 4:18 (3)"
# W2-1 vocabulary
enau = seqhits("2.6", 8, 9); assert vl(enau) == "1:16, 1:17, 1:19, 2:6, 2:7, 2:9, 2:10, 2:15", vl(enau)
assert vl(seqhits("2.6", 8, 9, wit=SBL)) == vl(enau)
AUT = st("2.6", 9); h_aut = H(lambda n: n == AUT, "2.6", "2.15"); assert vl(h_aut) == "2:6, 2:7, 2:9, 2:10, 2:12, 2:13, 2:15", vl(h_aut)
blep = st("2.8", 0, 4); h_blep = H(lambda n: n.startswith(blep)); assert vl(h_blep) == "2:5, 2:8, 4:17", vl(h_blep)
exo_ = st("2.10", 12, 6); h_exo = H(lambda n: n.startswith(exo_)); assert vl(h_exo) == "1:13, 1:16, 2:10, 2:15", vl(h_exo)
assert vl(H(lambda n: n.startswith(exo_), wit=SBL)) == vl(h_exo)
arc = st("2.10", 10, 3); h_arc = H(lambda n: n.startswith(arc)); assert vl(h_arc) == "1:16, 1:18, 2:10, 2:15, 4:17", vl(h_arc)
assert vl(H(lambda n: n.startswith(arc), wit=SBL)) == vl(h_arc)
per = st("2.11", 4, 7); h_per = H(lambda n: n.startswith(per)); assert vl(h_per) == "2:11 (2), 3:11, 4:11", vl(h_per)
akr = st("2.13", 9, 5); h_akr = H(lambda n: n.startswith(akr)); assert vl(h_akr) == "2:13, 3:11", vl(h_akr)
nek = st("2.13", 2, 4); h_nek = H(lambda n: n.startswith(nek)); assert vl(h_nek) == "1:18, 2:12, 2:13, 3:5", vl(h_nek)
apk = st("3.9", 4, 6); h_apk = H(lambda n: n.startswith(apk)); assert vl(h_apk) == "2:11, 2:15, 3:9", vl(h_apk)
th = st("2.15", 9, 5); assert vl(H(lambda n: n.startswith(th))) == "2:15"
pis = st("2.7", 9, 4); h_pis = H(lambda n: n.startswith(pis), "2.5", "2.12"); assert vl(h_pis) == "2:5, 2:7, 2:12", vl(h_pis)
plb = st("2.6", 2, 6); h_plb = H(lambda n: n.startswith(plb)); assert vl(h_plb) == "2:6, 4:17", vl(h_plb)
tish = seqhits("2.16", 2, 3); assert vl(tish) == "2:4, 2:8, 2:16", vl(tish)
assert vl(seqhits("2.16", 2, 3, wit=SBL)) == "2:8, 2:16"
# W2-2 vocabulary
dog = st("2.14", 6)[:5]; h_dog = H(lambda n: dog in n); assert vl(h_dog) == "2:14, 2:20", vl(h_dog)
sto = st("2.8", 20, 6); h_sto = H(lambda n: n.startswith(sto)); assert vl(h_sto) == "2:8, 2:20", vl(h_sto)
kos = st("2.8", 22, 4); h_kos = H(lambda n: n.startswith(kos)); assert vl(h_kos) == "1:6, 2:8, 2:20 (2)", vl(h_kos)
tap = st("2.18", 5, 8); h_tap = H(lambda n: n.startswith(tap)); assert vl(h_tap) == "2:18, 2:23, 3:12", vl(h_tap)
assert vl(H(lambda n: n.startswith(tap), wit=SBL)) == vl(h_tap)
thr = st("2.18", 7)[:5]; h_thr = H(lambda n: thr in n); assert vl(h_thr) == "2:18, 2:23", vl(h_thr)
assert vl(H(lambda n: thr in n, wit=SBL)) == vl(h_thr)
sar = st("2.18", 20, 3); h_sar = H(lambda n: n.startswith(sar)); assert vl(h_sar) == "1:22, 1:24, 2:1, 2:5, 2:11, 2:13, 2:18, 2:23, 3:22", vl(h_sar)
EI = st("2.20", 0); h_ei = first_is(EI); assert vl(h_ei) == "2:5, 2:20, 3:1", vl(h_ei)
assert vl(first_is(EI, wit=SBL)) == "1:23, 2:5, 2:20, 3:1", vl(first_is(EI, wit=SBL))
apt = st("2.20", 1, 6); h_apt = H(lambda n: n.startswith(apt)); assert vl(h_apt) == "2:20, 3:3", vl(h_apt)
syg = st("2.12", 8, 6); h_syg = H(lambda n: n.startswith(syg)); assert vl(h_syg) == "2:12, 3:1", vl(h_syg)
assert vl(H(lambda n: n.startswith(syg), wit=SBL)) == vl(h_syg)
ME = (st("2.16", 0), st("2.21", 2)); h_me = H(lambda n: n in ME, "2.16", "2.23"); assert vl(h_me) == "2:16, 2:18, 2:21 (3)", vl(h_me)
assert norm(RP[(2, 18)].split()[0]).startswith(ME[1][:3])
# W2-3 vocabulary
anw = st("3.1", 6); h_anw = H(lambda n: n == anw); assert vl(h_anw) == "3:1, 3:2", vl(h_anw)
zoe = st("3.3", 4, 3); h_zoe = H(lambda n: n.startswith(zoe)); assert vl(h_zoe) == "3:3, 3:4", vl(h_zoe)
fan = st("3.4", 3, 5); h_fan = H(lambda n: n.startswith(fan)); assert vl(h_fan) == "3:4 (2), 4:4", vl(h_fan)
teg = seqhits("3.2", 4, 7); assert vl(teg) == "1:16, 1:20, 3:2, 3:5", vl(teg)
assert vl(seqhits("3.2", 4, 7, wit=SBL)) == "1:20, 3:2, 3:5"
# W2-4 vocabulary
org = st("3.6", 4, 3); h_org = H(lambda n: n.startswith(org)); assert vl(h_org) == "3:6, 3:8", vl(h_org)
endy = st("3.10", 1, 4); h_endy = H(lambda n: n.startswith(endy)); assert vl(h_endy) == "3:10, 3:12", vl(h_endy)
assert vl(H(lambda n: n.startswith(endy), wit=SBL)) == vl(h_endy)
pote = st("3.7", 5); nuni = st("3.8", 0)
assert vl(H(lambda n: n == pote)) == "1:21, 3:7" and vl(H(lambda n: n == nuni)) == "1:21, 1:26, 3:8"
alll = st("3.13", 1, 4); h_all = H(lambda n: n.startswith(alll)); assert vl(h_all) == "3:9, 3:13", vl(h_all)
kti = st("3.10", 11, 4); h_kti = H(lambda n: n.startswith(kti)); assert vl(h_kti) == "1:15, 1:23, 3:10", vl(h_kti)
eik = st("3.10", 9, 4); h_eik = H(lambda n: n.startswith(eik)); assert vl(h_eik) == "3:10", vl(h_eik)
# W2-5 vocabulary
euc = st("3.17", 16, 5); h_euc = H(lambda n: n.startswith(euc)); assert vl(h_euc) == "1:3, 1:12, 2:7, 3:15, 3:17, 4:2", vl(h_euc)
pot = seqhits("3.17", 1, 3); assert vl(pot) == "3:17, 3:23", vl(pot)
assert vl(seqhits("3.17", 1, 3, wit=SBL)) == "3:17"
poi = st("3.17", 5); h_poi = H(lambda n: n == poi); assert vl(h_poi) == "3:17, 3:23", vl(h_poi)
assert vl(H(lambda n: n == poi, wit=SBL)) == vl(h_poi)
syd = st("3.14", 8, 6); h_syd = H(lambda n: n.startswith(syd)); assert vl(h_syd) == "2:19, 3:14", vl(h_syd)
eir = st("3.15", 2, 4); h_eir = H(lambda n: n.startswith(eir)); assert vl(h_eir) == "1:2, 1:20, 3:15", vl(h_eir)
# W2-6 vocabulary
VART = {st("3.18", 0), st("3.19", 0), st("3.20", 0)}
assert len(VART) == 3
voc = [k for k in KEYS if norm(RP[k].split()[0]) in VART and RP[k].split()[1].endswith(",")]
assert vl(voc) == "3:18, 3:19, 3:20, 3:21, 3:22, 4:1", vl(voc)
assert vl([k for k in KEYS if norm(SBL[k].split()[0]) in VART and SBL[k].split()[1].endswith(",")]) == vl(voc)
KY = st("3.18", 9, 4); h_ky = H(lambda n: n.startswith(KY), "3.18", "4.1")
assert vl(h_ky) == "3:18, 3:20, 3:22, 3:23, 3:24 (2), 4:1 (2)", vl(h_ky)
assert vl(H(lambda n: n.startswith(KY), "3.18", "4.1", SBL)) == "3:18, 3:20, 3:22 (2), 3:23, 3:24 (2), 4:1 (2)"
enk = seqhits("3.18", 8, 9); assert vl(enk) == "3:18, 3:20, 4:7, 4:17", vl(enk)
dou = st("3.22", 1)[:4]; h_dou = H(lambda n: dou in n); assert vl(h_dou) == "1:7, 3:11, 3:22 (2), 3:24, 4:1, 4:7, 4:12", vl(h_dou)
hyk = st("3.20", 2, 5); assert vl(H(lambda n: n.startswith(hyk))) == "3:20, 3:22"
eid = st("3.24", 0); h_eid = H(lambda n: n == eid); assert vl(h_eid) == "3:24, 4:1", vl(h_eid)
# W2-7 vocabulary
pre = st("4.2", 1, 6); h_pre = H(lambda n: n.startswith(pre)); assert vl(h_pre) == "1:3, 1:9, 4:2, 4:3, 4:12", vl(h_pre)
ppt = st("4.5", 2, 7); h_ppt = H(lambda n: n.startswith(ppt)); assert vl(h_ppt) == "1:10, 2:6, 4:5", vl(h_ppt)
assert noconn("4.5") and noconn("4.6") and noconn("4.6", SBL)
dei = st("4.4", 4); h_dei = H(lambda n: n == dei); assert vl(h_dei) == "4:4, 4:6", vl(h_dei)
lal = st("4.3", 13, 3); h_lal = H(lambda n: n.startswith(lal)); assert vl(h_lal) == "4:3, 4:4", vl(h_lal)
sop = st("4.5", 1, 4); h_sop = H(lambda n: n.startswith(sop)); assert vl(h_sop) == "1:9, 1:28, 2:3, 2:23, 3:16, 4:5", vl(h_sop)
# W2-8 vocabulary
gno = st("4.7", 4, 4); h_gno = H(lambda n: n.startswith(gno)); assert vl(h_gno) == "1:27, 4:7, 4:9", vl(h_gno)
assert vl(H(lambda n: n.startswith(gno), wit=SBL)) == vl(h_gno)
exh = seqhits("4.9", 9, 10); assert vl(exh) == "4:9, 4:12", vl(exh)
assert vl(seqhits("4.9", 9, 10, wit=SBL)) == vl(exh)
assert vl(H(lambda n: n.startswith(st("4.7", 6, 4)))) == "4:7" and vl(H(lambda n: n.startswith(st("4.9", 1, 5)))) == "4:9"
# W2-9 / W2-10 vocabulary
ASZ = st("4.10", 0); h_asz = H(lambda n: n == ASZ); assert vl(h_asz) == "4:10, 4:12, 4:14", vl(h_asz)
assert vl(H(lambda n: n == ASZ, wit=SBL)) == vl(h_asz)
asp = st("4.10", 0, 4); h_asp = H(lambda n: n.startswith(asp)); assert vl(h_asp) == "4:10, 4:12, 4:14, 4:15, 4:18", vl(h_asp)
assert vl(H(lambda n: n.startswith(asp), wit=SBL)) == vl(h_asp)
lao = st("4.13", 12, 5); h_lao = H(lambda n: n.startswith(lao)); assert vl(h_lao) == "2:1, 4:13, 4:15, 4:16 (2)", vl(h_lao)
epa = st("4.12", 2, 5); assert vl(H(lambda n: n.startswith(epa))) == "1:7, 4:12"
# second-person-plural verb endings -ete, -ate, -asthe, -esthe, -ēte, -ōte (letter-strings; mood and person INFERRED)
END2 = tuple(sorted({st("4.10", 13)[-3:], st("4.16", 7)[-3:], st("4.10", 19)[-4:], st("3.18", 2)[-4:], st("4.12", 16)[-3:], st("4.16", 22)[-3:]}))
assert len(END2) == 6, END2
e2a = [k for k in KEYS if (4, 10) <= k <= (4, 14) for w in RP[k].split() if norm(w).endswith(END2)]
e2b = [k for k in KEYS if (4, 15) <= k <= (4, 18) for w in RP[k].split() if norm(w).endswith(END2)]
assert vl(e2a) == "4:10 (2), 4:12", vl(e2a)
assert vl(e2b) == "4:15, 4:16 (2), 4:17, 4:18", vl(e2b)
assert norm(RP[(4, 10)].split()[13]).endswith(END2) and norm(RP[(4, 10)].split()[19]).endswith(END2) and norm(RP[(4, 12)].split()[16]).endswith(END2)
pau = st("4.18", 5, 4); h_pau = H(lambda n: n.startswith(pau)); assert vl(h_pau) == "1:1, 1:23, 4:18", vl(h_pau)
CHA = st("4.18", 11); h_cha = H(lambda n: n == CHA); assert vl(h_cha) == "1:2, 4:18", vl(h_cha)
AM = st("4.18", 14); assert vl(H(lambda n: n == AM)) == "4:18" and H(lambda n: n == AM, wit=SBL) == []
assert KEYS[-1] == (4, 18)
assert norm(SBL[(3, 25)].split()[1]) == GAR and norm(RP[(3, 25)].split()[1]) == DE
assert norm(RP[(4, 9)].split()[11]) == norm(SBL[(4, 9)].split()[11]) and SBL[(4, 9)].split()[10].endswith("·")
# whitespace word counts of the WEB face, used only in notes
def wc(a, b):
    return sum(len(WEB[k].split()) for k in KEYS if key(a) <= k <= key(b))


assert (wc("2.6", "2.7"), wc("2.6", "2.15"), wc("3.1", "3.4"), wc("3.1", "3.11"), wc("3.5", "3.17")) == (32, 217, 70, 198, 264)
assert (wc("4.10", "4.18"), wc("4.18", "4.18"), wc("4.7", "4.18"), wc("3.22", "4.1"), wc("4.2", "4.6")) == (198, 17, 265, 103, 80)
assert [k for k in KEYS if (2, 6) <= k <= (2, 15) and k not in h_aut] == [(2, 8), (2, 11), (2, 14)]
# witness-pair statements in device notes
assert norm(RP[(2, 18)].split()[11]) == ME[0] and ME[0] not in [norm(w) for w in SBL[(2, 18)].split()]
assert SBL[(2, 21)].endswith(",") and RP[(2, 21)].endswith("-")
assert SBL[(2, 23)].split()[0] != RP[(2, 23)].split()[0] and norm(SBL[(2, 23)].split()[0]) == norm(RP[(2, 23)].split()[0])
assert norm(SBL[(2, 23)].split()[7]) != norm(RP[(2, 23)].split()[7]) and thr in norm(SBL[(2, 23)].split()[7])
assert norm(SBL[(3, 4)].split()[6]) == st("3.5", 4) != st("3.4", 6) and SBL[(3, 4)].split()[6].startswith("⸀")
assert st("3.5", 4) not in [norm(w) for w in SBL[(3, 5)].split()]
assert "⸂" in SBL[(3, 6)] and SBL[(3, 7)].split()[-1].startswith("⸀")
assert [SBL[(3, v)].count("⸀") + SBL[(3, v)].count("⸂") > 0 for v in (13, 14, 15, 16, 17)] == [True] * 5
assert [last(r) for r in ("4.2", "4.3")] == ["·", "·"] and [last(r, SBL) for r in ("4.2", "4.3")] == [",", ","]
assert last("3.7", SBL) == "·" and last("3.7") == "."
assert st("3.18", 4) not in [norm(w) for w in SBL[(3, 18)].split()] and "⸂" in SBL[(3, 20)]
assert norm(SBL[(3, 22)].split()[-1]).startswith(KY) and not st("3.22", 20).startswith(KY)
assert GAR not in [norm(w) for w in SBL[(3, 24)].split()] and GAR in [norm(w) for w in RP[(3, 24)].split()]
assert "(" in SBL[(4, 10)] and "⸂" in SBL[(4, 13)] and "⸂" in SBL[(4, 15)] and SBL[(4, 17)].split()[2].endswith("·")
assert [norm(w) for w in SBL[(4, 12)].split()].count(st("4.12", 7)) == 1 and SBL[(4, 12)].count("⸀") == 3
# ---------------------------------------------------------------- WEB paragraph starts
PARA, ch, flag = set(), None, False
for line in (SRC / "Col_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ COLOSSIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1))))
    if line.strip(): flag = False
WEBPARA = vl([k for k in sorted(PARA) if k >= (2, 6)])
assert WEBPARA == "2:6, 2:8, 2:16, 2:20, 3:1, 3:5, 3:12, 3:14, 3:17, 3:18, 3:19, 3:20, 3:21, 3:22, 4:1, 4:2, 4:5, 4:7, 4:10, 4:12, 4:18", WEBPARA


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rn = [norm(w) for w in RP[k].split()]; want = rn[a:b + 1]
    sw = SBL[k].split(); sn = [norm(w) for w in sw]
    hit = next(((i, i + len(want) - 1) for i in range(len(sn) - len(want) + 1) if sn[i:i + len(want)] == want), None)
    if hit:
        lo, hi = hit
    else:
        mp = {}
        for blk in difflib.SequenceMatcher(None, rn, sn, autojunk=False).get_matching_blocks():
            for i in range(blk.size): mp[blk.a + i] = blk.b + i
        if a in mp: lo = mp[a]
        else:
            before = [i for i in mp if i < a]; lo = mp[max(before)] + 1 if before else 0
        if b in mp: hi = mp[b]
        else:
            after = [i for i in mp if i > b]; hi = mp[min(after)] - 1 if after else len(sw) - 1
        if lo > hi:
            nxt = sw[lo].rstrip(PUNCT) if lo < len(sw) else sw[-1].rstrip(PUNCT)
            assert nxt in SBL[k]
            NSL["sbl"] += 1
            return (f"rp:Col.{r} {sl(RP, r, a, b)} has no counterpart in the staged SBLGNT, whose word at that place "
                    f"is sbl:Col.{k[0]}.{k[1]} {nxt}")
        lo = min(lo, len(sw) - 1); hi = max(hi, lo)
    J = lambda: " ".join(sw[lo:hi + 1])
    while "⸃" in J().split("⸂")[0] and lo > 0: lo -= 1
    while J().count("⸂") > J().count("⸃") and hi < len(sw) - 1: hi += 1
    raw = J()
    if sn[lo:hi + 1] == want and not any(c in raw for c in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[k]
    NSL["sbl"] += 1
    return f"rp:Col.{r} {sl(RP, r, a, b)} against sbl:Col.{k[0]}.{k[1]} {text}"


ROWS = []


def emit(a, b, rationale, refs, rejected, lit, unit, parent, conf, devices, continuation=False):
    global USED
    ks = [k for k in KEYS if key(a) <= k <= key(b)]
    disc, seen = [], set()
    for u in USED:
        if u in seen: continue
        seen.add(u)
        d = disclosure(*u)
        if d: disc.append(d)
    USED = []
    notes = " ".join(devices.split())
    notes += (" Counts in this row are by script (W2_build.py) over the staged RP text of the whole book (1:1-4:18) "
              "unless a narrower range is named, on word forms lower-cased with accents and breathings removed (final "
              "sigma folded); forms and stems are named in Latin letters; 'forms beginning X-' counts words beginning "
              "with that letter-string, 'the form X' counts words equal to it, and 'letter-string X' counts words "
              "containing it; a count of a named form or stem counts those letter-strings only, with no morphology "
              "layer behind it.")
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row (given "
                  "wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, are "
                  "not contiguous, or carry a critical sign): " + "; ".join(disc) + ".")
    else:
        notes += (" No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign "
                  "(MEASURED by the same collation).")
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond "
              "what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"Col.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (" WEB paragraph starts inside the span after its first verse (MEASURED, Col_web_paras.txt): "
              + (", ".join(f"{c}:{v}" for c, v in inner) if inner else "none") + "; the onset verse "
              + ("is" if ks[0] in PARA else "is not") + " a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    kb = key(b)
    signals = [f"RP ends Col.{b} with '{RP[kb][-1]}' (MEASURED)",
               (f"WEB paragraph mark before {a} (MEASURED, orientation only)" if ks[0] in PARA
                else f"no WEB paragraph mark before {a} (MEASURED, orientation only)")]
    ROWS.append({
        "decision_id": f"W2-{len(ROWS) + 1}", "book": "Col", "model_id": "M8_fable",
        "writer_model": "claude-opus-5-5", "writer_part": "W2",
        "span": f"Col.{a}-Col.{b}", "boundary_rationale": " ".join(rationale.split()),
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": " ".join(rejected.split()),
        "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
        "device_notes": notes, "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": continuation})


P06 = "P06 (Warning against the philosophy, 2:6-23)"
P07 = "P07 (Life raised with Christ, 3:1-17)"
P08 = "P08 (Household code, 3:18-4:1)"
P09 = "P09 (Closing exhortations, 4:2-6)"
P10 = "P10 (Personal notes, greetings and signature, 4:7-18)"
CNOTE = ("no connective (de, gar, oun, alla, all, kai) among the first two words, in RP and in the staged SBLGNT "
         "(MEASURED)")
OUNNOTE = (f"oun as second word; verses of {RANGE} whose second word is oun: {vl(oun2)} (MEASURED; the same verses in "
           f"the staged SBLGNT)")
SEAMS = ["2.6", "2.16", "3.1", "3.5", "3.12", "3.18", "4.2", "4.7", "4.10", "4.15"]
assert SEAMS == list(ONSETS)
CO = [key(r) for r in SEAMS if key(r) in PARA]
NOTSEAM = [k for k in sorted(PARA) if k >= (2, 6) and k not in [key(r) for r in SEAMS]]
assert vl(CO) == "2:6, 2:16, 3:1, 3:5, 3:12, 3:18, 4:2, 4:7, 4:10", vl(CO)
assert vl(NOTSEAM) == "2:8, 2:20, 3:14, 3:17, 3:19, 3:20, 3:21, 3:22, 4:1, 4:5, 4:12, 4:18", vl(NOTSEAM)
INDEP = (f"Independence from the WEB paragraph layer (method section 4; MEASURED, Col_web_paras.txt): of the ten row "
         f"onsets of this part, WEB starts a paragraph at {vl(CO)} and not at 4:15; WEB paragraph starts in 2:6-4:18 "
         f"that are not row onsets: {vl(NOTSEAM)}. Each onset that coincides is argued from the Greek in its own row.")

# ================================================================ W2-1  2:6-15
emit("2.6", "2.15",
f"""Onset near: {q('2.6',0,7)} with the command {q('2.6',8,10)} (EXTRACTED): a comparative clause on what was
received, then a command to walk; {OUNNOTE}. The phrase en autō stands in {RANGE} at {vl(enau)} (MEASURED; the same
verses in the staged SBLGNT): three times in the hymn of chapter 1 and five times in 2:6-15, opening here. Onset far:
{q('2.5',12,25)} with the full stop in both editions (EXTRACTED), the last words of the writer's presence in spirit,
participles hanging on the first-person verb of 2:5 (INFERRED). Onset seam grade B: the near face opens a command
with an inferential oun that leans back on 1:24-2:5 (INFERRED); the far face ends a sentence in both editions
(MEASURED). Inside: 2:6-7 is one RP sentence, its only full stop at the end of 2:7 (MEASURED), and carries
{q('2.7',0,4)} and {q('2.7',12,16)} (EXTRACTED). Then the warning {q('2.8',0,6)} (EXTRACTED), with {CNOTE.replace('(MEASURED)', 'at 2:8 (MEASURED)')};
forms beginning blep- stand in RP at {vl(h_blep)} (MEASURED). Its ground opens {q('2.9',0,8)} and runs on through
{q('2.10',0,4)} and {q('2.10',5,12)} to {q('2.11',0,5)} and {q('2.12',5,8)} (EXTRACTED): RP's only full stop in
2:8-2:15 before the end of 2:15 is at the end of 2:12, 2:8 and 2:10 ending with raised points and 2:9 and 2:11 with
commas (MEASURED); the staged SBLGNT has no full stop in 2:8-2:14 and ends 2:12 with a raised point (MEASURED). 2:13
resumes the addressees: {q('2.13',0,3)} with {q('2.13',13,16)} (EXTRACTED), and the participles {q('2.14',0,4)} and
{q('2.15',0,5)} carry the act on (EXTRACTED). The form autō stands in every verse of 2:6-15 save 2:8, 2:11, 2:14:
{vl(h_aut)} (MEASURED, 2:6-2:15). Forms beginning exousi- stand in RP at {vl(h_exo)} and forms beginning arch- at
{vl(h_arc)} (MEASURED, the same in the staged SBLGNT): the pair of 2:10, head of every rule and authority, returns
at 2:15 as the rules and authorities stripped (reading as an inclusio INFERRED). Close near: {q('2.15',6,8)} and
{q('2.15',9,12)} with the full stop in both editions (EXTRACTED); forms beginning thriamb- stand in RP only at 2:15
(MEASURED). Close far: {q('2.16',0,4)} (EXTRACTED), {OUNNOTE.replace(f'verses of {RANGE} whose second word is oun: {vl(oun2)} (MEASURED; the same verses in the staged SBLGNT)', 'see the census above')}:
a third-person prohibition drawing a consequence (INFERRED). Close seam grade B: the near face ends a sentence on
the triumph over the powers that closes the inclusio; the far face opens a new prohibition but leans back on oun,
and the pair tis hymas stands in RP at {vl(tish)} (MEASURED; in the staged SBLGNT at 2:8, 2:16 only), tying the
prohibition of 2:16 to the warning of 2:8 across the seam (INFERRED).""",
[f"{q('2.6',0,7)} [WARRANT-onset:near] as you received Christ Jesus the Lord",
 f"{q('2.6',8,10)} [WARRANT-onset:near] walk in him",
 f"{q('2.5',12,25)} [WARRANT-onset:far] end of the writer's presence in spirit, full stop",
 f"{q('2.8',0,6)} warning: let no one take you captive",
 f"{q('2.9',0,8)} ground: in him dwells all the fullness",
 f"{q('2.10',5,12)} head of every rule and authority",
 f"{q('2.12',5,8)} raised with him",
 f"{q('2.13',0,3)} the addressees resumed",
 f"{q('2.15',0,5)} [WARRANT-close:near] the rules and authorities stripped",
 f"{q('2.15',9,12)} [WARRANT-close:near] triumphing over them, full stop",
 f"{q('2.16',0,4)} [WARRANT-close:far] let no one judge you",
 "web:Col.2.6-Col.2.15 walk in him as you received him; beware of philosophy after the elemental spirits; in him the fullness dwells; you were circumcised, buried and raised with him; he forgave us, cancelled the bond, and triumphed over the powers"],
f"""2:6-7 as a row of its own, with 2:8-15 as the next: WEB starts paragraphs at 2:6 and 2:8 (MEASURED,
Col_web_paras.txt), 2:7 ends a sentence in both editions and 2:8 opens with a new verb and no connective (MEASURED
above); many readers take 2:6-7 as the thesis of the whole warning section. This is a live conventional rival. Not
taken (INFERRED): 2:6-7 is a single command with its participles, about 32 WEB words (MEASURED by whitespace count of
Col_web.txt), and the in-him phrase that names its theme is the thread of 2:9-15 (MEASURED above); the warning of 2:8
is the negative of the same command, walk in him and not after the tradition of men. A second rival cuts at 2:12/2:13,
where RP sets a full stop and 2:13 opens with kai and the resumed addressees (MEASURED above); not taken: the staged
SBLGNT runs 2:12 into 2:13 with a raised point (MEASURED), the forms beginning nekr- stand at 2:12 and 2:13 on both
sides of that full stop (RP at {vl(h_nek)}, MEASURED), and the exousi- pair of 2:10 closes only at 2:15 (INFERRED).
The seam with 2:16-23 is argued above (close seam B). Confidence medium_low: the 2:6-7 rival is live and the row is long
(about 217 WEB words, MEASURED by the same count).""",
"Transition and warning: walk in Christ as received; beware the philosophy; the fullness in him, circumcision and baptism with him, the bond cancelled and the powers stripped",
"exhortation_with_christological_ground", P06, "medium_low",
f"""Comparative transition with inferential oun; agricultural and building metaphors (rooted, built up, established);
warning with blep-; triple kata series (tradition of men, elemental spirits of the world, not Christ); fullness
language (plērōma, peplērōmenoi); circumcision not made with hands (forms beginning peritom- in RP at {vl(h_per)},
MEASURED) and uncircumcision (forms beginning akrob- at {vl(h_akr)}, MEASURED); putting off (forms beginning apekdy- at
{vl(h_apk)}, MEASURED); co-burial and co-raising; the bond of ordinances wiped out and nailed to the cross; triumph
over the powers. Faith words (forms beginning pist- at {vl(h_pis)} in 2:5-2:12, MEASURED). {INDEP} Witness pair: the
staged SBLGNT has no full stop at the end of 2:12 (MEASURED above) and signs at 2:7, 2:11, 2:12, 2:13 (see the
disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-2  2:16-23
emit("2.16", "2.23",
f"""Onset near: {q('2.16',0,4)} with {q('2.16',5,9)} (EXTRACTED): a third-person prohibition about food, drink and
days, drawing a consequence with oun (see W2-1; {OUNNOTE}). Onset far: {q('2.15',9,12)} and the full stop in both
editions (EXTRACTED). Onset seam grade B (argued under W2-1). Inside: {q('2.17',0,4)} with {q('2.17',5,8)} and a full
stop (EXTRACTED); then a second prohibition {q('2.18',0,2)} with {q('2.18',3,9)} (EXTRACTED), {CNOTE.replace('(MEASURED)', 'at 2:18 (MEASURED)')},
and its participle chain to {q('2.19',0,4)} and {q('2.19',18,22)} with a full stop (EXTRACTED). The forms mē and mēde
stand in 2:16-2:23 at {vl(h_me)} (MEASURED, 2:16-2:23), the 2:18 prohibition opening with mēdeis. Then a condition:
{q('2.20',0,3)} with {q('2.20',4,8)} and the question {q('2.20',9,14)} (EXTRACTED); verses of {RANGE} whose first word
is ei: {vl(h_ei)} (MEASURED; the staged SBLGNT also at 1:23, where RP reads one word eige). The slogans
{q('2.21',0,5)} and the phrase {q('2.22',7,13)} end the question, with a question mark (;) at the end of 2:22 in both
editions (MEASURED). Forms
containing dogma stand in RP at {vl(h_dog)} only and forms beginning stoich- at {vl(h_sto)} only (MEASURED): the
ordinances and elemental spirits of 2:8 and 2:14 return here (INFERRED). Close near: {q('2.23',0,5)} with
{q('2.23',6,9)} and {q('2.23',13,20)} and the full stop in both editions (EXTRACTED). Forms beginning tapeinophros-
stand in RP at {vl(h_tap)} and the letter-string thrēsk- at {vl(h_thr)} only (MEASURED, the same in the staged
SBLGNT): the self-abasement and worship of 2:18 return in 2:23 inside the span (reading as an inclusio over 2:18-23
INFERRED). Close far: {q('3.1',0,4)} with {q('3.1',5,7)} (EXTRACTED), {OUNNOTE.replace(f'verses of {RANGE} whose second word is oun: {vl(oun2)} (MEASURED; the same verses in the staged SBLGNT)', 'see the census above')}.
Close seam grade B: the near face ends the evaluation of the regulations with a full stop; the far face opens a
positive command after a condition, but its condition answers the condition of 2:20 (died with, 2:20; raised with,
3:1; forms beginning apethan- in RP at {vl(h_apt)} only, forms beginning synēger- at {vl(h_syg)} only, MEASURED), a
tie across the seam (INFERRED).""",
[f"{q('2.16',0,4)} [WARRANT-onset:near] let no one judge you",
 f"{q('2.15',9,12)} [WARRANT-onset:far] triumph over the powers, full stop",
 f"{q('2.17',5,8)} the body is Christ's",
 f"{q('2.18',0,2)} second prohibition",
 f"{q('2.18',3,9)} self-abasement and worship of angels",
 f"{q('2.20',0,3)} condition: if you died with Christ",
 f"{q('2.20',9,14)} why submit to ordinances",
 f"{q('2.21',0,5)} the slogans",
 f"{q('2.23',6,9)} [WARRANT-close:near] self-made worship and self-abasement return",
 f"{q('2.23',13,20)} [WARRANT-close:near] of no value against the flesh, full stop",
 f"{q('3.1',0,4)} [WARRANT-close:far] if then you were raised with Christ",
 "web:Col.2.16-Col.2.23 let no one judge you in food or feasts, a shadow of things to come; let no one disqualify you, not holding the Head; if you died with Christ, why submit to ordinances; these have a show of wisdom but no value against the flesh"],
f"""Two rows, 2:16-19 and 2:20-23: WEB starts paragraphs at 2:16 and 2:20 (MEASURED, Col_web_paras.txt), and 2:20
opens without a connective on a condition (MEASURED above). This is a live conventional rival. Not taken (INFERRED):
2:20-22 asks the question that 2:16-19 forbids from the other side (submit to ordinances, forbid judging), the
ordinances and elemental-spirit words tie 2:20 back to 2:8 and 2:14 (MEASURED above), and the self-abasement and
worship words of 2:18 return in 2:23 (MEASURED above), so the evaluation of 2:23 closes both halves. A second rival
joins 2:20-23 to 3:1-4 (died with, raised with), cutting at 2:19/2:20; not taken: 3:1 turns from the regulations to the
things above with a command of its own, and 2:23 ends the case against the regulations with a full stop in both
editions (MEASURED for the full stop; INFERRED for the turn). Confidence medium_low: the 2:19/2:20 rival is live and
the onset seam is shared with W2-1, rated medium_low.""",
"Warning applied: let no one judge or disqualify you over food, days and angel worship; if you died with Christ, why submit to ordinances",
"polemical_prohibitions_with_rhetorical_question", P06, "medium_low",
f"""Two third-person prohibitions (mē tis, mēdeis); list of food, drink, feast, new moon, sabbath; shadow and body
antithesis; the Head and the body knit together (forms beginning syndesm- at 2:19, 3:14, MEASURED); conditional
question; quoted slogans with three negated verbs; world words (forms beginning kosm- at {vl(h_kos)}, MEASURED);
flesh (forms beginning sark- at {vl(h_sar)}, MEASURED); evaluation with men (an appearance of wisdom). Witness pair:
at 2:18 the staged SBLGNT has no negative before the seeing verb, at 2:21 it ends with a comma where RP has a dash, at
2:23 its first word is lower-case and the worship compound is spelled thrēskia (MEASURED; see the disclosures where
they fall on quotations). No seam rests on these.""")

# ================================================================ W2-3  3:1-4
emit("3.1", "3.4",
f"""Onset near: {q('3.1',0,4)} with the command {q('3.1',5,7)} and {q('3.1',8,16)} (EXTRACTED): a condition answering
2:20, then a command; {OUNNOTE}; verses whose first word is ei: see W2-2. The form anō stands in RP at {vl(h_anw)}
only (MEASURED). Onset far: {q('2.23',13,20)} and the full stop in both editions (EXTRACTED). Onset seam grade B (see
W2-2). Inside: {q('3.2',0,2)} and {q('3.2',3,7)} (EXTRACTED); the ground {q('3.3',0,1)} with {q('3.3',2,12)}
(EXTRACTED), gar as second word ({vl(gar2)} in RP, MEASURED). RP sets a full stop at the end of each of 3:1, 3:2, 3:3,
3:4 (MEASURED); the staged SBLGNT has its only full stop in 3:1-3:4 at the end of 3:4 (MEASURED), so in SBLGNT the
four verses are one sentence. Forms beginning zōē- stand in RP at {vl(h_zoe)} only (MEASURED). Close near:
{q('3.4',0,6)} with {q('3.4',7,14)} and the full stop in both editions (EXTRACTED): forms beginning phaner- stand in
RP at {vl(h_fan)} (MEASURED), the twice-used revealing verb ending the unit on future glory (INFERRED). Close far:
{q('3.5',0,8)} (EXTRACTED), {OUNNOTE.replace(f'verses of {RANGE} whose second word is oun: {vl(oun2)} (MEASURED; the same verses in the staged SBLGNT)', 'see the census above')}.
Close seam grade B: the near face ends on the future revealing in glory with a full stop in both editions; the far
face opens a new command with oun, and the four-word phrase ta epi tēs gēs stands in RP at {vl(teg)} (MEASURED; in
the staged SBLGNT at 1:20, 3:2, 3:5), so the earthly things of 3:2 are named again at 3:5, a tie across the seam
(INFERRED).""",
[f"{q('3.1',0,4)} [WARRANT-onset:near] if then you were raised with Christ",
 f"{q('3.1',5,7)} [WARRANT-onset:near] seek the things above",
 f"{q('2.23',13,20)} [WARRANT-onset:far] no value against the flesh, full stop",
 f"{q('3.2',0,2)} set your mind on the things above",
 f"{q('3.3',0,1)} ground: you died",
 f"{q('3.4',0,6)} [WARRANT-close:near] when Christ our life is revealed",
 f"{q('3.4',7,14)} [WARRANT-close:near] you too revealed with him in glory, full stop",
 f"{q('3.5',0,8)} [WARRANT-close:far] put to death your members on the earth",
 "web:Col.3.1-Col.3.4 if you were raised with Christ, seek the things above; set your mind there, not on earth; you died and your life is hidden with Christ; when he is revealed you will be revealed with him in glory"],
f"""Join 3:1-4 to 2:20-23 (died with Christ, 2:20; raised with Christ, 3:1), on the paired conditions (MEASURED above
for the first words and stems). Not taken (INFERRED): 2:20-23 rejects a practice and 3:1-4 grounds a new one, and the
commands of 3:1-2 are the base on which the oun commands of 3:5 and 3:12 build. A second rival joins 3:1-4 with
3:5-11 or with 3:5-17, as one section of new life (3:5 opens on oun and repeats ta epi tēs gēs, MEASURED above); not
taken: 3:1-4 is a complete argument from condition to future glory, and 3:5 begins the concrete vice catalogue
(INFERRED); the joined row would also run to about 198 WEB words, while 3:1-4 has about 70 (MEASURED by whitespace
count of Col_web.txt; length is not a ground here, only a note). Confidence medium_low: the onset seam is shared with
W2-2, rated medium_low, and the 2:20-3:4 pairing is a recognised reading.""",
"Seek the things above: raised with Christ, life hidden with him, revealed with him in glory",
"exhortation_with_eschatological_ground", P07, "medium_low",
f"""Conditional with oun answering 2:20; above against earth; spatial image of Christ seated at the right hand of God;
died and hidden; Christ our life; future revealing in glory. Witness pair: at 3:4 the staged SBLGNT reads the
second-person pronoun under a sign where RP has the first person plural (see the disclosure), and it sets raised
points or commas at the ends of 3:1-3:3 (MEASURED above). No seam rests on these.""")

# ================================================================ W2-4  3:5-11
emit("3.5", "3.11",
f"""Onset near: {q('3.5',0,8)} with the list {q('3.5',9,13)} and {q('3.5',17,19)} (EXTRACTED): a command with oun and a
catalogue of vices; {OUNNOTE}. Onset far: {q('3.4',7,14)} and the full stop in both editions (EXTRACTED). Onset seam
grade B (argued under W2-3). Inside: {q('3.6',0,6)} and {q('3.7',0,5)} with an RP full stop at the end of 3:7
(EXTRACTED; the staged SBLGNT has a raised point there, MEASURED); then {q('3.8',0,6)} with the second list
{q('3.8',7,11)} (EXTRACTED). The form pote stands in RP at {vl(H(lambda n: n == pote))} and the form nuni at
{vl(H(lambda n: n == nuni))} (MEASURED): once and now, inside the span. Forms beginning org- stand in RP at {vl(h_org)}
only (MEASURED). Then {q('3.9',0,3)} with {q('3.9',4,7)} and {q('3.10',0,3)} (EXTRACTED): forms beginning apekdy- stand
in RP at {vl(h_apk)} and forms beginning endy- at {vl(h_endy)} only (MEASURED, the latter the same in the staged
SBLGNT). Close near: {q('3.11',0,5)} with {q('3.11',13,19)} and the full stop in both editions (EXTRACTED); forms
beginning akrob- stand in RP at {vl(h_akr)} only and forms beginning peritom- at {vl(h_per)} (MEASURED): the renewal
ends on the removal of the old divisions with Christ all and in all (INFERRED). Close far: {q('3.12',0,1)} with
{q('3.12',2,8)} (EXTRACTED), {OUNNOTE.replace(f'verses of {RANGE} whose second word is oun: {vl(oun2)} (MEASURED; the same verses in the staged SBLGNT)', 'see the census above')}.
Close seam grade B: the near face ends a sentence on a summary formula; the far face opens a new command with oun and
a new address (chosen, holy, beloved), but its verb is the endy- verb of 3:10, a tie across the seam (INFERRED).""",
[f"{q('3.5',0,8)} [WARRANT-onset:near] put to death your members on the earth",
 f"{q('3.5',9,13)} [WARRANT-onset:near] first vice list",
 f"{q('3.4',7,14)} [WARRANT-onset:far] revealed with him in glory, full stop",
 f"{q('3.7',0,5)} once you walked in them",
 f"{q('3.8',0,6)} but now put them all away",
 f"{q('3.9',4,7)} having put off the old man",
 f"{q('3.10',0,3)} and having put on the new",
 f"{q('3.11',13,19)} [WARRANT-close:near] Christ is all and in all, full stop",
 f"{q('3.12',0,1)} [WARRANT-close:far] put on therefore",
 "web:Col.3.5-Col.3.11 put to death sexual immorality and covetousness; the wrath of God comes for these; once you walked in them, but now put away anger and slander; do not lie, having put off the old man and put on the new, where Christ is all and in all"],
f"""One row 3:5-17 (put off, put on), or a seam within at 3:8 or 3:9, with 3:12 continuing the clothing metaphor of
3:9-10 (forms beginning endy- at 3:10 and 3:12 only, MEASURED above). Not taken (INFERRED): 3:5-11 names what is put
to death and put off, ending on the summary formula of 3:11; 3:12-17 names what is put on and how the community lives,
with its own address and its own thanksgiving close (see W2-5); the joined row would be about 264 WEB words
(MEASURED by whitespace count of Col_web.txt; a note, not a ground). A cut at 3:7/3:8 (RP full stop; once and now) is
not taken: nuni de answers pote and does not open a new unit, and the two vice lists stand as a pair (INFERRED).
Confidence medium: both seams are B; the 3:4/3:5 seam is shared with W2-3, whose medium_low rests on its onset, not
this seam; WEB has no paragraph start inside the span (MEASURED, Col_web_paras.txt).""",
"Put to death and put off: two vice lists, the old self put off and the new put on, where Christ is all",
"paraenetic_vice_catalogue_with_ground", P07, "medium",
f"""Two five-member vice lists (sexual and speech vices; member count INFERRED from the commas); wrath of God on the
sons of disobedience; once and now; clothing metaphor (put off, put on); old and new man; renewal after the image of
the creator (forms beginning ktis- at {vl(h_kti)}, MEASURED, echoing the hymn of 1:15-20, INFERRED); list of
abolished divisions (Greek and Jew, circumcision and uncircumcision, barbarian, Scythian, slave, free). Witness pair:
at 3:5 the staged SBLGNT has no pronoun after the members noun, at 3:6 it marks the sons-of-disobedience phrase with
signs, at 3:7 it reads a demonstrative under a sign (see the disclosures where they fall on quotations); its only full
stop in 3:5-3:11 is at 3:11 (MEASURED above). No seam rests on these.""")

# ================================================================ W2-5  3:12-17
emit("3.12", "3.17",
f"""Onset near: {q('3.12',0,1)} with the address {q('3.12',2,8)} and the list {q('3.12',9,14)} (EXTRACTED): a command
with oun, a threefold description of the addressees and a catalogue of virtues; {OUNNOTE}. Onset far: {q('3.11',13,19)}
and the full stop in both editions (EXTRACTED). Onset seam grade B (argued under W2-4). Inside: 3:12-14 is one RP
sentence, its first full stop at the end of 3:14 (MEASURED), and carries {q('3.13',0,4)}, {q('3.13',11,16)} and
{q('3.14',0,5)} with {q('3.14',6,10)} (EXTRACTED). Then {q('3.15',0,9)} with {q('3.15',17,19)} and {q('3.16',0,7)}
(EXTRACTED), third-person commands of peace and word. Forms beginning euchar- stand in RP at
{vl(h_euc)} (MEASURED): at 3:15 and 3:17 inside the span. Close near: {q('3.17',0,5)}, {q('3.17',11,15)} and
{q('3.17',16,22)} with the full stop in both editions (EXTRACTED): a summary command on everything done, ending on
thanks to God (INFERRED). Close far: {q('3.18',0,5)} with {q('3.18',6,9)} (EXTRACTED): a nominative with the article
used as address, {CNOTE}. Verses of {RANGE} whose first word is the plural article (hai, hoi, ta) and whose second word
ends with a comma: {vl(voc)} (MEASURED, the same in the staged SBLGNT); none stands in 3:12-17. Close seam grade A on
the far face (a new addressee group opens a series); grade B on the near face, because the three-word phrase pan ho ti
stands in RP at {vl(pot)} (MEASURED; in the staged SBLGNT at 3:17 only) and the form poiēte at {vl(h_poi)} (MEASURED, the
same in SBLGNT), so 3:17 is echoed inside the household code at 3:23 (INFERRED).""",
[f"{q('3.12',0,1)} [WARRANT-onset:near] put on therefore",
 f"{q('3.12',2,8)} [WARRANT-onset:near] as God's chosen, holy and beloved",
 f"{q('3.11',13,19)} [WARRANT-onset:far] Christ all and in all, full stop",
 f"{q('3.13',11,16)} as Christ forgave you",
 f"{q('3.14',0,5)} above all these, love",
 f"{q('3.15',0,9)} the peace of God rule in your hearts",
 f"{q('3.16',0,7)} the word of Christ dwell in you",
 f"{q('3.17',0,5)} [WARRANT-close:near] whatever you do",
 f"{q('3.17',16,22)} [WARRANT-close:near] giving thanks to God the Father through him, full stop",
 f"{q('3.18',0,5)} [WARRANT-close:far] wives, be subject",
 "web:Col.3.12-Col.3.17 put on compassion, kindness, humility, meekness, patience; bear with and forgive one another; above all, love; let the peace of God rule and the word of Christ dwell in you; whatever you do, do all in the name of the Lord Jesus, giving thanks"],
f"""Join 3:17 to the household code (3:17-4:1), on the WEB paragraph start at 3:17 (MEASURED, Col_web_paras.txt;
orientation only) and on the echo of 3:17 at 3:23 (MEASURED above). Not taken (INFERRED): 3:17 opens with kai and
addresses all the readers, as 3:15 and 3:16 do, and none of the six address forms of the code stands before 3:18
(MEASURED above); 3:17 gathers 3:12-16 under the name of the Lord Jesus and thanksgiving, and 3:23 applies the same
phrase to slaves only. A second rival cuts at 3:14/3:15 (RP full stop; WEB paragraph start at 3:14, MEASURED); not
taken: 3:15 opens with kai and continues the commands to the same readers, and the thanksgiving words at 3:15 and 3:17
bind 3:15-17 to one close (MEASURED above for the forms, INFERRED for the binding). The join with 3:5-11 is treated
under W2-4. Confidence medium: onset B; close A on its far face, B on its near face.""",
"Put on the new life: virtues, forbearance and forgiveness, love, the peace and word of Christ, all done in the name of the Lord with thanks",
"paraenetic_virtue_catalogue_with_summary", P07, "medium",
f"""Five-member virtue list (count INFERRED from the commas); triple address (chosen, holy, beloved); bond of
perfection (forms beginning syndesm- at {vl(h_syd)}, MEASURED); peace (forms beginning eirēn- at {vl(h_eir)}, MEASURED);
the one body; psalms, hymns and spiritual songs; word and deed; name of the Lord Jesus; thanksgiving close. Witness
pair: at 3:13 the staged SBLGNT reads the Lord under a sign where RP reads Christ, at 3:14 a neuter relative, at 3:15
peace of Christ, at 3:16 signs on the song nouns and on the final dative, at 3:17 signs and the subjunctive particle
ean (see the disclosures where they fall on quotations); it has no full stop at the end of 3:16 (MEASURED above). No
seam rests on these.""")

# ================================================================ W2-6  3:18-4:1
emit("3.18", "4.1",
f"""Onset near: {q('3.18',0,5)} with {q('3.18',6,9)} (EXTRACTED): an addressee group named by the plural article and
noun, then a command; {CNOTE}. Verses of {RANGE} whose first word is the plural article (hai, hoi, ta) and whose second
word ends with a comma: {vl(voc)} (MEASURED, the same in the staged SBLGNT): six addresses, all inside this span and
none elsewhere in the book. Onset far: {q('3.17',16,22)} and the full stop in both editions (EXTRACTED). Onset seam:
grade A on the near face (a new address form opens a series); grade B on the far face (argued under W2-5: 3:17 is
echoed at 3:23). Inside: the pairs {q('3.19',0,4)}, {q('3.20',0,6)}, {q('3.21',0,6)}, {q('3.22',0,8)} (EXTRACTED), the
slaves' member running on through {q('3.23',0,5)} with {q('3.23',6,8)}, {q('3.24',9,13)} and {q('3.25',0,5)}
(EXTRACTED). The phrase en kyriō stands in RP at {vl(enk)} (MEASURED, the same in the staged SBLGNT), twice in the
code; forms beginning kyri- stand in 3:18-4:1 at {vl(h_ky)} (MEASURED, 3:18-4:1; the staged SBLGNT has one more at
3:22). Close near: {q('4.1',0,1)} with {q('4.1',2,9)} and {q('4.1',10,17)} and the full stop in both editions
(EXTRACTED): the last address, masters, answers the slaves, and the form eidotes stands in RP at {vl(h_eid)} only
(MEASURED), tying 4:1 to 3:24. Close far: {q('4.2',0,2)} (EXTRACTED): a command to persevere in prayer with no address
noun, {CNOTE}. Close seam grade A on both faces: the code ends with its sixth address and its heavenly-master ground;
the next command has no addressee group and returns to all the readers (INFERRED from the forms quoted).""",
[f"{q('3.18',0,5)} [WARRANT-onset:near] wives, be subject",
 f"{q('3.17',16,22)} [WARRANT-onset:far] thanks to God through him, full stop",
 f"{q('3.19',0,4)} husbands, love",
 f"{q('3.20',0,6)} children, obey",
 f"{q('3.21',0,6)} fathers, do not provoke",
 f"{q('3.22',0,8)} slaves, obey",
 f"{q('3.24',9,13)} you serve the Lord Christ",
 f"{q('4.1',0,1)} [WARRANT-close:near] masters, the sixth address",
 f"{q('4.1',10,17)} [WARRANT-close:near] you too have a Lord in heaven, full stop",
 f"{q('4.2',0,2)} [WARRANT-close:far] continue in prayer",
 "web:Col.3.18-Col.4.1 wives, be subject; husbands, love; children, obey; fathers, do not provoke; servants, obey and work heartily as for the Lord; masters, give what is just, knowing you have a Master in heaven"],
f"""Cut at the chapter number, 3:25/4:1, or set the slaves' member 3:22-4:1 apart (about 103 WEB words, MEASURED by
whitespace count of Col_web.txt). Not taken (INFERRED): chapter numbers never license a seam (strategy convention), and
4:1 completes the masters-slaves pair, tied to 3:24 by eidotes (MEASURED above); the six address forms stand only here
in the book (MEASURED above) and form one series of three pairs, so a cut would divide the series. WEB starts a
paragraph at each address, 3:18-3:22 and 4:1 (MEASURED, Col_web_paras.txt): this follows the members and is no ground
for separate rows. The join of 3:17 is treated under W2-5. Confidence high: the series is closed by its form on both
sides (MEASURED census of the address forms).""",
"Household code: three reciprocal pairs (wives and husbands, children and fathers, slaves and masters), each command grounded in the Lord",
"household_code", P08, "high",
f"""Six direct addresses by article and noun in three reciprocal pairs; subordinate party first; motive clauses (as is
fitting in the Lord, pleasing in the Lord, fearing the Lord); expanded slaves' member with eye-service and
men-pleasing, reward of the inheritance and impartiality; wordplay of kyrioi (earthly masters) and kyrios (the Lord)
(forms beginning doul- at {vl(h_dou)}, MEASURED). Witness pair: at 3:18 the staged SBLGNT has no idiois, at 3:20 it
orders the predicate under signs, at 3:22 it reads the Lord where RP reads God, at 3:23 it begins with the relative
under a sign, at 3:24 it has a compound verb and no gar, at 3:25 its second word is gar where RP has de, at 4:1 it
reads the singular heaven (see the disclosures where they fall on quotations); RP sets full stops at 3:24 and 3:25,
the staged SBLGNT at 3:22 and 3:25 (MEASURED above). No seam rests on these.""")

# ================================================================ W2-7  4:2-6
emit("4.2", "4.6",
f"""Onset near: {q('4.2',0,2)} with {q('4.2',3,7)} (EXTRACTED): a command to persevere in prayer, {CNOTE}; forms
beginning proseu- stand in RP at {vl(h_pre)} (MEASURED), twice here. Onset far: {q('4.1',10,17)} and the full stop in
both editions (EXTRACTED). Onset seam grade A (argued under W2-6). Inside: 4:2-4 is one RP sentence, its first full
stop at the end of 4:4 (MEASURED): {q('4.3',0,4)}, {q('4.3',18,21)} and {q('4.4',0,6)} (EXTRACTED). Then
{q('4.5',0,5)} with {q('4.5',6,8)} (EXTRACTED), {CNOTE.replace('(MEASURED)', 'at 4:5 (MEASURED)')}; forms beginning
peripat- stand in RP at {vl(h_ppt)} (MEASURED). The form dei stands in RP at {vl(h_dei)} only and forms beginning lal-
at {vl(h_lal)} only (MEASURED): how the writer must speak (4:4) and how the readers must answer (4:6) stand at the two
ends of the span (INFERRED). Close near: {q('4.6',0,7)} with {q('4.6',8,14)} and the full stop in both editions
(EXTRACTED). Close far: {q('4.7',0,6)} (EXTRACTED), {CNOTE}: news of the writer's affairs carried by a named envoy
(INFERRED). Close seam grade A on both faces: the near face ends the general commands on answering each one; the far
face opens a new subject, the writer's affairs and his envoys, with the first-person form emē and the future verb of
making known (EXTRACTED).""",
[f"{q('4.2',0,2)} [WARRANT-onset:near] continue in prayer",
 f"{q('4.1',10,17)} [WARRANT-onset:far] a Lord in heaven, full stop",
 f"{q('4.3',0,4)} praying also for us",
 f"{q('4.4',0,6)} that I may reveal it as I must speak",
 f"{q('4.5',0,5)} walk in wisdom toward outsiders",
 f"{q('4.6',0,7)} [WARRANT-close:near] your word always with grace",
 f"{q('4.6',8,14)} [WARRANT-close:near] how you must answer each one, full stop",
 f"{q('4.7',0,6)} [WARRANT-close:far] Tychicus will make known all my affairs",
 "web:Col.4.2-Col.4.6 continue in prayer with thanksgiving; pray for us, that God may open a door for the word; walk in wisdom toward outsiders; let your speech be with grace, that you may know how to answer each one"],
f"""Two rows, 4:2-4 (prayer) and 4:5-6 (conduct toward outsiders): WEB starts a paragraph at 4:5 (MEASURED,
Col_web_paras.txt) and 4:5 opens without a connective (MEASURED above). Not taken (INFERRED): the span is about 80 WEB
words (MEASURED by whitespace count; a note, not a ground), and its halves are bound by the must-speak and must-answer
pair (MEASURED above for dei), both on the word and on those outside the church; neither half stands as a unit of
discourse alone. A join with the household code is not taken: 4:2 has no address noun (MEASURED above). Confidence
high: both seams A; the 4:5 rival divides two short halves of one theme.""",
"Closing exhortations: persevere in prayer, pray for the writer's preaching, walk wisely toward outsiders with gracious speech",
"paraenetic_closing_exhortations", P09, "high",
f"""Prayer and watchfulness with thanksgiving (forms beginning euchar- at {vl(h_euc)}, MEASURED); request for prayer for
the writer (open door for the word, mystery of Christ, in chains); walk in wisdom (forms beginning soph- at {vl(h_sop)},
MEASURED); redeeming the time; speech with grace seasoned with salt. Witness pair: the staged SBLGNT ends 4:2 with a
comma and 4:3 with a comma where RP has a raised point (MEASURED as the last characters of the staged lines; see the
disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-8  4:7-9
emit("4.7", "4.9",
f"""Onset near: {q('4.7',0,6)} with {q('4.7',7,16)} (EXTRACTED): the writer's affairs to be made known by Tychicus, with
his commendation; {CNOTE}. Forms beginning gnōr- stand in RP at {vl(h_gno)} (MEASURED, the same in the staged SBLGNT).
Onset far: {q('4.6',8,14)} and the full stop in both editions (EXTRACTED). Onset seam grade A (argued under W2-7).
Inside: one RP sentence runs from 4:7 to the first full stop inside 4:9, 4:7 and 4:8 ending with raised points
(MEASURED; the staged SBLGNT sets a raised point inside 4:9 where RP has that full stop, MEASURED): {q('4.8',0,6)},
{q('4.8',7,16)}, {q('4.9',0,6)}, {q('4.9',7,10)} (EXTRACTED). Close near: {q('4.9',11,15)} with the full stop in both
editions (EXTRACTED): the making-known verb of 4:7 returns at the end, a frame (INFERRED). Close far: {q('4.10',0,5)}
(EXTRACTED): the greeting formula, {CNOTE}; the form aspazetai stands in RP at {vl(h_asz)} only (MEASURED, the same in
the staged SBLGNT). Close seam grade A on both faces: the near face closes the envoy notice with its frame; the far face
opens a series of greetings with a formula. The two-word phrase ex hymōn stands in RP at {vl(exh)} only (MEASURED),
naming Onesimus and Epaphras as Colossians on both sides of the seam; that is an identification, not a tie of syntax
(INFERRED).""",
[f"{q('4.7',0,6)} [WARRANT-onset:near] Tychicus will make known all my affairs",
 f"{q('4.6',8,14)} [WARRANT-onset:far] how you must answer each one, full stop",
 f"{q('4.8',0,6)} whom I sent for this very purpose",
 f"{q('4.9',0,6)} with Onesimus",
 f"{q('4.9',11,15)} [WARRANT-close:near] they will make known everything here, full stop",
 f"{q('4.10',0,5)} [WARRANT-close:far] Aristarchus greets you",
 "web:Col.4.7-Col.4.9 Tychicus, beloved brother and faithful servant, will make known my affairs; I sent him to comfort your hearts, with Onesimus, one of you; they will tell you everything here"],
f"""One row for all the personal matter, 4:7-18 (about 265 WEB words, MEASURED by whitespace count of Col_web.txt), or
4:7-14 with the envoys and those who greet. Not taken (INFERRED): 4:7-9 is one envoy notice framed by the making-known
verb (MEASURED above), and 4:10 opens the greeting formula that recurs at 4:12 and 4:14 (MEASURED above); the envoys
carry news, the greeters send greetings, and the two are separate epistolary members. Confidence high: both seams A.""",
"Envoy notice: Tychicus and Onesimus sent to make known the writer's affairs and to comfort the readers",
"epistolary_envoy_commendation", P10, "high",
f"""Commendation formulae (beloved brother, faithful servant, fellow slave in the Lord; faithful and beloved brother);
purpose of sending (that he may know, and comfort your hearts); the envoy's name and the companion's name each stand
once in RP (forms beginning tych- at 4:7 only, onēsim- at 4:9 only, MEASURED). Witness pair: at 4:8 the staged SBLGNT
reads second-person plural knowing and our affairs under signs (see the disclosure). No seam rests on these.""")

# ================================================================ W2-9  4:10-14
emit("4.10", "4.14",
f"""Onset near: {q('4.10',0,5)} with {q('4.10',6,10)} (EXTRACTED): the greeting formula with the sender named; {CNOTE};
the form aspazetai stands in RP at {vl(h_asz)} only (MEASURED, the same in the staged SBLGNT). Onset far:
{q('4.9',11,15)} and the full stop in both editions (EXTRACTED). Onset seam grade A (argued under W2-8). Inside: the
parenthesis {q('4.10',11,14)} with {q('4.10',15,20)}, then {q('4.11',0,4)} and {q('4.11',9,16)} (EXTRACTED); the
second formula {q('4.12',0,5)} with the prayer {q('4.12',15,17)} and the ground {q('4.13',0,4)} (EXTRACTED; gar as
second word, see W2-3); the third formula {q('4.14',0,8)} with the full stop in both editions (EXTRACTED), the close
near. Six senders are named (Aristarchus, Mark, Jesus Justus, Epaphras, Luke, Demas; INFERRED from the quotations).
Close far: {q('4.15',0,4)} (EXTRACTED): the greeting stem turns from aspazetai to aspasasthe, the readers bidden to
greet others (the person and mood are the writer's reading of the forms, INFERRED). Forms beginning aspa- stand in RP
at {vl(h_asp)} (MEASURED, the same in the staged SBLGNT), and forms beginning laodik- at {vl(h_lao)} (MEASURED): the
greeting stem and the Laodicea name both cross the 4:14/4:15 seam. Words ending in the letter-strings -ete, -ate,
-asthe, -esthe, -ēte or -ōte stand in 4:10-4:14 at {vl(e2a)} and in 4:15-4:18 at {vl(e2b)} (MEASURED): in 4:10-14 they
stand only inside the parenthesis of 4:10 (opened by peri hou, with its ean condition) and in the hina clause of 4:12
(EXTRACTED), and in 4:15-18 four of the five open or govern their sentence, the fifth standing in a hina clause of 4:16
(INFERRED). Close seam grade B: a full stop in both editions and a turn from greetings sent to greetings bidden, but
the same stem and the same place name continue across it.""",
[f"{q('4.10',0,5)} [WARRANT-onset:near] Aristarchus greets you",
 f"{q('4.9',11,15)} [WARRANT-onset:far] they will make known everything here, full stop",
 f"{q('4.10',6,10)} and Mark",
 f"{q('4.11',9,16)} the only fellow workers of the circumcision",
 f"{q('4.12',0,5)} Epaphras greets you",
 f"{q('4.13',0,4)} I bear him witness",
 f"{q('4.14',0,8)} [WARRANT-close:near] Luke and Demas greet you, full stop",
 f"{q('4.15',0,4)} [WARRANT-close:far] greet the brothers in Laodicea",
 "web:Col.4.10-Col.4.14 Aristarchus greets you, and Mark, and Jesus called Justus, my only fellow workers of the circumcision; Epaphras, one of you, greets you, striving in prayer for you; Luke and Demas greet you"],
f"""One row of greetings 4:10-18 (about 198 WEB words, MEASURED by whitespace count of Col_web.txt), on the greeting
stem that runs from 4:10 to 4:18 (MEASURED above). This is a live rival. Not taken (INFERRED): 4:10-14 is the series of
greetings sent by the writer's companions, three times the same formula with a named sender (MEASURED above), while
4:15-18 is a series of charges to the readers (greet, have it read, tell Archippus, remember) closed by the autograph;
the senders' series ends with the third formula at 4:14. A second rival cuts at 4:11/4:12 (WEB paragraph start at
4:12, MEASURED, Col_web_paras.txt), Epaphras apart as a Colossian (ex hymōn, MEASURED under W2-8); not taken: 4:12
opens with the same formula as 4:10 and 4:14 and belongs to the series. Confidence medium_low: the close seam is B
with a live rival that joins across it.""",
"Greetings from the writer's companions: Aristarchus, Mark, Jesus Justus, Epaphras (with his prayer and labour for the churches of the Lycus valley), Luke and Demas",
"epistolary_greetings_from_companions", P10, "medium_low",
f"""Thrice-repeated greeting formula with sender named; parenthetical instruction about Mark; the circumcision group;
fellow workers for the kingdom of God; Epaphras, servant of Christ, striving in prayers (forms beginning epaphr- at
1:7, 4:12, MEASURED); the three cities of the Lycus valley (Colossae implied, Laodicea, Hierapolis; INFERRED).
Witness pair: at 4:10 the staged SBLGNT spells Mark and Barnabas otherwise and sets the parenthesis in brackets, at
4:12 it reads signs on Christ, stand and fully assured, at 4:13 it reads much toil under signs where RP reads much zeal
(see the disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-10  4:15-18
emit("4.15", "4.18",
f"""Onset near: {q('4.15',0,4)} with {q('4.15',5,12)} (EXTRACTED): the readers bidden to greet the brothers in Laodicea
and Nymphas with the church in the house; {CNOTE}. Onset far: {q('4.14',0,8)} and the full stop in both editions
(EXTRACTED). Onset seam grade B (argued under W2-9). Inside: {q('4.16',0,6)} with {q('4.16',7,14)} (EXTRACTED), the
exchange of letters with Laodicea (forms beginning laodik- in RP at {vl(h_lao)}, MEASURED); {q('4.17',0,2)} with
{q('4.17',3,9)} and {q('4.17',10,12)} (EXTRACTED), a charge to Archippus (forms beginning blep- in RP at
{vl(h_blep)}, MEASURED). Close near: {q('4.18',0,5)}, {q('4.18',6,9)}, {q('4.18',10,13)} and {q('4.18',14)} with the
full stop (EXTRACTED): the autograph greeting, a charge to remember, the grace wish and amen. RP sets four full stops in
4:18, the staged SBLGNT three, and the form amēn stands in RP at 4:18 only and is absent from the staged SBLGNT
(MEASURED). Forms beginning paul- stand in RP at {vl(h_pau)} and the form charis at {vl(h_cha)} only (MEASURED): the
name and the grace of the letter's opening return at its end (INFERRED). Close far: none; 4:18 is the last verse key of
the three staged witnesses (MEASURED), the end of the book. Close seam grade A.""",
[f"{q('4.15',0,4)} [WARRANT-onset:near] greet the brothers in Laodicea",
 f"{q('4.14',0,8)} [WARRANT-onset:far] Luke and Demas greet you, full stop",
 f"{q('4.16',7,14)} have it read in the church of the Laodiceans",
 f"{q('4.17',3,9)} the charge to Archippus",
 f"{q('4.18',0,5)} [WARRANT-close:near] the greeting in my own hand, Paul's",
 f"{q('4.18',10,13)} [WARRANT-close:near] grace wish",
 f"{q('4.18',14)} [WARRANT-close:near] amen, RP only; close far is the end of the book",
 "web:Col.4.15-Col.4.18 greet the brothers in Laodicea and Nymphas and the assembly in his house; have this letter read in Laodicea and read the one from Laodicea; tell Archippus to fulfil his ministry; the greeting in my own hand; remember my chains; grace be with you"],
f"""4:18 as a row of its own (the autograph signature and grace wish, about 17 WEB words, MEASURED by whitespace count of
Col_web.txt), on the WEB paragraph start at 4:18 (MEASURED, Col_web_paras.txt; orientation only) and the turn to the
writer's own hand. This is a live conventional rival. Not taken (INFERRED): the autograph greeting carries the greeting
stem (aspasmos, in the aspa- census above), and its charge to remember is one more command to the readers after those
of 4:15-17; a one-verse signature is the last member of the letter close, not a unit of discourse by itself. The join
with 4:10-14 is treated under W2-9. Confidence medium_low: the onset seam is B and shared with W2-9, rated medium_low,
and the 4:18 rival is live.""",
"Letter close: greetings to Laodicea and Nymphas, the exchange of letters, a charge to Archippus, the autograph signature and grace",
"letter_close_with_instructions_and_signature", P10, "medium_low",
f"""Greeting command; house church; circulation of letters between churches; charge in direct speech (see to the
ministry you received in the Lord, that you fulfil it; forms beginning parelab- at {vl(h_plb)}, MEASURED, the received
of 2:6 and 4:17); autograph signature; remember my chains; grace wish; amen (RP). Witness pair: at 4:15 the staged
SBLGNT reads Nympha and her house under signs, at 4:16 it spells the Laodiceans otherwise under a sign, at 4:17 it sets
a raised point before the charge, and at 4:18 it has no amen (MEASURED; see the disclosures where they fall on
quotations). No seam rests on these.""")
# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    want = [k for k in sorted(WEB) if (2, 6) <= k <= (4, 18)]
    covered, flags = [], []
    for r in ROWS:
        m = re.fullmatch(r"Col\.(\d+)\.(\d+)-Col\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        covered += [k for k in sorted(WEB) if a <= k <= b]
        end = WEB[b].rstrip().rstrip("”’\"') ")
        rp_end = RP[b].rstrip()
        if not end.endswith((".", "?", "!")) or not rp_end.endswith((".", ";")):
            flags.append(r["decision_id"])
            if not r["continuation"]:
                errs.append(f"{r['decision_id']} last verse {b} does not end a sentence in WEB and RP")
    if covered != want:
        errs.append(f"tiling: covered {len(covered)} vs expected {len(want)}")
    tok = re.compile(r"(rp|sbl):Col\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀⸁⸂⸃ ,·;.]*)")
    n = 0

    def strs(x):
        if isinstance(x, str): yield x
        elif isinstance(x, list):
            for y in x: yield from strs(y)
    for r in ROWS:
        for v in r.values():
            for t in strs(v):
                for m in tok.finditer(nfc(t)):
                    n += 1
                    wit = RP if m.group(1) == "rp" else SBL
                    if m.group(4).strip().rstrip(PUNCT) not in wit[(int(m.group(2)), int(m.group(3)))]:
                        errs.append(f"{r['decision_id']} quote not in {m.group(1)} {m.group(2)}:{m.group(3)}: {m.group(4)}")
    return errs, n, flags


if __name__ == "__main__":
    errs, n, flags = checks()
    for e in errs: print("ERROR", e)
    print(f"slices made: rp {NSL['rp']}, sbl {NSL['sbl']}; quotations re-collated in the finished rows: {n}")
    print(f"rows whose last verse does not end in . ? ! (WEB) and . ; (RP): {flags or 'none'}")
    if errs: sys.exit("refusing to write")
    out = HERE / "W2.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {out} rows={len(ROWS)}")
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"])
