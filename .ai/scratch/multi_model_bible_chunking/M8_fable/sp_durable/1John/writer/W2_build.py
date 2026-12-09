#!/usr/bin/env python3
"""Writer W2 build: 1 John 2:28-5:21 (T750, lean process v1, writer part W2 of two). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index (q = RP,
s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from the
exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/2Pet/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W2.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1John_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB)
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—"


def key(r):
    c, v = r.split("."); return (int(c), int(v))


def norm(w):
    w = unicodedata.normalize("NFD", w)
    return "".join(ch for ch in w if ch.isalpha() and unicodedata.category(ch) not in ("Mn", "Lm")).lower().replace("ς", "σ")


def sl(wit, r, a, b):
    words = wit[key(r)].split()
    assert 0 <= a <= b < len(words), (r, a, b)
    text = " ".join(words[a:b + 1]).rstrip(PUNCT)
    assert text in wit[key(r)], (r, a, b)
    return text


USED = []


def q(r, a, b):
    USED.append((r, a, b)); return f"rp:1John.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:1John.{r} {sl(SBL, r, a, b)}"


def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]


def hits(keys, a, b, mode="starts", wit=None):
    wit = wit or RP
    out = []
    for k in rng(a, b):
        for w in wit[k].split():
            n = norm(w)
            if any((mode == "starts" and n.startswith(x)) or (mode == "eq" and n == x) for x in keys):
                out.append(k)
    return out


def phrase(a, b, seq, wit=None):
    wit = wit or RP
    out = []
    for k in rng(a, b):
        n = [norm(w) for w in wit[k].split()]
        for i in range(len(n) - len(seq) + 1):
            if all(n[i + j] == seq[j] for j in range(len(seq))): out.append(k)
    return out


def vl(ks):
    """places in verse order; a verse with more than one hit carries its count, e.g. 3:16 (2) (review fix)"""
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in seen.items()) if seen else "none"


def stop(r):
    assert RP[key(r)].endswith(".") and SBL[key(r)].endswith("."), r
    return "with the full stop in RP (and in the staged SBLGNT)"


def ends(wit, r, ch):
    assert wit[key(r)].endswith(ch), (r, wit[key(r)][-3:])
    return True


def stops(wit, a, b):
    return [k for k in rng(a, b) if "." in wit[k]]


def web_ends(a, b):
    return [k for k in rng(a, b) if WEB[k].rstrip().rstrip("”’\"'").rstrip()[-1] in ".?!"]


def web_words(a, b):
    return sum(len(WEB[k].split()) for k in rng(a, b))


def first_word(k):
    return norm(RP[k].split()[0])


BK0, BK1 = "1.1", "5.21"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "2.28", "5.21"    # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (5, 21) and len(KEYS) == 105
QM = ";"                   # the staged texts carry the Greek question mark as U+003B
ABSENT = set()             # no quotation in this part names RP words wholly absent from the staged SBLGNT

TL = dict(zip("αβγδεζηθικλμνξοπρστυφχψω", ["a", "b", "g", "d", "e", "z", "ē", "th", "i", "k", "l", "m", "n", "x", "o", "p", "r", "s", "t", "u", "ph", "ch", "ps", "ō"]))


def tl(k):
    return "".join(TL[c] for c in k)


def lab(keys, mode="starts"):
    """label generated from the exact key(s) searched"""
    if mode == "eq":
        return ("form " if len(keys) == 1 else "forms ") + ", ".join(tl(k) for k in keys)
    return ("stem " if len(keys) == 1 else "keys ") + ", ".join(tl(k) + "-" for k in keys)


def plab(seq):
    return "phrase " + " ".join(tl(k) for k in seq)


# ---- full stops, question marks and verse ends, asserted ----
RP_STOPS_PART = stops(RP, P0, P1)
NOSTOP = [(k, RP[k][-1]) for k in rng(P0, P1) if not RP[k].endswith(".")]
assert NOSTOP == [((3, 7), "·"), ((3, 11), "·"), ((3, 13), "·"), ((3, 17), QM), ((3, 19), ","), ((3, 21), ","), ((4, 2), "·"), ((4, 20), QM), ((5, 5), QM), ((5, 7), ","), ((5, 14), "·")], NOSTOP
WEB_OPEN = [k for k in rng(P0, P1) if k not in web_ends(P0, P1)]
assert WEB_OPEN == [(3, 11), (3, 19), (3, 21), (4, 2), (5, 7)], WEB_OPEN
CLOSES = ["3.10", "3.24", "4.6", "4.12", "4.21", "5.12", "5.17", "5.21"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".") and WEB[key(c)].rstrip()[-1] == ".", c
assert ends(RP, "5.5", QM) and ends(SBL, "5.5", QM) and WEB[(5, 5)].rstrip().endswith("?")
assert ends(RP, "2.27", ".") and ends(SBL, "2.27", ".") and WEB[(2, 27)].rstrip().endswith(".")
N27 = len(RP[(2, 27)].split()); assert N27 == 42
# lower-case run-ons after a raised point or comma (rows cannot end there)
for r in ("3.8", "3.12", "3.14", "3.20", "3.22", "4.3", "5.8", "5.15"):
    assert RP[key(r)][0].islower(), r
assert ends(RP, "3.7", "·") and ends(RP, "3.11", "·") and ends(RP, "3.13", "·") and ends(RP, "3.19", ",") and ends(RP, "3.21", ",")
assert ends(RP, "4.2", "·") and ends(RP, "5.7", ",") and ends(RP, "5.14", "·") and ends(SBL, "5.14", ".") and ends(SBL, "3.13", ".")
assert ends(RP, "3.17", QM) and ends(RP, "4.20", QM) and ends(SBL, "4.20", ".")
assert ends(RP, "3.3", ".") and ends(SBL, "3.3", ".") and ends(RP, "3.18", ".") and ends(RP, "5.3", ".") and ends(SBL, "5.3", ",")
assert ends(RP, "4.10", ".") and ends(RP, "4.16", ".") and ends(RP, "4.18", ".") and ends(RP, "5.8", ".") and ends(RP, "5.13", ".") and ends(RP, "5.20", ".")
# 4:16 holds two RP full stops: the second sentence opens with ho theos agapē estin (a mid-verse turn)
N_STOP_4_16 = RP[(4, 16)].count("."); assert N_STOP_4_16 == 2 and RP[(4, 16)].split()[12].endswith(".")
# 3:24 holds two RP full stops; the second sentence opens with kai en toutō
N_STOP_3_24 = RP[(3, 24)].count("."); assert N_STOP_3_24 == 2 and RP[(3, 24)].split()[12].endswith(".")

# ---- verse-initial capitals of the staged SBLGNT (disclosure only; RP capitalises every sentence start) ----
def sbl_cap(k):
    t = SBL[k].lstrip(SIGNS)
    return t[0].isupper()


SBL_CAP = [k for k in rng(P0, P1) if sbl_cap(k)]
assert SBL_CAP == [(2, 28), (3, 4), (3, 11), (3, 18), (4, 1), (4, 7), (4, 13), (5, 1), (5, 6), (5, 13), (5, 18), (5, 21)], SBL_CAP

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_TEKNIA = ("τεκνια",); TEKNIA = hits(K_TEKNIA, BK0, BK1, "eq"); assert TEKNIA == [(2, 1), (2, 12), (2, 28), (3, 7), (3, 18), (4, 4), (5, 21)]
TEKNIA_S = hits(K_TEKNIA, BK0, BK1, "eq", SBL); assert TEKNIA_S == TEKNIA
K_AGAPETOI = ("αγαπητοι",); AGAPETOI = hits(K_AGAPETOI, BK0, BK1, "eq"); assert AGAPETOI == [(3, 2), (3, 21), (4, 1), (4, 7), (4, 11)]
AGAPETOI_S = hits(K_AGAPETOI, BK0, BK1, "eq", SBL); assert AGAPETOI_S == [(2, 7)] + AGAPETOI
K_KAINYN = ("και", "νυν"); KAINYN = phrase(BK0, BK1, K_KAINYN); assert KAINYN == [(2, 18), (2, 28), (4, 3)]
KAINYN_S = phrase(BK0, BK1, K_KAINYN, SBL); assert KAINYN_S == KAINYN
K_MENETE = ("μενετε", "εν", "αυτω"); MENETE = phrase(BK0, BK1, K_MENETE); assert MENETE == [(2, 28)]
KAINYN_HEAD = [k for k in KEYS if [norm(w) for w in RP[k].split()[:2]] == list(K_KAINYN)]; assert KAINYN_HEAD == [(2, 28)]
K_ADELPHOI = ("αδελφοι",); ADELPHOI = hits(K_ADELPHOI, BK0, BK1, "eq"); assert ADELPHOI == [(2, 7), (3, 13)]
MENETE_S = phrase(BK0, BK1, K_MENETE, SBL); assert MENETE_S == [(2, 27), (2, 28)]
K_MENEITE = ("μενειτε",); MENEITE = hits(K_MENEITE, BK0, BK1, "eq"); assert MENEITE == [(2, 24), (2, 27)]
MENEITE_S = hits(K_MENEITE, BK0, BK1, "eq", SBL); assert MENEITE_S == [(2, 24)]
K_PHANEROTHE = ("φανερωθη",); PHANEROTHE = hits(K_PHANEROTHE, BK0, BK1, "eq"); assert PHANEROTHE == [(2, 28), (3, 2)]
PHANEROTHE_S = hits(K_PHANEROTHE, BK0, BK1, "eq", SBL); assert PHANEROTHE_S == PHANEROTHE
K_PHANER = ("φανερ", "εφανερ"); PHANER = hits(K_PHANER, BK0, BK1); assert PHANER == [(1, 2), (1, 2), (2, 19), (2, 28), (3, 2), (3, 2), (3, 5), (3, 8), (3, 10), (4, 9)]
K_PARRES = ("παρρησι",); PARRES = hits(K_PARRES, BK0, BK1); assert PARRES == [(2, 28), (3, 21), (4, 17), (5, 14)]
PARRES_S = hits(K_PARRES, BK0, BK1, wit=SBL); assert PARRES_S == PARRES
K_PAROUS = ("παρουσ",); PAROUS = hits(K_PAROUS, BK0, BK1); assert PAROUS == [(2, 28)]
K_TEKNA = ("τεκνα",); TEKNA = hits(K_TEKNA, BK0, BK1, "eq"); assert TEKNA == [(3, 1), (3, 2), (3, 10), (3, 10), (5, 2)]
TEKNA_S = hits(K_TEKNA, BK0, BK1, "eq", SBL); assert TEKNA_S == TEKNA
K_PDIK = ("ποιων", "την", "δικαιοσυνην"); PDIK = phrase(BK0, BK1, K_PDIK); assert PDIK == [(2, 29), (3, 7)]
K_PDIK2 = ("ποιων", "δικαιοσυνην"); PDIK2 = phrase(BK0, BK1, K_PDIK2); assert PDIK2 == [(3, 10)]
K_PHAM = ("ποιων", "την", "αμαρτιαν"); PHAM = phrase(BK0, BK1, K_PHAM); assert PHAM == [(3, 4), (3, 8)]
for _k in (K_PDIK, K_PDIK2, K_PHAM):
    assert phrase(BK0, BK1, _k, SBL) == phrase(BK0, BK1, _k)
K_GEGENN = ("γεγενν",); GEGENN = hits(K_GEGENN, BK0, BK1); assert GEGENN == [(2, 29), (3, 9), (3, 9), (4, 7), (5, 1), (5, 1), (5, 4), (5, 18)]
GEGENN_S = hits(K_GEGENN, BK0, BK1, wit=SBL); assert GEGENN_S == GEGENN
K_PASHO = ("πασ", "ο"); PASHO_P = phrase(P0, "3.10", K_PASHO); assert PASHO_P == [(2, 29), (3, 3), (3, 4), (3, 6), (3, 6), (3, 9), (3, 10)]
K_DIABOL = ("διαβολ",); DIABOL = hits(K_DIABOL, BK0, BK1); assert DIABOL == [(3, 8), (3, 8), (3, 8), (3, 10)]
DIABOL_S = hits(K_DIABOL, BK0, BK1, wit=SBL); assert DIABOL_S == DIABOL
K_ANOM = ("ανομι",); ANOM = hits(K_ANOM, BK0, BK1); assert ANOM == [(3, 4), (3, 4)]
K_KAIN = ("καιν",); KAIN = hits(K_KAIN, BK0, BK1, "eq"); assert KAIN == [(3, 12)]
K_MIS = ("μισ",); MIS = hits(K_MIS, BK0, BK1); assert MIS == [(2, 9), (2, 11), (3, 13), (3, 15), (4, 20)]
MIS_S = hits(K_MIS, BK0, BK1, wit=SBL); assert MIS_S == MIS
K_ALLEL = ("αλληλουσ",); ALLEL = hits(K_ALLEL, BK0, BK1, "eq"); assert ALLEL == [(3, 11), (3, 23), (4, 7), (4, 11), (4, 12)]
ALLEL_S = hits(K_ALLEL, BK0, BK1, "eq", SBL); assert ALLEL_S == ALLEL
K_AGALL = ("αγαπωμεν", "αλληλουσ"); AGALL = phrase(BK0, BK1, K_AGALL); assert AGALL == [(3, 11), (3, 23), (4, 7), (4, 12)]
AGALL_S = phrase(BK0, BK1, K_AGALL, SBL); assert AGALL_S == AGALL
K_HAUTE = ("αυτη", "εστιν"); HAUTE = phrase(BK0, BK1, K_HAUTE); assert HAUTE == [(2, 25), (3, 11), (3, 23), (5, 4), (5, 9), (5, 11), (5, 14)]
HAUTE_S = phrase(BK0, BK1, K_HAUTE, SBL); assert HAUTE_S == HAUTE
K_KARD = ("καρδι",); KARD = hits(K_KARD, BK0, BK1); assert KARD == [(3, 19), (3, 20), (3, 20), (3, 21)]
KARD_S = hits(K_KARD, BK0, BK1, wit=SBL); assert KARD_S == KARD
K_ALETH = ("αληθ",); ALETH_3 = hits(K_ALETH, "3.11", "3.24"); assert ALETH_3 == [(3, 18), (3, 19)]
K_ENTOL = ("εντολ",); ENTOL = hits(K_ENTOL, BK0, BK1); assert ENTOL == [(2, 3), (2, 4), (2, 7), (2, 7), (2, 7), (2, 8), (3, 22), (3, 23), (3, 23), (3, 24), (4, 21), (5, 2), (5, 3), (5, 3)]
ENTOL_S = hits(K_ENTOL, BK0, BK1, wit=SBL); assert ENTOL_S == ENTOL
K_PNEUM = ("πνευμ",); PNEUM = hits(K_PNEUM, BK0, BK1); assert PNEUM == [(3, 24), (4, 1), (4, 1), (4, 2), (4, 2), (4, 3), (4, 6), (4, 6), (4, 13), (5, 6), (5, 6), (5, 8)]
PNEUM_S = hits(K_PNEUM, BK0, BK1, wit=SBL); assert PNEUM_S == PNEUM
PNEUM_4_7_12 = hits(K_PNEUM, "4.7", "4.12"); assert PNEUM_4_7_12 == []
K_PSEUDOPR = ("ψευδοπροφητ",); PSEUDOPR = hits(K_PSEUDOPR, BK0, BK1); assert PSEUDOPR == [(4, 1)]
K_ANTICHR = ("αντιχριστ",); ANTICHR = hits(K_ANTICHR, BK0, BK1); assert ANTICHR == [(2, 18), (2, 18), (2, 22), (4, 3)]
ANTICHR_S = hits(K_ANTICHR, BK0, BK1, wit=SBL); assert ANTICHR_S == ANTICHR
K_EKTOUTOU = ("εκ", "τουτου"); EKTOUTOU = phrase(BK0, BK1, K_EKTOUTOU); assert EKTOUTOU == [(4, 6)]
EKTOUTOU_S = phrase(BK0, BK1, K_EKTOUTOU, SBL); assert EKTOUTOU_S == EKTOUTOU
K_ENTOUTO = ("εν", "τουτω"); ENTOUTO = phrase(BK0, BK1, K_ENTOUTO); assert ENTOUTO == [(2, 3), (2, 4), (2, 5), (2, 5), (3, 10), (3, 16), (3, 19), (3, 24), (4, 2), (4, 9), (4, 10), (4, 13), (4, 17), (5, 2)]
ENTOUTO_S = phrase(BK0, BK1, K_ENTOUTO, SBL); assert ENTOUTO_S == ENTOUTO
K_THAG = ("θεοσ", "αγαπη"); THAG = phrase(BK0, BK1, K_THAG); assert THAG == [(4, 8), (4, 16)]
THAG_S = phrase(BK0, BK1, K_THAG, SBL); assert THAG_S == THAG
K_TELEI = ("τελει", "τετελει"); TELEI = hits(K_TELEI, BK0, BK1); assert TELEI == [(2, 5), (4, 12), (4, 17), (4, 18), (4, 18)]
TELEI_S = hits(K_TELEI, BK0, BK1, wit=SBL); assert TELEI_S == TELEI
K_PHOB = ("φοβ",); PHOB = hits(K_PHOB, BK0, BK1); assert PHOB == [(4, 18)] * 4
K_HOTIIE = ("οτι", "ιησουσ", "εστιν"); HOTIIE = phrase(BK0, BK1, K_HOTIIE); assert HOTIIE == [(4, 15), (5, 1), (5, 5)]
HOTIIE_S = phrase(BK0, BK1, K_HOTIIE, SBL); assert HOTIIE_S == HOTIIE
K_NIK = ("νικ",); NIK = hits(K_NIK, BK0, BK1); assert NIK == [(5, 4), (5, 4), (5, 4), (5, 5)]
NIK_S = hits(K_NIK, BK0, BK1, wit=SBL); assert NIK_S == NIK
K_NENIK = ("νενικ",); NENIK = hits(K_NENIK, BK0, BK1); assert NENIK == [(2, 13), (2, 14), (4, 4)]
K_AGAP_5 = ("αγαπ",); AGAP_5_1_5 = hits(K_AGAP_5, "5.1", "5.5"); assert AGAP_5_1_5 == [(5, 1), (5, 1), (5, 2), (5, 2), (5, 3)]
AGAP_5_6_21 = hits(K_AGAP_5, "5.6", "5.21"); assert AGAP_5_6_21 == []
K_MARTYR = ("μαρτυρ", "μεμαρτυρ"); MARTYR = hits(K_MARTYR, BK0, BK1); assert MARTYR == [(1, 2), (4, 14), (5, 6), (5, 7)] + [(5, 9)] * 4 + [(5, 10)] * 3 + [(5, 11)]
MARTYR_S = hits(K_MARTYR, BK0, BK1, wit=SBL); assert MARTYR_S == MARTYR
MARTYR_5_1_5 = hits(K_MARTYR, "5.1", "5.5"); assert MARTYR_5_1_5 == []
K_HYDAT = ("υδατ", "υδωρ"); HYDAT = hits(K_HYDAT, BK0, BK1); assert HYDAT == [(5, 6), (5, 6), (5, 6), (5, 8)]
K_ZOEAI = ("ζωην", "αιωνιον"); ZOEAI = phrase(BK0, BK1, K_ZOEAI); assert ZOEAI == [(3, 15), (5, 11), (5, 13)]
ZOEAI_S = phrase(BK0, BK1, K_ZOEAI, SBL); assert ZOEAI_S == [(3, 15), (5, 11)]
K_TAEGR = ("ταυτα", "εγραψα"); TAEGR = phrase(BK0, BK1, K_TAEGR); assert TAEGR == [(2, 26), (5, 13)]
TAEGR_S = phrase(BK0, BK1, K_TAEGR, SBL); assert TAEGR_S == TAEGR
K_OIDAMEN = ("οιδαμεν",); OIDAMEN = hits(K_OIDAMEN, BK0, BK1, "eq"); assert OIDAMEN == [(3, 2), (3, 14), (5, 15), (5, 15), (5, 18), (5, 19), (5, 20)]
OIDAMEN_S = hits(K_OIDAMEN, BK0, BK1, "eq", SBL); assert OIDAMEN_S == OIDAMEN
K_AIT = ("αιτ",); AIT = hits(K_AIT, BK0, BK1); assert AIT == [(3, 22), (5, 14), (5, 15), (5, 15), (5, 16)]
AIT_S = hits(K_AIT, BK0, BK1, wit=SBL); assert AIT_S == AIT
K_THANAT = ("θανατ",); THANAT = hits(K_THANAT, BK0, BK1); assert THANAT == [(3, 14), (3, 14), (5, 16), (5, 16), (5, 16), (5, 17)]
THANAT_S = hits(K_THANAT, BK0, BK1, wit=SBL); assert THANAT_S == THANAT
K_HAMART = ("αμαρτ",); HAMART_5 = hits(K_HAMART, "5.13", "5.21"); assert HAMART_5 == [(5, 16)] * 4 + [(5, 17)] * 2 + [(5, 18)]
K_ALETHIN = ("αληθιν",); ALETHIN = hits(K_ALETHIN, BK0, BK1); assert ALETHIN == [(2, 8), (5, 20), (5, 20), (5, 20)]
ALETHIN_S = hits(K_ALETHIN, BK0, BK1, wit=SBL); assert ALETHIN_S == ALETHIN
K_EIDOL = ("ειδωλ",); EIDOL = hits(K_EIDOL, BK0, BK1); assert EIDOL == [(5, 21)]
EIDOL_S = hits(K_EIDOL, BK0, BK1, wit=SBL); assert EIDOL_S == EIDOL
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(5, 21)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == []
assert "Amen" not in WEB[(5, 21)] and RP[(5, 21)].split()[6] == "Ἀμήν."
ABSENT.add(("5.21", 6, 6))

# ---- 1 John 5:7-8 (the place of the Comma Johanneum), measured in both staged editions and in WEB ----
N7_RP, N7_SBL = len(RP[(5, 7)].split()), len(SBL[(5, 7)].split()); assert N7_RP == N7_SBL == 5
N8_RP, N8_SBL = len(RP[(5, 8)].split()), len(SBL[(5, 8)].split()); assert N8_RP == N8_SBL == 15
for _v in ((5, 7), (5, 8)):
    assert [norm(w) for w in RP[_v].split()] == [norm(w) for w in SBL[_v].split()], _v   # same words once accents, case, punctuation are ignored
    assert RP[_v] != SBL[_v] and not any(c in SBL[_v] for c in SIGNS), _v                 # the bytes differ; no critical sign
K_COMMA = ("ουρανω", "πατηρ", "λογοσ", "αγιον"); COMMA_RP = hits(K_COMMA, "5.7", "5.8", "eq"); assert COMMA_RP == []
COMMA_SBL = hits(K_COMMA, "5.7", "5.8", "eq", SBL); assert COMMA_SBL == []
for _w in ("heaven", "Father", "Word", "Holy"):
    assert _w not in WEB[(5, 7)] + " " + WEB[(5, 8)], _w
assert WEB[(5, 7)].rstrip().endswith(":")
DIFF_5_7 = [(a, b) for a, b in zip(RP[(5, 7)].split(), SBL[(5, 7)].split()) if a != b]
assert DIFF_5_7 == [("Ὅτι", "ὅτι"), ("εἰσὶν", "εἰσιν")], DIFF_5_7
DIFF_5_8 = [(a, b) for a, b in zip(RP[(5, 8)].split(), SBL[(5, 8)].split()) if a != b]
assert DIFF_5_8 == [("πνεῦμα,", "πνεῦμα"), ("ὕδωρ,", "ὕδωρ"), ("αἷμα·", "αἷμα,")], DIFF_5_8

# ---- head words, asserted ----
assert first_word((2, 28)) == "και" and norm(RP[(2, 28)].split()[1]) == "νυν" and norm(RP[(2, 28)].split()[2]) == "τεκνια"
assert first_word((2, 29)) == "εαν" and first_word((3, 1)) == "ιδετε" and first_word((3, 2)) == "αγαπητοι" and first_word((3, 4)) == "πασ"
assert first_word((3, 7)) == "τεκνια" and first_word((3, 10)) == "εν" and first_word((3, 11)) == "οτι" and first_word((3, 13)) == "μη"
assert first_word((3, 16)) == "εν" and first_word((3, 18)) == "τεκνια" and first_word((3, 19)) == "και" and first_word((3, 21)) == "αγαπητοι"
assert first_word((4, 1)) == "αγαπητοι" and first_word((4, 4)) == "υμεισ" and first_word((4, 5)) == "αυτοι" and first_word((4, 6)) == "ημεισ"
assert first_word((4, 7)) == "αγαπητοι" and first_word((4, 11)) == "αγαπητοι" and first_word((4, 13)) == "εν" and first_word((4, 17)) == "εν" and first_word((4, 19)) == "ημεισ"
assert first_word((5, 1)) == "πασ" and first_word((5, 4)) == "οτι" and first_word((5, 5)) == "τισ" and first_word((5, 6)) == "ουτοσ"
assert first_word((5, 13)) == "ταυτα" and first_word((5, 14)) == "και" and first_word((5, 16)) == "εαν" and first_word((5, 21)) == "τεκνια"
OID_HEAD = [k for k in rng("5.13", "5.21") if first_word(k) == "οιδαμεν"]; assert OID_HEAD == [(5, 18), (5, 19), (5, 20)]
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]
assert WEB_QUOTE == [(2, 4), (4, 20)], WEB_QUOTE

WEB_SPANS = [("2.28", "3.10"), ("2.28", "3.3"), ("3.4", "3.10"), ("3.11", "3.24"), ("3.11", "3.18"), ("3.19", "3.24"), ("3.11", "3.17"), ("3.18", "3.24"),
             ("4.1", "4.6"), ("4.1", "4.3"), ("4.4", "4.6"), ("3.19", "4.6"), ("4.7", "4.12"), ("4.7", "4.21"), ("4.13", "4.21"), ("4.13", "4.16"), ("4.17", "4.21"),
             ("5.1", "5.5"), ("5.1", "5.12"), ("4.7", "5.4"), ("5.6", "5.12"), ("5.6", "5.13"), ("5.6", "5.8"), ("5.9", "5.12"), ("5.13", "5.17"),
             ("5.13", "5.21"), ("5.14", "5.17"), ("5.18", "5.21"), ("5.18", "5.20")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {('2.28', '3.10'): 284, ('2.28', '3.3'): 129, ('3.4', '3.10'): 155, ('3.11', '3.24'): 292, ('3.11', '3.18'): 171,
                     ('3.19', '3.24'): 121, ('3.11', '3.17'): 152, ('3.18', '3.24'): 140, ('4.1', '4.6'): 166, ('4.1', '4.3'): WEB_WORDS[('4.1', '4.3')],
                     ('4.4', '4.6'): WEB_WORDS[('4.4', '4.6')], ('3.19', '4.6'): 287, ('4.7', '4.12'): 125, ('4.7', '4.21'): 327, ('4.13', '4.21'): 202,
                     ('4.13', '4.16'): 85, ('4.17', '4.21'): 117, ('5.1', '5.5'): 97, ('5.1', '5.12'): 254, ('4.7', '5.4'): 406, ('5.6', '5.12'): 157,
                     ('5.6', '5.13'): 198, ('5.6', '5.8'): WEB_WORDS[('5.6', '5.8')], ('5.9', '5.12'): WEB_WORDS[('5.9', '5.12')], ('5.13', '5.17'): 147,
                     ('5.13', '5.21'): 243, ('5.14', '5.17'): 106, ('5.18', '5.21'): 96, ('5.18', '5.20'): WEB_WORDS[('5.18', '5.20')]}, WEB_WORDS
assert WEB_WORDS[('4.1', '4.3')] + WEB_WORDS[('4.4', '4.6')] == 166 and WEB_WORDS[('5.6', '5.8')] + WEB_WORDS[('5.9', '5.12')] == 157

# ---- WEB paragraph starts ----
PARA = set(); MID = set(); ch = None; flag = False; last_v = None
for line in (SRC / "1John_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 JOHN (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m: last_v = int(m.group(1))
    if m and flag: PARA.add((ch, last_v)); flag = False
    elif flag and line.strip(): MID.add((ch, last_v)); flag = False
assert flag is False and MID == {(2, 13), (2, 14)}, MID   # the poetic lines of 2:13-14 lie in writer part W1
PARA_PART = sorted(k for k in PARA if k >= (2, 28))
assert PARA_PART == [(2, 28), (3, 1), (3, 4), (3, 7), (3, 13), (3, 16), (3, 18), (4, 1), (4, 7), (4, 13), (5, 1), (5, 6), (5, 13), (5, 14), (5, 16), (5, 18), (5, 21)], PARA_PART

PNEUM_4_1_6 = hits(K_PNEUM, "4.1", "4.6"); assert len(PNEUM_4_1_6) == 7
PHANER_ROW = hits(K_PHANER, "2.28", "3.10"); assert len(PHANER_ROW) == 6
ALLEL_ROW = hits(K_ALLEL, "4.7", "4.12", "eq"); assert len(ALLEL_ROW) == 3 and len(ALLEL) == 5
GEGENN_ROW = hits(K_GEGENN, "5.1", "5.5"); assert GEGENN_ROW == [(5, 1), (5, 1), (5, 4)]
ENTOL_3_22_24 = hits(K_ENTOL, "3.22", "3.24"); assert len(ENTOL_3_22_24) == 4
# 4:12 quoted to its last word (review fix M8-1John-010/011: the slice had stopped before hēmin)
E412 = len(RP[(4, 12)].split()) - 1; assert E412 == 19 and RP[(4, 12)].split()[E412] == "ἡμῖν."
# the 4:11/12 rival (review ruling M8-1John-010), measured
assert ends(RP, "4.11", ".") and ends(SBL, "4.11", ".") and WEB[(4, 11)].rstrip()[-1] == "."
assert (4, 12) not in PARA and (4, 12) not in SBL_CAP
K_MEN = ("μεν",); MEN_4 = hits(K_MEN, "4.7", "4.21"); assert MEN_4 == [(4, 12), (4, 13), (4, 15)] + [(4, 16)] * 3, MEN_4
assert hits(K_MEN, "4.7", "4.21", wit=SBL) == MEN_4 and hits(K_MEN, "4.7", "4.11") == [] and hits(K_MEN, "4.17", "5.21") == []
TELEI_4 = hits(K_TELEI, "4.7", "4.21"); assert TELEI_4 == [(4, 12), (4, 17), (4, 18), (4, 18)] and hits(K_TELEI, "4.7", "4.11") == []
AGAPETOI_4 = [k for k in rng("4.7", "4.21") if first_word(k) == "αγαπητοι"]; assert AGAPETOI_4 == [(4, 7), (4, 11)]
assert [k for k in AGAPETOI if (4, 7) <= k <= (4, 21)] == AGAPETOI_4
K_THEA = ("τεθεα",); THEA = hits(K_THEA, BK0, BK1); assert THEA == [(4, 12), (4, 14)] and hits(K_THEA, BK0, BK1, wit=SBL) == THEA
WW_4_7_11, WW_4_12_21 = web_words("4.7", "4.11"), web_words("4.12", "4.21"); assert (WW_4_7_11, WW_4_12_21) == (100, 227)
def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:1John.{r} {sl(RP, r, a, b)} against sbl:1John.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

    def contiguous(kk):
        sn = [norm(w) for w in SBL[kk].split()]
        for i in range(len(sn) - len(want) + 1):
            if sn[i:i + len(want)] == want: return i, i + len(want) - 1
        return None
    kk, hit = k, contiguous(k)
    i = KEYS.index(k)
    nbrs = ([KEYS[i - 1]] if i else []) + ([KEYS[i + 1]] if i + 1 < len(KEYS) else [])
    if hit is None:
        for nk in nbrs:
            if contiguous(nk): kk, hit = nk, contiguous(nk); break
    if hit is None:
        # verse division differs: take the verse (own or neighbour) holding most of the quoted words, aligned on the quote alone
        score = lambda kk2: sum(bl.size for bl in difflib.SequenceMatcher(None, want, [norm(w) for w in SBL[kk2].split()], autojunk=False).get_matching_blocks())
        best = max([k] + nbrs, key=score)
        if best != k and score(best) > score(k):
            kk = best
            sn2 = [norm(w) for w in SBL[kk].split()]
            bl = [x for x in difflib.SequenceMatcher(None, want, sn2, autojunk=False).get_matching_blocks() if x.size]
            lo2 = max(bl[0].b - bl[0].a, 0); hi2 = min(bl[-1].b + bl[-1].size - 1 + (len(want) - bl[-1].a - bl[-1].size), len(sn2) - 1)
            hit = (lo2, hi2)
    sw = SBL[kk].split(); sn = [norm(w) for w in sw]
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
        lo = min(lo, len(sw) - 1); hi = max(hi, lo)
    J = lambda: " ".join(sw[lo:hi + 1])
    while "⸃" in J().split("⸂")[0] and lo > 0: lo -= 1
    while J().count("⸂") > J().count("⸃") and hi < len(sw) - 1: hi += 1
    raw = J()
    if kk == k and sn[lo:hi + 1] == want and not any(c in raw for c in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[kk]
    c, v = kk
    return f"rp:1John.{r} {sl(RP, r, a, b)} against sbl:1John.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 5:9 (4); WEB word counts are whitespace tokens of 1John_web.txt; no morphology layer stands"
              " behind any count, and person, case or mood read from an ending, and every antecedent of a relative, is the writer's reading (INFERRED).")


def emit(span, rationale, refs, rejected, lit, unit, parent, conf, devices, continuation=False):
    global USED
    a, b = span
    n = len(ROWS) + 1
    ks = rng(a, b)
    disc, seen = [], set()
    for u in USED:
        if u in seen: continue
        seen.add(u)
        d = disclosure(*u)
        if d: disc.append(d)
    USED = []
    assert "@CONF@" in devices and conf in ("high", "medium", "medium_low", "low")
    devices = devices.replace("@CONF@", conf)
    notes = devices.strip() + f" WEB words in the span: {web_words(a, b)} (MEASURED)." + COUNT_NOTE
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, are not contiguous, or carry a critical sign): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign (MEASURED by the same collation)."
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"1John.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1John_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    caps = [k for k in ks[1:] if k in SBL_CAP]
    notes += (f" Verse-initial capitals of the staged SBLGNT inside the span after its first verse (MEASURED, disclosure only, method §7: no seam rests on the secondary edition): {vl(caps)}; "
              f"the onset verse {'opens' if ks[0] in SBL_CAP else 'does not open'} with a capital there.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1John.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "1John", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"1John.{a}-1John.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})












P06 = "P06 (Children of God, 2:28-3:10)"
P07 = "P07 (Love one another, 3:11-24)"
P08 = "P08 (Testing the spirits, 4:1-6)"
P09 = "P09 (God is love, 4:7-21)"
P10 = "P10 (Faith that overcomes; the testimony, 5:1-12)"
P11 = "P11 (Closing assurances, 5:13-21)"
W = lambda a, b: f"web:1John.{a}-1John.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W2-1  2:28-3:10 =================
emit(("2.28", "3.10"),
f"""Onset near: {q('2.28',0,5)} (EXTRACTED): the {plab(K_KAINYN)} stands at {vl(KAINYN)} (MEASURED) and heads a verse at {vl(KAINYN_HEAD)} only (MEASURED); the {lab(K_TEKNIA, 'eq')} stands at {vl(TEKNIA)} (MEASURED, the same in the staged SBLGNT). The verb is read as an imperative (INFERRED; the form is the same in the indicative, so the mood is not measured). Onset far: {q('2.27',N27-6,N27-1)}, {stop('2.27')} (EXTRACTED and MEASURED): the anointing passage closes on a promise (the verb read as a future, INFERRED). Onset seam grade B (hard seam 2:27/28; the writer-part boundary fixed by the strategy, argued here from the W2 side): near face B (a vocative and a command open, but the {plab(K_MENETE)} stands at {vl(MENETE)} only in RP and at {vl(MENETE_S)} in the staged SBLGNT, and the {lab(K_MENEITE, 'eq')} stands at {vl(MENEITE)} in RP (MEASURED), so 2:28 takes up the last words of 2:27 with the same verb, pointing back, INFERRED); far face B (2:27 closes with a full stop in all three, MEASURED, but its last clause is resumed). Inside: {q('2.28',6,8)} ... {q('2.28',16,19)} (EXTRACTED): the {lab(K_PHANEROTHE, 'eq')} stands at {vl(PHANEROTHE)} only (MEASURED, the same in the staged SBLGNT), so the appearing of 2:28 is taken up in {q('3.2',10,17)} (EXTRACTED), and the row's eschatological horizon is one (INFERRED); the {lab(K_PAROUS)} stands at {vl(PAROUS)} only (MEASURED). Inner hard seam 2:29/3:1, argued and kept inside: sentence-safe in all three, WEB opens a paragraph at 3:1 (MEASURED, orientation only), and {q('3.1',0,6)} (EXTRACTED) opens with no connective; but {q('3.1',7,10)} (EXTRACTED) restates as status what {q('2.29',5,14)} (EXTRACTED) states as birth, so 3:1 unfolds 2:29 (INFERRED); near face B, far face C (2:29 states a thesis that 3:1-10 develops). Inner seam 3:3/4, argued and kept inside: sentence-safe in all three and a WEB paragraph start at 3:4 (MEASURED), with a turn from hope to sin in {q('3.4',0,4)} (EXTRACTED); but the {plab(K_PASHO)} stands in 2:29-3:10 at {vl(PASHO_P)} (MEASURED), so 3:4 continues a run of 'everyone who' statements that crosses the seam (INFERRED), and the {plab(K_PDIK)} stands at {vl(PDIK)} only, its opposite the {plab(K_PHAM)} at {vl(PHAM)} only, and the {plab(K_PDIK2)} at {vl(PDIK2)} only (MEASURED, the same in the staged SBLGNT): the doing of righteousness named at 2:29 is denied of the sinner at 3:4-8 and closes the row at 3:10 (INFERRED frame 2:29-3:10). Near face B, far face B. Inner vocative {q('3.7',0,3)} (EXTRACTED), a WEB paragraph start: RP ends 3:7 with a raised point and runs on with the lower-case {q('3.8',0,7)} (EXTRACTED and MEASURED), so no row can end at 3:7 on the primary. The {lab(K_DIABOL)} stands at {vl(DIABOL)} only (MEASURED, the same in the staged SBLGNT). Close near: {q('3.10',0,12)}, then {q('3.10',13,22)} {q('3.10',23,29)}, {stop('3.10')} (EXTRACTED and MEASURED): a summary formula; the {lab(K_TEKNA, 'eq')} stands at {vl(TEKNA)} (MEASURED, the same in the staged SBLGNT), so the children of God named at 3:1-2 are named again at 3:10 with their opposite (INFERRED inclusio). Close far: {q('3.11',0,11)} (EXTRACTED). Close seam grade B (hard seam 3:10/11): near face B (the summary formula closes the contrast of the two families, but its last clause adds the love of the brother, which 3:11 takes up, INFERRED); far face C (the head word hoti is read as grounding 3:10b, so the onset points back, INFERRED).""",
[f"{W('2.28','3.10')} now, little children, remain in him; when he appears; everyone who practices righteousness has been born of him; see how great a love; children of God; we will be like him; everyone who sins also commits lawlessness; the Son of God was revealed; in this the children of God are revealed, and the children of the devil",
 f"{q('2.28',0,5)} [WARRANT-onset:near] vocative and command, resuming the verb of 2:27",
 f"{q('2.27',N27-3,N27-1)} [WARRANT-onset:far] the anointing passage closed, full stop",
 f"{q('3.1',7,10)} inner onset at 3:1 unfolding 2:29, kept inside",
 f"{q('3.4',0,4)} inner turn at 3:4 inside a run of 'everyone who' statements, kept inside",
 f"{q('3.10',0,12)} [WARRANT-close:near] summary formula on the two families, full stop",
 f"{q('3.11',0,11)} [WARRANT-close:far] message of love, headed by hoti"],
