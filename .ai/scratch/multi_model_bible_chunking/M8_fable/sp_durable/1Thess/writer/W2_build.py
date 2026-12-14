#!/usr/bin/env python3
"""Build W2.jsonl (1 Thessalonians 4:1-5:28) for the M8 lean process (T741). Writer: claude-opus-5-5.

Every Greek word in a row is sliced from 1Thess_rp.txt / 1Thess_sbl.txt by word index (q / s below); no Greek is
typed here, and search keys are themselves cut from witness words. Every count stated in a row is computed here from
the witness and asserted. The script refuses to write unless every slice collates, the spans tile 4:1-5:28 of
1Thess_web.txt exactly once in order, and every row's last verse ends in . ? ! in WEB and in a full stop in RP (or
the row is a flagged continuation). Read-only on the witnesses. Writes only writer/W2.jsonl.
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
    for line in (SRC / f"1Thess_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 89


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
    return f"rp:1Thess.{r} {sl(RP, r, a, b)}"


def s(r, a, b=None):
    b = a if b is None else b
    NSL["sbl"] += 1
    return f"sbl:1Thess.{r} {sl(SBL, r, a, b)}"


def st(r, i, n=None, wit=RP):
    """search key: accent-stripped lower-case spelling of witness word i of verse r, cut to n letters"""
    return norm(wit[key(r)].split()[i])[:n]


def H(pred, a="1.1", b="5.28", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) for w in wit[k].split() if norm(w) and pred(norm(w))]


def vl(ks):
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in sorted(seen.items())) if seen else "none"


def seqhits(r, a, b, lo="1.1", hi="5.28", wit=RP):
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
DE, GAR, OUN, ALLA, ALL, KAI = st("4.9", 1), st("4.2", 1), st("4.1", 1), st("4.8", 6), st("4.7", 8), st("4.10", 0)
CONN = {DE, GAR, OUN, ALLA, ALL, KAI}
assert len(CONN) == 6


def noconn(r, wit=RP):
    w = [norm(x) for x in wit[key(r)].split()[:2]]
    return not (set(w) & CONN)


def second_is(word, a="1.1", b="5.28", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and len(wit[k].split()) > 1 and norm(wit[k].split()[1]) == word]


def first_is(word, a="1.1", b="5.28", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[0]) == word]


def wc(a, b):
    """whitespace word count of the WEB face, used only in notes"""
    return sum(len(WEB[k].split()) for k in KEYS if key(a) <= k <= key(b))


# ---------------------------------------------------------------- measured values (each asserted)
RANGE = "RP 1 Thessalonians (all 89 verses)"
CLOSES = ("4.8", "4.12", "4.18", "5.11", "5.22", "5.28")
assert [last(r) for r in CLOSES] == ["."] * 6
assert [last(r, SBL) for r in CLOSES] == ["."] * 6
assert last("3.13") == "." and last("3.13", SBL) == "." and vl(dots("3.11", "3.13")) == "3:13"
ONSETS = ("4.1", "4.9", "4.13", "5.1", "5.12", "5.23")
assert [noconn(r) for r in ONSETS] == [False, False, True, False, False, False], [noconn(r) for r in ONSETS]
assert [noconn(r, SBL) for r in ONSETS] == [noconn(r) for r in ONSETS]
assert norm(RP[(4, 1)].split()[1]) == OUN
oun2 = second_is(OUN); assert vl(oun2) == "4:1, 5:6", vl(oun2)
assert vl(second_is(OUN, wit=SBL)) == vl(oun2)
de2 = second_is(DE, "4.1", "5.28"); assert vl(de2) == "4:9, 5:1, 5:4, 5:8, 5:12, 5:14, 5:21, 5:23", vl(de2)
assert vl(second_is(DE, "4.1", "5.28", SBL)) == vl(de2)
gar2 = second_is(GAR, "4.1", "5.28"); assert vl(gar2) == "4:2, 4:3, 4:7, 4:10, 4:14, 4:15, 5:2, 5:3, 5:7", vl(gar2)
peride = seqhits("4.9", 0, 1); assert vl(peride) == "4:9, 5:1" and vl(seqhits("4.9", 0, 1, wit=SBL)) == vl(peride)
CHR = st("4.9", 5); h_chr = H(lambda n: n == CHR); assert vl(h_chr) == "1:8, 4:9, 4:12, 5:1", vl(h_chr)
LOIPON = st("4.1", 0); assert vl(H(lambda n: n == LOIPON)) == "4:1" and vl(H(lambda n: n == LOIPON, wit=SBL)) == "4:1"
loip = st("4.1", 0, 4); h_loip = H(lambda n: n.startswith(loip)); assert vl(h_loip) == "4:1, 4:13, 5:6", vl(h_loip)
ero = st("4.1", 3, 5); h_ero = H(lambda n: n.startswith(ero)); assert vl(h_ero) == "4:1, 5:12", vl(h_ero)
assert vl(H(lambda n: n.startswith(ero), wit=SBL)) == vl(h_ero)
pkl = st("4.1", 6, 6); h_pkl = H(lambda n: n.startswith(pkl)); assert vl(h_pkl) == "2:11, 3:2, 4:1, 4:10, 4:18, 5:11, 5:14", vl(h_pkl)
adv = st("4.1", 2); h_adv = H(lambda n: n == adv, "4.1", "5.28"); assert vl(h_adv) == "4:1, 4:10, 4:13, 5:1, 5:4, 5:12, 5:14, 5:25", vl(h_adv)
# full stops, RP and SBLGNT
assert vl(dots("4.1", "4.8")) == "4:1, 4:2, 4:6, 4:7, 4:8" and vl(dots("4.1", "4.8", SBL)) == vl(dots("4.1", "4.8"))
assert [last(r) for r in ("4.3", "4.4", "4.5")] == ["·", ",", "·"] and [last(r, SBL) for r in ("4.3", "4.4", "4.5")] == [",", ",", ","]
assert vl(dots("4.9", "4.12")) == "4:10, 4:12" and vl(dots("4.9", "4.12", SBL)) == vl(dots("4.9", "4.12"))
assert RP[(4, 10)].split()[12].endswith(".") and SBL[(4, 10)].split()[12].endswith(".")
assert vl(dots("4.13", "4.18")) == "4:13, 4:14, 4:15, 4:17, 4:18" and vl(dots("4.13", "4.18", SBL)) == "4:13, 4:14, 4:17, 4:18"
assert last("4.15", SBL) == "·" and last("4.16") == "·" and last("4.16", SBL) == ","
assert vl(dots("5.1", "5.11")) == "5:1, 5:3, 5:6, 5:7, 5:8, 5:10, 5:11"
assert vl(dots("5.1", "5.11", SBL)) == "5:2, 5:3, 5:5, 5:6, 5:10, 5:11"
assert last("5.2") == "·" and last("5.3") == "." and last("5.3", SBL) == "." and last("5.5") == "·"
assert vl(dots("5.12", "5.22")) == "5:13 (2), 5:14, 5:15, 5:18, 5:22" and vl(dots("5.12", "5.22", SBL)) == vl(dots("5.12", "5.22"))
assert RP[(5, 13)].split()[10].endswith(".") and last("5.15") == "."
assert [last(r) for r in ("5.16", "5.17", "5.19", "5.20", "5.21")] == ["·"] * 5
assert [last(r, SBL) for r in ("5.16", "5.17", "5.19", "5.20", "5.21")] == [",", ",", ",", "·", ","]
assert [len(RP[(5, v)].split()) for v in range(16, 23)] == [2, 2, 12, 4, 3, 6, 5]
assert vl(dots("5.23", "5.28")) == "5:23, 5:24, 5:25, 5:26, 5:27, 5:28 (2)" and vl(dots("5.23", "5.28", SBL)) == "5:23, 5:24, 5:25, 5:26, 5:27, 5:28"
# connectives at verse openings in the closing chapters
assert [noconn(r) for r in ("5.15", "5.16", "5.17", "5.18", "5.19", "5.20", "5.22")] == [True] * 7 and not noconn("5.21")
assert [noconn(r, SBL) for r in ("5.15", "5.16", "5.17", "5.18", "5.19", "5.20", "5.22")] == [True] * 7
assert [noconn(r) for r in ("5.24", "5.25", "5.26", "5.27", "5.28")] == [True] * 5
assert [noconn(r, SBL) for r in ("5.24", "5.25", "5.26", "5.27", "5.28")] == [True] * 5
assert norm(RP[(4, 13)].split()[2]) == DE and norm(SBL[(4, 13)].split()[2]) == DE
assert not noconn("4.3") and not noconn("5.4") and noconn("4.18") and noconn("5.11")
# W2-1 vocabulary
hgs = st("4.3", 7, 6); h_hgs = H(lambda n: n.startswith(hgs)); assert vl(h_hgs) == "4:3, 4:4, 4:7", vl(h_hgs)
hgi = st("4.3", 7, 4); assert vl(H(lambda n: n.startswith(hgi), "4.1", "5.28")) == "4:3, 4:4, 4:7, 5:23"
thl = st("4.3", 3, 5); h_thl = H(lambda n: n.startswith(thl)); assert vl(h_thl) == "4:3, 5:18", vl(h_thl)
aka = st("4.7", 7, 6); h_aka = H(lambda n: n.startswith(aka)); assert vl(h_aka) == "2:3, 4:7", vl(h_aka)
TOI = st("4.8", 0); assert vl(H(lambda n: n == TOI)) == "4:8"
pnm = st("4.8", 13, 5); h_pnm = H(lambda n: n.startswith(pnm)); assert vl(h_pnm) == "1:5, 1:6, 4:8, 5:19, 5:23", vl(h_pnm)
ptg = st("4.2", 3, 6); h_ptg = H(lambda n: n.startswith(ptg)); assert vl(h_ptg) == "4:2", vl(h_ptg)
prg = st("4.11", 15, 6); assert vl(H(lambda n: n.startswith(prg))) == "4:11"
# 4:1-12 echoes (rival)
ppt = st("4.1", 18, 6); h_ppt = H(lambda n: n.startswith(ppt)); assert vl(h_ppt) == "2:12, 4:1, 4:12", vl(h_ppt)
MAL = st("4.1", 24); h_mal = H(lambda n: n == MAL); assert vl(h_mal) == "4:1, 4:10", vl(h_mal)
prs = st("4.1", 23, 6); h_prs = H(lambda n: n.startswith(prs)); assert vl(h_prs) == "2:17, 3:12, 4:1, 4:10", vl(h_prs)
assert wc("4.1", "4.8") == 154 and wc("4.1", "4.12") == 249 and wc("4.1", "4.2") == 45 and wc("4.3", "4.8") == 109
# W2-2 vocabulary
all_ = st("4.9", 17, 5); h_all = H(lambda n: n.startswith(all_)); assert vl(h_all) == "3:12, 4:9, 4:18, 5:11, 5:15", vl(h_all)
erg = st("4.11", 8, 3); h_erg = H(lambda n: n.startswith(erg)); assert vl(h_erg) == "1:3, 2:9, 4:11, 5:13", vl(h_erg)
assert wc("4.9", "4.12") == 95
# W2-3 vocabulary
agn = st("4.13", 4, 5); assert vl(H(lambda n: n.startswith(agn))) == "4:13"
koi = st("4.14", 13, 4); h_koi = H(lambda n: koi in n); assert vl(h_koi) == "4:13, 4:14, 4:15", vl(h_koi)
assert vl(H(lambda n: koi in n, wit=SBL)) == vl(h_koi)
elp = st("4.13", 19, 4); h_elp = H(lambda n: n.startswith(elp)); assert vl(h_elp) == "1:3, 2:19, 4:13, 5:8", vl(h_elp)
par = st("4.15", 15, 6); h_par = H(lambda n: n.startswith(par)); assert vl(h_par) == "2:19, 3:13, 4:15, 5:23", vl(h_par)
zon = st("4.15", 10, 3); h_zon = H(lambda n: n.startswith(zon)); assert vl(h_zon) == "1:9, 4:15, 4:17", vl(h_zon)
plp = st("4.15", 12, 6); h_plp = H(lambda n: n.startswith(plp)); assert vl(h_plp) == "4:15, 4:17", vl(h_plp)
PKA = seqhits("4.18", 1, 2); assert vl(PKA) == "4:18, 5:11" and vl(seqhits("4.18", 1, 2, wit=SBL)) == vl(PKA)
HOSTE = st("4.18", 0); assert vl(first_is(HOSTE)) == "1:7, 4:18"
assert wc("4.13", "4.18") == 157 and wc("4.13", "5.11") == 367
# W2-4 vocabulary
kth = st("5.6", 3, 6); h_kth = H(lambda n: n.startswith(kth)); assert vl(h_kth) == "5:6, 5:7 (2), 5:10", vl(h_kth)
grg = st("5.6", 9, 5); h_grg = H(lambda n: n.startswith(grg)); assert vl(h_grg) == "5:6, 5:10", vl(h_grg)
nep = st("5.6", 11, 3); h_nep = H(lambda n: n.startswith(nep)); assert vl(h_nep) == "5:6, 5:8", vl(h_nep)
hem = st("5.2", 6, 4); h_hem = H(lambda n: n.startswith(hem)); assert vl(h_hem) == "2:9, 3:10, 5:2, 5:4, 5:5, 5:8", vl(h_hem)
nyk = st("5.2", 11, 3); h_nyk = H(lambda n: n.startswith(nyk)); assert vl(h_nyk) == "2:9, 3:10, 5:2, 5:5, 5:7 (2)", vl(h_nyk)
sko = st("5.4", 6, 4); h_sko = H(lambda n: n.startswith(sko)); assert vl(h_sko) == "5:4, 5:5", vl(h_sko)
KLE = st("5.2", 9); h_kle = H(lambda n: n == KLE); assert vl(h_kle) == "5:2, 5:4", vl(h_kle)
assert vl(H(lambda n: n == KLE, wit=SBL)) == vl(h_kle)
sot = st("5.8", 13, 5); h_sot = H(lambda n: n.startswith(sot)); assert vl(h_sot) == "5:8, 5:9", vl(h_sot)
org = st("5.9", 7, 3); h_org = H(lambda n: n.startswith(org)); assert vl(h_org) == "1:10, 2:16, 5:9", vl(h_org)
DIO = st("5.11", 0); assert vl(first_is(DIO)) == "2:18, 3:1, 5:11"
hym = st("5.4", 0); h_hym = first_is(hym, "5.1", "5.11"); assert vl(h_hym) == "5:4", vl(h_hym)
hem1 = st("5.8", 0); assert vl(first_is(hem1, "5.1", "5.11")) == "5:8"
assert wc("5.1", "5.11") == 210 and wc("5.1", "5.3") == 66 and wc("5.4", "5.11") == 144
# W2-5 vocabulary
nou = st("5.12", 15, 6); h_nou = H(lambda n: n.startswith(nou)); assert vl(h_nou) == "5:12, 5:14", vl(h_nou)
PTT = st("5.16", 0); h_ptt = H(lambda n: n == PTT); assert vl(h_ptt) == "1:2, 2:16, 3:6, 4:17, 5:15, 5:16", vl(h_ptt)
pan = st("5.14", 15, 3); h_pan = H(lambda n: n.startswith(pan), "5.12", "5.22"); assert vl(h_pan) == "5:14, 5:15 (2), 5:16, 5:18, 5:21, 5:22", vl(h_pan)
assert vl(H(lambda n: n.startswith(pan), "5.12", "5.22", SBL)) == vl(h_pan)
pse = st("5.17", 1, 6); h_pse = H(lambda n: n.startswith(pse)); assert vl(h_pse) == "1:2, 5:17, 5:25", vl(h_pse)
eir = st("5.3", 3, 4); h_eir = H(lambda n: n.startswith(eir)); assert vl(h_eir) == "1:1, 5:3, 5:13, 5:23", vl(h_eir)
assert wc("5.12", "5.22") == 125 and wc("5.12", "5.15") == 80 and wc("5.16", "5.22") == 45 and wc("5.12", "5.13") == 39
assert wc("5.12", "5.24") == 163
apc = st("5.22", 4, 4); h_apc = H(lambda n: n.startswith(apc)); assert vl(h_apc) == "4:3, 5:22", vl(h_apc)
assert last("5.5", SBL) == "·" and SBL[(5, 5)].count(".") == 1
assert SBL[(5, 13)].count("⸀") == 2 and len(SBL[(5, 13)].split()) == len(RP[(5, 13)].split()) - 1
assert [last(r) for r in ("5.23", "5.24", "5.25", "5.26", "5.27", "5.28")] == ["."] * 6
# W2-6 vocabulary
ADT = seqhits("5.23", 0, 3); assert vl(ADT) == "3:11, 5:23" and vl(seqhits("5.23", 0, 3, wit=SBL)) == vl(ADT)
amp = st("5.23", 20, 5); h_amp = H(lambda n: n.startswith(amp)); assert vl(h_amp) == "2:10, 3:13, 5:23", vl(h_amp)
asp = st("5.26", 0, 4); assert vl(H(lambda n: n.startswith(asp))) == "5:26"
CHA = st("5.28", 1); h_cha = H(lambda n: n == CHA); assert vl(h_cha) == "1:1, 5:28", vl(h_cha)
AM = st("5.28", 9); assert vl(H(lambda n: n == AM)) == "5:28" and H(lambda n: n == AM, wit=SBL) == []
assert vl(first_is(adv)) == "5:25"
assert wc("5.23", "5.28") == 78 and wc("5.23", "5.24") == 38 and wc("5.25", "5.28") == 40
assert KEYS[-1] == (5, 28)
# witness-pair statements in device notes
assert "⸂" in SBL[(4, 1)] and SBL[(4, 1)].count("⸀") == 2 and len(SBL[(4, 1)].split()) > len(RP[(4, 1)].split())
assert norm(SBL[(4, 6)].split()[13]) == norm(RP[(4, 6)].split()[14]) and SBL[(4, 6)].split()[13].startswith("⸀")
assert st("4.6", 13) not in [norm(w) for w in SBL[(4, 6)].split()[11:14]]
assert st("4.11", 10) not in [norm(w) for w in SBL[(4, 11)].split()]
assert st("5.3", 1) not in [norm(w) for w in SBL[(5, 3)].split()] and st("5.5", 1, wit=SBL) == GAR
assert st("5.27", 0) != norm(SBL[(5, 27)].split()[0].lstrip(SIGNS)) and st("5.27", 9) not in [norm(w) for w in SBL[(5, 27)].split()]
assert "⸀" in SBL[(5, 25)] and "⸀" in SBL[(4, 13)]
# ---------------------------------------------------------------- WEB paragraph starts
PARA, MIDPARA, ch, flag, prev = set(), [], None, False, None
for line in (SRC / "1Thess_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 THESSALONIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        prev = (ch, int(m.group(1)))
        if flag: PARA.add(prev)
    elif line.strip() and flag:
        MIDPARA.append(prev)
    if line.strip(): flag = False
WEBPARA = vl([k for k in sorted(PARA) if k >= (4, 1)])
assert WEBPARA == "4:1, 4:9, 4:13, 5:1, 5:12, 5:16, 5:23, 5:24, 5:25, 5:26, 5:28", WEBPARA
assert MIDPARA == [(5, 13)], MIDPARA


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
            return (f"rp:1Thess.{r} {sl(RP, r, a, b)} has no counterpart in the staged SBLGNT, whose word at that place "
                    f"is sbl:1Thess.{k[0]}.{k[1]} {nxt}")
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
    return f"rp:1Thess.{r} {sl(RP, r, a, b)} against sbl:1Thess.{k[0]}.{k[1]} {text}"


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
    notes += (" Counts in this row are by script (W2_build.py) over the staged RP text of the whole book (1:1-5:28) "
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
              + (", ".join(f"1Thess.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    mid = [k for k in ks if k in MIDPARA]
    notes += (" WEB paragraph starts inside the span after its first verse (MEASURED, 1Thess_web_paras.txt): "
              + (", ".join(f"{c}:{v}" for c, v in inner) if inner else "none")
              + ("; a WEB paragraph mark also stands inside verse " + ", ".join(f"{c}:{v}" for c, v in mid)
                 + " (MEASURED)" if mid else "")
              + "; the onset verse " + ("is" if ks[0] in PARA else "is not")
              + " a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    kb = key(b)
    signals = [f"RP ends 1Thess.{b} with '{RP[kb][-1]}' (MEASURED)",
               (f"WEB paragraph mark before {a} (MEASURED, orientation only)" if ks[0] in PARA
                else f"no WEB paragraph mark before {a} (MEASURED, orientation only)")]
    ROWS.append({
        "decision_id": f"W2-{len(ROWS) + 1}", "book": "1Thess", "model_id": "M8_fable",
        "writer_model": "claude-opus-5-5", "writer_part": "W2",
        "span": f"1Thess.{a}-1Thess.{b}", "boundary_rationale": " ".join(rationale.split()),
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": " ".join(rejected.split()),
        "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
        "device_notes": notes, "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": continuation})


P07 = "P07 (Holiness and love, 4:1-12)"
P08 = "P08 (Those who have fallen asleep, 4:13-18)"
P09 = "P09 (Times and seasons, 5:1-11)"
P10 = "P10 (Community exhortations, 5:12-22)"
P11 = "P11 (Closing, 5:23-28)"
CNOTE = ("no connective (de, gar, oun, alla, all, kai) among the first two words, in RP and in the staged SBLGNT "
         "(MEASURED)")
PERIDE = (f"the pair peri de opens a verse of {RANGE} at {vl(peride)} only (MEASURED; the same verses in the staged "
          f"SBLGNT)")
CO = [key(r) for r in ONSETS if key(r) in PARA]
NOTSEAM = [k for k in sorted(PARA) if k >= (4, 1) and k not in [key(r) for r in ONSETS]]
assert vl(CO) == "4:1, 4:9, 4:13, 5:1, 5:12, 5:23", vl(CO)
assert vl(NOTSEAM) == "5:16, 5:24, 5:25, 5:26, 5:28", vl(NOTSEAM)
INDEP = (f"Independence from the WEB paragraph layer (method section 4; MEASURED, 1Thess_web_paras.txt): all six row "
         f"onsets of this part ({vl(CO)}) are WEB paragraph starts; WEB paragraph starts in 4:1-5:28 that are not row "
         f"onsets: {vl(NOTSEAM)}, and a mark inside verse 5:13. The coincidence is total on the onset side, so each "
         f"onset is argued from the Greek in its own row and no row rests on the mark.")

# ================================================================ W2-1  4:1-8
emit("4.1", "4.8",
f"""Onset near: {q('4.1',0,2)} with {q('4.1',3,9)} (EXTRACTED): a transition word, oun, the vocative and two verbs of
request; the form loipon stands in {RANGE} at 4:1 only (MEASURED; the same in the staged SBLGNT), and forms beginning
erōt- stand at {vl(h_ero)} only (MEASURED, the same in the staged SBLGNT), the two openings of the exhortation
chapters. Onset far: {q('3.13',0,5)} and {q('3.13',15,19)} to the full stop of 3:13 in both editions (EXTRACTED), the
last clause of the prayer-wish opened at {q('3.11',0,3)} (EXTRACTED); RP's only full stop in 3:11-3:13 is at the end
of 3:13 (MEASURED). Onset seam grade A: the near face opens a new section with loipon oun, the vocative and the
request verbs (INFERRED reading of loipon as a transition); the far face closes a prayer-wish with a full stop in
both editions (MEASURED). Inside: the request is that, {q('4.1',10,13)}, {q('4.1',14,21)} (EXTRACTED), and 4:2
grounds it, {q('4.2',0,4)} (EXTRACTED). Then the content of the instructions: {q('4.3',0,8)} with
{q('4.3',9,13)} (EXTRACTED), unfolded by infinitives in 4:4-4:6 (RP ends 4:3 and 4:5 with raised points and 4:4 with
a comma; RP's full stops in 4:1-4:8 are at the ends of 4:1, 4:2, 4:6, 4:7, 4:8, the same in the staged SBLGNT,
MEASURED). The sanction {q('4.6',11,14)} (EXTRACTED) and the ground {q('4.7',0,5)} {q('4.7',8,10)} (EXTRACTED)
follow. Forms beginning hagias- stand in {RANGE} at {vl(h_hgs)} only (MEASURED): the sanctification of 4:3 returns at
4:7 (reading as an inclusio INFERRED); forms beginning thelēm- stand at {vl(h_thl)} (MEASURED), and forms beginning
akathar- at {vl(h_aka)} (MEASURED). Close near: {q('4.8',0,5)} with {q('4.8',11,18)} and the full stop in both
editions (EXTRACTED): the form toigaroun stands in RP at 4:8 only (MEASURED), a drawn conclusion naming the Holy
Spirit given to the readers. Close far: {q('4.9',0,3)} with {q('4.9',4,8)} (EXTRACTED); {PERIDE}, and the form chreian
stands at {vl(h_chr)} (MEASURED): a new topic introduced with the same formula as 5:1 (INFERRED). Close seam grade A:
the near face ends a drawn conclusion with a full stop in both editions; the far face opens a new topic with peri de
and the no-need formula.""",
[f"{q('4.1',0,2)} [WARRANT-onset:near] finally then, brothers",
 f"{q('4.1',3,9)} [WARRANT-onset:near] we ask and exhort you in the Lord Jesus",
 f"{q('3.13',15,19)} [WARRANT-onset:far] at the coming of our Lord, end of the prayer-wish, full stop",
 f"{q('4.1',14,21)} how you must walk and please God",
 f"{q('4.2',0,4)} you know the instructions we gave",
 f"{q('4.3',0,8)} this is God's will, your sanctification",
 f"{q('4.3',9,13)} abstain from sexual immorality",
 f"{q('4.6',11,14)} the Lord is an avenger",
 f"{q('4.7',8,10)} but in sanctification",
 f"{q('4.8',0,5)} [WARRANT-close:near] therefore the one who rejects does not reject man",
 f"{q('4.8',11,18)} [WARRANT-close:near] who gives his Holy Spirit to you, full stop",
 f"{q('4.9',0,3)} [WARRANT-close:far] now concerning brotherly love",
 "web:1Thess.4.1-1Thess.4.8 walk and please God as you received from us; this is God's will, your sanctification: abstain from sexual immorality, control your body in holiness, do not wrong a brother; God called us to holiness, and whoever rejects this rejects God who gives his Holy Spirit"],
f"""4:1-12 as one row, the strategy's parent unit (P07): forms beginning peripat- stand in RP at {vl(h_ppt)}, the form
mallon at {vl(h_mal)} and forms beginning periss- at {vl(h_prs)} (MEASURED), so the walking and abounding of 4:1
return in 4:10-4:12. Not taken (INFERRED): those echoes show that 4:9-12 falls under the general request of 4:1, which
is the parent's claim, not that 4:1-12 is one literary unit; the peri de formula at 4:9 opens a new topic exactly as at
5:1 (MEASURED above), and the joined row would run to about {wc('4.1','4.12')} WEB words against {wc('4.1','4.8')}
here (MEASURED by whitespace count of 1Thess_web.txt; a note, not a ground). A second rival takes 4:1-2 as a heading
row (about {wc('4.1','4.2')} WEB words, MEASURED by the same count) over all of 4:1-5:22, with 4:3-8 as the first
topic; not taken: 4:3 opens with gar (second-word gar in 4:1-5:28 at {vl(gar2)}, MEASURED) and states what the
instructions of 4:2 were (INFERRED); forms beginning parangel- stand in RP at 4:2 only (MEASURED). Confidence medium_low:
both seams are A, but the 4:1-12 grouping is a recognised conventional reading that this row shares with W2-2 (also
medium_low), and the 4:1-2 heading reading is held by some readers.""",
"Exhortation to holiness: walk to please God as instructed; God's will is your sanctification, abstinence from sexual immorality, not wronging a brother; to reject this is to reject God who gives the Holy Spirit",
"paraenesis_on_sanctification_with_sanction", P07, "medium_low",
f"""Transition loipon oun with vocative; two request verbs (erōtōmen, parakaloumen; forms beginning parakal- in RP at
{vl(h_pkl)}, MEASURED); appeal to received tradition (parelabete) and to instructions given (parangelias); definition
of God's will as sanctification, unfolded by infinitives; contrast with the Gentiles who do not know God; sanction
(ekdikos) and solemn forewarning; uncleanness against sanctification; concluding toigaroun with the gift of the Spirit
(forms beginning pneum- in RP at {vl(h_pnm)}, MEASURED). Witness pair: at 4:1 the staged SBLGNT reads more words, with a
first hina and a further clause on the readers' present walk under signs; at 4:6 it reads the Lord without the article
under a sign (MEASURED; see the disclosures where they fall on quotations); it ends 4:3, 4:4 and 4:5 with commas
(MEASURED). No seam rests on these. {INDEP}""")

# ================================================================ W2-2  4:9-12
emit("4.9", "4.12",
f"""Onset near: {q('4.9',0,3)} with {q('4.9',4,8)} (EXTRACTED); {PERIDE}; the form chreian stands at {vl(h_chr)}
(MEASURED). Onset far: {q('4.8',11,18)} and the full stop in both editions (EXTRACTED). Onset seam grade A (argued
under W2-1). Inside: {q('4.9',9,13)} with {q('4.9',14,17)} (EXTRACTED), and {q('4.10',0,7)} (EXTRACTED); RP and the
staged SBLGNT both set a full stop inside 4:10 after its twelfth word (MEASURED), and the exhortation resumes:
{q('4.10',13,18)} (EXTRACTED), unfolded in 4:11 by {q('4.11',1,2)}, {q('4.11',7,12)} and {q('4.11',13,15)}
(EXTRACTED). RP's full stops in 4:9-4:12 are inside 4:10 and at the end of 4:12 only (MEASURED; the same in the staged
SBLGNT), so 4:10b-4:12 is one sentence. Close near: {q('4.12',0,5)} with {q('4.12',6,9)} and the full stop in both
editions (EXTRACTED): a purpose clause on conduct toward outsiders. The form chreian of 4:9 returns at 4:12 (MEASURED
above; reading the pair as an inclusio of the section INFERRED). Close far: {q('4.13',0,5)} with {q('4.13',6,8)}
(EXTRACTED): a disclosure formula with de as third word in both editions (MEASURED), the vocative, and a new subject,
the dead; forms beginning agnoe- stand in RP at 4:13 only (MEASURED). Close seam grade A: the near face ends a purpose
clause with a full stop in both editions and closes the need-inclusio; the far face opens a new topic with a
disclosure formula and a new subject (INFERRED reading of the formula).""",
[f"{q('4.9',0,3)} [WARRANT-onset:near] now concerning brotherly love",
 f"{q('4.9',4,8)} [WARRANT-onset:near] you have no need for us to write to you",
 f"{q('4.8',11,18)} [WARRANT-onset:far] who gives his Holy Spirit to you, full stop",
 f"{q('4.9',9,13)} you yourselves are taught by God",
 f"{q('4.10',0,7)} you do it to all the brothers",
 f"{q('4.10',13,18)} we exhort you to abound more",
 f"{q('4.11',1,2)} aspire to live quietly",
 f"{q('4.11',7,12)} work with your own hands",
 f"{q('4.12',0,5)} [WARRANT-close:near] walk properly toward outsiders",
 f"{q('4.12',6,9)} [WARRANT-close:near] and have need of nothing, full stop",
 f"{q('4.13',0,5)} [WARRANT-close:far] we do not want you to be ignorant, brothers",
 "web:1Thess.4.9-1Thess.4.12 concerning brotherly love you need no writing, for God has taught you to love one another, as you do in all Macedonia; abound more, live quietly, mind your own business, work with your hands, that you walk properly toward outsiders and need nothing"],
f"""Join 4:9-12 to 4:1-8 as one row 4:1-12 (see W2-1): the walking of 4:1 returns in 4:12 and the abounding more of 4:1 in
4:10 (MEASURED under W2-1), and this row is short, about {wc('4.9','4.12')} WEB words (MEASURED by whitespace count of
1Thess_web.txt). This is a live rival. Not taken (INFERRED): the peri de topic marker at 4:9 is the same device that
opens 5:1 (MEASURED above), the subject changes from sanctification to brotherly love and work, and the section has its
own need inclusio from 4:9 to 4:12; length is a note, not a ground. A second rival cuts inside 4:10 at the RP full stop
(brotherly love 4:9-10a, quiet life 4:10b-12); not taken: the cut falls mid-verse, and 4:10b continues with de and the
same exhortation to abound in the love just named (INFERRED). Confidence medium_low: the 4:1-12 join is live and the
row is below the size band.""",
"Brotherly love and quiet work: taught by God to love one another; abound more, live quietly, work with your hands, walk properly toward outsiders",
"paraenesis_topic_section_with_purpose", P07, "medium_low",
f"""Peri de topic formula with no-need formula (paraleipsis); theodidaktoi; love one another (forms beginning allēl- in
RP at {vl(h_all)}, MEASURED); commendation (you do it in all Macedonia); exhortation to abound more; chain of three
infinitives (be quiet, mind your own affairs, work with your hands; forms beginning erg- in RP at {vl(h_erg)},
MEASURED); appeal to prior instruction (parēngeilamen, forms beginning parangel- in RP at 4:2 only, and forms beginning
parēngeil- at 4:11 only, MEASURED); purpose clause on outsiders. Witness pair: at 4:9 the staged SBLGNT has a comma
where RP has a raised point, and at 4:11 it has no word for own before hands, under a sign (MEASURED; see the
disclosures where they fall on quotations). No seam rests on these.""")
assert RP[(4, 9)].split()[8].endswith("·") and SBL[(4, 9)].split()[8].endswith(",")

# ================================================================ W2-3  4:13-18
emit("4.13", "4.18",
f"""Onset near: {q('4.13',0,5)} with {q('4.13',6,8)} (EXTRACTED): a disclosure formula, the vocative and the new
subject; forms beginning agnoe- stand in RP at 4:13 only (MEASURED). Onset far: {q('4.12',6,9)} and the full stop in
both editions (EXTRACTED). Onset seam grade A (argued under W2-2). Inside: the purpose {q('4.13',9,11)} with
{q('4.13',12,19)} (EXTRACTED); the ground {q('4.14',0,7)} with {q('4.14',8,13)} (EXTRACTED); the word of the Lord
{q('4.15',0,6)} (EXTRACTED) with {q('4.15',7,12)} and {q('4.15',18,22)} (EXTRACTED); the descent {q('4.16',0,3)} with
{q('4.16',13,15)} and {q('4.16',16,22)} (EXTRACTED); and {q('4.17',0,5)} with {q('4.17',18,23)} (EXTRACTED). The
letter-string koim stands in {RANGE} at {vl(h_koi)} only (MEASURED; the same verses in the staged SBLGNT): the sleepers
of 4:13 are named three times inside 4:13-15 and nowhere else; forms beginning perileip- stand at {vl(h_plp)} only
(MEASURED). RP's full stops in 4:13-4:18 stand at the ends of 4:13, 4:14, 4:15, 4:17, 4:18 (MEASURED; the staged
SBLGNT ends 4:15 with a raised point and has no full stop there, MEASURED); RP ends 4:16 with a raised point
(MEASURED). Close near: {q('4.18',0,6)} with the full stop in both editions (EXTRACTED): the verse opens with hōste
(the form hōste opens a verse of RP at {vl(first_is(HOSTE))} only, MEASURED) and the pair parakaleite allēlous stands
in RP at {vl(PKA)} only (MEASURED; the same in the staged SBLGNT), so the section closes with the formula that also
closes 5:1-11 (INFERRED). Close far: {q('5.1',0,7)} with {q('5.1',8,12)} (EXTRACTED); {PERIDE}. Close seam grade A:
the near face ends on a drawn exhortation formula with a full stop in both editions; the far face opens a new topic
with peri de and the no-need formula.""",
[f"{q('4.13',0,5)} [WARRANT-onset:near] we do not want you to be ignorant, brothers",
 f"{q('4.13',6,8)} [WARRANT-onset:near] concerning those who have fallen asleep",
 f"{q('4.12',6,9)} [WARRANT-onset:far] and have need of nothing, full stop",
 f"{q('4.13',9,11)} that you not grieve",
 f"{q('4.14',0,7)} if we believe that Jesus died and rose",
 f"{q('4.15',0,6)} this we say by the word of the Lord",
 f"{q('4.16',0,3)} the Lord himself",
 f"{q('4.16',13,15)} will descend from heaven",
 f"{q('4.17',18,23)} so we will always be with the Lord",
 f"{q('4.18',0,6)} [WARRANT-close:near] therefore comfort one another with these words, full stop",
 f"{q('5.1',0,7)} [WARRANT-close:far] now concerning the times and the seasons, brothers",
 "web:1Thess.4.13-1Thess.4.18 do not grieve like those without hope for those who have fallen asleep; as Jesus died and rose, God will bring them with him; by the word of the Lord the living will not precede them; the Lord will descend, the dead in Christ rise first, then we are caught up to meet him; comfort one another with these words"],
f"""One row 4:13-5:11 on the return of the Lord, both parts closing on parakaleite allēlous (MEASURED above) and the
sleep and waking words of 5:6-10 (forms beginning katheud- at {vl(h_kth)}, forms beginning grēgor- at {vl(h_grg)},
MEASURED) answering the sleepers of 4:13-15. Not taken (INFERRED): the shared closing formula marks two sections, not
one; 5:1 opens a new topic with the peri de device of 4:9 (MEASURED above), and the subject turns from the fate of the
dead to the time of the day; the joined row would be about {wc('4.13','5.11')} WEB words (MEASURED by whitespace count
of 1Thess_web.txt; a note, not a ground). A second rival cuts at 4:14/4:15, setting the word of the Lord apart; not
taken: 4:15 opens with gar (MEASURED above, the second-word gar census) and grounds 4:14, and the koim census runs
across it (MEASURED above). Confidence high: both seams are A on both faces, with formulae of the letter's own
vocabulary on each side.""",
"Consolation concerning those who have fallen asleep: Jesus died and rose; by a word of the Lord the dead in Christ rise first and the living are caught up with them; comfort one another",
"eschatological_instruction_with_consolation_formula", P08, "high",
f"""Disclosure formula (we do not want you to be ignorant); contrast with the rest who have no hope (forms beginning
elpid- in RP at {vl(h_elp)}, MEASURED); creed-like ground (Jesus died and rose); appeal to a word of the Lord; the
living who remain (forms beginning zōnt- in RP at {vl(h_zon)}, MEASURED); parousia (forms beginning parousi- in RP at
{vl(h_par)}, MEASURED); cry of command, archangel's voice, trumpet of God; the dead in Christ rise first; caught up in
clouds to meet the Lord; closing consolation formula with hōste. Witness pair: at 4:13 the staged SBLGNT reads another form of the
sleeping word under a sign, and it sets a raised point at the end of 4:15 and a comma at the end
of 4:16 (MEASURED; see the disclosures where they fall on quotations). No seam rests on these.""")
assert norm(SBL[(4, 13)].split()[8]) != norm(RP[(4, 13)].split()[8]) and SBL[(4, 13)].split()[8].startswith("⸀")

# ================================================================ W2-4  5:1-11
emit("5.1", "5.11",
f"""Onset near: {q('5.1',0,7)} with {q('5.1',8,12)} (EXTRACTED); {PERIDE}; the form chreian stands at {vl(h_chr)}
(MEASURED). Onset far: {q('4.18',0,6)} and the full stop in both editions (EXTRACTED). Onset seam grade A (argued
under W2-3). Inside: {q('5.2',0,3)} with {q('5.2',5,13)} (EXTRACTED); {q('5.3',0,5)} with {q('5.3',18,21)} and the
full stop in both editions (EXTRACTED); then the turn to the readers {q('5.4',0,6)} (EXTRACTED), the first word of 5:4
being humeis with de second (MEASURED; the form humeis opens no other verse of 5:1-5:11, MEASURED), and
{q('5.5',0,7)} (EXTRACTED). The exhortation {q('5.6',0,3)} with {q('5.6',8,11)} (EXTRACTED), oun as second word (in
{RANGE} at {vl(oun2)} only, MEASURED), is grounded by 5:7 and resumed in {q('5.8',0,4)} with {q('5.8',5,9)}
(EXTRACTED); the ground {q('5.9',0,7)} (EXTRACTED) runs on through 5:10 to {q('5.10',5,12)} (EXTRACTED). The form
kleptēs stands in RP at {vl(h_kle)} only (MEASURED); forms beginning hēmer- stand at {vl(h_hem)}, forms beginning nykt-
at {vl(h_nyk)} and forms beginning skot- at {vl(h_sko)} only (MEASURED): the day, night and darkness words run across
5:2-5:8. RP's full stops in 5:1-5:11 stand at the ends of 5:1, 5:3, 5:6, 5:7, 5:8, 5:10, 5:11 (MEASURED); the staged
SBLGNT's at 5:2, 5:3, 5:5 (inside the verse), 5:6, 5:10, 5:11 (MEASURED). Close near: {q('5.11',0,4)} with
{q('5.11',8,10)} and the full stop in both editions (EXTRACTED): the verse opens with dio (the form dio opens a verse
of RP at 2:18, 3:1, 5:11, MEASURED) and carries the pair parakaleite allēlous, which stands in RP at {vl(PKA)} only
(MEASURED; the same in the staged SBLGNT), the formula that closed 4:13-18. Close far: {q('5.12',0,3)} with
{q('5.12',4,6)} (EXTRACTED): de as second word, the vocative and a request verb; forms beginning erōt- stand in RP at
{vl(h_ero)} only (MEASURED), as in the opening request of 4:1. Close seam grade B: the near face ends on the closing
formula with a full stop in both editions (A on that face); the far face opens a new set of requests with de but no
topic formula of the peri de kind (B on that face, INFERRED).""",
[f"{q('5.1',0,7)} [WARRANT-onset:near] now concerning the times and the seasons, brothers",
 f"{q('5.1',8,12)} [WARRANT-onset:near] you have no need that anything be written to you",
 f"{q('4.18',0,6)} [WARRANT-onset:far] therefore comfort one another with these words, full stop",
 f"{q('5.2',5,13)} the day of the Lord comes like a thief in the night",
 f"{q('5.3',18,21)} they will not escape, full stop",
 f"{q('5.4',0,6)} but you, brothers, are not in darkness",
 f"{q('5.5',0,7)} all of you are sons of light and sons of day",
 f"{q('5.6',0,3)} so then let us not sleep",
 f"{q('5.8',5,9)} putting on the breastplate of faith and love",
 f"{q('5.9',0,7)} God did not appoint us to wrath",
 f"{q('5.10',5,12)} whether we wake or sleep we live with him",
 f"{q('5.11',0,4)} [WARRANT-close:near] therefore comfort one another and build up",
 f"{q('5.11',8,10)} [WARRANT-close:near] as you are doing, full stop",
 f"{q('5.12',0,3)} [WARRANT-close:far] we ask you, brothers",
 "web:1Thess.5.1-1Thess.5.11 of the times you need no writing: the day of the Lord comes like a thief, sudden destruction on those who say peace; but you are children of light and day, so let us watch and be sober, armed with faith, love and hope, for God appointed us to salvation through Christ who died for us; therefore exhort and build up one another"],
f"""Two rows, 5:1-3 and 5:4-11: RP ends 5:3 with a full stop in both editions (MEASURED above), and 5:4 turns from
they to you with humeis de and the vocative (MEASURED above); some readers divide here. Not taken (INFERRED): 5:1-3
(about {wc('5.1','5.3')} WEB words, MEASURED by whitespace count of 1Thess_web.txt) states the topic that 5:4-11
applies, and the thief and day words run across the cut (the form kleptēs at 5:2 and 5:4; hēmer- forms at 5:2 and
5:4, MEASURED above); WEB has no paragraph start at 5:4 (MEASURED, 1Thess_web_paras.txt; orientation only). A second
rival joins 5:1-11 to 4:13-18 (argued under W2-3). A third cuts at 5:8/5:9 (RP full stop at 5:8, 5:9 opening with
hoti); not taken: 5:9-10 grounds the hope of salvation just named (forms beginning sōtēr- in RP at {vl(h_sot)} only,
MEASURED). Confidence medium: both seams hold (A at the onset, B at the close), but the row is long, about
{wc('5.1','5.11')} WEB words (MEASURED by the same count), and the 5:3/5:4 division is a recognised reading.""",
"The day of the Lord: it comes like a thief; you are children of light and day, so watch and be sober, armed with faith, love and hope; God appointed us to salvation; build one another up",
"eschatological_paraenesis_with_closing_formula", P09, "medium",
f"""Peri de topic formula with no-need formula; thief in the night simile; quoted slogan (peace and safety; forms
beginning eirēn- in RP at {vl(h_eir)}, MEASURED); birth-pang simile; contrast they and you; light and darkness, day and
night antitheses; sleep, waking and sobriety (forms beginning nēph- at {vl(h_nep)}, MEASURED); armour image
(breastplate of faith and love, helmet of hope; forms beginning elpid- at {vl(h_elp)}, MEASURED); wrath against
salvation (forms beginning org- at {vl(h_org)}, MEASURED); Christ who died for us; closing formula with dio. Witness
pair: the staged SBLGNT reads no article before day at 5:2, no gar at 5:3, gar after the first word of 5:5, and peri
for huper at 5:10, under signs where they fall, and it sets its full stops otherwise (MEASURED; see the disclosures
where they fall on quotations). No seam rests on these.""")
assert st("5.2", 5) not in [norm(w) for w in SBL[(5, 2)].split()[4:7]]
assert norm(SBL[(5, 10)].split()[2]) != norm(RP[(5, 10)].split()[2]) and SBL[(5, 10)].split()[2].startswith("⸀")

# ================================================================ W2-5  5:12-22
emit("5.12", "5.22",
f"""Onset near: {q('5.12',0,3)} with {q('5.12',4,6)} (EXTRACTED): de as second word, the vocative and a request verb;
forms beginning erōt- stand in RP at {vl(h_ero)} only (MEASURED). Onset far: {q('5.11',0,4)} with {q('5.11',8,10)} and
the full stop in both editions (EXTRACTED). Onset seam grade B (argued under W2-4). Inside: the request for the
leaders runs to the RP full stop inside 5:13, then {q('5.13',11,13)} (EXTRACTED); 5:13 holds two RP full stops
(MEASURED; the same in the staged SBLGNT). Then {q('5.14',0,3)} with {q('5.14',4,6)} (EXTRACTED), four commands, and
{q('5.15',0,7)} with {q('5.15',8,12)} (EXTRACTED). Forms beginning nouthet- stand in RP at {vl(h_nou)} only
(MEASURED): those who admonish (5:12) and the charge to admonish (5:14). 5:16-5:22 are seven short verses of 2, 2,
12, 4, 3, 6 and 5 RP words (MEASURED): {q('5.16',0,1)}, {q('5.17',0,1)}, {q('5.18',0,2)} with {q('5.18',3,11)},
{q('5.19',0,3)}, {q('5.20',0,2)}, {q('5.21',0,2)} (EXTRACTED). None of 5:15-5:20 or 5:22 has a connective among its
first two words, in RP and in the staged SBLGNT (MEASURED); 5:21 has de second (MEASURED above). The form pantote
stands in {RANGE} at {vl(h_ptt)} (MEASURED): it links the last clause of 5:15 to the first word of 5:16 (reading as a
link INFERRED); forms beginning pant- stand in 5:12-5:22 at {vl(h_pan)} (MEASURED, the same in the staged SBLGNT).
RP's full stops in 5:12-5:22 stand at 5:13 (two), 5:14, 5:15, 5:18, 5:22 (MEASURED; the same in the staged SBLGNT);
RP ends 5:16, 5:17, 5:19, 5:20, 5:21 with raised points (MEASURED). Close near: {q('5.22',0,4)} with the full stop in
both editions (EXTRACTED): the last command of the series. Close far: {q('5.23',0,3)} with {q('5.23',4,8)}
(EXTRACTED): the run autos de ho theos stands in RP at {vl(ADT)} only (MEASURED; the same in the staged SBLGNT), the
opening of the prayer-wish that closed 3:11-13 (INFERRED), here with a third-person verb of wishing (mood label
INFERRED). Close seam grade B: the far face opens a prayer-wish with the letter's own formula (A on that face); the
near face ends a series of commands that could in form run on (B on that face, INFERRED).""",
[f"{q('5.12',0,3)} [WARRANT-onset:near] we ask you, brothers",
 f"{q('5.12',4,6)} [WARRANT-onset:near] to know those who labour",
 f"{q('5.11',8,10)} [WARRANT-onset:far] as you are doing, full stop",
 f"{q('5.13',11,13)} be at peace among yourselves",
 f"{q('5.14',0,3)} we exhort you, brothers",
 f"{q('5.14',4,6)} admonish the disorderly",
 f"{q('5.15',8,12)} always pursue the good",
 f"{q('5.16',0,1)} always rejoice",
 f"{q('5.18',3,11)} this is God's will in Christ Jesus for you",
 f"{q('5.19',0,3)} do not quench the Spirit",
 f"{q('5.21',0,2)} test all things",
 f"{q('5.22',0,4)} [WARRANT-close:near] abstain from every form of evil, full stop",
 f"{q('5.23',0,3)} [WARRANT-close:far] may the God of peace himself",
 "web:1Thess.5.12-1Thess.5.22 respect those who labour among you and lead you; be at peace; admonish the disorderly, encourage the faint-hearted, support the weak, be patient; repay no evil; always rejoice, pray, give thanks; do not quench the Spirit or despise prophecies; test all things, hold the good, abstain from evil"],
f"""Two rows, 5:12-15 and 5:16-22: WEB starts a paragraph at 5:16 (MEASURED, 1Thess_web_paras.txt; orientation only),
5:15 ends a sentence in both editions (MEASURED above), and 5:16-22 is a run of short commands without connectives
(MEASURED above) on worship and discernment rather than on relations in the community. This is a live conventional
rival. Not taken (INFERRED): the second-person commands of 5:14-15 run on into 5:16 with no new address or request
verb, the form pantote passes from 5:15 into 5:16 (MEASURED above), and 5:16-22 (about {wc('5.16','5.22')} WEB words,
MEASURED by whitespace count of 1Thess_web.txt) has no opening device of its own; 5:12-22 is one series of
exhortations opened by the request of 5:12 and ended by the prayer-wish of 5:23. A second rival cuts at 5:13/5:14 (the
second request with de and the vocative, MEASURED above; a WEB mark stands inside 5:13, MEASURED), leaving 5:12-13
(about {wc('5.12','5.13')} WEB words) on the leaders; not taken: 5:14 repeats the request pattern of 5:12 inside one
series, and the nouthet- pair ties the two (MEASURED above). A third joins 5:23-24 to this row (argued under W2-6).
Confidence medium_low: the 5:15/5:16 rival is live and the close seam is B.""",
"Community exhortations: respect for leaders, peace, care for the disorderly, faint-hearted and weak, no retaliation; then short commands on joy, prayer, thanksgiving, the Spirit, prophecy and testing",
"paraenetic_series_of_commands", P10, "medium_low",
f"""Request formula with vocative (erōtōmen de, parakaloumen de); three participles describing the leaders; four
asyndetic commands (5:14); prohibition of retaliation with horate mē; asyndetic short commands 5:16-22, many with
pant- words (MEASURED above); God's will named (forms beginning thelēm- in RP at {vl(h_thl)}, MEASURED); the Spirit and
prophecy; testing and holding fast the good, abstaining from evil (forms beginning apech- in RP at {vl(h_apc)} only, MEASURED: the abstaining of 4:3 returns at
5:22, reading as an echo INFERRED). Prayer words (forms beginning proseuch- in RP at {vl(h_pse)}, MEASURED). Witness
pair: at 5:13 the staged SBLGNT reads a longer adverb and the reflexive under signs, and at 5:15 it has no kai after
the pursuing verb under a sign (MEASURED; see the disclosures where they fall on quotations); it ends 5:16, 5:17,
5:19 and 5:21 with commas (MEASURED). No seam rests on these.""")
assert st("5.15", 13) == KAI and KAI not in [norm(w) for w in SBL[(5, 15)].split()[12:14]]

# ================================================================ W2-6  5:23-28
emit("5.23", "5.28",
f"""Onset near: {q('5.23',0,3)} with {q('5.23',4,8)} (EXTRACTED): the run autos de ho theos stands in RP at {vl(ADT)}
only (MEASURED; the same in the staged SBLGNT), opening a prayer-wish as at 3:11 (INFERRED). Onset far: {q('5.22',0,4)}
and the full stop in both editions (EXTRACTED). Onset seam grade B (argued under W2-5). Inside: {q('5.23',9,19)} and
{q('5.23',21,25)} (EXTRACTED): forms beginning parousi- stand at {vl(h_par)} and forms beginning amemp- at {vl(h_amp)}
(MEASURED), so the prayer-wish takes up the words of 3:13 (INFERRED). Then {q('5.24',0,3)} with {q('5.24',4,6)}
(EXTRACTED), and four short members with no connective among the first two words of 5:24-5:28, in RP and in the
staged SBLGNT (MEASURED): {q('5.25',0,3)} (EXTRACTED; the form adelphoi opens a verse of RP at 5:25 only, MEASURED),
{q('5.26',0,6)} (EXTRACTED; forms beginning aspa- stand in RP at 5:26 only, MEASURED), {q('5.27',0,1)} with
{q('5.27',4,6)} (EXTRACTED), and the grace wish. RP's full stops in 5:23-5:28 stand at the end of every verse, with two
in 5:28 (MEASURED); the staged SBLGNT has one in 5:28 (MEASURED). Close near: {q('5.28',0,8)} and {q('5.28',9)} with
the full stop (EXTRACTED): the form charis stands in RP at {vl(h_cha)} only (MEASURED), so the grace of the greeting of
1:1 returns at the end (INFERRED); the form amēn stands in RP at 5:28 only and is absent from the staged SBLGNT
(MEASURED). Close far: none; 5:28 is the last verse key of the three staged witnesses (MEASURED), the end of the book.
Close seam grade A.""",
[f"{q('5.23',0,3)} [WARRANT-onset:near] may the God of peace himself",
 f"{q('5.23',4,8)} [WARRANT-onset:near] sanctify you completely",
 f"{q('5.22',0,4)} [WARRANT-onset:far] abstain from every form of evil, full stop",
 f"{q('5.23',21,25)} at the coming of the Lord",
 f"{q('5.24',0,3)} faithful is he who calls you",
 f"{q('5.25',0,3)} brothers, pray for us",
 f"{q('5.26',0,6)} greet all the brothers with a holy kiss",
 f"{q('5.27',4,6)} that the letter be read",
 f"{q('5.28',0,8)} [WARRANT-close:near] grace wish",
 f"{q('5.28',9)} [WARRANT-close:near] amen, RP only; close far is the end of the book",
 "web:1Thess.5.23-1Thess.5.28 may the God of peace sanctify you completely and keep you blameless at the coming of the Lord; he who calls you is faithful; pray for us; greet the brothers with a holy kiss; have this letter read to all; grace be with you"],
f"""Two rows, 5:23-24 (the prayer-wish and its assurance, about {wc('5.23','5.24')} WEB words) and 5:25-28 (requests,
greeting, adjuration and grace, about {wc('5.25','5.28')} WEB words; MEASURED by whitespace count of 1Thess_web.txt),
or 5:23-24 joined to 5:12-22 as the close of the exhortations (as 3:11-13 closes 1:2-3:10): WEB starts paragraphs at
5:23, 5:24, 5:25, 5:26 and 5:28 (MEASURED, 1Thess_web_paras.txt; orientation only), and 5:25 opens with the vocative
and a new request (MEASURED above). This is a live conventional rival. Not taken (INFERRED): the prayer-wish of 5:23
gathers words of the letter (sanctify, peace, parousia, blameless; MEASURED above) as the letter's own closing, and
the members after it (assurance, request, greeting, adjuration, grace) are each one or two clauses with no section
device of their own; the joined 5:12-24 would run to about {wc('5.12','5.24')} WEB words (MEASURED by the same count;
a note, not a ground). Confidence medium_low: the 5:24/5:25 rival is live and the onset seam is B.""",
"Letter close: prayer-wish for complete sanctification at the coming of the Lord, assurance of God's faithfulness, request for prayer, holy kiss, adjuration to read the letter, grace",
"letter_close_with_prayer_wish_and_benediction", P11, "medium_low",
f"""Prayer-wish with autos de ho theos (as 3:11); triad spirit, soul and body; blamelessness at the parousia (as 3:13);
faithfulness formula with relative clause; request for prayer (forms beginning proseuch- in RP at {vl(h_pse)}, MEASURED); holy kiss;
adjuration by the Lord that the letter be read to all; grace benediction; amen (RP). Witness pair: at 5:25 the staged
SBLGNT marks the prayer verb with a sign, at 5:27 it reads a compound adjuration verb and no word for holy, under
signs, and at 5:28 it has no amen (MEASURED; see the disclosures where they fall on quotations). No seam rests on
these.""")
# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    want = [k for k in sorted(WEB) if (4, 1) <= k <= (5, 28)]
    covered, flags = [], []
    for r in ROWS:
        m = re.fullmatch(r"1Thess\.(\d+)\.(\d+)-1Thess\.(\d+)\.(\d+)", r["span"])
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
    tok = re.compile(r"(rp|sbl):1Thess\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀⸁⸂⸃ ,·;.]*)")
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
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        errs.append(f"more than half the rows are high ({highs} of {len(ROWS)})")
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
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"], wc(*[x.split(".", 1)[1] for x in r["span"].split("-")]))
