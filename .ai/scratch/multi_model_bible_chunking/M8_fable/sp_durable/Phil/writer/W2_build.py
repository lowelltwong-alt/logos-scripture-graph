#!/usr/bin/env python3
"""Build W2.jsonl (Philippians 3:1-4:23) for the M8 lean process (T739). Writer: claude-opus-5-5.

Every Greek word in a row is sliced from Phil_rp.txt / Phil_sbl.txt by word index (q / s below); no Greek is typed
here, and search keys are themselves cut from witness words. Every count stated in a row is computed here from the
witness and asserted. The script refuses to write unless every slice collates, the spans tile 3:1-4:23 of
Phil_web.txt exactly once in order, and every row's last verse ends in . ? ! in WEB and in a full stop in RP (or the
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
    for line in (SRC / f"Phil_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 104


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
    return f"rp:Phil.{r} {sl(RP, r, a, b)}"


def s(r, a, b=None):
    b = a if b is None else b
    NSL["sbl"] += 1
    return f"sbl:Phil.{r} {sl(SBL, r, a, b)}"


def st(r, i, n=None, wit=RP):
    """search key: accent-stripped lower-case spelling of witness word i of verse r, cut to n letters"""
    return norm(wit[key(r)].split()[i])[:n]


def H(pred, a="1.1", b="4.23", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) for w in wit[k].split() if norm(w) and pred(norm(w))]


def vl(ks):
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in sorted(seen.items())) if seen else "none"


def seqhits(r, a, b, lo="1.1", hi="4.23", wit=RP):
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
DE, GAR, OUN, ALLA, ALL, KAI = st("3.12", 8), st("3.3", 1), st("3.8", 2), st("3.8", 0), st("3.7", 0), st("3.3", 9)
CONN = {DE, GAR, OUN, ALLA, ALL, KAI}
assert len(CONN) == 6


def noconn(r, wit=RP):
    w = [norm(x) for x in wit[key(r)].split()[:2]]
    return not (set(w) & CONN)


def second_is(word, a="1.1", b="4.23", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[1]) == word]


# ---------------------------------------------------------------- measured values (each asserted)
RANGE = "RP Philippians (all 104 verses)"
CLOSES = ("3.11", "3.16", "4.1", "4.3", "4.7", "4.9", "4.20", "4.23")
assert [last(r) for r in CLOSES] == ["."] * 8
assert [last(r, SBL) for r in CLOSES] == ["."] * 8
assert last("2.30") == "." and last("2.30", SBL) == "."
ONSETS = ("3.1", "3.12", "3.17", "4.2", "4.4", "4.8", "4.10", "4.21")
# connective among the first two words of each onset verse, both witnesses
assert [noconn(r) for r in ONSETS] == [True, True, True, True, True, True, False, True]
assert [noconn(r, SBL) for r in ONSETS] == [True, True, True, True, True, True, False, True]
assert noconn("3.2") and noconn("3.2", SBL) and noconn("4.1") and noconn("4.5") and noconn("4.6") and noconn("4.11")
assert noconn("4.14") and noconn("4.17") and noconn("3.13") and noconn("4.22") and noconn("4.23")
assert not noconn("3.7") and not noconn("4.7") and not noconn("4.15") and not noconn("3.15")
# phrase of finality to loipon
tl = seqhits("3.1", 0, 1); assert vl(tl) == "3:1, 4:8", vl(tl)
assert vl(seqhits("3.1", 0, 1, wit=SBL)) == vl(tl)
loi = st("3.1", 1, 4); h_loi = H(lambda n: n.startswith(loi)); assert vl(h_loi) == "1:13, 3:1, 4:3, 4:8", vl(h_loi)
ADV = st("3.1", 2)
assert norm(RP[(3, 1)].split()[2]) == ADV and norm(RP[(4, 8)].split()[2]) == ADV
assert norm(SBL[(3, 1)].split()[2]) == ADV and norm(SBL[(4, 8)].split()[2]) == ADV
ade = st("3.1", 2, 5); h_ade = H(lambda n: n.startswith(ade))
assert vl(h_ade) == "1:12, 1:14, 2:25, 3:1, 3:13, 3:17, 4:1, 4:8, 4:21", vl(h_ade)
# rejoice in the Lord
cel = seqhits("3.1", 4, 6); assert vl(cel) == "3:1, 4:4", vl(cel)
assert vl(seqhits("3.1", 4, 6, wit=SBL)) == vl(cel)
chai = st("3.1", 4, 4); h_chai = H(lambda n: n.startswith(chai)); assert vl(h_chai) == "1:18, 2:17, 2:18, 3:1, 4:4 (2)", vl(h_chai)
assert dots("3.1", "3.1") == [(3, 1), (3, 1)] and RP[(3, 1)].split()[6].endswith(".")
blep = st("3.2", 0, 4); h_blep = H(lambda n: n.startswith(blep)); assert vl(h_blep) == "3:2 (3)", vl(h_blep)
tom = st("3.2", 9)[4:7]; h_tom = H(lambda n: tom in n); assert vl(h_tom) == "3:2, 3:3, 3:5", vl(h_tom)
sar = st("3.3", 17, 3); h_sar = H(lambda n: n.startswith(sar)); assert vl(h_sar) == "1:22, 1:24, 3:3, 3:4 (2)", vl(h_sar)
assert vl(dots("3.2", "3.6")) == "3:6" and [last(r) for r in ("3.2", "3.3", "3.4", "3.5")] == ["·", "·", "·", ","]
assert vl(dots("3.2", "3.6", SBL)) == "3:2, 3:4, 3:6", vl(dots("3.2", "3.6", SBL))
ker = st("3.7", 4, 4); h_ker = H(lambda n: n.startswith(ker)); assert vl(h_ker) == "1:21, 3:7, 3:8", vl(h_ker)
ZEM = (st("3.7", 10, 3), st("3.8", 22, 4)); h_zem = H(lambda n: n.startswith(ZEM))
assert vl(h_zem) == "3:7, 3:8 (2)", vl(h_zem)
HEG = (st("3.8", 4, 4), st("3.7", 6, 3)); h_heg = H(lambda n: n.startswith(HEG))
assert vl(h_heg) == "2:3, 2:6, 2:25, 3:7, 3:8 (2)", vl(h_heg)
assert vl(dots("3.8", "3.11")) == "3:11" and [last(r) for r in ("3.7", "3.8", "3.9", "3.10")] == [".", ",", "·", ","]
ana = st("3.10", 7, 6); h_ana = H(lambda n: ana in n); assert vl(h_ana) == "3:10, 3:11", vl(h_ana)
mor = st("3.10", 15)[3:7]; h_mor = H(lambda n: mor in n); assert vl(h_mor) == "2:6, 2:7, 3:10, 3:21", vl(h_mor)
oh = seqhits("3.12", 0, 1); assert vl(oh) == "3:12, 4:11, 4:17", vl(oh)
assert vl(seqhits("3.12", 0, 1, wit=SBL)) == vl(oh)
# take-hold vocabulary of 3:12-13: words containing the letter-strings lab or leph or lemph
LAB = (st("3.12", 3)[1:4], st("3.12", 15)[4:7], st("3.12", 15, wit=SBL)[4:8])
assert len(set(LAB)) == 3
h_lab = H(lambda n: any(x in n for x in LAB)); assert vl(h_lab) == "2:7, 3:12 (3), 3:13, 4:9", vl(h_lab)
KATL = (st("3.12", 11, 5), st("3.12", 15, 5), st("3.13", 5, 6))
assert len(set(KATL)) == 3
h_katl = H(lambda n: n.startswith(KATL)); assert vl(h_katl) == "3:12 (2), 3:13", vl(h_katl)
tel = st("3.15", 2, 5); h_tel = H(lambda n: tel in n); assert vl(h_tel) == "3:12, 3:15", vl(h_tel)
dio = st("3.12", 7, 3); h_dio = H(lambda n: n.startswith(dio)); assert vl(h_dio) == "3:6, 3:12, 3:14", vl(h_dio)
assert vl(H(lambda n: n.startswith(dio), wit=SBL)) == vl(h_dio)
assert vl(dots("3.12", "3.16")) == "3:12, 3:14, 3:16" and [last(r) for r in ("3.13", "3.15")] == [",", "·"]
assert vl(second_is(OUN, "3.1", "4.23")) == "3:15", vl(second_is(OUN, "3.1", "4.23"))
fro = st("3.15", 4, 4); EFRO = st("4.10", 16, 5)
h_fro = H(lambda n: n.startswith(fro) or n.startswith(EFRO))
assert vl(h_fro) == "1:7, 2:2 (2), 2:5, 3:15 (2), 3:16, 3:19, 4:2, 4:10 (2)", vl(h_fro)
h_fro_s = H(lambda n: n.startswith(fro) or n.startswith(EFRO), wit=SBL)
assert vl(h_fro_s) == "1:7, 2:2 (2), 2:5, 3:15 (2), 3:19, 4:2, 4:10 (2)", vl(h_fro_s)
# SBLGNT 3:16 is RP 3:16 without its last four words (norm comparison)
r316 = [norm(w) for w in RP[(3, 16)].split()]; s316 = [norm(w) for w in SBL[(3, 16)].split()]
assert r316[:7] == s316 and len(r316) == 11
tafr = seqhits("4.2", 5, 7); assert vl(tafr) == "3:16, 4:2", vl(tafr)
assert vl(seqhits("4.2", 5, 7, wit=SBL)) == "4:2"
mim = st("3.17", 0)[3:8]; h_mim = H(lambda n: mim in n); assert vl(h_mim) == "3:17", vl(h_mim)
per = st("3.17", 8, 7); h_per = H(lambda n: n.startswith(per)); assert vl(h_per) == "3:17, 3:18", vl(h_per)
hou = st("3.17", 7, 4); h_hou = H(lambda n: n.startswith(hou)); assert vl(h_hou) == "3:17, 4:1", vl(h_hou)
gar2 = second_is(GAR); assert vl(gar2) == "1:8, 1:18, 1:19, 1:21, 2:5, 2:20, 2:27, 3:3, 3:18, 3:20", vl(gar2)
assert vl(second_is(GAR, "3.1", "4.23", SBL)) == "3:3, 3:18, 3:20"
assert vl(dots("3.17", "3.21")) == "3:17, 3:19, 3:21" and [last(r) for r in ("3.18", "3.20")] == ["·", "·"]
assert vl(dots("3.17", "3.21", SBL)) == "3:19, 3:21", vl(dots("3.17", "3.21", SBL))
som = st("3.21", 3, 3); h_som = H(lambda n: n.startswith(som)); assert vl(h_som) == "1:20, 3:21 (2)", vl(h_som)
tap = st("3.21", 5, 6); h_tap = H(lambda n: tap in n); assert vl(h_tap) == "2:3, 2:8, 3:21, 4:12", vl(h_tap)
dox = st("3.19", 11, 3); h_dox = H(lambda n: n.startswith(dox)); assert vl(h_dox) == "1:11, 2:11, 3:19, 3:21, 4:19, 4:20", vl(h_dox)
hos = st("4.1", 0); h_hos = H(lambda n: n == hos); assert vl(h_hos) == "1:13, 2:12, 4:1", vl(h_hos)
assert vl(H(lambda n: n == hos, wit=SBL)) == vl(h_hos)
assert norm(RP[(2, 12)].split()[1]) == st("4.1", 14)
agp = st("4.1", 3, 6); h_agp = H(lambda n: n.startswith(agp)); assert vl(h_agp) == "2:12, 4:1 (2)", vl(h_agp)
stk = st("4.1", 11, 4); h_stk = H(lambda n: n.startswith(stk)); assert vl(h_stk) == "1:27, 4:1", vl(h_stk)
enk = seqhits("4.1", 12, 13); assert vl(enk) == "1:14, 2:19, 2:24, 2:29, 3:1, 4:1, 4:2, 4:4, 4:10", vl(enk)
pak = st("4.2", 1, 5); h_pak = H(lambda n: n.startswith(pak)); assert vl(h_pak) == "2:1, 4:2 (2)", vl(h_pak)
NAMES = (st("4.2", 0, 4), st("4.2", 3, 5), st("4.3", 16, 4))
h_nam = H(lambda n: n.startswith(NAMES)); assert vl(h_nam) == "4:2 (2), 4:3", vl(h_nam)
SG2 = {st("4.3", 3), st("4.3", 3)[0] + st("3.1", 2)[-2:], st("4.3", 3)[0] + st("3.1", 3)[-2:], st("4.3", 3)[0] + st("3.1", 10)[0]}
assert len(SG2) == 4
h_sg2 = H(lambda n: n in SG2); assert vl(h_sg2) == "4:3", vl(h_sg2)
assert vl(dots("4.2", "4.3")) == "4:2, 4:3"
eir = st("4.7", 2, 4); h_eir = H(lambda n: n.startswith(eir)); assert vl(h_eir) == "1:2, 4:7, 4:9", vl(h_eir)
assert vl(H(lambda n: n.startswith(eir), wit=SBL)) == vl(h_eir)
assert vl(dots("4.4", "4.7")) == "4:4, 4:5 (2), 4:6, 4:7", vl(dots("4.4", "4.7"))
assert vl(dots("4.4", "4.7", SBL)) == "4:4, 4:5, 4:7", vl(dots("4.4", "4.7", SBL))
hosa = st("4.8", 3); h_hosa = H(lambda n: n == hosa); assert vl(h_hosa) == "4:8 (6)", vl(h_hosa)
man = st("4.9", 2, 4); h_man = H(lambda n: n.startswith(man))
assert vl(h_man) == "4:9, 4:11", vl(h_man)
assert vl(dots("4.8", "4.9")) == "4:8, 4:9" and vl(dots("4.8", "4.9", SBL)) == "4:9"
chr_ = st("4.16", 10, 4); h_chr = H(lambda n: n.startswith(chr_)); assert vl(h_chr) == "2:25, 4:16, 4:19", vl(h_chr)
hys = st("4.11", 3, 5); h_hys = H(lambda n: n.startswith(hys)); assert vl(h_hys) == "2:30, 4:11, 4:12", vl(h_hys)
koi = st("4.15", 17)[2:7]; h_koi = H(lambda n: koi in n); assert vl(h_koi) == "1:5, 1:7, 2:1, 3:10, 4:14, 4:15", vl(h_koi)
epa = st("4.18", 8, 5); h_epa = H(lambda n: n.startswith(epa)); assert vl(h_epa) == "2:25, 4:18", vl(h_epa)
pli = st("4.19", 4, 4); h_pli = H(lambda n: pli in n); assert vl(h_pli) == "1:11, 2:2, 2:30, 4:18, 4:19", vl(h_pli)
phi = st("4.15", 4, 7); h_phi = H(lambda n: n.startswith(phi)); assert vl(h_phi) == "4:15", vl(h_phi)
am = st("4.20", 13); h_am = H(lambda n: n == am); assert vl(h_am) == "4:20, 4:23", vl(h_am)
assert vl(H(lambda n: n == am, wit=SBL)) == "4:20"
asp = st("4.21", 0, 4); h_asp = H(lambda n: n.startswith(asp)); assert vl(h_asp) == "4:21 (2), 4:22", vl(h_asp)
chs = st("4.23", 1); h_chs = H(lambda n: n == chs); assert vl(h_chs) == "1:2, 4:23", vl(h_chs)
assert vl(dots("4.10", "4.20")) == "4:10, 4:11, 4:12, 4:13, 4:14, 4:16, 4:17, 4:18, 4:19, 4:20 (2)", vl(dots("4.10", "4.20"))
assert KEYS[-1] == (4, 23)
assert norm(RP[(4, 20)].split()[1]) == DE and norm(SBL[(4, 20)].split()[1]) == DE
assert [last(r, SBL) for r in ("4.11", "4.12", "4.15")] == ["·", "·", ","]
aut = st("4.11", 11, 6); h_aut = H(lambda n: n.startswith(aut)); assert vl(h_aut) == "4:11", vl(h_aut)
assert [norm(w) for w in RP[(3, 8)].split()[1:3]] != [] and len(SBL[(3, 8)].split()[1].split()) == 1 and norm(SBL[(3, 8)].split()[1]).startswith(norm(RP[(3, 8)].split()[1]) + norm(RP[(3, 8)].split()[2]))
# witness-pair statements in device notes
assert norm(RP[(3, 5)].split()[0]) == norm(SBL[(3, 5)].split()[0]) and RP[(3, 5)].split()[0] != SBL[(3, 5)].split()[0]
_s38 = [norm(w) for w in SBL[(3, 8)].split()]; _i = _s38.index(st("3.8", 25))
assert _s38[_i + 1] == st("3.8", 27) and st("3.8", 26) == st("3.8", 7)
_s321 = [norm(w) for w in SBL[(3, 21)].split()]; assert _s321[6:8] == [st("3.21", 6), st("3.21", 11)]
assert norm(SBL[(4, 13)].split()[-1]) == st("4.13", 5) and SBL[(4, 13)].split()[-1].startswith("⸀")
assert [norm(w) for w in SBL[(4, 3)].split()[4:6]] == [st("4.3", 5), st("4.3", 4)]
# first-person singular pronoun forms ego, mou, moi, me, emoi, emou, emauton (cut from witness words)
SG1 = {st("3.13", 1), st("3.1", 3), st("3.7", 3), st("4.13", 5), st("4.9", 10), st("4.10", 11), st("3.13", 2)}
assert len(SG1) == 7, SG1
h_sg1 = H(lambda n: n in SG1, "3.15", "3.16"); assert h_sg1 == []
assert vl(H(lambda n: n in SG1, "3.12", "3.14")) == "3:13 (2)", vl(H(lambda n: n in SG1, "3.12", "3.14"))
SG1NOTE = "the forms egō, mou, moi, me, emoi, emou, emauton"
assert last("4.5", SBL) == "·" and last("4.6", SBL) == "·"
assert [norm(w) for w in SBL[(4, 6)].split()[10:12]] == [st("4.6", 10)[:-1], st("4.6", 11)]
# SBLGNT 4:23 has no amen and ends with a sign-bearing word
assert SBL[(4, 23)].split()[-1].startswith("⸀")

# ---------------------------------------------------------------- WEB paragraph starts
PARA, ch, flag = set(), None, False
for line in (SRC / "Phil_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ PHILIPPIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1))))
    if line.strip(): flag = False
WEBPARA = vl([k for k in sorted(PARA) if k >= (3, 1)])
assert WEBPARA == "3:1, 3:2, 3:7, 3:13, 3:17, 4:1, 4:2, 4:4, 4:8, 4:10, 4:21, 4:23", WEBPARA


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
            return (f"rp:Phil.{r} {sl(RP, r, a, b)} has no counterpart in the staged SBLGNT, whose word at that place "
                    f"is sbl:Phil.{k[0]}.{k[1]} {nxt}")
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
    return f"rp:Phil.{r} {sl(RP, r, a, b)} against sbl:Phil.{k[0]}.{k[1]} {text}"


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
    notes += (" Counts in this row are by script (W2_build.py) over the staged RP text of the whole book (1:1-4:23) "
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
              + (", ".join(f"Phil.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (" WEB paragraph starts inside the span after its first verse (MEASURED, Phil_web_paras.txt): "
              + (", ".join(f"{c}:{v}" for c, v in inner) if inner else "none") + "; the onset verse "
              + ("is" if ks[0] in PARA else "is not") + " a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    kb = key(b)
    signals = [f"RP ends Phil.{b} with '{RP[kb][-1]}' (MEASURED)",
               (f"WEB paragraph mark before {a} (MEASURED, orientation only)" if ks[0] in PARA
                else f"no WEB paragraph mark before {a} (MEASURED, orientation only)")]
    ROWS.append({
        "decision_id": f"W2-{len(ROWS) + 1}", "book": "Phil", "model_id": "M8_fable",
        "writer_model": "claude-opus-5-5", "writer_part": "W2",
        "span": f"Phil.{a}-Phil.{b}", "boundary_rationale": " ".join(rationale.split()),
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": " ".join(rejected.split()),
        "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
        "device_notes": notes, "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": continuation})


P06 = "P06 (Warning and Paul's example, 3:1-4:1)"
P07 = "P07 (Exhortations, 4:2-9)"
P08 = "P08 (Thanks for the gift, 4:10-20)"
P09 = "P09 (Greetings and benediction, 4:21-23)"
CNOTE = ("no connective (de, gar, oun, alla, all, kai) among the first two words, in RP and in the staged SBLGNT "
         "(MEASURED)")
TLNOTE = (f"the two-word phrase to loipon stands in {RANGE} at {vl(tl)} (MEASURED; the same verses in the staged "
          f"SBLGNT), each time followed at once by the vocative adelphoi (MEASURED in both texts)")
GARNOTE = (f"verses of {RANGE} whose second word is gar: {vl(gar2)} (MEASURED; in 3:1-4:23 the staged SBLGNT has the "
           f"same three, 3:3, 3:18, 3:20)")

# ================================================================ W2-1  3:1-11
emit("3.1", "3.11",
f"""Onset near: {q('3.1',0,3)} with the command {q('3.1',4,6)} (EXTRACTED): a phrase of finality, a vocative
address with the first-person possessive, and a command; {CNOTE}; {TLNOTE}. Onset far: the ground clause
{q('2.30',0,8)} with {q('2.30',12,20)} and the RP full stop (EXTRACTED), the last words of the commendation of
Epaphroditus (forms beginning epaphr- stand in RP at {vl(h_epa)}, MEASURED). Onset seam grade A: the near face opens
with a formula and an address; the far face is a ground clause completing a commendation, with a full stop in both
editions (MEASURED). Inside: RP sets a second full stop inside 3:1, after the command (MEASURED: two full stops in
3:1), and 3:1 continues {q('3.1',7,10)} with {q('3.1',15,17)} (EXTRACTED). Then the warning {q('3.2',0,2)},
{q('3.2',3,6)}, {q('3.2',7,9)} (EXTRACTED): forms beginning blep- stand in RP only at {vl(h_blep)} (MEASURED), and
3:2 has {CNOTE}. Its ground {q('3.3',0,4)} (gar as second word; {GARNOTE}) and the concession {q('3.4',0,6)} lead into
the list {q('3.5',0,1)}, {q('3.5',7,9)}, {q('3.5',10,12)}, {q('3.6',0,4)}, {q('3.6',5,11)} (EXTRACTED). In RP there
is no full stop between the end of 3:1 and the end of 3:6, 3:2-3:4 each ending with a raised point and 3:5 with a
comma (MEASURED); the staged SBLGNT sets full stops in this stretch at {vl(dots('3.2','3.6',SBL))} (MEASURED). The
reversal follows: {q('3.7',0,6)} and {q('3.8',0,6)} (EXTRACTED). Forms beginning kerd- stand in RP at {vl(h_ker)},
forms beginning zēm- or ezēm- at {vl(h_zem)} only, and forms beginning hēgē- or hēgou- at {vl(h_heg)} (MEASURED):
the gains listed in 3:5-6 are reckoned as loss in 3:7-8 (INFERRED). From 3:8 one period runs to 3:11: RP's only full
stop in 3:8-3:11 is at the end of 3:11, 3:8 ending with a comma, 3:9 with a raised point, 3:10 with a comma
(MEASURED); it carries {q('3.8',27,29)}, {q('3.9',0,3)}, {q('3.10',0,2)} (EXTRACTED). Close near: {q('3.11',0,7)}
with the full stop in RP and the staged SBLGNT (EXTRACTED); the letter-string anastas- stands in RP at {vl(h_ana)}
only (MEASURED), so the resurrection words of 3:10 and 3:11 end the period together. Close far: {q('3.12',0,6)}
(EXTRACTED): a correction, with {CNOTE.replace(', in RP and in the staged SBLGNT (MEASURED)', ' (MEASURED, both texts)')};
the two-word phrase ouch hoti stands in RP at {vl(oh)} (MEASURED, the same in SBLGNT). Close seam grade B: the near
face ends a long period on the resurrection; the far face is a new sentence after a full stop in both editions, and
its take-hold and perfection vocabulary runs on to 3:15 (see W2-2); but the verb {q('3.12',3)} has no object in its
own clause and takes its sense from 3:10-11 (INFERRED), a tie of sense across the seam.""",
[f"{q('3.1',0,3)} [WARRANT-onset:near] phrase of finality with address",
 f"{q('3.1',4,6)} [WARRANT-onset:near] rejoice in the Lord",
 f"{q('2.30',12,20)} [WARRANT-onset:far] end of the commendation of Epaphroditus, full stop",
 f"{q('3.2',0,2)} warning, first of three",
 f"{q('3.3',0,4)} ground: we are the circumcision",
 f"{q('3.7',0,6)} reversal: gains reckoned loss",
 f"{q('3.8',0,6)} the reckoning extended",
 f"{q('3.11',0,7)} [WARRANT-close:near] end of the period on the resurrection, full stop",
 f"{q('3.12',0,6)} [WARRANT-close:far] correction: not that I have already obtained",
 "web:Phil.3.1-Phil.3.11 rejoice in the Lord; beware of the dogs; we are the circumcision; Paul's confidence in the flesh; gains counted loss for Christ; the righteousness from God; to know him and attain the resurrection"],
f"""Seam at 3:1/3:2 instead: 3:1 closing what precedes, or standing alone as a transition, and the warning row
beginning at 3:2 (WEB sets a paragraph mark before 3:2 and before 3:7, MEASURED, Phil_web_paras.txt; 3:2 has no
connective, MEASURED above; the rejoicing command of 3:1 shares the stem chair- with 1:18, 2:17, 2:18, all forms of
the stem in RP standing at {vl(h_chai)}, MEASURED). This is a live conventional rival. Not taken (INFERRED): a verse
row cannot divide 3:1, and 3:1 alone is a transition rather than a unit; the phrase of finality with the vocative is
the same formula taken as an onset at 4:8 (MEASURED above), and the second sentence of 3:1, {q('3.1',15,17)}, reads
as a preface to the warning of 3:2 rather than an end; whether the same things written point back to the rejoicing
or on to the warning is contested and is not decided by the bytes (INFERRED). A second rival, cutting at 3:6/3:7 (the
credentials apart from their reckoning), is not taken: 3:7 opens with {q('3.7',0)} answering the list, and the gain
and loss words stand only in 3:7-8 within this part (MEASURED above), so the cut would divide one antithesis
(INFERRED). Joining 3:12-16 is treated under W2-2. Confidence medium_low because of the 3:1/3:2 rival.""",
"Warning against the circumcision party, with the writer's credentials and their revaluation (gains counted loss for Christ)",
"polemical_warning_with_autobiographical_argument", P06, "medium_low",
f"""Phrase of finality with address; command to rejoice; threefold anaphora of the warning verb; paronomasia on the
letter-string -tom- (katatomē, peritomē; RP at {vl(h_tom)} only, MEASURED); list of credentials (circumcised the eighth
day, of Israel, of Benjamin, Hebrew of Hebrews, Pharisee, zeal, blamelessness in the law); flesh against Christ
(forms beginning sark- at {vl(h_sar)}, MEASURED); ledger metaphor of gain and loss; two righteousnesses (from the law,
through faith); knowledge of Christ, power of the resurrection, fellowship of sufferings; conformity to his death
(the letter-string morph- stands at {vl(h_mor)}, MEASURED). Witness pair: the staged SBLGNT ends 3:2 with a full stop
and has a full stop inside 3:4 where RP has raised points (MEASURED above); at 3:5 the first word differs in accent
and iota subscript (case INFERRED); signs stand at 3:6, 3:8, 3:10, 3:11; at 3:8 the SBLGNT has a single particle
form under a sign where RP has two words, and no infinitive after the refuse noun (see the disclosures where they
fall on quotations). No seam rests on these.""")

# ================================================================ W2-2  3:12-16
emit("3.12", "3.16",
f"""Onset near: {q('3.12',0,6)} with {q('3.12',7,8)} and {q('3.12',9,15)} (EXTRACTED): a correction opening with the
phrase ouch hoti and {CNOTE}. Words containing the letter-strings lab, lēph or lēmph stand in RP at {vl(h_lab)}
(MEASURED): three of the six stand in 3:12 and one in 3:13; of these, the forms beginning katal-, katel- or kateil- (the take-hold verb) stand in RP at {vl(h_katl)} only (MEASURED). The letter-string telei- stands in RP at {vl(h_tel)} only,
and forms beginning diōk- at {vl(h_dio)} (MEASURED). Onset far: {q('3.11',0,7)} with the full stop in both editions
(EXTRACTED). Onset seam grade B (see W2-1: the far face ends a period, but the object of the first verb here is
supplied from 3:10-11, INFERRED). Inside: the address {q('3.13',0)} with {q('3.13',1,5)} restates the denial of 3:12
with the same take-hold verb (EXTRACTED: {q('3.13',5)} beside {q('3.12',11)}); {q('3.13',6,7)} and the two
participles {q('3.13',8,15)} lead to {q('3.14',0,5)} (EXTRACTED); 3:13 ends with a comma and RP's full stops in
3:12-3:16 stand at {vl(dots('3.12','3.16'))} (MEASURED), so 3:13-14 is one sentence. Then {q('3.15',0,4)}, oun as
second word (the only verse of RP 3:1-4:23 with oun as its second word, MEASURED), drawing the application, and
{q('3.15',5,15)} (EXTRACTED); 3:15 ends with a raised point and 3:15-16 is one sentence in RP (MEASURED). Close near:
{q('3.16',0,7)}, {q('3.16',8,10)}, with the RP full stop (EXTRACTED); the staged SBLGNT ends 3:16 after its seventh
word, without RP's last four words (MEASURED; see the disclosure). Close far: {q('3.17',0,3)} with
{q('3.17',4,8)} (EXTRACTED): a command with a vocative and {CNOTE}; the letter-string mimēt- stands in RP at
{vl(h_mim)} only, and forms beginning peripat- at {vl(h_per)} only (MEASURED). Close seam grade B: the near face ends
the sentence and the pressing-on matter with a first-person plural exhortation (INFERRED reading of the verb forms);
the far face begins a new command with its own address and its own vocabulary; but forms beginning phron- or ephron-
run across the seam (RP at {vl(h_fro)}; the 3:16 form stands in RP alone, SBLGNT having {vl(h_fro_s)}, MEASURED), and the
rule to walk by (3:16) is close in sense to those who walk (3:17) (INFERRED).""",
[f"{q('3.12',0,6)} [WARRANT-onset:near] correction: not that I have already obtained or been perfected",
 f"{q('3.12',7,8)} [WARRANT-onset:near] but I press on",
 f"{q('3.11',0,7)} [WARRANT-onset:far] end of the period on the resurrection, full stop",
 f"{q('3.13',1,5)} the denial restated with the take-hold verb",
 f"{q('3.14',0,5)} pressing toward the goal",
 f"{q('3.15',0,4)} application with oun",
 f"{q('3.16',0,7)} [WARRANT-close:near] walk by the same rule, full stop",
 f"{q('3.17',0,3)} [WARRANT-close:far] be imitators of me, with address",
 "web:Phil.3.12-Phil.3.16 not already obtained; forgetting what is behind, pressing on toward the prize; let the mature think this way; walk by the same rule"],
f"""The WEB division: 3:7-12 as one paragraph and 3:13-16 as the next (WEB sets a paragraph mark before 3:13 and
none before 3:12, MEASURED). This is a live conventional rival. Not taken (EXTRACTED and INFERRED): {q('3.13',5)}
takes up {q('3.12',11)} and {q('3.12',15)}, the forms beginning katal-, katel- or kateil- standing in RP only at {vl(h_katl)} (MEASURED), and
3:13 restates the not-yet of 3:12 in the first person (INFERRED); a seam at 3:12/3:13 would divide that restatement
from what it restates. A second rival joins 3:12-16 to 3:1-11, since the correction of 3:12 depends in sense on
3:10-11 (INFERRED). Not taken (INFERRED): the full stop at the end of 3:11 stands in both editions (MEASURED), and the
matter carried from 3:12 (taking hold, perfection, pressing on: letter-string telei- at {vl(h_tel)}, forms beginning
diōk- at {vl(h_dio)}, MEASURED) runs to the application of 3:15-16; where the same phrase ouch hoti stands at 4:11
and 4:17 it is kept inside W2-7 because there the correction is followed by matter that continues the topic before
it (the gift), whereas here it opens a stretch with vocabulary of its own. A third rival, 3:12-14 apart from 3:15-16,
is not taken: 3:15 opens with oun as its second word, drawing an inference from 3:12-14 (INFERRED), and the
perfection letter-string of 3:12 returns in 3:15 (MEASURED above). Confidence medium_low because of the WEB rival
and the tie of sense at 3:11/3:12.""",
"Autobiographical exhortation: not yet perfected, pressing on toward the prize, with an application to the readers",
"autobiographical_exhortation", P06, "medium_low",
f"""Correction formula (not that); athletic imagery (pressing on, forgetting what is behind, straining forward, the
goal, the prize of the upward call); wordplay on taking hold and being taken hold of; perfection named and then
applied to the mature (letter-string telei- at {vl(h_tel)}, MEASURED); first-person singular giving way to
first-person plural exhortation (no first-person singular pronoun form among {SG1NOTE} stands in 3:15-16, MEASURED; verb person INFERRED); promise of revelation; walking by a rule.
Witness pair: at 3:12 the staged SBLGNT has another spelling of the passive verb and a shorter Christ title under a
sign; at 3:13 a sign on the negative; at 3:14 a sign on the preposition; at 3:16 the staged SBLGNT ends after its
seventh word, without RP's last four words, with a sign on the infinitive (MEASURED; see the disclosures). The close
seam rests on RP's full stop at 3:16 and on the onset of 3:17, both of which stand in SBLGNT as well (MEASURED); the
phron- form of RP 3:16 is cited only with its SBLGNT absence disclosed.""")

# ================================================================ W2-3  3:17-4:1
emit("3.17", "4.1",
f"""Onset near: {q('3.17',0,3)}, {q('3.17',4,8)} and {q('3.17',9,12)} (EXTRACTED): a command to imitate, with a
vocative and {CNOTE}; the letter-string mimēt- stands in RP at {vl(h_mim)} only (MEASURED). Onset far:
{q('3.16',0,7)} with the RP full stop (EXTRACTED). Onset seam grade B (see W2-2). Inside: two grounds with gar as
second word, {q('3.18',0,2)} and {q('3.20',0,6)} ({GARNOTE}), the first describing those who walk otherwise,
{q('3.18',12,17)}, {q('3.19',0,3)}, {q('3.19',16,19)}, the second the citizenship in the heavens and the Saviour
awaited, {q('3.20',7,14)} (EXTRACTED). Forms beginning peripat- stand in RP at {vl(h_per)} only (MEASURED). RP's full
stops in 3:17-21 stand at {vl(dots('3.17','3.21'))}, with 3:18 and 3:20 ending with raised points (MEASURED); 3:21
opens with a relative, {q('3.21',0,6)}, continuing the sentence of 3:20 (EXTRACTED; relative reading INFERRED). Then
{q('4.1',0,5)}, {q('4.1',6,9)} and the command {q('4.1',10,14)} (EXTRACTED). The form hōste stands in RP at
{vl(h_hos)} (MEASURED, the same in SBLGNT); the form houtōs stands in RP at {vl(h_hou)} only (MEASURED), so the 'so'
of 4:1 takes up the 'so' of those who walk in 3:17 (INFERRED). Close near: {q('4.1',10,14)}, with the RP full stop
(EXTRACTED); the vocative forms beginning adelph- of 3:17 and 4:1 frame the stretch (forms beginning adelph- in RP at
{vl(h_ade)}, MEASURED; that this is a frame is INFERRED). Close far: {q('4.2',0,4)} (EXTRACTED): two women named,
with {CNOTE}; forms beginning euod-, synty- or klēm- stand in RP at {vl(h_nam)} only (MEASURED), and forms beginning
parak- at {vl(h_pak)} (MEASURED). Close seam grade B: on the near face an inferential conjunction draws a conclusion
with 'so' pointing back (INFERRED) and a full stop in both editions; on the far face named persons enter; but the
phrase en kyriō stands on both faces (RP at {vl(enk)}, MEASURED), and a like opening, {q('2.12',0,2)}, opens an
exhortation at 2:12 (EXTRACTED; that the two openings are alike in shape is INFERRED), so 4:1 can be read as an onset.""",
[f"{q('3.17',0,3)} [WARRANT-onset:near] be imitators of me, with address",
 f"{q('3.16',0,7)} [WARRANT-onset:far] walk by the same rule, full stop",
 f"{q('3.18',0,2)} first ground with gar: many walk",
 f"{q('3.20',0,6)} second ground with gar: our citizenship is in the heavens",
 f"{q('3.21',0,6)} relative clause: who will transform the body",
 f"{q('4.1',0,5)} [WARRANT-close:near] inferential conjunction with address",
 f"{q('4.1',10,14)} [WARRANT-close:near] so stand firm in the Lord, full stop",
 f"{q('4.2',0,4)} [WARRANT-close:far] Euodia and Syntyche named",
 "web:Phil.3.17-Phil.4.1 be imitators of me; many walk as enemies of the cross; our citizenship is in heaven; the Lord will change our body; therefore stand firm in the Lord"],
f"""Take 4:1 as the onset of the next stretch (4:1-3 or 4:1-9), closing this row at 3:21: the chapter division and a
WEB paragraph mark stand before 4:1 (MEASURED, orientation only), and {q('4.1',0,2)} has the shape of
{q('2.12',0,2)}, which opens an exhortation (EXTRACTED). This is a live conventional rival. Not taken (INFERRED): the
'so' of 4:1 points back to the pattern of walking in 3:17 (the form houtōs at {vl(h_hou)} only, MEASURED) and to the
hope of 3:20-21; the command to stand firm (forms beginning stēk- in RP at {vl(h_stk)}, MEASURED) applies what 3:17-21
set out rather than introducing the appeal to the two women, who are named only from 4:2 (MEASURED above); and
chapter numbers and WEB marks license no seam. A row 4:1 alone is not taken: an inferential sentence whose 'so'
depends on what precedes is no unit by itself. Confidence medium_low because of the rival.""",
"Exhortation to imitation, with contrasting examples (enemies of the cross; citizens of heaven) and a concluding appeal to stand firm",
"paraenetic_exhortation_with_example", P06, "medium_low",
f"""Imitation formula with a pattern (typos); contrast of two ways of walking; weeping speech; vice description
(end, god, glory in shame, earthly minded); citizenship in the heavens and expectation of the Saviour;
transformation of the body of humiliation into conformity with the body of glory (the letter-string morph- at
{vl(h_mor)}, the letter-string tapein- at {vl(h_tap)}, forms beginning dox- at {vl(h_dox)}, MEASURED); affectionate
vocatives (beloved and longed for, my joy and crown; forms beginning agapēt- at {vl(h_agp)}, MEASURED). Witness pair:
the staged SBLGNT ends 3:17 with a raised point where RP has a full stop (MEASURED), so in SBLGNT 3:17-19 is one
sentence; signs stand at 3:21, where SBLGNT also lacks RP's infinitive phrase before the conformity adjective (see
the disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-4  4:2-3
emit("4.2", "4.3",
f"""Onset near: {q('4.2',0,4)} with {q('4.2',5,9)} (EXTRACTED): two women named, each with the appeal verb, and
{CNOTE}; forms beginning euod-, synty- or klēm- stand in RP at {vl(h_nam)} only, and forms beginning parak- at
{vl(h_pak)} (MEASURED). Onset far: {q('4.1',10,14)} with the RP full stop (EXTRACTED). Onset seam grade B (see W2-3).
Inside: {q('4.3',0,5)} (EXTRACTED): the forms sy, se, soi, sou stand in RP only at {vl(h_sg2)} (MEASURED), so 4:3 holds the
letter's only form among these four; then {q('4.3',6,7)} and the relative {q('4.3',8,13)} with
{q('4.3',14,16)} (EXTRACTED). The phrase to auto with the infinitive phronein stands in RP at {vl(tafr)} (MEASURED;
in SBLGNT at 4:2 only). Close near: {q('4.3',22,27)} with the full stop in RP and SBLGNT (EXTRACTED). Close far:
{q('4.4',0,3)} with {q('4.4',4,6)} (EXTRACTED): a plural command with {CNOTE}; the phrase chairete en kyriō stands in
RP at {vl(cel)} (MEASURED, the same in SBLGNT). Close seam grade B: the named persons enter at 4:2, and none of the three names
(Euodia, Syntyche, Clement) stands again after 4:3 (MEASURED above); the far face turns to a general command (INFERRED); but en kyriō stands on both
faces (RP at {vl(enk)}, MEASURED).""",
[f"{q('4.2',0,4)} [WARRANT-onset:near] I appeal to Euodia and to Syntyche",
 f"{q('4.1',10,14)} [WARRANT-onset:far] stand firm in the Lord, full stop",
 f"{q('4.3',0,5)} the true yokefellow addressed in the singular",
 f"{q('4.3',22,27)} [WARRANT-close:near] names in the book of life, full stop",
 f"{q('4.4',0,3)} [WARRANT-close:far] rejoice in the Lord always",
 "web:Phil.4.2-Phil.4.3 I exhort Euodia and Syntyche to think the same way; true partner, help these women, whose names are in the book of life"],
f"""Take the strategy's parent P07 (4:2-9) as one row, or 4:2-7: the commands run on from 4:2 to 4:9 and en kyriō
recurs at 4:2 and 4:4 (MEASURED above). Not taken (INFERRED): 4:2-3 has its own addressees, named women and a single
helper (MEASURED above), and its matter (reconciliation of two co-workers) is not continued after 4:3; 4:4 turns to
all the readers. The rival 4:1-3 (see W2-3) is live and conventional, since the chapter division and a WEB mark stand
before 4:1, and it moves this row's onset; confidence medium_low for that reason.""",
"Personal appeal to two named co-workers, with a request to a third person to help them",
"personal_appeal", P07, "medium_low",
f"""Repeated appeal verb with each name; same-mindedness formula ('the same' with the mind verb; forms beginning
phron- or ephron- at {vl(h_fro)}, MEASURED); singular address to an unnamed partner; co-workers in the gospel; Clement
named; book of life. Witness pair: at 4:3 the staged SBLGNT orders the address to the partner the other way between
signs (see the disclosure). No seam rests on it.""")