f"""Two rows, 2:28-3:3 ({WW('2.28','3.3')} WEB words) and 3:4-10 ({WW('3.4','3.10')} WEB words) (MEASURED). This rival is live: the cut is sentence-safe in all three, WEB opens a paragraph at 3:4, the staged SBLGNT opens 3:4 with a capital (MEASURED, disclosure only), and the subject turns from the hope of the appearing (2:28-3:3) to sin and lawlessness (3:4-10) (INFERRED). Not taken: the 'everyone who' run and the doing-righteousness phrase named in the rationale cross 3:3/4 (MEASURED), and the children of God of 3:1-2 return at 3:10 (MEASURED for the words, INFERRED for the frame). Second rival: 2:28-29 closing the preceding unit (2:18-29), with 3:1-10 as one row ({WW('2.28','3.10')} WEB words for this row as drawn). This rival is live as a reading of 2:28 (the verb of 2:27 resumed, MEASURED) but it crosses the writer-part boundary fixed by the strategy at 2:27/28 (REPORTED, book_strategy/1John.md), so it is left to the review; within W2, 2:28 cannot stand alone, and 2:29 leads into 3:1 (INFERRED). Size is no ground either way: the row is {WW('2.28','3.10')} WEB words, above the 100-170 band (MEASURED), and method §4 forbids a size-only seam.""",
"Exhortation and doctrinal argument: abiding at his appearing; children of God and children of the devil", "argument", P06, "medium_low",
f"""Abiding; boldness at his coming; born of him; the Father's love; children of God; hope and purity; sin as lawlessness; the Son revealed to take away sins and destroy the devil's works; his seed abides; the two families revealed (EXTRACTED for the words). The {lab(K_GEGENN)} stands at {vl(GEGENN)} (MEASURED, the same in the staged SBLGNT): born of him at 2:29 and born of God twice at 3:9 frame the argument (INFERRED). The {lab(K_PHANER)} stands at {vl(PHANER)} (MEASURED): {len(PHANER_ROW)} of its places fall in this row, the appearing to come (2:28, 3:2) and the appearing that has been (3:5, 3:8) (INFERRED). The {lab(K_ANOM)} stands at {vl(ANOM)} only (MEASURED). The {lab(K_PARRES)} stands at {vl(PARRES)} (MEASURED, the same in the staged SBLGNT): boldness at the coming (2:28) returns as boldness in the day of judgment (4:17) (INFERRED). Confidence @CONF@ because the onset resumes the verb of 2:27, the close seam has a far face C, the inner break 3:3/4 is sentence-safe with a WEB paragraph start, and two rivals are live.""")

