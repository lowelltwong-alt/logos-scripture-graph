#!/usr/bin/env python3
"""Build W2.jsonl (Ephesians 4:1-6:24) for the M8 lean process (T738). Writer: claude-opus-5-5.

Every Greek word in a row is sliced from Eph_rp.txt / Eph_sbl.txt by word index (q / s below); no Greek is typed
here, and search keys are themselves cut from witness words. Every count stated in a row is computed here from the
witness and asserted. The script refuses to write unless every slice collates, the spans tile 4:1-6:24 of
Eph_web.txt exactly once in order, and every row's last verse ends in . ? ! in WEB and in a full stop in RP (or the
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
    for line in (SRC / f"Eph_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 155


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
    return f"rp:Eph.{r} {sl(RP, r, a, b)}"


def s(r, a, b=None):
    b = a if b is None else b
    NSL["sbl"] += 1
    return f"sbl:Eph.{r} {sl(SBL, r, a, b)}"


def st(r, i, n=None, wit=RP):
    """search key: accent-stripped lower-case spelling of witness word i of verse r, cut to n letters"""
    return norm(wit[key(r)].split()[i])[:n]


def H(pred, a="1.1", b="6.24", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) for w in wit[k].split() if norm(w) and pred(norm(w))]


def vl(ks):
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in sorted(seen.items())) if seen else "none"


def seqhits(r, a, b, lo="1.1", hi="6.24", wit=RP):
    want = [norm(w) for w in RP[key(r)].split()[a:b + 1]]
    out = []
    for k in KEYS:
        if not key(lo) <= k <= key(hi): continue
        n = [norm(w) for w in wit[k].split()]
        out += [k for i in range(len(n) - len(want) + 1) if n[i:i + len(want)] == want]
    return out


def last(r, wit=RP):
    return wit[key(r)][-1]


def ends_full(a, b, wit=RP):
    """verses in a..b whose text ends in a full stop"""
    return [k for k in KEYS if key(a) <= k <= key(b) and wit[k].rstrip().endswith(".")]


def dots(a, b, wit=RP):
    """verses in a..b containing a full stop anywhere"""
    return [k for k in KEYS if key(a) <= k <= key(b) for _ in range(wit[k].count("."))]


# connectives, cut from witness words
DE, GAR, OUN, ALLA, KAI, ALL = st("4.7", 1), st("5.12", 1), st("4.1", 1), st("5.4", 9), st("4.11", 0), st("4.29", 9)
CONN = {DE, GAR, OUN, ALLA, KAI, ALL}
assert len(CONN) == 6


def noconn(r, wit=RP):
    w = [norm(x) for x in wit[key(r)].split()[:2]]
    return not (set(w) & CONN)


def second_is(word, a="1.1", b="6.24", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[1]) == word]


# ---------------------------------------------------------------- measured values (each asserted)
RANGE = "RP Ephesians (all 155 verses)"
# end punctuation of every verse that closes or opens a row, both witnesses
CLOSES = ("3.21", "4.6", "4.16", "4.24", "5.2", "5.14", "5.21", "5.33", "6.4", "6.9", "6.20", "6.24")
assert [last(r) for r in CLOSES] == ["."] * 12
assert [last(r, SBL) for r in CLOSES[:-1]] == ["."] * 11 and SBL[(6, 24)].endswith("."), [last(r, SBL) for r in CLOSES]
oun2 = second_is(OUN); assert vl(oun2) == "2:19, 4:1, 4:17, 5:1, 5:7, 5:15, 6:14", vl(oun2)
assert vl(second_is(OUN, wit=SBL)) == vl(oun2)
pk = st("4.1", 0, 6); h_pk = H(lambda n: n.startswith(pk)); assert vl(h_pk) == "4:1, 6:22", vl(h_pk)
dsm = st("4.1", 5, 5); h_dsm = H(lambda n: n.startswith(dsm)); assert vl(h_dsm) == "3:1, 4:1", vl(h_dsm)
am = st("3.21", 17); h_am = H(lambda n: n == am); assert vl(h_am) == "3:21, 6:24", vl(h_am)
assert vl(H(lambda n: n == am, wit=SBL)) == "3:21"
pp1, pp2 = st("4.1", 9, 7), st("2.2", 3, 7)
WALK = lambda n: n.startswith(pp1) or n.startswith(pp2)
h_walk = H(WALK); assert vl(h_walk) == "2:2, 2:10, 4:1, 4:17 (2), 5:2, 5:8, 5:15", vl(h_walk)
assert vl(H(WALK, wit=SBL)) == vl(h_walk)
kl1, kl2 = st("4.1", 11, 4), st("4.1", 13, 5)
h_kl = H(lambda n: n.startswith(kl1) or n.startswith(kl2)); assert vl(h_kl) == "1:18, 4:1 (2), 4:4 (2)", vl(h_kl)
# the 'one' words of 4:4-6, counted by exact accented lower-case form (accent-stripping would merge eis 'one' with eis 'into')
ONE = {RP[(4, 4)].split()[0].lower(), RP[(4, 5)].split()[0], RP[(4, 5)].split()[2], RP[(4, 4)].split()[9]}
assert len(ONE) == 4
one46 = [k for k in KEYS if (4, 4) <= k <= (4, 6) for w in RP[k].split() if w.rstrip(PUNCT).lower() in ONE]
assert len(one46) == 7 and vl(one46) == "4:4 (3), 4:5 (3), 4:6", vl(one46)
eno = st("4.3", 3, 5); h_eno = H(lambda n: n.startswith(eno)); assert vl(h_eno) == "4:3, 4:13", vl(h_eno)
met = st("4.7", 9, 4); h_met = H(lambda n: n.startswith(met)); assert vl(h_met) == "4:7, 4:13, 4:16", vl(h_met)
edk = st("4.8", 8); h_edk = H(lambda n: n == edk); assert vl(h_edk) == "1:22, 4:8, 4:11", vl(h_edk)
oik = st("4.12", 9, 6); h_oik = H(lambda n: n.startswith(oik)); assert vl(h_oik) == "2:21, 4:12, 4:16, 4:29", vl(h_oik)
dio_leg = seqhits("4.8", 0, 1); assert vl(dio_leg) == "4:8, 5:14", vl(dio_leg)
assert vl(seqhits("4.8", 0, 1, wit=SBL)) == "4:8, 5:14"
assert vl(dots("4.11", "4.16")) == "4:16" and vl(dots("4.1", "4.6")) == "4:3, 4:6" and vl(dots("4.7", "4.10")) == "4:7, 4:8, 4:10"
assert RP[(4, 9)].rstrip().endswith(";")
assert vl(dots("4.17", "4.24")) == "4:19, 4:24"
mk = st("4.17", 7); h_mk = H(lambda n: n == mk); assert vl(h_mk) == "4:14, 4:17, 4:28", vl(h_mk)
apo = st("4.22", 0, 4); h_apo = H(lambda n: n.startswith(apo)); assert vl(h_apo) == "4:22, 4:25", vl(h_apo)
assert vl(H(lambda n: n.startswith(apo), wit=SBL)) == vl(h_apo)
gin = st("5.1", 0); h_gin = H(lambda n: n == gin); assert vl(h_gin) == "4:32, 5:1, 5:7, 5:17", vl(h_gin)
assert vl(H(lambda n: n == gin, wit=SBL)) == vl(h_gin)
kkh = seqhits("4.32", 8, 10); assert vl(kkh) == "4:32, 5:2, 5:25, 5:29", vl(kkh)
assert vl(seqhits("4.32", 8, 10, wit=SBL)) == vl(kkh)
por = st("5.3", 0, 4); h_por = H(lambda n: n.startswith(por)); assert vl(h_por) == "5:3, 5:5", vl(h_por)
aka = st("5.3", 4, 6); h_aka = H(lambda n: aka in n); assert vl(h_aka) == "4:19, 5:3, 5:5", vl(h_aka)
ple = st("5.3", 6, 6); h_ple = H(lambda n: n.startswith(ple)); assert vl(h_ple) == "4:19, 5:3, 5:5", vl(h_ple)
assert vl(dots("4.25", "5.2")) == "4:25, 4:27, 4:28, 4:29, 4:30, 4:32, 5:2", vl(dots("4.25", "5.2"))
sko = st("5.8", 3, 4); h_sko = H(lambda n: sko in n); assert vl(h_sko) == "4:18, 5:8, 5:11, 6:12", vl(h_sko)
FOS = {st("5.8", 6), st("5.8", 11)}; assert len(FOS) == 2
h_fos = H(lambda n: n in FOS); assert vl(h_fos) == "5:8 (2), 5:13 (2)", vl(h_fos)
assert vl(H(lambda n: n in FOS, wit=SBL)) == "5:8 (2), 5:9, 5:13, 5:14", vl(H(lambda n: n in FOS, wit=SBL))
assert vl(dots("5.3", "5.14")) == "5:4, 5:5, 5:6, 5:12, 5:13, 5:14", vl(dots("5.3", "5.14"))
# RP's last clause of 5:13 stands at the head of SBLGNT 5:14
assert [norm(w) for w in RP[(5, 13)].split()[8:14]] == [norm(w) for w in SBL[(5, 14)].split()[0:6]]
# participles of 5:18-21: words ending -ntes or -menoi (endings cut from witness words)
E1, E2 = st("5.19", 0)[-4:], st("5.21", 0)[-5:]
pt = [k for k in KEYS if (5, 18) <= k <= (5, 21) for w in RP[k].split() if norm(w).endswith(E1) or norm(w).endswith(E2)]
assert vl(pt) == "5:19 (3), 5:20, 5:21", vl(pt)
pts = [k for k in KEYS if (5, 18) <= k <= (5, 21) for w in SBL[k].split() if norm(w).endswith(E1) or norm(w).endswith(E2)]
assert vl(pts) == vl(pt)
assert vl(dots("5.18", "5.21")) == "5:21" and vl(dots("5.18", "5.21", SBL)) == "5:21"
assert [last(r) for r in ("5.17", "5.18", "5.19", "5.20")] == [".", ",", ",", ","]
assert [last(r, SBL) for r in ("5.17", "5.18", "5.19", "5.20")] == ["·", ",", ",", ","]
upo = st("5.21", 0, 7); h_upo = H(lambda n: n.startswith(upo)); assert vl(h_upo) == "5:21, 5:22, 5:24", vl(h_upo)
assert vl(H(lambda n: n.startswith(upo), wit=SBL)) == "5:21, 5:24"
# SBLGNT 5:22 has no form of RP's verb of 5:22 (the hupotass- check above) and is RP 5:22 minus that one word
r522 = [norm(w) for w in RP[(5, 22)].split()]; s522 = [norm(w) for w in SBL[(5, 22)].split()]
assert r522[:5] + r522[6:] == s522 and r522[5].startswith(upo)
fob = st("5.21", 3, 3); h_fob = H(lambda n: n.startswith(fob)); assert vl(h_fob) == "5:21, 5:33, 6:5", vl(h_fob)
# group openings: a verse whose first word (after an initial kai) is a plural article hai/hoi/ta not followed by a connective
ART = {st("5.22", 0), st("5.25", 0), st("6.1", 0)}; assert len(ART) == 3


def group_open(wit):
    out = []
    for k in KEYS:
        w = [norm(x) for x in wit[k].split()]
        if w[0] == KAI: w = w[1:]
        if w[0] in ART and w[1] not in CONN: out.append(k)
    return out


GO = group_open(RP); assert vl(GO) == "5:22, 5:25, 6:1, 6:4, 6:5, 6:9", vl(GO)
assert group_open(SBL) == GO
gyn = st("5.22", 1, 3); h_gyn = H(lambda n: n.startswith(gyn)); assert vl(h_gyn) == "5:22, 5:23, 5:24, 5:25, 5:28 (2), 5:31, 5:33 (2)", vl(h_gyn)
A1, A2 = st("5.25", 1, 4), st("5.23", 1, 4)
h_and = H(lambda n: n.startswith(A1) or n.startswith(A2)); assert vl(h_and) == "4:13, 5:22, 5:23, 5:24, 5:25, 5:28, 5:33", vl(h_and)
tek = st("6.1", 1, 4); h_tek = H(lambda n: n.startswith(tek)); assert vl(h_tek) == "2:3, 5:1, 5:8, 6:1, 6:4", vl(h_tek)
kyr = st("6.9", 2, 4); h_kyr69 = H(lambda n: n.startswith(kyr), "6.5", "6.9"); assert vl(h_kyr69) == "6:5, 6:7, 6:8, 6:9 (2)", vl(h_kyr69)
dou = st("6.5", 1, 4); h_dou = H(lambda n: n.startswith(dou)); assert vl(h_dou) == "6:5, 6:6, 6:7, 6:8", vl(h_dou)
ade = st("6.10", 2, 5); h_ade = H(lambda n: n.startswith(ade)); assert vl(h_ade) == "6:10, 6:21, 6:23", vl(h_ade)
assert vl(H(lambda n: n.startswith(ade), wit=SBL)) == "6:21, 6:23"
loi = st("6.10", 1, 4); h_loi = H(lambda n: n.startswith(loi)); assert vl(h_loi) == "2:3, 4:17, 6:10", vl(h_loi)
assert vl(H(lambda n: n.startswith(loi), wit=SBL)) == "2:3, 6:10"
pan = st("6.11", 2, 6); h_pan = H(lambda n: n.startswith(pan)); assert vl(h_pan) == "6:11, 6:13", vl(h_pan)
STAND = {st("6.11", 9), st("6.13", 9), st("6.14", 0)}; assert len(STAND) == 3
h_sta = H(lambda n: n in STAND); assert vl(h_sta) == "6:11, 6:13 (2), 6:14", vl(h_sta)
ends = st("6.11", 0, 5); h_end = H(lambda n: n.startswith(ends)); assert vl(h_end) == "4:24, 6:11, 6:14", vl(h_end)
assert vl(dots("6.10", "6.20")) == "6:10, 6:11, 6:12, 6:13, 6:16, 6:20", vl(dots("6.10", "6.20"))
assert [last(r) for r in ("6.17", "6.18", "6.19")] == ["·", ",", ","]
assert [last(r, SBL) for r in ("6.16", "6.17", "6.18")] == ["·", ",", ","]
tyc = st("6.21", 13, 4); h_tyc = H(lambda n: n.startswith(tyc)); assert vl(h_tyc) == "6:21", vl(h_tyc)
gno = st("6.19", 14, 5); h_gno = H(lambda n: n.startswith(gno)); assert vl(h_gno) == "1:9, 3:10, 6:19, 6:21", vl(h_gno)
eir = st("6.23", 0, 5); h_eir = H(lambda n: n.startswith(eir)); assert vl(h_eir) == "1:2, 2:14, 2:15, 2:17, 4:3, 6:15, 6:23", vl(h_eir)
assert KEYS[-1] == (6, 24)
hek = st("4.7", 2, 5); h_hek = H(lambda n: n.startswith(hek)); assert vl(h_hek) == "4:7, 4:16, 4:25, 5:33, 6:8", vl(h_hek)
assert vl(dots("4.1", "4.6", SBL)) == "4:6"
assert vl(sorted(set(oun2) & set(h_walk))) == "4:1, 4:17, 5:15"
assert last("6.1", SBL) == "·" and last("6.1") == "."
assert WEB[(5, 20)].rstrip().endswith(";") and WEB[(6, 18)].rstrip().endswith(".")
assert not norm(RP[(1, 22)].split()[2]).startswith(upo)
assert [norm(w) for w in RP[(6, 21)].split()[2:5]] == [norm(w) for w in SBL[(6, 21)].split()[2:5]]
assert [norm(w) for w in RP[(6, 21)].split()[11:13]] == [norm(w) for w in SBL[(6, 21)].split()[11:13]][::-1]
assert noconn("4.1") is False and noconn("6.10") and noconn("6.10", SBL) and noconn("5.22") and noconn("6.1") and noconn("6.5")
assert noconn("4.7") is False and noconn("4.17") is False and noconn("5.3") is False and noconn("6.21") is False
assert noconn("6.23") and noconn("6.24")

# ---------------------------------------------------------------- WEB paragraph starts
PARA, ch, flag = set(), None, False
for line in (SRC / "Eph_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ EPHESIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1))))
    if line.strip(): flag = False
assert vl([k for k in sorted(PARA) if k >= (4, 1)]) == \
    "4:1, 4:11, 4:17, 4:25, 5:1, 5:3, 5:5, 5:6, 5:15, 5:22, 5:25, 6:1, 6:4, 6:5, 6:9, 6:10, 6:21, 6:23"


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
            return (f"rp:Eph.{r} {sl(RP, r, a, b)} has no counterpart in the staged SBLGNT, whose word at that place "
                    f"is sbl:Eph.{k[0]}.{k[1]} {nxt}")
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
    return f"rp:Eph.{r} {sl(RP, r, a, b)} against sbl:Eph.{k[0]}.{k[1]} {text}"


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
    notes += (" Counts in this row are by script (W2_build.py) over the staged RP text of the whole book (1:1-6:24) "
              "unless a narrower range is named, on word forms lower-cased with accents and breathings removed (the "
              "'one' words of 4:4-6 excepted, counted by exact accented form); stems and forms are named in Latin "
              "letters, and a count of a named form or stem counts those letter-strings only, with no morphology "
              "layer behind it.")
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row (given "
                  "wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, or "
                  "carry a critical sign): " + "; ".join(disc) + ".")
    else:
        notes += (" No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign "
                  "(MEASURED by the same collation).")
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond "
              "what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"Eph.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (" WEB paragraph starts inside the span after its first verse (MEASURED, Eph_web_paras.txt): "
              + (", ".join(f"{c}:{v}" for c, v in inner) if inner else "none") + "; the onset verse "
              + ("is" if ks[0] in PARA else "is not") + " a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    ROWS.append({
        "decision_id": f"W2-{len(ROWS) + 1}", "book": "Eph", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"Eph.{a}-Eph.{b}", "boundary_rationale": " ".join(rationale.split()),
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": " ".join(rejected.split()),
        "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
        "device_notes": notes, "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5"})


P05 = "P05 (The walk worthy of the calling, 4:1-5:20 in the strategy; this part ends it at 5:21, see W2-6)"
P06 = "P06 (Household code, 5:21-6:9 in the strategy; this part begins it at 5:22, see W2-6)"
P07 = "P07 (The armour of God, 6:10-20)"
P08 = "P08 (Closing, 6:21-24)"
OUNNOTE = (f"verses of {RANGE} whose second word is the particle oun: {vl(oun2)} (MEASURED; the same verses in the "
           f"staged SBLGNT)")
WALKNOTE = (f"forms beginning peripat- or periepat- (walk) stand in {RANGE} at {vl(h_walk)} (MEASURED; the same in "
            f"SBLGNT)")
GONOTE = (f"verses of {RANGE} whose first word, after an initial kai if there is one, is a plural article (hai, hoi, "
          f"ta) not followed by a connective (de, gar, oun, alla, all, kai): {vl(GO)} (MEASURED; the same six verses "
          f"in the staged SBLGNT); at each the article stands with a noun naming a group, read as a group of the household (INFERRED)")

# ================================================================ W2-1  4:1-6
emit("4.1", "4.6",
f"""Onset near: {q('4.1',0,3)} with {q('4.1',4,7)} and the content of the appeal, {q('4.1',8,13)} (EXTRACTED): a
verb of appeal in the first person with oun as second word ({OUNNOTE}), the speaker naming himself as he did at the
broken-off opening of 3:1 (forms beginning desmi- in {RANGE} only at {vl(h_dsm)}; forms beginning parakal- only at
{vl(h_pk)}; MEASURED), and the first walk verb since 2:10 ({WALKNOTE}). Onset far: the doxology {q('3.21',0,2)}
with {q('3.21',9,16)} and {q('3.21',17)} (EXTRACTED), the last verse of writer part W1, read and not edited; the
form amen stands in RP at {vl(h_am)} only (MEASURED; in the staged SBLGNT only at 3:21). Onset seam grade A: a
doxology closed by amen on the far face, an appeal formula with an inferential particle on the near face. Inside:
4:1-3 is one sentence (full stops in RP 4:1-6 at {vl(dots('4.1','4.6'))} only, each at verse end, MEASURED), the
appeal carried by participles, {q('4.2',7,10)} and {q('4.3',0,5)} (EXTRACTED; that these depend on the appeal is
INFERRED). Then a verbless acclamation of unity, {q('4.4',0,4)} through {q('4.6',0,4)} (EXTRACTED): the 'one' words
(exact forms hen, mia, mia with iota subscript, heis, case-folded) number {len(one46)} in 4:4-6 ({vl(one46)};
MEASURED). The calling words of the appeal return inside the row: forms beginning klis- or eklith- stand in RP at
{vl(h_kl)} (MEASURED), {q('4.4',5,7)} with {q('4.4',11,13)} answering {q('4.1',10,13)}. Close near: {q('4.6',0,4)}
and the triple prepositional climax {q('4.6',5,14)}, with the RP full stop (EXTRACTED). Close far: {q('4.7',0,4)}
with {q('4.7',7,13)} (EXTRACTED): the simple connective de as second word, and a turn from what all share to what
is given to each one (forms beginning hekast- in RP at {vl(h_hek)}, MEASURED: the first token in the book
is this one). Close seam grade B: the near face completes the acclamation with a full stop in both texts
(MEASURED); the far face is joined to it by de and turns the subject from unity to distribution (INFERRED), but
4:7-16 still serves the unity of 4:3 (see the rejected alternative).""",
[f"{q('4.1',0,3)} [WARRANT-onset:near] appeal formula, first person, oun as second word",
 f"{q('4.1',4,7)} [WARRANT-onset:near] the prisoner in the Lord, resuming 3:1",
 f"{q('3.21',9,16)} [WARRANT-onset:far] doxology formula (W1's last verse)",
 f"{q('3.21',17)} [WARRANT-onset:far] amen, full stop",
 f"{q('4.4',0,4)} one body and one Spirit: start of the acclamation",
 f"{q('4.6',5,14)} [WARRANT-close:near] over all, through all, in all: end of the acclamation, full stop",
 f"{q('4.7',0,4)} [WARRANT-close:far] to each one of us: from all to each, connective de",
 "web:Eph.4.1-Eph.4.6 walk worthily of the calling; one body, one Spirit, one Lord, one faith, one baptism, one God"],
f"""Take 4:1-16 as one row (the strategy's orientation names 4:1-16 'unity and gifts'): the noun of unity stands in
{RANGE} only at {vl(h_eno)} (MEASURED), framing 4:3-13; the gifts of 4:7-16 are given for the building of the one
body of 4:4 (INFERRED). A strong rival. Not taken (INFERRED): the two stretches have different forms, an appeal with
a confessional acclamation (4:1-6) and an argument from a citation with its exposition (4:7-16); 4:7 opens a new
frame, the measure noun (forms beginning metr- in RP only at {vl(h_met)}, MEASURED) standing at its start and twice
later in it (4:13, 4:16), so that 4:7-16 is bounded by its own vocabulary; and the full stop at the end of 4:6 stands in both
texts (MEASURED). A reviewer who weighs the unity frame above the measure frame could fairly merge the two rows;
neither choice cuts a sentence.""",
"Paraenetic appeal with a confessional acclamation of unity",
"paraenetic_appeal", P05, "medium",
f"""Appeal formula (parakalo oun) with self-designation as prisoner; worthy-walk motif; virtue list; seven-fold 'one'
acclamation (body, Spirit, hope, Lord, faith, baptism, God and Father); triadic prepositional climax (over, through,
in). Witness pair: SBLGNT ends 4:3 with a raised point where RP has a full stop (MEASURED), so in SBLGNT 4:1-6 is one
sentence; and SBLGNT ends 4:6 without the last word of RP (see the disclosures); the seams rest on neither.""")

# ================================================================ W2-2  4:7-16
emit("4.7", "4.16",
f"""Onset near: {q('4.7',0,4)} and {q('4.7',5,13)} (EXTRACTED): from all to each, with the grace measured by the
gift of Christ; the measure noun has its first token in the book here (forms beginning metr- in RP only at
{vl(h_met)}, MEASURED). Onset far: {q('4.6',5,14)}, the close of the acclamation with the RP full stop (EXTRACTED).
Onset seam grade B (see W2-1). Inside: a citation with a formula, {q('4.8',0,1)} and {q('4.8',2,6)} with
{q('4.8',7,11)} (EXTRACTED; the sequence dio legei stands in RP and in SBLGNT only at {vl(dio_leg)}, MEASURED); its
exposition, {q('4.9',0,2)}, a question ending in the Greek question mark at the end of 4:9, and {q('4.10',0,5)}
(EXTRACTED). The verb of the citation is resumed by {q('4.11',0,2)} (the form edoken in RP at {vl(h_edk)}, MEASURED),
and 4:11-16 is one sentence: no full stop in RP 4:11-16 before the end of 4:16 (full stops in that range:
{vl(dots('4.11','4.16'))}, MEASURED). Its purpose and goal phrases, {q('4.12',0,4)} with {q('4.12',8,13)} and
{q('4.13',0,3)} with {q('4.13',19,25)}, the warning {q('4.14',0,3)}, and the growth {q('4.15',0,4)} (EXTRACTED). Close
near: {q('4.16',0,4)} through {q('4.16',20,29)}, with the RP full stop (EXTRACTED): the body builds itself up in
love; the building noun stands in this sentence at 4:12 and 4:16 (forms beginning oikodom- in RP at {vl(h_oik)}, MEASURED).
Close far: {q('4.17',0,6)} with {q('4.17',7,9)} (EXTRACTED): a verb of saying joined to a verb of solemn witness,
with oun as second word ({OUNNOTE}), and the walk verb of 4:1 taken up again ({WALKNOTE}). Close seam grade A: the
end of a long sentence closing on the growth of the body, against a resumptive formula that returns to the
exhortation of 4:1 (INFERRED from the EXTRACTED words).""",
[f"{q('4.7',0,4)} [WARRANT-onset:near] to each one of us was given grace, connective de",
 f"{q('4.6',5,14)} [WARRANT-onset:far] end of the acclamation, full stop",
 f"{q('4.8',0,1)} citation formula",
 f"{q('4.11',0,2)} the citation's verb resumed; start of the one sentence 4:11-16",
 f"{q('4.16',20,29)} [WARRANT-close:near] growth and building up in love, full stop",
 f"{q('4.17',0,6)} [WARRANT-close:far] resumptive formula of saying and witness, oun as second word",
 "web:Eph.4.7-Eph.4.16 grace to each by Christ's gift; he ascended and gave gifts; apostles, prophets, evangelists, shepherds and teachers; the body builds itself up in love"],
f"""Divide at 4:10/4:11: the citation and its exposition (4:7-10) apart from the gifts and the growth of the body
(4:11-16), one long sentence (MEASURED above); WEB starts a paragraph at 4:11. Not taken (INFERRED): {q('4.11',0,2)}
repeats the verb of the citation, {q('4.8',8,9)}, and names the gifts the citation speaks of; the pronoun of 4:11
picks up the subject of 4:10, {q('4.10',1,3)}; and the measure noun of 4:7 returns at 4:13 and 4:16 (MEASURED above),
so the two halves share one frame. The merge rival 4:1-16 is treated under W2-1.""",
"Argument from a scriptural citation with exposition: the gifts of the ascended Christ and the growth of the body",
"citation_exposition_argument", P05, "medium",
f"""Contrastive opening (to each one); citation with formula (dio legei) and midrash on 'ascended' (ascend and descend
forms, 4:8-10); list of four ministries with ton men / tous de; chain of purpose phrases (pros, eis, mechri, hina);
body and head imagery; growth and building language. The citation corresponds to Ps 68:18 (identification INFERRED;
WEB marks the words as a quotation, EXTRACTED from Eph_web.txt). Witness pair: at 4:8 RP has a connective before the
second verb of the citation where the staged SBLGNT has none and a sign; at 4:9 RP has one word more
({q('4.9',10)}); at 4:15 RP has an article before the name, {q('4.15',13,14)}, where SBLGNT has the name alone
under a sign, {s('4.15',13)} (EXTRACTED); no seam rests on these.""")

# ================================================================ W2-3  4:17-24
emit("4.17", "4.24",
f"""Onset near: {q('4.17',0,6)} with {q('4.17',7,9)} and the comparison {q('4.17',10,15)} (EXTRACTED); oun as second
word ({OUNNOTE}); the negative adverb mēketi stands in RP at {vl(h_mk)} (MEASURED), here governing the
walk infinitive ({WALKNOTE}). Onset far: {q('4.16',20,29)} with the RP full stop (EXTRACTED). Onset seam grade A.
Inside: the Gentile way of life, {q('4.18',0,2)} and {q('4.19',0,5)}, a sentence ending with the RP full stop at
4:19; then the contrast {q('4.20',0,6)} (EXTRACTED), the pronoun of the readers first (second person plural: label INFERRED) and de second. 4:20-24 is one
sentence in RP (full stops in 4:17-24 at {vl(dots('4.17','4.24'))} only, MEASURED): the teaching, {q('4.21',0,6)},
has for its content three infinitives (INFERRED parse), {q('4.22',0,1)}, {q('4.23',0)}, {q('4.24',1)}, which set
{q('4.22',6,8)} against {q('4.24',2,4)} (EXTRACTED). Close near: {q('4.24',5,14)} with the RP full stop
(EXTRACTED): the new man created in righteousness and holiness ends the antithesis. Close far: {q('4.25',0,3)} with
{q('4.25',4,5)} (EXTRACTED): an inferential particle first, and its participle repeats the putting-off verb of 4:22
(forms beginning apoth- in RP only at {vl(h_apo)}, MEASURED; the same in SBLGNT). Close seam grade B: the far face
draws its inference from this row and repeats its verb (INFERRED), so the two rows are bound by a catchword; the seam
rests on the change from the content of what was taught, given in infinitives, to a series of commands addressed to
the readers, each with its own reason (INFERRED; mood labels are the writer's reading, no morphology layer staged).""",
[f"{q('4.17',0,6)} [WARRANT-onset:near] solemn resumptive formula, oun as second word",
 f"{q('4.17',7,9)} [WARRANT-onset:near] no longer walk",
 f"{q('4.16',20,29)} [WARRANT-onset:far] close of the body sentence, full stop",
 f"{q('4.20',0,6)} contrast of the readers with the Gentiles",
 f"{q('4.22',6,8)} the old man",
 f"{q('4.24',2,4)} the new man",
 f"{q('4.24',5,14)} [WARRANT-close:near] created in righteousness and holiness of truth, full stop",
 f"{q('4.25',0,3)} [WARRANT-close:far] inference and the putting-off verb repeated as a participle",
 "web:Eph.4.17-Eph.4.24 no longer walk as the Gentiles; put away the old man, be renewed, put on the new man"],
f"""Take 4:17-32 as one row, or 4:17-5:2: 4:25 is joined to 4:22-24 by its inferential first word and its repeated
verb (MEASURED above), and the truth noun runs across the seam ({q('4.21',9)} in 4:21, {q('4.24',14)} in 4:24,
{q('4.25',5)} in 4:25, EXTRACTED). Not taken (INFERRED): 4:17-24 is a closed antithesis, Gentile mind against Christian
teaching, old man against new, whose second sentence ends on the new man; 4:25-32 is a different form, a series of
concrete precepts, each with a prohibition or command and a ground; the catchword marks the second as the application
of the first, which is a link between units, not a reason to fuse them. A reviewer who reads 4:25 as the continuation of
the instruction could merge; neither choice cuts a sentence.""",
"Paraenetic antithesis: the Gentile way of life against the putting off of the old and putting on of the new",
"paraenetic_antithesis", P05, "medium",
f"""Solemn formula of saying and witness; Gentile vice description (darkened understanding, alienation, hardening,
licentiousness); contrast Hymeis de; old man / new man with the clothing metaphor (put off, put on; forms beginning
endys- in RP at {vl(h_end)}, MEASURED); renewal of mind. Witness pair: at 4:17 RP has a word the staged SBLGNT lacks
after a sign (see the disclosure; EXTRACTED: {s('4.17',12,13)}); at 4:18 SBLGNT has another participle form under a
sign; RP 4:21 opens with one word where SBLGNT has two ({s('4.21',0,1)}); no seam rests on these.""")

# ================================================================ W2-4  4:25-5:2
emit("4.25", "5.2",
f"""Onset near: {q('4.25',0,3)} with {q('4.25',4,10)} and the ground {q('4.25',11,14)} (EXTRACTED): inference, a
command and its reason; the participle repeats the verb of 4:22 (MEASURED under W2-3). Onset far: {q('4.24',5,14)}
with the RP full stop (EXTRACTED). Onset seam grade B (see W2-3). Inside: a run of precepts, each a short sentence or
clause: {q('4.26',0,3)}, {q('4.26',4,11)}, {q('4.27',0,4)}; {q('4.28',0,3)}; {q('4.29',0,8)}; {q('4.30',0,8)};
{q('4.31',0,10)} (EXTRACTED); full stops in RP 4:25-5:2 stand at {vl(dots('4.25','5.2'))} (MEASURED). The positive
side follows at {q('4.32',0,5)} and is grounded by {q('4.32',8,15)} (EXTRACTED). Then {q('5.1',0,4)} with
{q('5.1',5,7)} (EXTRACTED): the form ginesthe stands in RP at {vl(h_gin)} (MEASURED), so 5:1 repeats the verb that
opens 4:32, with oun as second word; and {q('5.2',0,3)} is grounded by {q('5.2',4,9)} (EXTRACTED). The three-word
sequence kathōs kai ho (just as also the) stands in RP at {vl(kkh)} (MEASURED; the same in SBLGNT): 4:32 (God
forgave) and 5:2 (Christ loved) are parallel grounds (INFERRED). Close near: {q('5.2',10,17)} with
{q('5.2',18,22)} and the RP full stop (EXTRACTED): the self-offering of Christ in sacrificial language. Close far:
{q('5.3',0,1)} with {q('5.3',2,6)} and {q('5.3',7,10)} (EXTRACTED): de as second word and a list of vices whose
nouns reopen the vocabulary of 4:19 (forms beginning porn- in RP only at {vl(h_por)}; forms containing akathar- at
{vl(h_aka)}; forms beginning pleone- at {vl(h_ple)}; MEASURED). Close seam grade B: on the near face the sacrificial
phrase completes the imitation of God and Christ, with a full stop in both texts (MEASURED); on the far face a vice
list set by de against self-giving love (INFERRED).""",
[f"{q('4.25',0,3)} [WARRANT-onset:near] inference; putting away falsehood",
 f"{q('4.24',5,14)} [WARRANT-onset:far] close of the old-new antithesis, full stop",
 f"{q('4.32',8,15)} first kathos kai ho ground: God forgave",
 f"{q('5.1',0,4)} be imitators of God, oun as second word",
 f"{q('5.2',4,9)} second kathos kai ho ground: Christ loved",
 f"{q('5.2',18,22)} [WARRANT-close:near] sacrificial formula, full stop",
 f"{q('5.3',0,1)} [WARRANT-close:far] vice noun with de",
 f"{q('5.3',7,10)} [WARRANT-close:far] let it not even be named among you",
 "web:Eph.4.25-Eph.5.2 speak truth; be angry and do not sin; do not grieve the Holy Spirit; be kind, forgiving, imitators of God; walk in love"],
f"""Cut at 4:32/5:1, giving 4:25-32 and a 5:1-14 (or 5:1-2) unit: the strategy's orientation places 5:1 at the head
of 'imitators of God / light 5:1-14'; RP sets a full stop at the end of 4:32 (MEASURED); WEB starts a paragraph at
5:1; and 5:1 has oun as second word, as 4:1, 4:17 and 5:15 do (MEASURED above). Not taken
(INFERRED): 5:1 repeats the verb that opens 4:32 and draws its inference from the clause just ended, God's
forgiveness in Christ, so that the imitation of God is the consequence of 4:32; and 5:2 repeats the grounding
sequence of 4:32 (MEASURED above), forgiving as God forgave and loving as Christ loved. To cut at 4:32/5:1 would
separate the two members of one parallel. The far face of 5:3 is the stronger break: a new subject (sexual sin,
greed) set against self-giving with de, reopening the vice words of 4:19 (MEASURED above). A reviewer who gives the
oun opening the weight it has at 4:1 and 4:17 could cut at 5:1; that cut breaks no sentence.""",
"Paraenetic precept series with grounds, closed by the call to imitate God and walk in love",
"paraenetic_precepts", P05, "medium",
f"""Inferential opening (dio) resuming the putting-off image; precept pairs of prohibition and command with grounds
(we are members of one another; that he may have to share; that it may give grace); words that WEB marks as a
quotation at 4:26 (EXTRACTED from Eph_web.txt; identification with Ps 4:4 is INFERRED, no formula in RP); the Holy
Spirit and the day of redemption; vice list of five nouns at 4:31; kathos kai ho grounds at 4:32 and 5:2;
imitation of God as beloved children; sacrificial formula. Witness pair: at 4:32 RP has de as second word where the
staged SBLGNT has none, and RP's last word is under a sign in SBLGNT with another pronoun; at 5:2 SBLGNT carries signs
on both pronouns (see the disclosures); none of these touches a seam.""")

# ================================================================ W2-5  5:3-14
emit("5.3", "5.14",
f"""Onset near: {q('5.3',0,1)} with {q('5.3',2,6)}, the prohibition {q('5.3',7,10)} and its norm {q('5.3',11,13)}
(EXTRACTED); the vice nouns reopen 4:19 (MEASURED under W2-4). Onset far: {q('5.2',18,22)} with the RP full stop
(EXTRACTED). Onset seam grade B (see W2-4). Inside: a second list closed by its opposite, {q('5.4',9,11)}; a warning
of exclusion, {q('5.5',0,3)} with {q('5.5',14,19)}, where the three vices of 5:3 return as persons (the three stems
porn-, akathar-, pleone- each at 5:3 and 5:5, MEASURED under W2-4); {q('5.6',0,4)} with {q('5.6',5,12)}, and the
conclusion {q('5.7',0,4)} (EXTRACTED; oun as second word, {OUNNOTE}). The ground follows, {q('5.8',0,8)} (EXTRACTED):
the once and now contrast of darkness and light, then {q('5.8',9,12)} (walk again: {WALKNOTE}). Light and
darkness words: forms containing skot- stand in RP at {vl(h_sko)} (two of the four in this row), and the forms phōs
and phōtos only at {vl(h_fos)}, all in this row (MEASURED). Close near: a citation with a formula, {q('5.14',0,1)} with {q('5.14',2,9)} and
{q('5.14',10,14)}, with the RP full stop (EXTRACTED; the sequence dio legei stands in RP only at {vl(dio_leg)},
MEASURED): the summons to the sleeper ends on light (the verb of shining on), answering the light of 5:8-13 (INFERRED).
Close far: {q('5.15',0,4)} with {q('5.15',5,10)} (EXTRACTED): a verse-initial command to watch, oun as second word,
and the walk verb ({WALKNOTE}). Close seam grade A: a citation ending a section on the near face, and on the far face
the formula pattern that opens 4:1 and 4:17 (oun as second word with the walk verb in the same verse: 4:1, 4:17,
5:15; MEASURED from the two lists named).""",
[f"{q('5.3',0,1)} [WARRANT-onset:near] vice noun with de",
 f"{q('5.3',7,10)} [WARRANT-onset:near] let it not even be named among you",
 f"{q('5.2',18,22)} [WARRANT-onset:far] sacrificial formula, full stop",
 f"{q('5.5',14,19)} exclusion from the inheritance",
 f"{q('5.7',0,4)} do not be partakers with them",
 f"{q('5.8',0,8)} once darkness, now light",
 f"{q('5.14',0,1)} [WARRANT-close:near] citation formula",
 f"{q('5.14',10,14)} [WARRANT-close:near] Christ will shine on you, full stop",
 f"{q('5.15',0,4)} [WARRANT-close:far] watch how you walk, oun as second word",
 "web:Eph.5.3-Eph.5.14 sexual immorality, uncleanness and covetousness not named among you; once darkness, now light; awake, you who sleep"],
f"""Divide at 5:7/5:8 (warning against the sons of disobedience, then children of light) or at 5:5/5:6 (WEB starts
paragraphs at 5:5 and 5:6). Not taken (INFERRED): 5:8 has gar as its second word ({q('5.8',0,2)}, EXTRACTED) and
gives the reason for the command of 5:7, so 5:7 and 5:8 are one step of argument; 5:6 names in {q('5.6',5,6)} the
things listed in 5:3-5 as the cause of wrath, so it is tied backwards; and the citation of 5:14 answers the light
words of 5:8-13, which have no token in 5:15-21 (forms phōs and phōtos in RP only at 5:8 and 5:13, MEASURED above). One
movement runs from the vices that must not be named to the exposure of darkness by light. The rival that joins 5:1-2 to
this row is treated under W2-4. Confidence medium: inner cuts at 5:5/5:6 or 5:7/5:8 break no sentence and a reviewer
could prefer smaller units.""",
"Paraenetic warning: vices excluded, children of light, closed by a citation",
"paraenetic_warning_with_citation", P05, "medium",
f"""Vice lists (5:3, 5:4) with the counter-term thanksgiving; exclusion formula (no inheritance in the kingdom);
warning against empty words; once-now contrast (pote … nyn de) of darkness and light; walk as children of light;
fruit; exposure; a citation with formula (dio legei) that names no source (EXTRACTED: the formula has no name or book; the
identification of a source is UNAVAILABLE from the staged texts); WEB marks it as a quotation (EXTRACTED). Witness pair: the staged SBLGNT divides 5:13/5:14
otherwise than RP: the last clause of RP 5:13, {q('5.13',8,13)}, stands at the head of SBLGNT 5:14,
{s('5.14',0,5)} (MEASURED by collation of the word lists), so the citation formula stands inside SBLGNT 5:14 after a
full stop; the seam 5:14/5:15 is not touched. At 5:9 the staged SBLGNT reads the light noun under a sign where RP
has the Spirit noun (EXTRACTED: {s('5.9',3,4)}), so the counts of phos/photos above are RP's only; RP ends 5:8 and
5:9 with a dash where SBLGNT has commas. At 5:5 SBLGNT has another verb under a sign (see the disclosure).""")

# ================================================================ W2-6  5:15-21
emit("5.15", "5.21",
f"""Onset near: {q('5.15',0,4)} with {q('5.15',5,10)} (EXTRACTED): oun as second word ({OUNNOTE}) and the walk verb
({WALKNOTE}). Onset far: the citation's close {q('5.14',10,14)} with the RP full stop (EXTRACTED). Onset seam grade
A (see W2-5). Inside: wise and unwise, {q('5.16',0,2)}, then {q('5.17',0,4)} and {q('5.17',5,10)} (EXTRACTED); then
{q('5.18',0,3)} against {q('5.18',8,11)} (EXTRACTED), the not-but pattern of 5:17 repeated (INFERRED). 5:18-21 is one
sentence in RP: RP 5:17 ends with a full stop, 5:18, 5:19 and 5:20 with commas, and the next full stop is at the end
of 5:21 (MEASURED); in SBLGNT 5:17 ends with a raised point and 5:18-20 with commas, so its stretch without a full
stop runs from 5:17 to the end of 5:21 (MEASURED); in both, no full stop stands between the end of 5:17 and the end
of 5:21. In it the words ending -ntes or -menoi in RP 5:18-21 are five:
{q('5.19',0)}, {q('5.19',8)}, {q('5.19',10)}, {q('5.20',0)} and {q('5.21',0)} ({vl(pt)}, MEASURED; the same five in
SBLGNT); that they are participles dependent on the command of 5:18 is INFERRED. Close near: {q('5.21',0,4)} with the
full stop in both texts (EXTRACTED). Close far: {q('5.22',0,1)} with {q('5.22',2,8)} (EXTRACTED): the first of six
group openings ({GONOTE}). Close seam grade C. The near face is the last member of a sentence and ends with a full
stop; the far face opens a form that runs to 6:9, a household code (INFERRED). Against the seam: forms beginning
hypotass- (be subject) stand in RP at {vl(h_upo)} and in the staged SBLGNT at 5:21, 5:24 only (MEASURED; the
aorist of the same verb at 1:22 begins otherwise and is not counted); SBLGNT 5:22
is RP 5:22 without RP's verb (MEASURED by collation of the word lists; see the disclosure), so in SBLGNT 5:22 has no
verb of its own and takes it from 5:21 (INFERRED). The seam is decided on RP, the primary, where 5:22 has its own
verb (EXTRACTED: {q('5.22',5)}); in SBLGNT it leaves 5:22 apart from the participle that supplies its verb. That is
disclosed here, and the confidence is medium for it.""",
[f"{q('5.15',0,4)} [WARRANT-onset:near] watch how you walk, oun as second word",
 f"{q('5.14',10,14)} [WARRANT-onset:far] end of the citation, full stop",
 f"{q('5.18',8,11)} be filled in the Spirit: the command that heads the sentence 5:18-21",
 f"{q('5.20',0)} giving thanks: fourth -ntes form",
 f"{q('5.21',0,4)} [WARRANT-close:near] being subject to one another in the fear of Christ, full stop in both texts",
 f"{q('5.22',0,1)} [WARRANT-close:far] first group opening: article with the group noun",
 f"{q('5.22',5)} [WARRANT-close:far] RP's own verb at 5:22 (the staged SBLGNT has none, see the disclosure)",
 "web:Eph.5.15-Eph.5.21 walk carefully, redeeming the time; be filled with the Spirit, speaking, singing, giving thanks, subjecting yourselves to one another"],
f"""Close the row at 5:20 and open the household code at 5:21, as the strategy's parent P06 does (5:21-6:9): 5:21
states the principle of mutual subjection that 5:22-6:9 apply; it shares the stem hypotass- with 5:22 (RP) and 5:24
(MEASURED above); and its fear noun is answered by the last clause of the marriage section, {q('5.33',17,20)} (forms
beginning phob- in RP at {vl(h_fob)}, MEASURED). Not taken: 5:20 ends with a comma in both texts, and 5:21 continues
the sentence that began at 5:18 (MEASURED above); a cut at 5:20/5:21 would cut inside a Greek sentence, which this
book's strategy forbids, and WEB 5:20 ends with a semicolon (EXTRACTED). A second rival, which keeps SBLGNT's 5:22
with the participle that gives it its verb: one row 5:15-5:33 (or 5:15-6:9). Not taken (INFERRED), on grounds that
hold in both texts: the full stop at the end of 5:21; the six group openings, which begin at 5:22 in both texts and
give the household code its own form (MEASURED above); and the change from the whole community, addressed as one body, to named groups
(INFERRED; person labels are the writer's reading). RP's own verb at 5:22 is not used to reject this rival (method, witness pair
rule 1). This is the seam of this part a reviewer is most likely to reopen.""",
"Paraenetic exhortation to wise walking and Spirit-filled worship, ending in mutual subjection",
"paraenetic_exhortation", P05, "medium",
f"""Verse-initial command to watch with oun; wise and unwise antithesis; redeeming the time; not-but antithesis at 5:17
and 5:18; Spirit-filling; a chain of five -ntes/-menoi forms (speaking, singing, making melody, giving thanks, being
subject); psalms, hymns and songs; thanksgiving in the name of the Lord Jesus Christ. Parent: the strategy's P05 ends
at 5:20 and its P06 begins at 5:21; this row keeps 5:21 with its sentence (INFERRED), so P05 is taken to end at 5:21
and P06 to begin at 5:22 (a proposal to the review, not a ruling). Witness pair: at 5:15 the staged SBLGNT has two
words in another order between signs; at 5:17 it has another form of the verb of understanding under a sign and ends
the verse with a raised point (see the disclosures); at 5:19 it lacks RP's preposition before the heart noun and has two signs (EXTRACTED; see the
disclosure); at 5:22 it lacks RP's verb (see above). The 5:21/5:22 seam is the one place in this part where the
witness pair bears on a seam.""")

# ================================================================ W2-7  5:22-33
emit("5.22", "5.33",
f"""Onset near: {q('5.22',0,1)} with {q('5.22',2,5)} and {q('5.22',6,8)} (EXTRACTED): the first group opening
({GONOTE}). Onset far: {q('5.21',0,4)} with the full stop in both texts (EXTRACTED). Onset seam grade C (see W2-6:
the staged SBLGNT 5:22 lacks RP's verb, MEASURED there; that it has no verb of its own is INFERRED). Inside: the ground {q('5.23',0,5)} with
{q('5.23',6,12)}; {q('5.24',0,6)} with {q('5.24',7,15)}; the second group opening {q('5.25',0,1)} with
{q('5.25',2,5)} and the ground {q('5.25',6,12)} (EXTRACTED), the grounding sequence kathōs kai ho standing in RP at
{vl(kkh)} (MEASURED); three purpose clauses, {q('5.26',0,2)}, {q('5.27',0,3)} and {q('5.27',16,21)}; the duty restated,
{q('5.28',0,4)}; {q('5.29',0,6)}; a scripture sentence with no citation formula in RP, {q('5.31',0,3)} through
{q('5.31',16,22)} (EXTRACTED; WEB marks it as a quotation; identification with Gen 2:24 is INFERRED); and its
interpretation, {q('5.32',0,4)} with {q('5.32',5,13)} (EXTRACTED). Forms beginning gyn- (wife, woman) stand in RP
Ephesians only in this row, at {vl(h_gyn)} (MEASURED). Close near: {q('5.33',0,2)} with {q('5.33',6,13)} and
{q('5.33',14,20)}, with the RP full stop (EXTRACTED): an adversative summary that addresses both groups of the row
again, husband and wife, in the row's own words (INFERRED from the EXTRACTED words). Close far: {q('6.1',0,1)} with
{q('6.1',2,7)} (EXTRACTED): the third group opening. Close seam grade A: a summary of both parties on the near face,
a new group named with a new command on the far face, and the group noun of the near face (forms beginning gyn-)
has no token after 5:33 (MEASURED above).""",
[f"{q('5.22',0,1)} [WARRANT-onset:near] group opening: wives",
 f"{q('5.21',0,4)} [WARRANT-onset:far] end of the sentence 5:18-21, full stop in both texts",
 f"{q('5.25',0,1)} second group opening: husbands",
 f"{q('5.31',0,3)} scripture sentence without formula",
 f"{q('5.32',0,4)} the mystery is great",
 f"{q('5.33',0,2)} [WARRANT-close:near] adversative summary",
 f"{q('5.33',14,20)} [WARRANT-close:near] and the wife, that she fear her husband, full stop",
 f"{q('6.1',0,1)} [WARRANT-close:far] third group opening: children",
 "web:Eph.5.22-Eph.5.33 wives, be subject to your husbands; husbands, love your wives as Christ loved the assembly; the two become one flesh; this mystery is great"],
f"""Divide at 5:24/5:25, wives (5:22-24) and husbands (5:25-33), on the group openings (MEASURED above) and the WEB
paragraph at 5:25. Not taken (INFERRED): the household code addresses its groups in pairs, wives and husbands, children
and fathers, slaves and masters, and the summary of 5:33 addresses both members of this pair; the head and body image
of 5:23 is carried through 5:28-30 into the husbands' section, so 5:22-24 is not complete without 5:25-33. The
opposite rival, the whole household code 5:22-6:9 as one row, is answered by the close of 5:33, which ends the
marriage pair with its own summary and its own mystery saying; the three pairs are three units of one form, kept under
one parent. The 5:21 rival is treated under W2-6.""",
"Household code, first pair: wives and husbands, with the Christ-assembly analogy and a scripture sentence",
"household_code_pair", P06, "medium",
f"""Group address (article with nominative noun) and command; ground clauses (hoti; hos kai; kathos kai ho);
Christ-assembly analogy (head, body, saviour, love, self-giving, cleansing, presenting); purpose clauses; scripture
sentence without formula; mystery saying; adversative summary (plen). The fear stem of 5:21 returns at 5:33 (MEASURED
under W2-6); it is not used as a warrant for this onset. Witness pair: at 5:22 the staged SBLGNT lacks RP's verb (see
W2-6 and the disclosure); at 5:23 and 5:24 it is shorter than RP at places under signs; at 5:25 it lacks RP's
reflexive after a sign; at 5:31 signs stand at four places, SBLGNT lacks RP's pronoun after the father noun and has a dative phrase,
{s('5.31',11,12)}, where RP has a prepositional phrase, {q('5.31',12,14)} (EXTRACTED; see the disclosures). The
close of the row does not touch a difference.""")

# ================================================================ W2-8  6:1-4
emit("6.1", "6.4",
f"""Onset near: {q('6.1',0,1)} with {q('6.1',2,7)} and its ground {q('6.1',8,11)} (EXTRACTED): the third group
opening ({GONOTE}). Onset far: {q('5.33',14,20)} with the RP full stop (EXTRACTED). Onset seam grade A (see W2-7).
Inside: the commandment, {q('6.2',0,6)}, its description {q('6.2',7,12)}, and the promise {q('6.3',0,9)} (EXTRACTED;
WEB marks 6:2-3 as a quotation, EXTRACTED; identification with Exod 20:12 / Deut 5:16 is INFERRED); within the quoted
words the address is in the second person singular ({q('6.2',3)}, {q('6.3',2)}; person INFERRED). Close near:
{q('6.4',0,2)}, the fourth group opening, with {q('6.4',3,7)} and {q('6.4',8,15)}, and the RP full stop (EXTRACTED).
Close far: {q('6.5',0,1)} with {q('6.5',2,6)} (EXTRACTED): the fifth group opening. Forms beginning tekn- stand in RP
at {vl(h_tek)} (MEASURED): the children named at 6:1 return as the object at 6:4, and the noun has no token after 6:4.
Close seam grade A: a pair completed on the near face, a new group with a new command on the far face (INFERRED from
the MEASURED openings).""",
[f"{q('6.1',0,1)} [WARRANT-onset:near] group opening: children",
 f"{q('5.33',14,20)} [WARRANT-onset:far] end of the marriage summary, full stop",
 f"{q('6.2',0,6)} the commandment cited",
 f"{q('6.2',7,12)} first commandment with a promise",
 f"{q('6.4',0,2)} [WARRANT-close:near] group opening: fathers",
 f"{q('6.4',8,15)} [WARRANT-close:near] nurture in the discipline of the Lord, full stop",
 f"{q('6.5',0,1)} [WARRANT-close:far] group opening: slaves",
 "web:Eph.6.1-Eph.6.4 children, obey your parents; honour your father and mother; fathers, do not provoke your children"],
f"""Take 6:1-9 as one row (children, fathers, slaves, masters), or divide 6:1-3 from 6:4 on the WEB paragraph at 6:4.
Not taken (INFERRED): the fathers of 6:4 are addressed about the children of 6:1 (the tekn- forms frame 6:1-4, MEASURED
above), so 6:1-3 and 6:4 are the two members of one pair; and 6:5 opens a pair with its own persons (forms beginning
tekn- have no token after 6:4; forms beginning doul- stand in RP only at
{vl(h_dou)}; MEASURED). The pair structure is applied the same way to all three pairs (W2-7, W2-8, W2-9).""",
"Household code, second pair: children and fathers, with the commandment and its promise",
"household_code_pair", P06, "high",
f"""Group address with command and ground; commandment citation without formula, described as the first with a
promise; promise clause; negative and positive commands to fathers; discipline and admonition of the Lord. Witness
pair: SBLGNT ends 6:1 with a raised point where RP has a full stop (MEASURED); at 6:4 RP writes the adversative
elided where SBLGNT has it in full (see the disclosures where they apply). No seam rests on either.""")

# ================================================================ W2-9  6:5-9
emit("6.5", "6.9",
f"""Onset near: {q('6.5',0,1)} with {q('6.5',2,6)} and {q('6.5',7,10)} (EXTRACTED): the fifth group opening
({GONOTE}). Onset far: {q('6.4',8,15)} with the RP full stop (EXTRACTED). Onset seam grade A (see W2-8). Inside: the
manner of service, {q('6.6',0,4)} against {q('6.6',5,9)} and {q('6.7',0,5)}, and the ground {q('6.8',0,1)} with
{q('6.8',13,16)} (EXTRACTED); forms beginning doul- stand in RP at {vl(h_dou)} only (MEASURED). Close near:
{q('6.9',0,2)}, the sixth and last group opening, with {q('6.9',3,7)}, the ground {q('6.9',11,20)} and
{q('6.9',21,26)}, with the RP full stop (EXTRACTED). The masters are told what the slaves were told, the same
participle opening the ground ({q('6.8',0,1)}; {q('6.9',11,12)}), and the row plays on the stem kyri- (lord, master),
which stands in RP 6:5-9 at {vl(h_kyr69)} (MEASURED). Close far: {q('6.10',0,3)} with {q('6.10',4,6)} (EXTRACTED): a
phrase of finality, an address to the brothers, and no connective among the first two words in either text
(MEASURED). Close seam grade A: the last of the six group openings has no successor (MEASURED above) and the household
code ends with its ground; the far face opens the last section of the letter. The address is RP's: the form adelph-
stands in RP at {vl(h_ade)} and in SBLGNT at 6:21, 6:23 only, and SBLGNT reads the finality phrase in another case
between signs (MEASURED; see the disclosure); the far-face warrant rests on the phrase of finality, read in both texts,
and on the change of subject, not on the address.""",
[f"{q('6.5',0,1)} [WARRANT-onset:near] group opening: slaves",
 f"{q('6.4',8,15)} [WARRANT-onset:far] end of the children-fathers pair, full stop",
 f"{q('6.8',0,1)} ground: knowing that",
 f"{q('6.9',0,2)} [WARRANT-close:near] last group opening: masters",
 f"{q('6.9',21,26)} [WARRANT-close:near] no partiality with him, full stop",
 f"{q('6.10',0,1)} [WARRANT-close:far] phrase of finality (SBLGNT has another case, see the disclosure)",
 f"{q('6.10',4,6)} [WARRANT-close:far] be strong in the Lord",
 "web:Eph.6.5-Eph.6.9 servants, obey your masters as to Christ; masters, do the same, knowing your Master is in heaven"],
f"""Take the whole household code 5:22-6:9 as one row, or 6:1-9 as one: the six group openings are one form
(MEASURED above), and the strategy's parent P06 holds them together. Not taken (INFERRED): each pair is complete in
itself, with the first group commanded, the command grounded in the Lord, and the second group addressed in return
(5:22-33, 6:1-4, 6:5-9); the slaves and masters pair has its own vocabulary (doul- forms only in 6:5-8, MEASURED
above, and the play on kyri-), and it ends on a ground of its own that closes the code. Holding the three pairs under
one parent keeps the form visible without making a row of 22 verses whose inner seams are each grade A.""",
"Household code, third pair: slaves and masters, grounded in service to the Lord",
"household_code_pair", P06, "high",
f"""Group address with command; manner phrases (with fear and trembling, in singleness of heart, not eye-service, from
the soul, with good will); as-to-Christ / as-to-the-Lord comparisons; ground with knowing that; reciprocity (the same
things); master and Lord wordplay; no partiality. Witness pair: at 6:5 the staged SBLGNT has RP's three words in
another order between signs; at 6:6 a sign on the slaves noun and no article before the name; at 6:8 the relative
clause and the verb differ under signs; at 6:9 the pronouns stand in another order between signs (see the
disclosures where they fall on quotations). No seam rests on these.""")

# ================================================================ W2-10  6:10-20
emit("6.10", "6.20",
f"""Onset near: {q('6.10',0,3)} with {q('6.10',4,6)} and {q('6.10',7,13)} (EXTRACTED): a phrase of finality, an
address, and a command; no connective among the first two words in either text (MEASURED); forms beginning loip-
stand in RP at {vl(h_loi)} (MEASURED), and only here as a phrase of finality (INFERRED). Onset far: {q('6.9',21,26)}
with the RP full stop (EXTRACTED). Onset seam grade A (see W2-9; the address is RP's only). Inside: the command
{q('6.11',0,4)} with its purpose {q('6.11',5,9)}, the ground {q('6.12',0,5)} with {q('6.12',6,9)}, and the command
repeated, {q('6.13',0,6)} (EXTRACTED): forms beginning panopl- stand in RP only at {vl(h_pan)}, and the forms
stēnai, antistēnai, stēte at {vl(h_sta)} only (MEASURED). Then {q('6.14',0,1)}, oun as second word ({OUNNOTE}), and
the pieces of armour, {q('6.14',9,13)}, {q('6.15',1,3)}, {q('6.16',2,6)}, {q('6.17',1,5)}, {q('6.17',7,10)}
(EXTRACTED). Full stops in RP 6:10-20 stand at {vl(dots('6.10','6.20'))} (MEASURED): 6:17-20 is one sentence in RP,
6:17 ending with a raised point and 6:18 and 6:19 with commas (MEASURED), so the prayer of 6:18-20 is joined to the
last piece of armour, {q('6.18',0,5)} (EXTRACTED). Close near: the request for the writer, {q('6.19',0,2)} with
{q('6.19',3,6)}, and {q('6.20',0,4)} with {q('6.20',5,12)}, and the RP full stop (EXTRACTED). Close far:
{q('6.21',0,4)} with {q('6.21',12,16)} (EXTRACTED): de as second word, a new person (forms beginning tychik- stand in
RP only at {vl(h_tyc)}, MEASURED), and news of the writer's affairs. Close seam grade B: the near face ends the
sentence and the armour section with the writer's own speaking; the far face turns to the courier; but the verb of
making known runs across the seam (forms beginning gnōr- in RP at {vl(h_gno)}, MEASURED: {q('6.19',14)} and
{q('6.21',12)}), and the writer's first person continues (INFERRED), so the far face is a change of matter within the
letter's close rather than a new form.""",
[f"{q('6.10',0,1)} [WARRANT-onset:near] phrase of finality (SBLGNT: another case, see the disclosure)",
 f"{q('6.10',4,6)} [WARRANT-onset:near] be strong in the Lord",
 f"{q('6.9',21,26)} [WARRANT-onset:far] end of the household code, full stop",
 f"{q('6.11',0,4)} put on the full armour of God",
 f"{q('6.13',0,6)} the command repeated with dia touto",
 f"{q('6.14',0,1)} stand therefore",
 f"{q('6.18',0,5)} prayer joined to the armour sentence",
 f"{q('6.20',5,12)} [WARRANT-close:near] that I may speak boldly, full stop",
 f"{q('6.21',0,4)} [WARRANT-close:far] that you also may know, de as second word",
 f"{q('6.21',12,16)} [WARRANT-close:far] Tychicus introduced",
 "web:Eph.6.10-Eph.6.20 be strong in the Lord; the whole armour of God; stand; truth, righteousness, the gospel of peace, faith, salvation, the word; pray for me"],
f"""Divide the armour from the prayer: 6:10-17 and 6:18-20 (WEB ends 6:18 with a full stop and begins 6:19 with a new
command, 'Pray for me', EXTRACTED). Not taken: in RP 6:17 ends with a raised point and 6:18 with a comma, and the
sentence that begins at 6:17 runs to the full stop at the end of 6:20 (MEASURED above); a cut at 6:17/6:18 or
6:18/6:19 would cut inside a Greek sentence, the WEB full stop at 6:18 being the translator's. A second rival, 6:10-13
apart from 6:14-20 (the call and the equipping), is not taken (INFERRED): 6:14 opens with the stand verb of 6:11 and 6:13
and has oun as its second word, drawing its conclusion from them, and the armour noun of 6:11 and 6:13 is unpacked piece by piece in
6:14-17; the whole is one figure. Confidence high for the onset, medium for the close (see the grade).""",
"Closing exhortation: the armour of God and the call to prayer",
"paraenetic_exhortation_extended_metaphor", P07, "medium",
f"""Phrase of finality; armour metaphor (belt, breastplate, shoes, shield, helmet, sword) with virtues and gifts named
for each piece; cosmic opponents (rulers, authorities, world rulers of this darkness, spiritual forces in the heavenly
places); stand vocabulary; repeated command with dia touto; prayer in the Spirit for all the saints and for the
writer; ambassador in a chain; boldness of speech. Witness pair: at 6:10 the staged SBLGNT reads the finality phrase
in another case between signs and has no address; at 6:12 it is shorter than RP after a sign; at 6:16 its first word
and the article before the participle differ; at 6:17 it has an imperative under a sign where RP has an infinitive,
{q('6.17',5)} (person and mood INFERRED); at 6:18 RP has a word more and SBLGNT a comma after the first noun pair (see
the disclosures). Only the first touches a seam, and the seam does not rest on the case or on the address.""")

# ================================================================ W2-11  6:21-24
emit("6.21", "6.24",
f"""Onset near: {q('6.21',0,4)} with {q('6.21',5,9)} and {q('6.21',10,21)} (EXTRACTED): a purpose clause placed
first, de as second word, and the courier named (tychik- in RP only at {vl(h_tyc)}, MEASURED). Onset far:
{q('6.20',5,12)} with the RP full stop (EXTRACTED). Onset seam grade B (see W2-10). Inside: the sending of the
courier, {q('6.22',0,6)} with the double purpose {q('6.22',7,11)} and {q('6.22',12,16)} (EXTRACTED; forms beginning
parakal- in RP only at {vl(h_pk)}, MEASURED; that the appeal verb of 4:1 returns here as the comfort the courier brings is INFERRED). Then
the peace wish {q('6.23',0,4)} with {q('6.23',5,13)} and the grace wish {q('6.24',0,12)} (EXTRACTED); neither verse
has a connective among its first two words (MEASURED). Close near: {q('6.24',13)}, with the RP full stop (EXTRACTED);
the form amen stands in RP at {vl(h_am)} (MEASURED) and is absent from the staged SBLGNT at 6:24 (MEASURED; SBLGNT
ends the book with {s('6.24',11,12)}). The grace and peace of the opening, {q('1.2',0,3)}, return here in the
reverse order (EXTRACTED; that this is a frame is INFERRED). Close far: none; 6:24 is the last verse key of the
three staged witnesses (MEASURED), the end of the book. Close seam grade A.""",
[f"{q('6.21',0,4)} [WARRANT-onset:near] purpose clause with de: that you also may know",
 f"{q('6.21',12,13)} [WARRANT-onset:near] Tychicus named",
 f"{q('6.20',5,12)} [WARRANT-onset:far] end of the prayer request, full stop",
 f"{q('6.23',0,4)} peace wish",
 f"{q('6.24',0,12)} [WARRANT-close:near] grace wish",
 f"{q('6.24',13)} [WARRANT-close:near] amen, RP only; close far is the end of the book",
 f"{q('1.2',0,3)} the grace and peace of the opening",
 "web:Eph.6.21-Eph.6.24 Tychicus will make all known; peace to the brothers; grace to all who love our Lord Jesus Christ"],
f"""Divide 6:21-22 (the commendation of the courier) from 6:23-24 (the closing wishes), on the WEB paragraph at 6:23
and on the change from first-person news to third-person wishes (INFERRED). Not taken (INFERRED): the commendation and
the wishes are the ordinary last members of one letter close, and 6:21-22 is no unit of discourse without them; the
two-verse units would be rows of form, not of matter. A merge with 6:10-20 is treated under W2-10. Confidence high.""",
"Letter close: commendation of the courier, peace wish and grace wish",
"letter_close", P08, "high",
f"""Courier commendation (beloved brother and faithful minister in the Lord); purpose of the sending (that you may know;
that he may comfort); peace wish with love and faith from God the Father and the Lord Jesus Christ; grace wish on all
who love the Lord; amen (RP). The peace noun stands in RP at {vl(h_eir)} (MEASURED). Witness pair: at 6:21 two
stretches of the staged SBLGNT stand between signs, the first with RP's words in RP's order, the second with two words
in the reverse order (MEASURED; see the disclosures); at 6:24 SBLGNT's last word
carries a sign and SBLGNT has no amen (MEASURED). The close of the book is its last verse key in both texts.""")


# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    want = [k for k in sorted(WEB) if (4, 1) <= k <= (6, 24)]
    covered, flags = [], []
    for r in ROWS:
        m = re.fullmatch(r"Eph\.(\d+)\.(\d+)-Eph\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        covered += [k for k in sorted(WEB) if a <= k <= b]
        end = WEB[b].rstrip().rstrip("”’\"') ")
        rp_end = RP[b].rstrip()
        if not end.endswith((".", "?", "!")) or not rp_end.endswith("."):
            flags.append(r["decision_id"])
            if not r["continuation"]:
                errs.append(f"{r['decision_id']} last verse {b} does not end a sentence in WEB and RP")
    if covered != want:
        errs.append(f"tiling: covered {len(covered)} vs expected {len(want)}")
    tok = re.compile(r"(rp|sbl):Eph\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀⸁⸂⸃ ,·;.]*)")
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
    print(f"rows whose last verse does not end in . ? ! (WEB) and . (RP): {flags or 'none'}")
    if errs: sys.exit("refusing to write")
    out = HERE / "W2.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {out} rows={len(ROWS)}")
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"])