# ================================================================ W2-5  4:4-7
emit("4.4", "4.7",
f"""Onset near: {q('4.4',0,3)} with {q('4.4',4,6)} (EXTRACTED): a command repeated, with {CNOTE}; the phrase
chairete en kyriō stands in RP at {vl(cel)} (MEASURED), and forms beginning chair- at {vl(h_chai)} (MEASURED). Onset
far: {q('4.3',22,27)} with the full stop in both editions (EXTRACTED). Onset seam grade B (see W2-4). Inside: a
string of commands, {q('4.5',0,5)}, {q('4.6',0,1)}, {q('4.6',2,9)}, {q('4.6',12,18)} (EXTRACTED), with the short
statement {q('4.5',6,8)} (EXTRACTED); 4:5 and 4:6 open with no connective among their first two words (MEASURED), so
none of the three verses 4:4-6 has a connective at its head (MEASURED); 4:6 has one inside it, {q('4.6',2)} (EXTRACTED). RP's full stops in 4:4-7 stand at {vl(dots('4.4','4.7'))}
(MEASURED); the staged SBLGNT has {vl(dots('4.4','4.7',SBL))}, ending 4:5 and 4:6 with raised points (MEASURED).
Close near: {q('4.7',0,8)} with {q('4.7',9,19)} and the full stop in both editions (EXTRACTED): kai as first word
joins a promise to the commands (future reading of the verb INFERRED); forms beginning eirēn- stand in RP at
{vl(h_eir)} only (MEASURED). Close far: {q('4.8',0,2)} with {q('4.8',3,5)} (EXTRACTED): the phrase of finality and
the vocative, with {CNOTE}; {TLNOTE}. Close seam grade A: a promise of peace closes the near face, and the formula
that opened W2-1 opens the far face.""",
[f"{q('4.4',0,3)} [WARRANT-onset:near] rejoice in the Lord always",
 f"{q('4.4',4,6)} [WARRANT-onset:near] again I will say, rejoice",
 f"{q('4.3',22,27)} [WARRANT-onset:far] names in the book of life, full stop",
 f"{q('4.5',6,8)} the Lord is near",
 f"{q('4.6',0,1)} do not be anxious",
 f"{q('4.7',0,8)} [WARRANT-close:near] the peace of God that surpasses all understanding",
 f"{q('4.7',9,19)} [WARRANT-close:near] will guard your hearts and thoughts, full stop",
 f"{q('4.8',0,2)} [WARRANT-close:far] phrase of finality with address",
 "web:Phil.4.4-Phil.4.7 rejoice in the Lord always; let your gentleness be known; the Lord is at hand; be anxious for nothing; the peace of God will guard your hearts"],
f"""Take 4:4-9 as one row: the two peace sentences, {q('4.7',0,4)} and {q('4.9',13,17)}, would frame one stretch of
commands (EXTRACTED; forms beginning eirēn- at {vl(h_eir)}, MEASURED). Not taken (INFERRED): the phrase of finality
with the vocative at 4:8 is the formula taken as an onset at 3:1 (W2-1), and treating it alike in both places is the
convention of this part; each peace sentence closes its own stretch, the first promising God's peace as a guard,
the second the presence of the God of peace (INFERRED). A second rival, 4:2-7, is treated under W2-4. Confidence medium: the onset seam is B,
the close seam A.""",
"Exhortation series: rejoicing, gentleness, prayer without anxiety, with a closing promise of God's peace",
"paraenetic_series_with_promise", P07, "medium",
f"""Repeated command to rejoice (anaphora within 4:4); eschatological statement (the Lord is near); antithesis of
anxiety and prayer; four prayer words (prayer, petition, thanksgiving, requests); promise of guarding peace in
military language (INFERRED); hearts and thoughts paired. Witness pair: the staged SBLGNT ends 4:5 and 4:6 with
raised points (MEASURED above), making 4:5b-7 one sentence there; at 4:6 the preposition before thanksgiving is
elided in SBLGNT (MEASURED; no quotation in this row falls on it). No seam rests on these.""")