# ================= W2-2  3:11-24 =================
emit(("3.11", "3.24"),
f"""Onset near: {q('3.11',0,11)} (EXTRACTED): RP ends 3:11 with a raised point and runs on with the lower-case {q('3.12',0,11)} (EXTRACTED and MEASURED). Onset far: {q('3.10',23,29)}, {stop('3.10')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face C, far face B). The row is framed: the {plab(K_HAUTE)} stands at {vl(HAUTE)} (MEASURED, the same in the staged SBLGNT) and the {plab(K_AGALL)} at {vl(AGALL)} only (MEASURED, the same in the staged SBLGNT), so {q('3.11',0,4)} ... {q('3.11',9,11)} and {q('3.23',0,5)} ... {q('3.23',15,17)} (EXTRACTED) open and close the row with the same frame, the message and the commandment that we love one another (INFERRED inclusio). Inside: the {lab(K_KAIN, 'eq')} stands at {vl(KAIN)} only (MEASURED); {q('3.13',0,8)} (EXTRACTED) with a vocative, the {lab(K_MIS)} at {vl(MIS)} (MEASURED, the same in the staged SBLGNT); {q('3.16',0,4)} (EXTRACTED); {q('3.17',22,29)} (EXTRACTED), a question in RP (MEASURED). Inner seam 3:17/18, argued and kept inside: sentence-safe in all three, WEB opens a paragraph at 3:18 (MEASURED, orientation only), and {q('3.18',0,12)} (EXTRACTED) opens with a vocative; but the command not to love in word is read as drawing the consequence of the closed heart of 3:17 (INFERRED); near face B, far face B. Inner seam 3:18/19, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('3.19',0,8)} (EXTRACTED) opens with kai, and its truth takes up the truth of 3:18 (the {lab(K_ALETH)} stands in 3:11-24 at {vl(ALETH_3)} only, MEASURED), so the formula is read as pointing back to 3:18 (INFERRED); near face C, far face B. RP ends 3:19 and 3:21 with a comma and runs on with lower-case words (MEASURED), and WEB ends neither with a sentence end (MEASURED: WEB verse ends without a sentence end in this part are {vl(WEB_OPEN)}), so no row can end there; the {lab(K_KARD)} stands at {vl(KARD)} only (MEASURED, the same in the staged SBLGNT) and binds 3:19-21. The {lab(K_ENTOL)} stands at {vl(ENTOL)} (MEASURED, the same in the staged SBLGNT): {len(ENTOL_3_22_24)} times in 3:22-24. Close near: {q('3.24',0,12)}. {q('3.24',13,26)}, {stop('3.24')} (EXTRACTED and MEASURED; RP 3:24 holds {N_STOP_3_24} full stops): keeping the commands ends in mutual abiding, and the row closes on the Spirit given; the {lab(K_PNEUM)} stands at {vl(PNEUM)} (MEASURED, the same in the staged SBLGNT), so 3:24 is its first place in the book. Close far: {q('4.1',0,8)} (EXTRACTED). Close seam grade B (hard seam 3:24/4:1): near face B (3:24a closes the commandment theme on abiding, but 3:24b names the Spirit that 4:1-6 tests, a catchword, INFERRED); far face A (a vocative and a negated command on a new matter; the verb is read as an imperative, INFERRED, the form being the same in the indicative).""",
[f"{W('3.11','3.24')} this is the message which you heard from the beginning, that we should love one another; unlike Cain; don't be surprised if the world hates you; by this we know love; let's not love in word only; by this we know that we are of the truth; this is his commandment; by the Spirit which he gave us",
 f"{q('3.11',0,11)} [WARRANT-onset:near] the message: love one another",
 f"{q('3.10',23,29)} [WARRANT-onset:far] the two families closed on the love of the brother, full stop",
 f"{q('3.18',0,12)} inner vocative drawing the consequence of 3:17, kept inside",
 f"{q('3.19',0,8)} inner formula pointing back to 3:18, kept inside",
 f"{q('3.23',0,5)} the commandment answering the message of 3:11 (inclusio)",
 f"{q('3.24',13,26)} [WARRANT-close:near] the Spirit given, full stop",
 f"{q('4.1',0,8)} [WARRANT-close:far] vocative and command: test the spirits"],
f"""Two rows, 3:11-18 ({WW('3.11','3.18')} WEB words) and 3:19-24 ({WW('3.19','3.24')} WEB words) (MEASURED). This rival is live: 3:18/19 is sentence-safe in all three, and the matter turns from love in deed to assurance before God (INFERRED). Not taken: 3:19 opens with kai and a formula read as pointing back to 3:18 (INFERRED), and the frame of 3:11 and 3:23 (MEASURED for the words, INFERRED for the frame) holds the row together. Second rival: 3:11-17 ({WW('3.11','3.17')} WEB words) and 3:18-24 ({WW('3.18','3.24')} WEB words) (MEASURED), with a WEB paragraph start and a verse-initial capital in the staged SBLGNT at 3:18 (MEASURED, orientation and disclosure only). Not taken: 3:18 is read as the consequence of 3:16-17 (INFERRED), and the frame holds. Size is no ground either way: the row is {WW('3.11','3.24')} WEB words, above the 100-170 band (MEASURED), and method §4 forbids a size-only seam.""",
"Paraenesis: the message of mutual love; Cain; love in deed; assurance and the commandment", "exhortation", P07, "medium_low",
f"""The message from the beginning; Cain of the evil one; the world's hatred; passing from death to life; the murderer; laying down life; the brother in need; love in deed and truth; the heart that condemns; boldness toward God; asking and receiving; believing in the name and loving one another; abiding; the Spirit given (EXTRACTED for the words). The {lab(K_ALLEL, 'eq')} stands at {vl(ALLEL)} (MEASURED, the same in the staged SBLGNT): the row's frame opens at the first place of this form in the book, 3:11 (MEASURED; other case forms of the reciprocal were not searched). The {lab(K_PARRES)} stands at {vl(PARRES)} (MEASURED): boldness toward God at 3:21 joined to asking at 3:22, as at 5:14-15 (the {lab(K_AIT)} at {vl(AIT)}, MEASURED; INFERRED parallel). Confidence @CONF@ because the onset points back by hoti, the inner seam 3:17/18 is sentence-safe with a WEB paragraph start, and the two-row rivals are live.""")

# ================= W2-3  4:1-6 =================
emit(("4.1", "4.6"),
f"""Onset near: {q('4.1',0,8)} (EXTRACTED): a vocative and a command on a new matter; the {lab(K_AGAPETOI, 'eq')} stands at {vl(AGAPETOI)} (MEASURED; in the staged SBLGNT also at 2:7, where RP has the {lab(K_ADELPHOI, 'eq')}, at {vl(ADELPHOI)} in RP). {q('4.1',14,20)} (EXTRACTED): the {lab(K_PSEUDOPR)} stands at {vl(PSEUDOPR)} only (MEASURED). Onset far: {q('3.24',13,26)}, {stop('3.24')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face A, far face B). Inside: {q('4.2',0,6)} ... {q('4.2',7,19)} (EXTRACTED): RP ends 4:2 with a raised point and runs on with the lower-case kai of 4:3, and WEB ends 4:2 with a comma (MEASURED), so the test of confession is one sentence over 4:2-3; {q('4.3',16,21)} (EXTRACTED): the {lab(K_ANTICHR)} stands at {vl(ANTICHR)} (MEASURED, the same in the staged SBLGNT), so 4:3 takes up the antichrist teaching of 2:18-22 (INFERRED). Inner seam 4:3/4, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('4.4',0,8)}, {q('4.5',0,4)}, {q('4.6',0,4)} (EXTRACTED): the verses 4:4, 4:5 and 4:6 open with three plural pronouns in turn, you, they, we (MEASURED for the head words), which apply the test of 4:2-3 to the readers, the false prophets and the writers (INFERRED); near face B, far face B. Close near: {q('4.6',20,31)}, {stop('4.6')} (EXTRACTED and MEASURED): the {plab(K_EKTOUTOU)} stands at {vl(EKTOUTOU)} only (MEASURED, the same in the staged SBLGNT), and the two spirits named in it answer the command to test the spirits in 4:1 (INFERRED inclusio); the {lab(K_PNEUM)} stands at {vl(PNEUM)} (MEASURED): {len(PNEUM_4_1_6)} of its places fall in 4:1-6. Close far: {q('4.7',0,2)} (EXTRACTED): a vocative and an exhortation on love; the {lab(K_PNEUM)} has no place in 4:7-12 ({vl(PNEUM_4_7_12)}, MEASURED). Close seam grade A (hard seam 4:6/7): near face A (a summary formula closing the test, full stop in all three, MEASURED); far face A (a vocative and a new exhortation, INFERRED for the mood).""",
[f"{W('4.1','4.6')} beloved, don't believe every spirit, but test the spirits; many false prophets; every spirit who confesses that Jesus Christ has come in the flesh is of God; the spirit of the Antichrist; you are of God, little children; they are of the world; we are of God; by this we know the spirit of truth, and the spirit of error",
 f"{q('4.1',0,8)} [WARRANT-onset:near] vocative and command: test the spirits",
 f"{q('3.24',13,26)} [WARRANT-onset:far] the Spirit given, full stop",
 f"{q('4.4',0,8)} inner pronoun-headed verse, kept inside",
 f"{q('4.6',20,31)} [WARRANT-close:near] summary formula: the spirit of truth and of error",
 f"{q('4.7',0,2)} [WARRANT-close:far] vocative and exhortation to love"],
f"""Two rows, 4:1-3 ({WW('4.1','4.3')} WEB words) and 4:4-6 ({WW('4.4','4.6')} WEB words) (MEASURED), at the sentence-safe break 4:3/4. Not taken: 4:4-6 apply the test of 4:2-3 by its pronoun-headed verses and close on the two spirits that 4:1 asked the readers to test (INFERRED); there is no WEB paragraph start at 4:4 (MEASURED). Second rival: 3:19-4:6 ({WW('3.19','4.6')} WEB words, MEASURED), joining the Spirit of 3:24 to the spirits of 4:1-6. Not taken: catchwords do not by themselves join units (strategy form note, REPORTED), and 3:24 closes the commandment frame of 3:11-23 (INFERRED).""",
"Paraenesis with test formula: discerning the spirits", "exhortation", P08, "high",
f"""Testing the spirits; false prophets gone out into the world; confession of Jesus Christ come in the flesh; the antichrist already in the world; overcoming; of God and of the world; hearing us; the spirit of truth and the spirit of error (EXTRACTED for the words). The {lab(K_NENIK)} stands at {vl(NENIK)} (MEASURED): the readers have overcome the evil one (2:13-14) and the false prophets (4:4) (INFERRED). The {plab(K_ENTOUTO)} stands at {vl(ENTOUTO)} (MEASURED, the same in the staged SBLGNT): it opens the test at 4:2, and the row closes on its variant {plab(K_EKTOUTOU)} at 4:6 (INFERRED). Confidence @CONF@: both seams carry a face A, the onset is joined to 3:24 by a catchword only, there is no WEB paragraph start inside the span, and the two-row rival at 4:3/4 has no WEB paragraph start or other mark behind it.""")