# ================================================================ W2-6  4:8-9
emit("4.8", "4.9",
f"""Onset near: {q('4.8',0,2)} with {q('4.8',3,5)} (EXTRACTED): the phrase of finality and the vocative, with
{CNOTE}; {TLNOTE}. The form hosa stands in RP at {vl(h_hosa)} only (MEASURED): a sixfold list. Onset far:
{q('4.7',9,19)} with the full stop in both editions (EXTRACTED). Onset seam grade A (see W2-5). Inside: the
conditions {q('4.8',16,22)} and the command {q('4.8',23,24)}; then {q('4.9',0,10)} and {q('4.9',11,12)}
(EXTRACTED): two commands, each with a resumptive tauta (INFERRED reading of the demonstrative). RP's full stops in
4:8-9 stand at {vl(dots('4.8','4.9'))} (MEASURED); the staged SBLGNT ends 4:8 with a raised point (MEASURED). Close
near: {q('4.9',13,20)} with the full stop in both editions (EXTRACTED): a promise of the God of peace (forms
beginning eirēn- at {vl(h_eir)} only, MEASURED). Close far: {q('4.10',0,4)} with {q('4.10',5,12)} (EXTRACTED): de as
second word, a first-person statement of joy over the readers' renewed concern, the first words of the matter of
the gift (forms beginning chrei- in RP at {vl(h_chr)}, forms beginning epaphr- at {vl(h_epa)}, MEASURED). Close seam
grade B: the near face ends on a promise of peace as 4:7 did; the far face begins new matter; but de links the
faces, forms beginning emath- stand on both sides ({vl(h_man)}, MEASURED), and the joy verb of 4:10 echoes
the rejoicing of 4:4 (INFERRED).""",
[f"{q('4.8',0,2)} [WARRANT-onset:near] phrase of finality with address",
 f"{q('4.8',3,5)} [WARRANT-onset:near] first of six hosa clauses",
 f"{q('4.7',9,19)} [WARRANT-onset:far] the peace of God will guard, full stop",
 f"{q('4.8',23,24)} think on these things",
 f"{q('4.9',11,12)} do these things",
 f"{q('4.9',13,20)} [WARRANT-close:near] the God of peace will be with you, full stop",
 f"{q('4.10',0,4)} [WARRANT-close:far] I rejoiced greatly in the Lord, de as second word",
 "web:Phil.4.8-Phil.4.9 finally, whatever is true, honorable, just, pure, lovely, of good report, think on these; do what you learned and saw in me; the God of peace will be with you"],
f"""Join 4:8-9 to 4:4-7 (see W2-5), or treat 4:8-9 as the end of the letter's exhortation and join nothing. The first
is the live rival; it is not taken because the phrase of finality with the vocative is taken as an onset wherever it
stands in this part (3:1, 4:8; MEASURED above), and 4:7 closes with a promise of its own (INFERRED). A cut at
4:8/4:9 (list of virtues apart from the example of the writer) is not taken: 4:9 opens with a relative whose
correlative tauta follows in the same verse, and its command and promise answer the command of 4:8 (INFERRED); the
two verses end on the second peace promise. Confidence medium.""",
"Closing exhortation: a list of things to think on, the writer's example to practise, and a promise of the God of peace",
"paraenetic_list_with_promise", P07, "medium",
f"""Phrase of finality with address; sixfold anaphora of hosa with virtue adjectives; paired conditional clauses
(if any virtue, if any praise); fourfold kai with verbs of learning, receiving, hearing and seeing; the writer as
example; promise of the God of peace. Witness pair: the staged SBLGNT ends 4:8 with a raised point where RP has a
full stop (MEASURED above). No seam rests on it.""")