# ================= W2-4  4:7-12 =================
emit(("4.7", "4.12"),
f"""Onset near: {q('4.7',0,2)} (EXTRACTED): a vocative and an exhortation; {q('4.7',3,9)} (EXTRACTED) grounds it. Onset far: {q('4.6',20,31)}, {stop('4.6')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row. The row is framed: the {plab(K_AGALL)} stands at {vl(AGALL)} only (MEASURED, the same in the staged SBLGNT), so the exhortation of 4:7 is returned to in the condition of 4:12 (INFERRED inclusio). Inside: {q('4.8',7,11)} (EXTRACTED): the {plab(K_THAG)} stands at {vl(THAG)} only (MEASURED, the same in the staged SBLGNT); {q('4.9',0,8)} and {q('4.10',0,4)} (EXTRACTED) define the love of God by the sending of the Son. Inner seam 4:10/11, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('4.11',0,11)} (EXTRACTED) has a vocative, but its condition takes up the love of 4:9-10 by an adverb read as pointing back (INFERRED), so 4:11 draws the conclusion of 4:9-10; near face C, far face B. Close near: {q('4.12',0,3)}; {q('4.12',4,E412)}, {stop('4.12')} (EXTRACTED and MEASURED): the love of one another closes the frame, and God's love is perfected in us. Close far: {q('4.13',0,10)} (EXTRACTED): a formula whose pronoun is read as pointing forward to the hoti-clause on the Spirit at 4:13b (INFERRED), {q('4.13',11,17)} (EXTRACTED); the {lab(K_PNEUM)} returns at 4:13 after no place in 4:7-12 (MEASURED). Close seam grade B: near face A (the frame closes, full stop in all three, MEASURED); far face B (the onset formula reads forward, but its verb of abiding takes up the abiding of 4:12, INFERRED).""",
[f"{W('4.7','4.12')} beloved, let's love one another, for love is of God; God is love; by this God's love was revealed in us; in this is love; if God loved us in this way, we also ought to love one another; if we love one another, God remains in us",
 f"{q('4.7',0,2)} [WARRANT-onset:near] vocative and exhortation: love one another",
 f"{q('4.6',20,31)} [WARRANT-onset:far] summary formula closing the test of spirits",
 f"{q('4.11',0,11)} inner vocative drawing the conclusion of 4:9-10, kept inside",
 f"{q('4.12',4,E412)} [WARRANT-close:near] the frame closed: if we love one another",
 f"{q('4.13',0,10)} [WARRANT-close:far] formula on abiding, the Spirit given"],
f"""One row 4:7-21 ({WW('4.7','4.21')} WEB words, MEASURED), the strategy's orientation unit P09. This rival is live: 4:16 repeats the 'God is love' of 4:8 (MEASURED for the phrase) and love is the matter to 4:21 (INFERRED). Not taken: the frame of 4:7 and 4:12 (MEASURED for the phrase, INFERRED for the frame) closes at 4:12, and 4:13 opens on the Spirit and on confession (4:13-15), which 4:7-12 does not name (MEASURED for the stem pneum-); WEB opens a paragraph and the staged SBLGNT has a verse-initial capital at 4:13 (MEASURED, orientation and disclosure only). Second rival: 4:7-10 and 4:11-12 at the sentence-safe break 4:10/11. Not taken: 4:11 draws its conclusion from 4:9-10 (INFERRED). Third rival: 4:7-11 ({WW_4_7_11} WEB words) and 4:12-21 ({WW_4_12_21} WEB words) (MEASURED) at the sentence-safe break 4:11/12 (full stop in RP, the staged SBLGNT and WEB, MEASURED; no WEB paragraph start and no SBLGNT verse-initial capital at 4:12, MEASURED). This rival is live on measured facts: the {lab(K_AGAPETOI, 'eq')} heads 4:7 and 4:11 (at {vl(AGAPETOI_4)} in 4:7-21, MEASURED), so 4:11 could open a unit as 4:7 does; the {lab(K_MEN)} stands in 4:7-21 at {vl(MEN_4)} and at no place in 4:7-11 (MEASURED, the same in the staged SBLGNT); hits of the {lab(K_TELEI)} fall in 4:7-21 at {vl(TELEI_4)} and at no place in 4:7-11 (MEASURED); and the {lab(K_THEA)} stands at {vl(THEA)} only (MEASURED), linking 4:12 with 4:14. Not taken: 4:12 is the apodosis of 4:11: {q('4.12',4,6)} (EXTRACTED) resumes {q('4.11',10,11)} (EXTRACTED), so the obligation of 4:11 and its outcome in 4:12 stand together (INFERRED); and {q('4.13',0,6)} (EXTRACTED) opens with a pronoun read as having the God of 4:12 for its antecedent (INFERRED), so 4:13 itself points back to 4:12 and a seam at 4:11/12 would not free 4:13 from it.""",
"Paraenesis grounded in a definition: God is love, so love one another", "exhortation", P09, "medium",
f"""Love is of God; born of God and knowing God; God is love; the only Son sent that we might live; love defined as God's love for us; the atoning sacrifice; the obligation to love; no one has seen God; love perfected (EXTRACTED for the words). The {lab(K_ALLEL, 'eq')} stands at {vl(ALLEL)} (MEASURED): {len(ALLEL_ROW)} of its {len(ALLEL)} places fall in this row. The {lab(K_TELEI)} stands at {vl(TELEI)} (MEASURED, the same in the staged SBLGNT): love perfected at 4:12 is taken up at 4:17-18 (INFERRED). Confidence @CONF@ because the close seam is B and the one-row rival 4:7-21 and the 4:11/12 rival are live, though both seams carry a face A and no WEB paragraph starts inside the span.""")

# ================= W2-5  4:13-21 =================
emit(("4.13", "4.21"),
f"""Onset near: {q('4.13',0,10)}, {q('4.13',11,17)} (EXTRACTED). Onset far: {q('4.12',4,E412)}, {stop('4.12')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('4.14',0,4)} (EXTRACTED) and {q('4.16',0,4)} (EXTRACTED) open with kai and the first-person plural pronoun, read as the writers' testimony (INFERRED); {q('4.15',0,9)} (EXTRACTED): the {plab(K_HOTIIE)} stands at {vl(HOTIIE)} only (MEASURED, the same in the staged SBLGNT). Mid-verse turn at 4:16: RP 4:16 holds {N_STOP_4_16} full stops (MEASURED), and {q('4.16',13,16)} (EXTRACTED) repeats the 'God is love' of 4:8 (the {plab(K_THAG)} at {vl(THAG)} only, MEASURED); rows end only at verse ends, so 4:16b stays with 4:16a. Inner seam 4:16/17, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('4.17',0,6)} (EXTRACTED): the formula is read as pointing back to the abiding in love of 4:16b (INFERRED), and the {lab(K_TELEI)} stands at {vl(TELEI)} (MEASURED), so the perfecting of love runs from 4:17 into 4:18; near face C, far face B. Inner seam 4:18/19, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('4.19',0,7)} (EXTRACTED) opens with a pronoun and no connective, but grounds the love that 4:20 tests; the {lab(K_PHOB)} stands at {vl(PHOB)} only (MEASURED). {q('4.20',0,13)} (EXTRACTED): the claimed speech and its verdict stand in one verse inside the row; WEB quotation marks stand at {vl(WEB_QUOTE)} only (MEASURED). Close near: {q('4.21',0,16)}, {stop('4.21')} (EXTRACTED and MEASURED): the commandment sums up 4:19-20; the {lab(K_ENTOL)} stands at {vl(ENTOL)} (MEASURED), and between 3:24 and 5:2 only at 4:21. Close far: {q('5.1',0,11)} (EXTRACTED): no connective, and a new subject, the one who believes. Close seam grade B (hard seam 4:21/5:1): near face B (the commandment closes the paragraph on love of God and the brother, INFERRED); far face B (5:1 opens on faith with no connective, but {q('5.1',12,23)} (EXTRACTED) keeps the love of 4:20-21, read as pointing back, INFERRED).""",
[f"{W('4.13','4.21')} by this we know that we remain in him and he in us, because he has given us of his Spirit; we have seen and testify; whoever confesses that Jesus is the Son of God; God is love; in this, love has been made perfect among us; there is no fear in love; we love him, because he first loved us; this commandment we have from him",
 f"{q('4.13',0,10)} [WARRANT-onset:near] formula on abiding",
 f"{q('4.12',4,E412)} [WARRANT-onset:far] the frame of 4:7-12 closed, full stop",
 f"{q('4.16',13,16)} mid-verse restatement, held in its verse",
 f"{q('4.17',0,6)} inner formula pointing back to 4:16b, kept inside",
 f"{q('4.21',0,16)} [WARRANT-close:near] the commandment: love God and the brother, full stop",
 f"{q('5.1',0,11)} [WARRANT-close:far] new subject: the one who believes"],
f"""Two rows, 4:13-16 ({WW('4.13','4.16')} WEB words) and 4:17-21 ({WW('4.17','4.21')} WEB words) (MEASURED), at the sentence-safe break 4:16/17, with 4:16b as the hinge. Not taken: 4:17 is read as pointing back to 4:16b (INFERRED), and 4:16b, which opens the matter of 4:17-18, cannot be parted from 4:16a at a verse end (MEASURED: two full stops in 4:16). Second rival: 4:13-5:4 or 4:7-5:4 ({WW('4.7','5.4')} WEB words for the latter, MEASURED), carrying the love of the brother into 5:1-3. Not taken: 5:1 opens a new subject without a connective, and the faith confessed at 5:1 returns at 5:5 (MEASURED for the phrase hoti iēsous estin, INFERRED for the frame).""",
"Assurance and paraenesis: abiding, confession, perfected love, love of God and brother", "argument", P09, "medium_low",
f"""The Spirit given; the Father sent the Son as Saviour; confession; knowing and believing the love; God is love; boldness in the day of judgment; fear cast out; we love because he first loved; the liar who hates his brother; the commandment (EXTRACTED for the words). The {lab(K_PARRES)} stands at {vl(PARRES)} (MEASURED, the same in the staged SBLGNT): boldness at his coming (2:28) is boldness in the day of judgment (4:17) (INFERRED). The {lab(K_MIS)} stands at {vl(MIS)} (MEASURED). Confidence @CONF@ because both seams are B, two inner breaks are sentence-safe (neither with a WEB paragraph start), the onset reads forward, and the 4:11/12 and 4:7-21 rivals are live (both argued in the previous row).""")