# ================================================================ W2-7  4:10-20
emit("4.10", "4.20",
f"""Onset near: {q('4.10',0,4)} with {q('4.10',5,12)} and {q('4.10',13,18)} (EXTRACTED): de as second word; a
statement of joy over the readers' renewed care for the writer, opening the matter of the gift (INFERRED). Onset far:
{q('4.9',13,20)} with the full stop in both editions (EXTRACTED). Onset seam grade B (see W2-6). Inside: two
corrections with ouch hoti, {q('4.11',0,4)} and {q('4.17',0,4)} (the phrase at {vl(oh)} in RP, MEASURED), each
correcting the statement before it (INFERRED); the self-sufficiency of the writer, {q('4.11',5,12)},
{q('4.12',0,5)}, {q('4.13',0,6)}; the readers' sharing, {q('4.14',0,6)}; the history of their giving,
{q('4.15',0,4)} with {q('4.15',14,22)} and {q('4.16',0,3)} (EXTRACTED). The vocative of the city name stands in RP
at {vl(h_phi)} only (forms beginning philippē-, MEASURED). The gift is received: {q('4.18',0,4)}, {q('4.18',5,8)},
{q('4.18',12,18)}; and the promise {q('4.19',0,7)} (EXTRACTED). Word links inside the row (MEASURED, whole-book
counts): forms beginning hyster- at {vl(h_hys)}; letter-string koinōn at {vl(h_koi)}; forms beginning chrei- at
{vl(h_chr)}; letter-string plēr at {vl(h_pli)} ('I am filled' 4:18, 'will fill' 4:19). RP's full stops in 4:10-20
stand at {vl(dots('4.10','4.20'))} (MEASURED). Close near: the doxology {q('4.20',0,12)} and {q('4.20',13)}, with
the full stop in both editions (EXTRACTED); the form amēn stands in RP at {vl(h_am)} (MEASURED), in the staged SBLGNT
at 4:20 only (MEASURED); forms beginning dox- stand at 4:19 and 4:20 together (whole-book list {vl(h_dox)},
MEASURED). Close far: {q('4.21',0,5)} with {q('4.21',6,11)} (EXTRACTED): a greeting command with {CNOTE}; forms
beginning aspa- stand in RP at {vl(h_asp)} only (MEASURED). Close seam grade A: a doxology with amen on the near face;
the greeting formula of the letter close on the far face.""",
[f"{q('4.10',0,4)} [WARRANT-onset:near] I rejoiced in the Lord greatly",
 f"{q('4.10',5,12)} [WARRANT-onset:near] that you revived your care for me",
 f"{q('4.9',13,20)} [WARRANT-onset:far] the God of peace will be with you, full stop",
 f"{q('4.11',0,4)} first correction: not that I speak from want",
 f"{q('4.14',0,6)} nevertheless you did well to share my affliction",
 f"{q('4.15',0,4)} the Philippians addressed by name",
 f"{q('4.17',0,4)} second correction: not that I seek the gift",
 f"{q('4.18',5,8)} filled, having received from Epaphroditus",
 f"{q('4.19',0,7)} promise: my God will fill every need of yours",
 f"{q('4.20',0,12)} [WARRANT-close:near] doxology",
 f"{q('4.20',13)} [WARRANT-close:near] amen, in both editions",
 f"{q('4.21',0,5)} [WARRANT-close:far] greet every saint",
 "web:Phil.4.10-Phil.4.20 I rejoice that you revived your thought for me; I have learned contentment; I can do all things through Christ; you shared my affliction; you sent to my need; I am filled by your gift; my God will supply every need; to God be the glory, amen"],
f"""Divide the gift section at 4:13/4:14 (the writer's contentment, 4:10-13; the readers' giving, 4:14-20), on the
particle {q('4.14',0)} that opens 4:14 and on the change from the writer's state to the readers' deeds (INFERRED).
Not taken (INFERRED): 4:14 opens with plēn, which qualifies what 4:11-13 said (you did well all the same), and the matter of 4:10 (the readers' care) returns in 4:14-18; the two corrections with ouch hoti at
4:11 and 4:17 stand one in each half and do the same work (MEASURED above for the phrase; INFERRED for its function),
so the halves are one argument. A second rival sets the promise and doxology (4:19-20) apart as a closing; not taken:
4:19 answers 4:18 with the same fill words (MEASURED above) and the doxology has de as its second word, tying it to
the promise (MEASURED; reading INFERRED). Confidence medium: the onset seam is B, the close seam A.""",
"Thanks for the Philippians' gift: the writer's contentment, the readers' partnership, the gift as sacrifice, promise and doxology",
"epistolary_thanks_for_gift", P08, "medium",
f"""Joy over renewed care; two corrections with ouch hoti; self-sufficiency (forms beginning autark- in RP at {vl(h_aut)} only, MEASURED);
antithetic pairs (humbled and abounding, filled and hungry, abounding and lacking); being initiated; strength through
the one who strengthens; partnership vocabulary (koinōn-); commercial language (account of giving and receiving,
fruit credited to your account, I have received in full); sacrificial language (fragrant offering, acceptable
sacrifice, well pleasing to God); promise of supply according to riches in glory; doxology with amen. Witness pair:
at 4:13 the staged SBLGNT ends with the pronoun under a sign and has no name after it; at 4:19 the riches noun and its article stand
in other forms between signs; SBLGNT ends 4:11 and 4:12 with raised points and 4:15 with a comma (MEASURED; see the
disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-8  4:21-23
emit("4.21", "4.23",
f"""Onset near: {q('4.21',0,5)} with {q('4.21',6,11)} (EXTRACTED): greeting commands and greetings sent, with
{CNOTE}; forms beginning aspa- stand in RP at {vl(h_asp)} only (MEASURED). Onset far: the doxology
{q('4.20',0,12)} with {q('4.20',13)} and the full stop in both editions (EXTRACTED). Onset seam grade A (see W2-7).
Inside: {q('4.22',0,4)} with {q('4.22',5,11)} (EXTRACTED). Close near: the grace wish {q('4.23',0,8)} and
{q('4.23',9)} with the RP full stop (EXTRACTED); the form charis stands in RP at {vl(h_chs)} only (MEASURED), at the
greeting of the opening and here (that this frames the letter is INFERRED); the form amēn stands in RP at {vl(h_am)}
and is absent from the staged SBLGNT at 4:23 (MEASURED; see the disclosure). Close far: none; 4:23 is the last verse
key of the three staged witnesses (MEASURED), the end of the book. Close seam grade A.""",
[f"{q('4.21',0,5)} [WARRANT-onset:near] greet every saint in Christ Jesus",
 f"{q('4.21',6,11)} [WARRANT-onset:near] the brothers with me greet you",
 f"{q('4.20',13)} [WARRANT-onset:far] amen of the doxology, full stop",
 f"{q('4.22',5,11)} especially those of Caesar's household",
 f"{q('4.23',0,8)} [WARRANT-close:near] grace wish",
 f"{q('4.23',9)} [WARRANT-close:near] amen, RP only; close far is the end of the book",
 "web:Phil.4.21-Phil.4.23 greet every saint; the brothers with me and all the saints greet you, especially Caesar's household; the grace of the Lord Jesus Christ be with you all"],
f"""Divide the greetings (4:21-22) from the grace wish (4:23), on the WEB paragraph mark before 4:23 (MEASURED,
orientation only) and on the change from greetings to a wish (INFERRED). Not taken (INFERRED): the greetings and the
grace wish are the ordinary last members of one letter close, and neither is a unit of discourse without the other.
A merge with 4:10-20 is treated under W2-7. Confidence high: both seams are marked by strong formulae (doxology with
amen; greeting formula; grace wish and the end of the book).""",
"Letter close: greetings and grace benediction",
"letter_close", P09, "high",
f"""Greeting command and greetings sent (three forms of the greeting verb); saints; Caesar's household; grace wish
with the full Lord Jesus Christ title; amen (RP). Witness pair: at 4:23 the staged SBLGNT reads the grace wish with
the spirit of you under signs and has no amen (MEASURED; see the disclosures). The close of the book is its last
verse key in both texts; no seam rests on the variant.""")


# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    want = [k for k in sorted(WEB) if (3, 1) <= k <= (4, 23)]
    covered, flags = [], []
    for r in ROWS:
        m = re.fullmatch(r"Phil\.(\d+)\.(\d+)-Phil\.(\d+)\.(\d+)", r["span"])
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
    tok = re.compile(r"(rp|sbl):Phil\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀⸁⸂⸃ ,·;.]*)")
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