# ================= W2-6  5:1-5 =================
emit(("5.1", "5.5"),
f"""Onset near: {q('5.1',0,11)} (EXTRACTED): no connective and a new subject. Onset far: {q('4.21',0,16)}, {stop('4.21')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face B). The row is framed: the {plab(K_HOTIIE)} stands at {vl(HOTIIE)} only (MEASURED, the same in the staged SBLGNT), so the one who believes that Jesus is the Christ (5:1) returns as the one who believes that Jesus is the Son of God (5:5) (INFERRED inclusio). Inside: {q('5.1',12,23)}; {q('5.2',0,8)}; {q('5.3',0,11)} (EXTRACTED): the {lab(K_AGAP_5)} stands in 5:1-5 at {vl(AGAP_5_1_5)} and in 5:6-21 at {vl(AGAP_5_6_21)} (MEASURED), so the love words of 4:7-21 end inside this row. Inner seam 5:3/4, argued and kept inside: sentence-safe in RP and WEB (the staged SBLGNT ends 5:3 with a comma, MEASURED, disclosure only), with no WEB paragraph start; {q('5.4',0,9)} (EXTRACTED) opens with hoti, read as grounding 5:3 (INFERRED); near face C, far face B. {q('5.4',10,21)} (EXTRACTED): the {lab(K_NIK)} stands at {vl(NIK)} only (MEASURED, the same in the staged SBLGNT; the forms under the {lab(K_NENIK)}, read as perfects (INFERRED), stand at {vl(NENIK)}). Close near: {q('5.5',0,16)} (EXTRACTED), with a question mark in RP and in the staged SBLGNT and WEB (MEASURED): the question closes the frame. Close far: {q('5.6',0,9)} (EXTRACTED): the {lab(K_MARTYR)} stands at {vl(MARTYR)} (MEASURED, the same in the staged SBLGNT) and has no place in 5:1-5 ({vl(MARTYR_5_1_5)}, MEASURED), so the testimony of 5:6-11 is a new matter (INFERRED). Close seam grade B: near face A (the frame closed by a question, MEASURED for the marks); far face C (the demonstrative is read as pointing back to the Son of 5:5, INFERRED).""",
[f"{W('5.1','5.5')} whoever believes that Jesus is the Christ has been born of God; by this we know that we love the children of God; his commandments are not grievous; whatever is born of God overcomes the world; this is the victory, your faith; who is he who overcomes the world, but he who believes that Jesus is the Son of God?",
 f"{q('5.1',0,11)} [WARRANT-onset:near] new subject: the one who believes",
 f"{q('4.21',0,6)} [WARRANT-onset:far] the commandment closed, full stop",
 f"{q('5.4',0,9)} inner hoti clause grounding 5:3, kept inside",
 f"{q('5.5',0,16)} [WARRANT-close:near] the frame closed by a question",
 f"{q('5.6',0,9)} [WARRANT-close:far] the one who came by water and blood"],
f"""One row 5:1-12 ({WW('5.1','5.12')} WEB words, MEASURED), the strategy's orientation unit P10. This rival is live: 5:6 opens with a demonstrative read as pointing back to 5:5 (INFERRED). Not taken: the frame of 5:1 and 5:5 (MEASURED for the phrase) closes at 5:5, and the testimony words begin at 5:6 (MEASURED). Second rival: carry 5:1-3, or 5:1-4, with 4:7-21 ({WW('4.7','5.4')} WEB words for 4:7-5:4, MEASURED), since the love and commandment words run to 5:3 (MEASURED). Not taken: 5:1 opens a new subject without a connective, and the overcoming of 5:4 is answered by the question of 5:5 (INFERRED). Size is no ground: the row is {WW('5.1','5.5')} WEB words, below the 100-170 band (MEASURED).""",
"Doctrinal argument: faith, birth from God, love and commandments, victory over the world", "argument", P10, "medium_low",
f"""Born of God; loving the begetter and the begotten; the children of God; keeping his commandments; not burdensome; overcoming the world; our faith; Jesus the Son of God (EXTRACTED for the words). The {lab(K_GEGENN)} stands at {vl(GEGENN)} (MEASURED): {len(GEGENN_ROW)} of its places fall in this row (5:1 twice, 5:4). Confidence @CONF@ because the one-row rival 5:1-12 and the rival that joins 5:1-4 to the love passage are both live, and the close seam has a far face C.""")

# ================= W2-7  5:6-12 =================
emit(("5.6", "5.12"),
f"""Onset near: {q('5.6',0,9)} (EXTRACTED): the demonstrative is read as pointing back to the Son of 5:5 (INFERRED), but the matter is new: the {lab(K_HYDAT)} stands at {vl(HYDAT)} only (MEASURED). Onset far: {q('5.5',0,16)} (EXTRACTED), a question in RP, the staged SBLGNT and WEB (MEASURED). Onset seam grade B, argued in the previous row (near face C, far face A). Inside: {q('5.6',22,33)} (EXTRACTED). 5:7-8: {q('5.7',0,4)} {q('5.8',0,14)} (EXTRACTED); RP ends 5:7 with a comma and WEB ends 5:7 with a colon (MEASURED), so no row can end at 5:7. Disclosure at 5:7-8, as the two staged editions show it: RP 5:7 has {N7_RP} words and the staged SBLGNT {N7_SBL}; RP 5:8 has {N8_RP} and the staged SBLGNT {N8_SBL}; once accents, case and punctuation are ignored the two editions have the same words in the same order in both verses, and neither carries a critical sign there (MEASURED); {s('5.7',0,4)} {s('5.8',0,14)} (EXTRACTED, disclosure only). No word equal to the {lab(K_COMMA, 'eq')} stands in 5:7-8 of either edition (MEASURED: {vl(COMMA_RP)} in RP, {vl(COMMA_SBL)} in the staged SBLGNT), and WEB 5:7-8 has none of the words heaven, Father, Word or Holy (MEASURED): the words on three witnesses in heaven (the Comma Johanneum) are in neither staged edition nor in WEB. The strategy's note that the two editions differ in length here is not borne out by the staged texts (MEASURED: equal word counts); they differ only in an initial capital and an accent in 5:7 and in three punctuation marks in 5:8 (MEASURED). Whether any other witness carries more here is UNAVAILABLE (no apparatus staged). {q('5.9',0,11)} (EXTRACTED); {q('5.11',0,20)} (EXTRACTED): the testimony is defined; the {lab(K_MARTYR)} stands at {vl(MARTYR)} (MEASURED, the same in the staged SBLGNT): every place from 5:6 to 5:11 falls in this row. Inner seam 5:8/9, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; 5:9 compares the testimony of men with the testimony of God, read as naming whose testimony 5:6-8 gives (INFERRED); near face B, far face B. Close near: {q('5.12',0,17)}, {stop('5.12')} (EXTRACTED and MEASURED): two antithetic clauses close the testimony on life in the Son. Close far: {q('5.13',0,11)} (EXTRACTED): the {plab(K_TAEGR)} stands at {vl(TAEGR)} only (MEASURED, the same in the staged SBLGNT). Close seam grade B (hard seam 5:12/13): near face A (the antithesis closes, full stop in all three, MEASURED); far face B (the demonstrative of the formula points back to what has been written, and the {plab(K_ZOEAI)} at {vl(ZOEAI)} (MEASURED; in the staged SBLGNT at {vl(ZOEAI_S)}, where 5:13 orders the words otherwise, see the disclosure) takes up 5:11, INFERRED).""",
[f"{W('5.6','5.12')} this is he who came by water and blood, Jesus Christ; it is the Spirit who testifies; there are three who testify: the Spirit, the water, and the blood; the witness of God is greater; the testimony is this: that God gave to us eternal life; he who has the Son has the life",
 f"{q('5.6',0,9)} [WARRANT-onset:near] water and blood: a new matter",
 f"{q('5.5',0,16)} [WARRANT-onset:far] the frame of 5:1-5 closed by a question",
 f"{q('5.7',0,4)} 5:7 runs on into 5:8 (comma in RP); disclosure of both staged editions in the rationale",
 f"{q('5.12',0,17)} [WARRANT-close:near] antithetic close on life in the Son, full stop",
 f"{q('5.13',0,11)} [WARRANT-close:far] these things I wrote"],
f"""One row 5:6-13 ({WW('5.6','5.13')} WEB words, MEASURED), with 5:13 as the close: eternal life (5:11, 5:13) and the Son of God (5:10, 5:13) recur in it (INFERRED), and the formula 'I wrote these things' can close a passage. This rival is live. Not taken: the purpose clause of 5:13, that you may know, is answered by the we-know verses of 5:15 and 5:18-20 (the {lab(K_OIDAMEN, 'eq')} at {vl(OIDAMEN)}, MEASURED; INFERRED for the answer), so 5:13 is read as heading the closing assurances; WEB opens a paragraph and the staged SBLGNT has a verse-initial capital at 5:13 (MEASURED, orientation and disclosure only). Second rival: 5:6-8 ({WW('5.6','5.8')} WEB words) and 5:9-12 ({WW('5.9','5.12')} WEB words) (MEASURED). Not taken: 5:9 names whose testimony 5:6-8 gives (INFERRED).""",
"Doctrinal argument: the threefold testimony and the testimony of God", "argument", P10, "medium_low",
f"""Water and blood; the Spirit who testifies; three witnesses; the testimony of men and of God; having the testimony in oneself; making God a liar; eternal life in the Son; having the Son, having the life (EXTRACTED for the words). The {lab(K_PNEUM)} stands at {vl(PNEUM)} (MEASURED): its last places in the book fall at 5:6 and 5:8. Confidence @CONF@ because the onset points back by a demonstrative and the one-row rival 5:6-13 is live.""")

# ================= W2-8  5:13-17 =================
emit(("5.13", "5.17"),
f"""Onset near: {q('5.13',0,11)}, {q('5.13',12,17)} (EXTRACTED): the {plab(K_TAEGR)} stands at {vl(TAEGR)} only (MEASURED); the {lab(('εγραψα',), 'eq')} stands at {vl(hits(('εγραψα',), BK0, BK1, 'eq'))} (MEASURED), so 5:13 is its last place. Onset far: {q('5.12',0,17)}, {stop('5.12')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inner seam 5:13/14, argued and kept inside: sentence-safe in all three, WEB opens a paragraph at 5:14 (MEASURED, orientation only); {q('5.14',0,8)} (EXTRACTED) opens with kai, and the confidence named is read as resting on the eternal life the readers know they have (5:13, INFERRED); the {lab(K_PARRES)} stands at {vl(PARRES)} (MEASURED), so 5:14 is its last place; near face B, far face B. RP ends 5:14 with a raised point and runs on with the lower-case kai of 5:15 (MEASURED; the staged SBLGNT ends 5:14 with a full stop), so no row can end at 5:14 on the primary. The {lab(K_AIT)} stands at {vl(AIT)} (MEASURED, the same in the staged SBLGNT): asking binds 5:14-16. Inner seam 5:15/16, argued and kept inside: sentence-safe in all three, WEB opens a paragraph at 5:16 (MEASURED); {q('5.16',0,10)} (EXTRACTED) has no connective, but the verb {q('5.16',11,11)} (EXTRACTED) applies the asking of 5:14-15 to a brother who sins (INFERRED); near face B, far face C. {q('5.16',21,30)} (EXTRACTED). The {lab(K_THANAT)} stands at {vl(THANAT)} (MEASURED, the same in the staged SBLGNT). Close near: {q('5.17',0,9)}, {stop('5.17')} (EXTRACTED and MEASURED): a general statement closes the distinction of sins. Close far: {q('5.18',0,9)} (EXTRACTED): the {lab(K_OIDAMEN, 'eq')} heads 5:18, 5:19 and 5:20 (MEASURED: verse-initial at {vl(OID_HEAD)} in 5:13-21), an anaphora that opens a series. Close seam grade B (hard seam 5:17/18): near face B (5:17 closes the distinction, full stop in all three, MEASURED); far face B (the anaphora opens, but the not sinning of 5:18 takes up the sin of 5:16-17: the {lab(K_HAMART)} stands in 5:13-21 at {vl(HAMART_5)}, MEASURED; INFERRED for the link).""",
[f"{W('5.13','5.17')} these things I have written to you who believe in the name of the Son of God, that you may know that you have eternal life; this is the boldness which we have toward him; if we ask anything according to his will, he listens to us; if anyone sees his brother sinning a sin not leading to death, he shall ask; there is sin leading to death; all unrighteousness is sin",
 f"{q('5.13',0,4)} [WARRANT-onset:near] the formula: these things I wrote",
 f"{q('5.12',0,6)} [WARRANT-onset:far] antithetic close on life in the Son, full stop",
 f"{q('5.14',0,8)} inner onset with kai, kept inside",
 f"{q('5.16',0,10)} inner application of asking to a sinning brother, kept inside",
 f"{q('5.17',0,9)} [WARRANT-close:near] general statement closing the distinction, full stop",
 f"{q('5.18',0,9)} [WARRANT-close:far] first of three we-know verses"],
f"""One row 5:13-21 ({WW('5.13','5.21')} WEB words, MEASURED), the strategy's orientation unit P11. This rival is live: the we-know verses 5:18-20 answer the purpose clause of 5:13 (INFERRED), and the closing of a letter is often read as one unit. Not taken: the anaphora of 5:18-20 opens a series of its own (MEASURED for the head words), and 5:17 closes the matter of prayer for the sinning brother (INFERRED). Second rival: 5:13 with 5:6-12 and a row 5:14-17 ({WW('5.14','5.17')} WEB words, MEASURED). Not taken: argued in the previous row (INFERRED).""",
"Closing assurances: purpose statement, confidence in prayer, prayer for the sinning brother", "letter_closing", P11, "medium_low",
f"""Writing to those who believe; knowing that you have eternal life; boldness toward him; asking according to his will; being heard; the petitions; a brother sinning; sin not leading to death and sin leading to death; all unrighteousness is sin (EXTRACTED for the words). Confidence @CONF@ because the onset points back by its formula, two inner seams are sentence-safe with WEB paragraph starts (5:14, 5:16), and the one-row rival 5:13-21 is live.""")

# ================= W2-9  5:18-21 =================
emit(("5.18", "5.21"),
f"""Onset near: {q('5.18',0,9)} (EXTRACTED): no connective; the verb heads 5:18, 5:19 and 5:20 ({vl(OID_HEAD)}, MEASURED). Onset far: {q('5.17',0,9)}, {stop('5.17')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face B). Inside: {q('5.19',0,5)} (EXTRACTED); {q('5.20',0,7)} (EXTRACTED) and {q('5.20',27,34)} (EXTRACTED): the {lab(K_ALETHIN)} stands at {vl(ALETHIN)} (MEASURED, the same in the staged SBLGNT): three times in 5:20. Inner seam 5:20/21, argued and kept inside: sentence-safe in all three, WEB opens a paragraph at 5:21 and the staged SBLGNT has a verse-initial capital there (MEASURED, orientation and disclosure only); {q('5.21',0,5)} (EXTRACTED) has a vocative and a command (the {lab(K_TEKNIA, 'eq')} at {vl(TEKNIA)}, MEASURED); the {lab(K_EIDOL)} stands at {vl(EIDOL)} only (MEASURED), and the idols are read as the opposite of the true God named in 5:20 (INFERRED), so the last command closes the we-know series rather than standing as a unit of its own; near face B, far face B. Close near: {q('5.21',0,5)} and {q('5.21',6,6)}, {stop('5.21')} (EXTRACTED and MEASURED): the {lab(K_AMEN, 'eq')} stands at {vl(AMEN)} only in RP, the staged SBLGNT has it nowhere in the book (MEASURED, see the disclosure), and WEB 5:21 has no Amen (MEASURED). Close seam: book end, no far face; grade A.""",
[f"{W('5.18','5.21')} we know that whoever is born of God doesn't sin; we know that we are of God; we know that the Son of God has come; this is the true God and eternal life; little children, keep yourselves from idols",
 f"{q('5.18',0,9)} [WARRANT-onset:near] first of three we-know verses",
 f"{q('5.17',0,9)} [WARRANT-onset:far] the distinction of sins closed, full stop",
 f"{q('5.20',27,34)} the true God and eternal life",
 f"{q('5.21',0,5)} [WARRANT-close:near] final command at book end"],
f"""Two rows, 5:18-20 ({WW('5.18','5.20')} WEB words) and 5:21 alone (MEASURED), with 5:21 opening on a vocative and a WEB paragraph start. Not taken: 5:21 is read as the counterpart of the true God of 5:20 (INFERRED), and a one-verse row would rest on the vocative alone. Second rival: 5:13-21 as one row, argued in the previous row and not taken there (INFERRED). Size is no ground: the row is {WW('5.18','5.21')} WEB words, below the 100-170 band (MEASURED).""",
"Closing affirmations (we know) and final command", "letter_closing", P11, "medium_low",
f"""Born of God does not sin; kept, and the evil one does not touch him; of God, and the whole world in the evil one; the Son of God has come; understanding to know him who is true; the true God and eternal life; keep yourselves from idols (EXTRACTED for the words). The {lab(K_GEGENN)} stands at {vl(GEGENN)} (MEASURED): its last place in the book is 5:18. Confidence @CONF@ because the inner seam 5:20/21 is sentence-safe with a WEB paragraph start, and the onset's not sinning takes up the sin of 5:16-17.""")
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"1John\.(\d+)\.(\d+)-1John\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if key(P0) <= k <= key(P1)]
    if flat != want:
        sys.exit("spans do not tile 2:28-5:21 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):1John\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
    n = 0
    for r in ROWS:
        for s_ in [x for x in r.values() if isinstance(x, str)] + [x for x in r["boundary_evidence_refs"]]:
            for m in cite.finditer(s_):
                wit = RP if m.group(1) == "rp" else SBL
                txt = m.group(4).strip().rstrip(PUNCT + "·").strip()
                if txt not in wit[(int(m.group(2)), int(m.group(3)))]:
                    sys.exit(f"{r['decision_id']} citation does not collate: {m.group(0)[:80]}")
                n += 1
    if n == 0:
        sys.exit("re-check found no citations")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 2:28-5:21 in order; every close ends a WEB sentence and an RP full stop or question mark; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()


