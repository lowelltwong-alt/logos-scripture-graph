#!/usr/bin/env python3
"""Writer W1 build: 1 John 1:1-2:27 (T750, lean process v1, writer part W1 of 2; W2 is 2:28-5:21). Writer model claude-opus-5-5
(owner decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from
the exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/2Pet/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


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
P0, P1 = "1.1", "2.27"     # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (5, 21) and len(KEYS) == 105
QM = ";"                   # the staged texts carry the Greek question mark as U+003B
ABSENT = set()             # no quotation in this part names RP words wholly absent from the staged SBLGNT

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






# ---- full stops and question marks, asserted ----
RP_QM = [k for k in KEYS if QM in RP[k]]; assert RP_QM == [(2, 22), (3, 12), (3, 17), (4, 20), (5, 5)], RP_QM
CLOSES = ["1.4", "2.2", "2.11", "2.14", "2.17", "2.27"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".") and WEB[key(c)].rstrip().endswith("."), c
# 1:1-4: RP full stops at 1:1, 1:2, 1:4; SBLGNT dashes at 1:1 and 1:2; WEB 1:2 in parentheses
RP_STOPS_1_1_4 = stops(RP, "1.1", "1.4"); assert RP_STOPS_1_1_4 == [(1, 1), (1, 2), (1, 4)], RP_STOPS_1_1_4
assert ends(SBL, "1.1", "—") and ends(SBL, "1.2", "—") and ends(RP, "1.3", "·") and ends(SBL, "1.3", "·")
SBL_STOPS_1_1_3 = stops(SBL, "1.1", "1.3"); assert SBL_STOPS_1_1_3 == []
assert WEB[(1, 2)].lstrip().startswith("(") and WEB[(1, 2)].rstrip().endswith(");")
WEB_END_1_1_4 = web_ends("1.1", "1.4"); assert WEB_END_1_1_4 == [(1, 3), (1, 4)], WEB_END_1_1_4
assert RP[(1, 4)][0].islower() and SBL[(1, 4)][0].islower() and first_word((1, 4)) == "και"
# 1:10/2:1 and 2:1 interior
assert ends(RP, "1.10", ".") and ends(SBL, "1.10", ".") and WEB[(1, 10)].rstrip().endswith(".")
assert RP[(2, 1)].split()[7].endswith(".") and ends(RP, "2.1", "·") and ends(SBL, "2.1", ",")
# 2:6/7, 2:23/24, 2:25/26 sentence-safe in all three
for c in ("2.6", "2.23", "2.25", "2.19", "2.21"):
    assert ends(RP, c, ".") and ends(SBL, c, ".") and WEB[key(c)].rstrip().endswith("."), c
assert WEB[(2, 5)].rstrip().endswith(":") and ends(RP, "2.5", "·")
assert WEB[(2, 15)].rstrip().endswith(".") and WEB[(2, 16)].startswith("For ")
assert ends(RP, "2.15", ".") and ends(SBL, "2.15", "·") and ends(RP, "2.16", ".") and ends(SBL, "2.16", "·")
N_STOP_2_13 = RP[(2, 13)].count("."); assert N_STOP_2_13 == 3
N_STOP_2_14 = RP[(2, 14)].count("."); assert N_STOP_2_14 == 2
N_W_2_23 = len(RP[(2, 23)].split()); assert N_W_2_23 == 9 and "⸂" in SBL[(2, 23)] and len(SBL[(2, 23)].split()) == 17
assert RP[(2, 22)].split()[13].endswith(QM) and SBL[(2, 22)].count(QM) == 1

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_KOINON = ("κοινων",); KOINON = hits(K_KOINON, BK0, BK1); assert KOINON == [(1, 3), (1, 3), (1, 6), (1, 7)]
KOINON_S = hits(K_KOINON, BK0, BK1, wit=SBL); assert KOINON_S == KOINON
K_TGRAPHOMEN = ("ταυτα", "γραφομεν"); TGRAPHOMEN = phrase(BK0, BK1, K_TGRAPHOMEN); assert TGRAPHOMEN == [(1, 4)]
TGRAPHOMEN_S = phrase(BK0, BK1, K_TGRAPHOMEN, SBL); assert TGRAPHOMEN_S == TGRAPHOMEN
K_TGRAPHO = ("ταυτα", "γραφω"); TGRAPHO = phrase(BK0, BK1, K_TGRAPHO); assert TGRAPHO == [(2, 1)]
K_TEGRAPSA = ("ταυτα", "εγραψα"); TEGRAPSA = phrase(BK0, BK1, K_TEGRAPSA); assert TEGRAPSA == [(2, 26), (5, 13)]
TEGRAPSA_S = phrase(BK0, BK1, K_TEGRAPSA, SBL); assert TEGRAPSA_S == TEGRAPSA
K_AKEKOAMEN = ("ακηκοαμεν",); AKEKOAMEN = hits(K_AKEKOAMEN, BK0, BK1, "eq"); assert AKEKOAMEN == [(1, 1), (1, 3), (1, 5)]
AKEKOAMEN_S = hits(K_AKEKOAMEN, BK0, BK1, "eq", SBL); assert AKEKOAMEN_S == AKEKOAMEN
K_ANGEL = ("αγγελ", "απαγγελ", "αναγγελ"); ANGEL = hits(K_ANGEL, BK0, BK1); assert ANGEL == [(1, 2), (1, 3), (1, 5), (1, 5), (3, 11)]
ANGEL_S = hits(K_ANGEL, BK0, BK1, wit=SBL); assert ANGEL_S == ANGEL
K_ZAI = ("ζωην", "την", "αιωνιον"); ZAI = phrase(BK0, BK1, K_ZAI); assert ZAI == [(1, 2), (2, 25)]
ZAI_S = phrase(BK0, BK1, K_ZAI, SBL); assert ZAI_S == ZAI
K_APARCHES = ("απ", "αρχησ"); APARCHES = phrase(BK0, BK1, K_APARCHES); assert APARCHES == [(1, 1), (2, 7), (2, 7), (2, 13), (2, 14), (2, 24), (2, 24), (3, 8), (3, 11)]
APARCHES_S = phrase(BK0, BK1, K_APARCHES, SBL); assert APARCHES_S == [(1, 1), (2, 7), (2, 13), (2, 14), (2, 24), (2, 24), (3, 8), (3, 11)]
K_EANEIP = ("εαν", "ειπωμεν"); EANEIP = phrase(BK0, BK1, K_EANEIP); assert EANEIP == [(1, 6), (1, 8), (1, 10)]
EANEIP_S = phrase(BK0, BK1, K_EANEIP, SBL); assert EANEIP_S == EANEIP
K_EAN = ("εαν",); EAN_P = hits(K_EAN, P0, P1, "eq"); assert EAN_P == [(1, 6), (1, 7), (1, 8), (1, 9), (1, 10), (2, 1), (2, 3), (2, 15), (2, 24)]
EAN_P_S = hits(K_EAN, P0, P1, "eq", SBL); assert EAN_P_S == EAN_P
K_SKOT = ("σκοτ",); SKOT = hits(K_SKOT, BK0, BK1); assert SKOT == [(1, 5), (1, 6), (2, 8), (2, 9), (2, 11), (2, 11), (2, 11)]
SKOT_S = hits(K_SKOT, BK0, BK1, wit=SBL); assert SKOT_S == SKOT
K_PHOT = ("φωσ", "φωτ"); PHOT = hits(K_PHOT, BK0, BK1); assert PHOT == [(1, 5), (1, 7), (1, 7), (2, 8), (2, 9), (2, 10)]
PHOT_S = hits(K_PHOT, BK0, BK1, wit=SBL); assert PHOT_S == PHOT
K_HAMART = ("αμαρτ", "ημαρτ"); HAMART_A = hits(K_HAMART, "1.5", "2.2"); assert HAMART_A == [(1, 7), (1, 8), (1, 9), (1, 9), (1, 10), (2, 1), (2, 1), (2, 2)]
HAMART_B = hits(K_HAMART, "2.3", "2.11"); assert HAMART_B == []
HAMART_A_S = hits(K_HAMART, "1.5", "2.11", wit=SBL); assert HAMART_A_S == HAMART_A
K_TEKNIA = ("τεκνια",); TEKNIA = hits(K_TEKNIA, BK0, BK1, "eq"); assert TEKNIA == [(2, 1), (2, 12), (2, 28), (3, 7), (3, 18), (4, 4), (5, 21)]
TEKNIA_S = hits(K_TEKNIA, BK0, BK1, "eq", SBL); assert TEKNIA_S == TEKNIA
K_PAIDIA = ("παιδια",); PAIDIA = hits(K_PAIDIA, BK0, BK1, "eq"); assert PAIDIA == [(2, 13), (2, 18)]
PAIDIA_S = hits(K_PAIDIA, BK0, BK1, "eq", SBL); assert PAIDIA_S == [(2, 14), (2, 18)]
K_ADELPHOI = ("αδελφοι",); ADELPHOI = hits(K_ADELPHOI, BK0, BK1, "eq"); assert ADELPHOI == [(2, 7), (3, 13)]
ADELPHOI_S = hits(K_ADELPHOI, BK0, BK1, "eq", SBL); assert ADELPHOI_S == [(3, 13)]
K_AGAPETOI = ("αγαπητοι",); AGAPETOI = hits(K_AGAPETOI, BK0, BK1, "eq"); assert AGAPETOI == [(3, 2), (3, 21), (4, 1), (4, 7), (4, 11)]
AGAPETOI_S = hits(K_AGAPETOI, BK0, BK1, "eq", SBL); assert AGAPETOI_S == [(2, 7), (3, 2), (3, 21), (4, 1), (4, 7), (4, 11)]
K_ETG = ("εν", "τουτω", "γινωσκομεν"); ETG = phrase(BK0, BK1, K_ETG); assert ETG == [(2, 3), (2, 5), (3, 19), (3, 24), (4, 13), (5, 2)]
ETG_S = phrase(BK0, BK1, K_ETG, SBL); assert ETG_S == [(2, 3), (2, 5), (3, 24), (4, 13), (5, 2)]
K_HOLEGON = ("ο", "λεγων"); HOLEGON = phrase(BK0, BK1, K_HOLEGON); assert HOLEGON == [(2, 4), (2, 6), (2, 9)]
HOLEGON_S = phrase(BK0, BK1, K_HOLEGON, SBL); assert HOLEGON_S == HOLEGON
K_ENTOL = ("εντολ",); ENTOL_P = hits(K_ENTOL, P0, P1); assert ENTOL_P == [(2, 3), (2, 4), (2, 7), (2, 7), (2, 7), (2, 8)]
ENTOL_P_S = hits(K_ENTOL, P0, P1, wit=SBL); assert ENTOL_P_S == ENTOL_P
K_TER = ("τηρ",); TER_P = hits(K_TER, P0, P1); assert TER_P == [(2, 3), (2, 4), (2, 5)]
K_ADELPH = ("αδελφ",); ADELPH_P = hits(K_ADELPH, P0, P1); assert ADELPH_P == [(2, 7), (2, 9), (2, 10), (2, 11)]
ADELPH_P_S = hits(K_ADELPH, P0, P1, wit=SBL); assert ADELPH_P_S == [(2, 9), (2, 10), (2, 11)]
K_PERIPAT = ("περιπατ", "περιεπατ"); PERIPAT = hits(K_PERIPAT, BK0, BK1); assert PERIPAT == [(1, 6), (1, 7), (2, 6), (2, 6), (2, 11)]
K_PARAGETAI = ("παραγεται",); PARAGETAI = hits(K_PARAGETAI, BK0, BK1, "eq"); assert PARAGETAI == [(2, 8), (2, 17)]
PARAGETAI_S = hits(K_PARAGETAI, BK0, BK1, "eq", SBL); assert PARAGETAI_S == PARAGETAI
K_GRAPH = ("γραφ", "εγραψ"); GRAPH_P = hits(K_GRAPH, P0, P1); assert GRAPH_P == [(1, 4), (2, 1), (2, 7), (2, 8), (2, 12), (2, 13), (2, 13), (2, 13), (2, 14), (2, 14), (2, 21), (2, 26)]
GRAPH_1214 = hits(K_GRAPH, "2.12", "2.14"); assert GRAPH_1214 == [(2, 12), (2, 13), (2, 13), (2, 13), (2, 14), (2, 14)]
GRAPH_1214_S = hits(K_GRAPH, "2.12", "2.14", wit=SBL); assert GRAPH_1214_S == [(2, 12), (2, 13), (2, 13), (2, 14), (2, 14), (2, 14)]
GRAPH_1520 = hits(K_GRAPH, "2.15", "2.20"); assert GRAPH_1520 == []
K_VOC = ("τεκνια", "πατερεσ", "νεανισκοι", "παιδια"); VOC = hits(K_VOC, "2.12", "2.14", "eq"); assert VOC == [(2, 12), (2, 13), (2, 13), (2, 13), (2, 14), (2, 14)]
VOC_S = hits(K_VOC, "2.12", "2.14", "eq", SBL); assert VOC_S == [(2, 12), (2, 13), (2, 13), (2, 14), (2, 14), (2, 14)]
VOC_1517 = hits(K_VOC + K_ADELPHOI + K_AGAPETOI, "2.15", "2.17", "eq"); assert VOC_1517 == []
K_EAPA = ("εγνωκατε", "τον", "απ", "αρχησ"); EAPA = phrase(BK0, BK1, K_EAPA); assert EAPA == [(2, 13), (2, 14)]
EAPA_S = phrase(BK0, BK1, K_EAPA, SBL); assert EAPA_S == EAPA
K_NIKA = ("νενικηκ", "νικ"); NIKA = hits(K_NIKA, BK0, BK1); assert NIKA == [(2, 13), (2, 14), (4, 4), (5, 4), (5, 4), (5, 4), (5, 5)]
K_PONER = ("πονηρ",); PONER = hits(K_PONER, BK0, BK1); assert PONER == [(2, 13), (2, 14), (3, 12), (3, 12), (5, 18), (5, 19)]
PONER_S = hits(K_PONER, BK0, BK1, wit=SBL); assert PONER_S == PONER
K_KOSM = ("κοσμ",); KOSM_P = hits(K_KOSM, P0, P1); assert KOSM_P == [(2, 2), (2, 15), (2, 15), (2, 15), (2, 16), (2, 16), (2, 17)]
KOSM_P_S = hits(K_KOSM, P0, P1, wit=SBL); assert KOSM_P_S == KOSM_P
K_EPITHYM = ("επιθυμ",); EPITHYM = hits(K_EPITHYM, BK0, BK1); assert EPITHYM == [(2, 16), (2, 16), (2, 17)]
EPITHYM_S = hits(K_EPITHYM, BK0, BK1, wit=SBL); assert EPITHYM_S == EPITHYM
K_MEN = ("μεν", "μειν", "μεμεν"); MEN_P = hits(K_MEN, "2.6", "2.28"); assert MEN_P == [(2, 6), (2, 10), (2, 14), (2, 17), (2, 19), (2, 24), (2, 24), (2, 24), (2, 27), (2, 27), (2, 28)]
MEN_P_S = hits(K_MEN, "2.6", "2.28", wit=SBL); assert MEN_P_S == MEN_P
K_ESCH = ("εσχατη", "ωρα"); ESCH = phrase(BK0, BK1, K_ESCH); assert ESCH == [(2, 18), (2, 18)]
ESCH_S = phrase(BK0, BK1, K_ESCH, SBL); assert ESCH_S == ESCH
K_ANTICHR = ("αντιχριστ",); ANTICHR = hits(K_ANTICHR, BK0, BK1); assert ANTICHR == [(2, 18), (2, 18), (2, 22), (4, 3)]
ANTICHR_S = hits(K_ANTICHR, BK0, BK1, wit=SBL); assert ANTICHR_S == ANTICHR
K_CHRISMA = ("χρισμα",); CHRISMA = hits(K_CHRISMA, BK0, BK1, "eq"); assert CHRISMA == [(2, 20), (2, 27), (2, 27)]
CHRISMA_S = hits(K_CHRISMA, BK0, BK1, "eq", SBL); assert CHRISMA_S == CHRISMA
K_HYMEIS = ("υμεισ",); HYMEIS = hits(K_HYMEIS, BK0, BK1, "eq"); assert HYMEIS == [(1, 3), (2, 20), (2, 24), (2, 24), (2, 27), (4, 4)]
HYMEIS_S = hits(K_HYMEIS, BK0, BK1, "eq", SBL); assert HYMEIS_S == HYMEIS
K_ARNE = ("αρνουμ",); ARNE = hits(K_ARNE, BK0, BK1); assert ARNE == [(2, 22), (2, 22), (2, 23)]
ARNE_S = hits(K_ARNE, BK0, BK1, wit=SBL); assert ARNE_S == ARNE
K_HOMOLOG = ("ομολογ",); HOMOLOG = hits(K_HOMOLOG, BK0, BK1); assert HOMOLOG == [(1, 9), (4, 2), (4, 3), (4, 15)]
HOMOLOG_S = hits(K_HOMOLOG, BK0, BK1, wit=SBL); assert HOMOLOG_S == [(1, 9), (2, 23), (4, 2), (4, 3), (4, 15)]
K_SONFA = ("υιον", "υιω", "πατερα", "πατρι"); SONFA = hits(K_SONFA, "2.18", "2.27", "eq"); assert SONFA == [(2, 22), (2, 22), (2, 23), (2, 23), (2, 24), (2, 24)]
N_MEN_19_27 = sum(1 for k in MEN_P if (2, 19) <= k <= (2, 27)); assert N_MEN_19_27 == 6 and MEN_P.count((2, 24)) == 3
K_OUN = ("ουν",); OUN = hits(K_OUN, BK0, BK1, "eq"); assert OUN == [(2, 24)]
OUN_S = hits(K_OUN, BK0, BK1, "eq", SBL); assert OUN_S == []
K_DIDASK = ("διδασκ", "εδιδαξ"); DIDASK = hits(K_DIDASK, BK0, BK1); assert DIDASK == [(2, 27), (2, 27), (2, 27)]
K_PLAN = ("πλαν",); PLAN = hits(K_PLAN, BK0, BK1); assert PLAN == [(1, 8), (2, 26), (3, 7), (4, 6)]
K_PSEU = ("ψευ",); PSEU_P = hits(K_PSEU, P0, P1); assert PSEU_P == [(1, 6), (1, 10), (2, 4), (2, 21), (2, 22), (2, 27)]
K_EPANG = ("επαγγελ", "επηγγειλ"); EPANG = hits(K_EPANG, BK0, BK1); assert EPANG == [(2, 25), (2, 25)]
K_MENEITE = ("μενειτε", "εν", "αυτω"); MENEITE = phrase(BK0, BK1, K_MENEITE); assert MENEITE == [(2, 27)]
MENEITE_S = phrase(BK0, BK1, K_MENEITE, SBL); assert MENEITE_S == []
K_MENETE = ("μενετε", "εν", "αυτω"); MENETE = phrase(BK0, BK1, K_MENETE); assert MENETE == [(2, 28)]
MENETE_S = phrase(BK0, BK1, K_MENETE, SBL); assert MENETE_S == [(2, 27), (2, 28)]
K_KAINYN = ("και", "νυν"); KAINYN = phrase(BK0, BK1, K_KAINYN); assert KAINYN == [(2, 18), (2, 28), (4, 3)]
K_HILASM = ("ιλασμ",); HILASM = hits(K_HILASM, BK0, BK1); assert HILASM == [(2, 2), (4, 10)]
K_KAIHYM = ("και", "υμεισ"); KAIHYM = phrase(BK0, BK1, K_KAIHYM); assert KAIHYM == [(1, 3), (2, 20), (2, 24), (2, 27)]

# ---- head words, asserted ----
assert first_word((1, 1)) == "ο" and first_word((1, 3)) == "ο" and first_word((1, 5)) == "και" and first_word((2, 1)) == "τεκνια"
assert first_word((2, 3)) == "και" and first_word((2, 7)) == "αδελφοι" and norm(SBL[(2, 7)].split()[0]) == "αγαπητοι" and "⸀" in SBL[(2, 7)].split()[0]
assert first_word((2, 9)) == "ο" and first_word((2, 12)) == "γραφω" and first_word((2, 15)) == "μη" and first_word((2, 16)) == "οτι"
assert RP[(2, 16)][0].isupper() and SBL[(2, 16)][0].islower()
assert first_word((2, 18)) == "παιδια" and first_word((2, 20)) == "και" and first_word((2, 22)) == "τισ" and first_word((2, 24)) == "υμεισ"
assert norm(RP[(2, 24)].split()[1]) == "ουν" and first_word((2, 26)) == "ταυτα" and first_word((2, 27)) == "και" and first_word((2, 28)) == "και"
assert norm(RP[(2, 28)].split()[7]) == "οταν" and norm(SBL[(2, 28)].split()[7]) == "εαν"
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]
assert WEB_QUOTE == [(2, 4), (4, 20)], WEB_QUOTE

WEB_SPANS = [("1.1", "1.4"), ("1.5", "2.2"), ("1.5", "1.10"), ("2.1", "2.2"), ("1.5", "1.7"), ("1.8", "2.2"), ("1.1", "1.10"),
             ("2.3", "2.11"), ("2.3", "2.6"), ("2.7", "2.11"), ("2.12", "2.14"), ("2.12", "2.17"), ("2.15", "2.17"),
             ("2.18", "2.27"), ("2.18", "2.28"), ("2.18", "2.23"), ("2.24", "2.27"), ("2.15", "2.27")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {('1.1', '1.4'): 109, ('1.5', '2.2'): 189, ('1.5', '1.10'): 140, ('2.1', '2.2'): 49, ('1.5', '1.7'): 80, ('1.8', '2.2'): 109,
                     ('1.1', '1.10'): 249, ('2.3', '2.11'): 201, ('2.3', '2.6'): 76, ('2.7', '2.11'): 125, ('2.12', '2.14'): 95, ('2.12', '2.17'): 165,
                     ('2.15', '2.17'): 70, ('2.18', '2.27'): 265, ('2.18', '2.28'): 288, ('2.18', '2.23'): 153, ('2.24', '2.27'): 112, ('2.15', '2.27'): 335}, WEB_WORDS


# ---- WEB paragraph starts (a mark at a paragraph's first verse; mid-verse marks kept apart) ----
PARA = set(); MID = []; ch = None; flag = False; last_v = None
for line in (SRC / "1John_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 JOHN (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m: last_v = int(m.group(1))
    if m and flag: PARA.add((ch, last_v)); flag = False
    elif flag and line.strip(): MID.append((ch, last_v)); flag = False
assert flag is False
MID_ALL = list(MID); assert MID_ALL == [(2, 13), (2, 13), (2, 14)], MID_ALL
PARA_P = sorted(k for k in PARA if k <= (2, 28)); assert PARA_P == [(1, 1), (1, 5), (2, 1), (2, 7), (2, 12), (2, 13), (2, 14), (2, 15), (2, 18), (2, 24), (2, 26), (2, 28)], PARA_P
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
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 2:1 (2); WEB word counts are whitespace tokens of 1John_web.txt; no morphology layer stands"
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
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; WEB paragraph marks inside a verse in the span: "
              f"{vl([k for k in MID if k in ks])}; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1John.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "1John", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"1John.{a}-1John.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})










P01 = "P01 (Prologue, 1:1-4)"
P02 = "P02 (God is light, 1:5-2:2)"
P03 = "P03 (Keeping his commands, 2:3-11)"
P04 = "P04 (Address to children, fathers, young men 2:12-14; do not love the world 2:15-17)"
P05 = "P05 (Antichrists and the anointing, 2:18-27)"
W = lambda a, b: f"web:1John.{a}-1John.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W1-1  1:1-4 =================
emit(("1.1", "1.4"),
f"""Onset near: {q('1.1',0,3)} (EXTRACTED): a neuter relative clause at the head of the book, with no sender formula, greeting or addressee before it (the writer's reading of the opening, INFERRED); there is no far face (book start). Onset seam grade A. Inside: the relative clauses {q('1.1',4,12)} (EXTRACTED) and the topic {q('1.1',18,22)} (EXTRACTED) are resumed by {q('1.3',0,5)} (EXTRACTED), whose main verb is read as governing the relatives of 1:1 (INFERRED); {q('1.2',0,3)} (EXTRACTED) is set by WEB in parentheses (MEASURED: WEB 1:2 opens with a bracket and ends with a bracket and a semicolon). RP ends 1:1 and 1:2 with a full stop (RP full stops in 1:1-4 at {vl(RP_STOPS_1_1_4)}, MEASURED; the staged SBLGNT ends both with a dash and has no full stop in 1:1-3 (full stops found there: {vl(SBL_STOPS_1_1_3)}), MEASURED, disclosure only), but WEB ends no sentence at the end of 1:1 or 1:2 (WEB verse-final sentence ends in 1:1-4 at {vl(WEB_END_1_1_4)} only, MEASURED), and the object of the verb of 1:3 stands in 1:1 (INFERRED), so neither inner RP full stop is a seam: a row ending at 1:1 or 1:2 would cut a WEB sentence and a Greek construction. Inner 1:3/4: RP and the staged SBLGNT end 1:3 with a raised point and 1:4 opens lower-case with kai (MEASURED); kept inside, since 1:4 states the purpose of the announcing (INFERRED). The {lab(K_KOINON)} stands at {vl(KOINON)} only (MEASURED, the same in the staged SBLGNT). Close near: {q('1.4',0,9)}, {stop('1.4')} (EXTRACTED and MEASURED): the {plab(K_TGRAPHOMEN)} stands at {vl(TGRAPHOMEN)} only (MEASURED, the same in the staged SBLGNT): the writer's statement of why he writes, read as closing the prologue (INFERRED). Close far: {q('1.5',0,11)} (EXTRACTED): the demonstrative is read as pointing forward to {q('1.5',12,16)} (EXTRACTED; INFERRED for the reading), which gives the content of the message for the first time. Close seam grade B (hard seam 1:4/5): near face A (the purpose clause closed with a full stop in RP, the staged SBLGNT and WEB, MEASURED); far face B (1:5 opens with kai, and its verbs take up the hearing and announcing of 1:1-3: the {lab(K_AKEKOAMEN, 'eq')} stands at {vl(AKEKOAMEN)} only and the {lab(K_ANGEL)} at {vl(ANGEL)} (MEASURED, the same in the staged SBLGNT), so 1:5 points back by catchword while it opens the message, INFERRED).""",
[f"{W('1.1','1.4')} that which was from the beginning, that which we have heard, seen and touched, concerning the Word of life; the life was revealed; we declare to you, that you also may have fellowship with us; we write these things to you, that our joy may be fulfilled",
 f"{q('1.1',0,3)} [WARRANT-onset:near] relative clause at book start",
 f"{q('1.3',0,5)} resumption of the relatives of 1:1; inner full stops of RP at 1:1 and 1:2 kept inside",
 f"{q('1.4',0,9)} [WARRANT-close:near] purpose of the writing, full stop in all three",
 f"{q('1.5',0,11)} [WARRANT-close:far] the message announced: its content begins"],
f"""One row 1:1-10 ({WW('1.1','1.10')} WEB words, MEASURED), reading 1:5 as the prologue's own announcing carried on: 1:5 opens with kai and repeats the verbs of hearing and announcing (the forms named in the rationale, MEASURED). Not taken: 1:5 states the content of the message, God is light, which the three claims of 1:6-10 then test (the {plab(K_EANEIP)} at {vl(EANEIP)} only, MEASURED), while 1:1-4 states the fact and purpose of the announcing; the purpose clause of 1:4 closes with a full stop in all three (MEASURED for the marks, INFERRED for the reading); a catchword across a seam does not by itself join units (strategy form note). Second rival: a seam at 1:1/2 or 1:2/3, where RP has full stops (MEASURED). Not taken: WEB ends neither verse with a sentence end, and the relatives of 1:1 are the object of the verb of 1:3 (INFERRED), so either cut would part a construction from its head.""",
"Prologue: the word of life seen, heard and announced, for fellowship and joy", "prologue", P01, "high",
f"""Relative clauses heaped before their verb; hearing, seeing, beholding, touching; the word of life; the life revealed; eternal life with the Father; fellowship with us, with the Father and with his Son; joy fulfilled (EXTRACTED for the words). The {plab(K_ZAI)} stands at {vl(ZAI)} only (MEASURED, the same in the staged SBLGNT): the eternal life announced at 1:2 is named as the promise at 2:25 (INFERRED). The {plab(K_APARCHES)} stands at {vl(APARCHES)} (MEASURED; in the staged SBLGNT at {vl(APARCHES_S)}): the phrase of the book's first line recurs through 2:24, read as a refrain and not as a seam marker (INFERRED). Confidence @CONF@: the onset is the book start, the close seam is graded B only on its far face (a catchword link, which the strategy says does not by itself join units), and no rival keeps a sentence-safe cut inside the row.""")

# ================= W1-2  1:5-2:2 =================
emit(("1.5", "2.2"),
f"""Onset near: {q('1.5',0,11)}, {q('1.5',12,23)} (EXTRACTED): the message and its content. Onset far: {q('1.4',0,9)}, {stop('1.4')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B by kai and catchword, far face A). Inside: the thesis is tested by three claims: the {plab(K_EANEIP)} stands at {vl(EANEIP)} only (MEASURED, the same in the staged SBLGNT): {q('1.6',0,6)}, {q('1.8',0,5)}, {q('1.10',0,4)} (EXTRACTED); each of the first two is answered by a conditional of its own, {q('1.7',0,5)} and {q('1.9',0,4)} (EXTRACTED). The {lab(K_EAN, 'eq')} stands in 1:1-2:27 at {vl(EAN_P)} (MEASURED, the same in the staged SBLGNT): in every verse 1:6-2:1, then once each at 2:3, 2:15 and 2:24. Light and darkness: the {lab(K_SKOT)} stands at {vl(SKOT)} and the {lab(K_PHOT)} at {vl(PHOT)} (MEASURED, the same in the staged SBLGNT), in this row at 1:5-7 only. Inner seam 1:10/2:1 (argued and kept inside): sentence-safe in all three (full stop at the end of 1:10 in RP, the staged SBLGNT and WEB, MEASURED), and WEB opens a paragraph at 2:1 (MEASURED, orientation only); 2:1 opens {q('2.1',0,7)} (EXTRACTED), a vocative and a statement of writing; the {lab(K_TEKNIA, 'eq')} stands at {vl(TEKNIA)} (MEASURED, the same in the staged SBLGNT) and the {plab(K_TGRAPHO)} at {vl(TGRAPHO)} only (MEASURED). Kept inside: the purpose not to sin answers the claims about sin of 1:8 and 1:10, and {q('2.1',8,13)} (EXTRACTED) continues the run of conditionals with the answer to the third claim, as 1:7 answers the first and 1:9 the second (INFERRED). The {lab(K_HAMART)} stand in 1:5-2:2 at {vl(HAMART_A)} and in 2:3-11 at {vl(HAMART_B)} (MEASURED; the staged SBLGNT the same over 1:5-2:11): the sin words run from 1:7 to 2:2 and stop at the close. Near face B (1:10 ends the third claim with no answer yet, INFERRED); far face B (the vocative and the writing verb are onset devices, but the clause answers 1:10, INFERRED). Close near: {q('2.2',0,7)}; {q('2.2',14,19)}, {stop('2.2')} (EXTRACTED and MEASURED): the atoning sacrifice, extended to the whole world, closes the answer; the {lab(K_HILASM)} stands at {vl(HILASM)} only (MEASURED). Close far: {q('2.3',0,6)} {q('2.3',7,11)} (EXTRACTED): the {plab(K_ETG)} stands at {vl(ETG)} (MEASURED; in the staged SBLGNT at {vl(ETG_S)}), here read as pointing forward to its conditional, a test of knowing him by keeping his commands (INFERRED); the {lab(K_ENTOL)} stands in 1:1-2:27 at {vl(ENTOL_P)} only (MEASURED, the same in the staged SBLGNT), so the commands begin at 2:3. Close seam grade B (hard seam 2:2/3): near face A (a closed clause with a full stop in all three, MEASURED); far face B (2:3 opens with kai, and keeping his commands may take up the purpose not to sin of 2:1, INFERRED).""",
[f"{W('1.5','2.2')} God is light, and in him is no darkness at all; if we say that we have fellowship with him and walk in the darkness, we lie; if we say that we have no sin; if we confess our sins; if we say that we haven't sinned; my little children, I write these things to you so that you may not sin; he is the atoning sacrifice for our sins",
 f"{q('1.5',0,11)} [WARRANT-onset:near] the message and its content",
 f"{q('1.4',0,9)} [WARRANT-onset:far] the prologue closed on its purpose, full stop",
 f"{q('1.10',0,4)} third claim, answered in 2:1-2",
 f"{q('2.1',0,7)} inner vocative and writing formula, kept inside",
 f"{q('2.2',14,19)} [WARRANT-close:near] the whole world, full stop",
 f"{q('2.3',0,6)} [WARRANT-close:far] test formula with the first command words"],
f"""Two rows, 1:5-10 ({WW('1.5','1.10')} WEB words) and 2:1-2 ({WW('2.1','2.2')} WEB words) (MEASURED). This rival is live: 1:10/2:1 is sentence-safe in all three, WEB opens a paragraph at 2:1, and 2:1 opens with a vocative and a statement of writing, the devices that head units elsewhere in the book (MEASURED for the forms and places, INFERRED for their force). Not taken: 2:1b-2 answers the third claim (1:10) as 1:7 and 1:9 answer the first two (INFERRED), the conditionals run on into 2:1 (MEASURED), and the sin words run unbroken from 1:7 to 2:2 (MEASURED); 2:1-2 alone would be an answer without its claim. Second rival: 1:5-7 ({WW('1.5','1.7')} WEB words) and 1:8-2:2 ({WW('1.8','2.2')} WEB words) (MEASURED), at the turn from light and darkness to sin. Not taken: the sin words begin at 1:7 inside the first answer, so the two word groups overlap at 1:7 (MEASURED), and the three claims are one series (INFERRED).""",
"Thesis (God is light) tested by three false claims and their answers, closing on the advocate and atoning sacrifice", "argument", P02, "medium_low",
f"""Message; light and darkness; fellowship; walking; lying and doing the truth; sin, confession, cleansing; faithful and righteous; the advocate with the Father; atoning sacrifice for the whole world (EXTRACTED for the words). The {lab(K_KOINON)} stands at {vl(KOINON)} only (MEASURED): fellowship, announced at 1:3, is tested at 1:6-7 (INFERRED). The {lab(K_PERIPAT)} stand at {vl(PERIPAT)} (MEASURED): walking in light or darkness returns at 2:6 and 2:11, which the writer reads as a catchword echo across the seam 2:2/3 and not as a join (INFERRED). Confidence @CONF@ because the onset points back by kai and catchword, and an inner sentence-safe break with a WEB paragraph start and an onset vocative (2:1) supports a live two-row rival.""")

# ================= W1-3  2:3-11 =================
emit(("2.3", "2.11"),
f"""Onset near: {q('2.3',0,6)}, {q('2.3',7,11)} (EXTRACTED): a test formula and its conditional. Onset far: {q('2.2',14,19)}, {stop('2.2')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('2.4',0,3)} (EXTRACTED): the claim and its introduction stand in one verse inside the row (WEB quotation marks stand at {vl(WEB_QUOTE)} only, MEASURED); {q('2.5',15,21)} (EXTRACTED); {q('2.6',0,5)} (EXTRACTED). The {plab(K_HOLEGON)} stands at {vl(HOLEGON)} only (MEASURED, the same in the staged SBLGNT): three tests of a claim, two before 2:7 and one after, so the series runs across the inner seam 2:6/7 (INFERRED). The {plab(K_ETG)} stands at 2:3 and 2:5 in this row (MEASURED, census in the previous row). Inner seam 2:6/7 (argued and kept inside): sentence-safe in all three (full stop at the end of 2:6, MEASURED), and WEB opens a paragraph at 2:7 (MEASURED, orientation only); 2:7 opens {q('2.7',0,5)} (EXTRACTED), a vocative and the writing verb. The staged SBLGNT reads another vocative there with a critical sign (see the disclosure): the {lab(K_ADELPHOI, 'eq')} stands at {vl(ADELPHOI)} in RP and at {vl(ADELPHOI_S)} in the staged SBLGNT, and the {lab(K_AGAPETOI, 'eq')} at {vl(AGAPETOI)} in RP and at {vl(AGAPETOI_S)} in the staged SBLGNT (MEASURED); by method §7 nothing here rests on which vocative stands at 2:7. Kept inside: the command of 2:7-8 is the command whose keeping 2:3-4 tests (the {lab(K_ENTOL)} in 1:1-2:27 at {vl(ENTOL_P)} only, MEASURED; the {lab(K_TER)} in 1:1-2:27 at {vl(TER_P)} only, MEASURED), {q('2.8',0,4)} ... {q('2.8',13,23)} (EXTRACTED) grounds the new command in the passing darkness and the shining light, and {q('2.9',0,5)} (EXTRACTED) resumes the test of a claim (INFERRED); near face B (2:6 closes the second test, INFERRED), far face B (the vocative and writing verb are onset devices, but the command words point back to 2:3-4, INFERRED). Light and darkness: the {lab(K_SKOT)} at {vl(SKOT)} and the {lab(K_PHOT)} at {vl(PHOT)} (MEASURED): the pair returns at 2:8-11 after 1:5-7, read as a catchword echo that does not join this row to the last (strategy form note; INFERRED). The {lab(K_ADELPH)} stands in 1:1-2:27 at {vl(ADELPH_P)} only (MEASURED; in the staged SBLGNT at {vl(ADELPH_P_S)}): the brother is named at 2:9, 2:10 and 2:11. Close near: {q('2.11',0,9)} ... {q('2.11',20,26)}, {stop('2.11')} (EXTRACTED and MEASURED): the one who hates his brother ends in blindness, the last of the three portraits 2:9-11. Close far: {q('2.12',0,7)} (EXTRACTED): a verse-initial writing verb with no connective, a vocative and a causal clause, the first of a series of parallel addresses (the {lab(K_GRAPH)} in 2:12-14 at {vl(GRAPH_1214)}, MEASURED). Close seam grade A (hard seam 2:11/12): near face A (the antithesis of love and hate closed with a full stop in all three, MEASURED, INFERRED for the reading); far face A (a new form opening without a connective, MEASURED for the head word, INFERRED for the form).""",
[f"{W('2.3','2.11')} this is how we know that we know him: if we keep his commandments; one who says, I know him, and doesn't keep his commandments, is a liar; I write no new commandment to you, but an old commandment; he who says he is in the light and hates his brother is in the darkness; the darkness has blinded his eyes",
 f"{q('2.3',0,6)} [WARRANT-onset:near] test formula",
 f"{q('2.2',14,19)} [WARRANT-onset:far] the answer closed, full stop",
 f"{q('2.7',0,5)} inner vocative and writing verb, kept inside",
 f"{q('2.9',0,5)} the third test of a claim, after the inner seam",
 f"{q('2.11',20,26)} [WARRANT-close:near] blindness of the one who hates, full stop",
 f"{q('2.12',0,7)} [WARRANT-close:far] asyndetic address series begins"],
f"""Two rows, 2:3-6 ({WW('2.3','2.6')} WEB words) and 2:7-11 ({WW('2.7','2.11')} WEB words) (MEASURED). This rival is live: 2:6/7 is sentence-safe in all three, WEB opens a paragraph at 2:7, 2:7 opens with a vocative and the writing verb, and the subject moves from keeping his commands and word to the old and new command, love of the brother, and light (INFERRED). Not taken: the test of a claim stands at 2:4, 2:6 and 2:9, across the cut (MEASURED for the phrase, INFERRED for the series), and the command words of 2:3-4 are defined in 2:7-8 (MEASURED for the words, INFERRED for the reading). Second rival: join 2:3-11 to 1:5-2:2 on the light and darkness words. Not taken: 2:3 opens a new test formula, the command words begin there, and the sin words stop at 2:2 (MEASURED for the words, INFERRED for the reading); a catchword does not by itself join units.""",
"Tests of knowing God: keeping his commands; the old and new command; love and hate of the brother", "argument", P03, "medium_low",
f"""Knowing him; keeping commands and word; the love of God perfected; remaining in him; walking as he walked; old and new commandment; the darkness passing and the true light shining; loving and hating the brother; stumbling; blindness (EXTRACTED for the words). The {lab(K_PARAGETAI, 'eq')} stands at {vl(PARAGETAI)} only (MEASURED, the same in the staged SBLGNT): the darkness passing (2:8) and the world passing (2:17) (INFERRED). The {lab(K_PERIPAT)} stand at {vl(PERIPAT)} (MEASURED). Confidence @CONF@ because the onset points back by kai, and an inner sentence-safe break with a WEB paragraph start and an onset vocative (2:7) supports a live two-row rival.""")

# ================= W1-4  2:12-14 =================
emit(("2.12", "2.14"),
f"""Onset near: {q('2.12',0,11)} (EXTRACTED). Onset far: {q('2.11',20,26)}, {stop('2.11')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row. Inside: {q('2.13',0,7)}; {q('2.13',8,14)}; {q('2.13',15,21)}; {q('2.14',0,7)}; {q('2.14',8,13)} ... {q('2.14',22,25)} (EXTRACTED). The {lab(K_GRAPH)} stand in 2:12-14 at {vl(GRAPH_1214)} in RP and at {vl(GRAPH_1214_S)} in the staged SBLGNT (MEASURED): RP has six writing statements, four with one verb form at 2:12-13 and two with another at 2:14 (the tenses are the writer's reading of the forms, INFERRED); the staged SBLGNT divides the verses differently, setting the third address to the children at the head of its 2:14 with the second form and a critical sign (MEASURED; see the disclosure). The {lab(K_VOC, 'eq')} stand in 2:12-14 at {vl(VOC)} in RP and at {vl(VOC_S)} in the staged SBLGNT (MEASURED): one vocative in each writing statement. The {plab(K_EAPA)} stands at {vl(EAPA)} only (MEASURED, the same in the staged SBLGNT): the ground given to the fathers is repeated word for word. RP 2:13 holds {N_STOP_2_13} full stops and RP 2:14 holds {N_STOP_2_14} (MEASURED), and WEB marks paragraphs inside verses at {vl(MID_ALL)} only (MEASURED, orientation only); rows end only at verse ends, so neither is a candidate. Close near: {q('2.14',14,25)}, {stop('2.14')} (EXTRACTED and MEASURED): the young men in whom the word of God remains and who have overcome the evil one end the series; the {lab(K_NIKA)} stand at {vl(NIKA)} and the {lab(K_PONER)} at {vl(PONER)} (MEASURED), so the victory over the evil one closes both lines to the young men (INFERRED). Close far: {q('2.15',0,8)} (EXTRACTED): a verse-initial negative with a second-person plural verb, read as a prohibition (INFERRED), with no connective; no vocative stands in 2:15-17 (the {lab(K_VOC + K_ADELPHOI + K_AGAPETOI, 'eq')}, searched over 2:15-17: {vl(VOC_1517)}, MEASURED); the {lab(K_GRAPH)} stand nowhere in 2:15-20 ({vl(GRAPH_1520)}, MEASURED). Close seam grade B (hard seam 2:14/15): near face A (the address series closes with a full stop in all three, MEASURED); far face B (the prohibition names no addressee of its own and is read as addressed to those just named, INFERRED).""",
[f"{W('2.12','2.14')} I write to you, little children, because your sins are forgiven you; I write to you, fathers; I write to you, young men, because you have overcome the evil one; I have written to you, young men, because you are strong, and the word of God remains in you",
 f"{q('2.12',0,7)} [WARRANT-onset:near] asyndetic writing verb and vocative",
 f"{q('2.11',20,26)} [WARRANT-onset:far] blindness of the one who hates, full stop",
 f"{q('2.13',15,21)} RP's third present-tense address (the staged SBLGNT has it at its 2:14)",
 f"{q('2.14',14,25)} [WARRANT-close:near] the series closed on victory over the evil one, full stop",
 f"{q('2.15',0,8)} [WARRANT-close:far] prohibition with no connective and no vocative"],
f"""One row 2:12-17 ({WW('2.12','2.17')} WEB words, MEASURED), the strategy's orientation unit P04, address and charge. This rival is live: 2:15 names no addressee and can be read as the charge that the address grounds, and the remaining of the word in the young men (2:14) is answered by the one who does God's will remaining for ever (2:17) (the {lab(K_MEN)} over 2:6-2:28 at {vl(MEN_P)}, MEASURED, the same in the staged SBLGNT; INFERRED for the link). Not taken: 2:12-14 is closed by its own form, parallel writing statements each with a vocative and a causal clause, and 2:15-17 turns to prohibition, condition and ground in another form (INFERRED); size is no ground either way. Second rival: two rows 2:12-13 and 2:14 at the change of verb form. Not taken: 2:14 repeats the addressees and the grounds of 2:13 (the repeated ground given to the fathers, MEASURED), so it is the second half of one series (INFERRED).""",
"Address to the readers in three groups, twice, with the grounds of assurance", "address", P04, "medium_low",
f"""Little children, fathers, young men, children; sins forgiven for his name's sake; knowing him who is from the beginning; overcoming the evil one; strong; the word of God remaining (EXTRACTED for the words). The {plab(K_APARCHES)} stands at {vl(APARCHES)} (MEASURED; in the staged SBLGNT at {vl(APARCHES_S)}). The row is short ({WW('2.12','2.14')} WEB words, MEASURED), and size is no ground. Confidence @CONF@ because the close seam has a live conventional rival (one row 2:12-17), though the onset is graded A.""")

# ================= W1-5  2:15-17 =================
emit(("2.15", "2.17"),
f"""Onset near: {q('2.15',0,8)} (EXTRACTED). Onset far: {q('2.14',14,25)}, {stop('2.14')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('2.15',9,21)} (EXTRACTED): a conditional; {q('2.16',0,5)} ... {q('2.16',20,29)} (EXTRACTED): a ground clause; RP ends 2:15 with a full stop and opens 2:16 with a capital, the staged SBLGNT ends 2:15 with a raised point and opens 2:16 lower-case (MEASURED, disclosure only); WEB ends 2:15 with a full stop and opens 2:16 with For (MEASURED). The three things in the world: {q('2.16',6,19)} (EXTRACTED). The {lab(K_KOSM)} stands in 1:1-2:27 at {vl(KOSM_P)} only (MEASURED, the same in the staged SBLGNT): six times in 2:15-17. The {lab(K_EPITHYM)} stands at {vl(EPITHYM)} only (MEASURED, the same in the staged SBLGNT). Close near: {q('2.17',0,7)}; {q('2.17',8,18)}, {stop('2.17')} (EXTRACTED and MEASURED): the passing world is set against the one who does the will of God and remains for ever. Close far: {q('2.18',0,3)} (EXTRACTED): a vocative and a new subject, the last hour, with no connective; the {plab(K_ESCH)} stands at {vl(ESCH)} only (MEASURED, the same in the staged SBLGNT), and the {lab(K_ANTICHR)} at {vl(ANTICHR)} (MEASURED, the same in the staged SBLGNT): the antichrist words begin at 2:18. Close seam grade A (hard seam 2:17/18): near face A (the antithesis closed on remaining for ever, full stop in all three, MEASURED); far face A (vocative, no connective, new subject; MEASURED for the head word, INFERRED for the reading).""",
[f"{W('2.15','2.17')} don't love the world or the things that are in the world; the lust of the flesh, the lust of the eyes, and the pride of life; the world is passing away with its lusts, but he who does God's will remains forever",
 f"{q('2.15',0,8)} [WARRANT-onset:near] prohibition, no connective",
 f"{q('2.14',14,25)} [WARRANT-onset:far] the address series closed, full stop",
 f"{q('2.17',8,18)} [WARRANT-close:near] remaining for ever, full stop",
 f"{q('2.18',0,3)} [WARRANT-close:far] vocative and the last hour"],
f"""One row 2:12-17 ({WW('2.12','2.17')} WEB words, MEASURED), argued in the previous row; live there and not taken (INFERRED). Second rival: join 2:15-17 to 2:18-27 ({WW('2.15','2.27')} WEB words, MEASURED), reading the passing world and the last hour as one eschatological subject. Not taken: 2:18 opens with a vocative and no connective and turns to the antichrists who went out (MEASURED for the head word and the antichrist words, INFERRED for the reading), and 2:17 closes the prohibition's ground on remaining for ever.""",
"Prohibition of love for the world, with its ground and the contrast of passing and remaining", "exhortation", P04, "medium_low",
f"""Loving the world; the love of the Father; the lust of the flesh and of the eyes; the pride of life; of the Father or of the world; passing away; doing the will of God; remaining for ever (EXTRACTED for the words). The {lab(K_PARAGETAI, 'eq')} stands at {vl(PARAGETAI)} only (MEASURED): the world passing (2:17) echoes the darkness passing (2:8) (INFERRED). The row is short ({WW('2.15','2.17')} WEB words, MEASURED), and size is no ground. Confidence @CONF@ because the onset seam is graded B on its far face and the row has a live conventional rival (one row 2:12-17).""")

# ================= W1-6  2:18-27 =================
emit(("2.18", "2.27"),
f"""Onset near: {q('2.18',0,3)} (EXTRACTED). Onset far: {q('2.17',8,18)}, {stop('2.17')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row. Inside: {q('2.18',5,15)}; {q('2.18',16,21)} (EXTRACTED): the last hour frames 2:18 (the phrase twice there). {q('2.19',0,7)} (EXTRACTED): the antichrists went out. {q('2.20',0,6)} (EXTRACTED): the readers set against them; the {plab(K_KAIHYM)} stands at {vl(KAIHYM)} (MEASURED) and the {lab(K_HYMEIS, 'eq')} at {vl(HYMEIS)} (MEASURED, the same in the staged SBLGNT): in this row at 2:20, 2:24 and 2:27, so the address to the readers recurs through the row (INFERRED). {q('2.21',0,7)} (EXTRACTED); {q('2.22',0,13)} (EXTRACTED; RP sets a question mark after it, MEASURED) and {q('2.22',14,24)} (EXTRACTED); the {lab(K_ARNE)} stands at {vl(ARNE)} only (MEASURED, the same in the staged SBLGNT). {q('2.23',0,8)} (EXTRACTED): RP 2:23 has {N_W_2_23} words and no second clause, where the staged SBLGNT has a further clause between critical signs and WEB a second sentence (MEASURED: the {lab(K_HOMOLOG)} stands at {vl(HOMOLOG)} in RP and at {vl(HOMOLOG_S)} in the staged SBLGNT). Inner seam 2:23/24 (argued and kept inside): sentence-safe in all three and WEB opens a paragraph at 2:24 (MEASURED, orientation only); 2:24 opens {q('2.24',0,8)} (EXTRACTED), the pronoun of address with an inferential particle (the {lab(K_OUN, 'eq')} at {vl(OUN)} only in RP and at {vl(OUN_S)} in the staged SBLGNT, MEASURED, so the cut is not refused on that particle, method §7). Kept inside: 2:24 draws the consequence of the denial of 2:22-23, since the {lab(K_SONFA, 'eq')} stand in 2:18-27 at {vl(SONFA)} only (MEASURED), and the denial of Son and Father is answered by remaining in Son and Father (INFERRED); near face B, far face B. {q('2.25',0,12)} (EXTRACTED): the {plab(K_ZAI)} stands at {vl(ZAI)} only (MEASURED). Inner seam 2:25/26 (argued and kept inside): sentence-safe in all three and WEB opens a paragraph at 2:26 (MEASURED, orientation only); {q('2.26',0,6)} (EXTRACTED): the {plab(K_TEGRAPSA)} stands at {vl(TEGRAPSA)} only (MEASURED, the same in the staged SBLGNT), read as looking back over the warning (INFERRED), and the {lab(K_PLAN)} at {vl(PLAN)} (MEASURED); 2:27 then returns to the anointing of 2:20: the {lab(K_CHRISMA, 'eq')} stands at {vl(CHRISMA)} only (MEASURED, the same in the staged SBLGNT), an inclusio 2:20/2:27 (INFERRED). The {lab(K_DIDASK)} stand at {vl(DIDASK)} only (MEASURED). Close near: {q('2.27',0,10)} ... {q('2.27',35,41)}, {stop('2.27')} (EXTRACTED and MEASURED): the anointing's teaching closes on remaining in him; the {plab(K_MENEITE)} stands at {vl(MENEITE)} only in RP and at {vl(MENEITE_S)} in the staged SBLGNT, which reads at 2:27 the same words as RP 2:28 (the {plab(K_MENETE)} at {vl(MENETE)} in RP and at {vl(MENETE_S)} in the staged SBLGNT, MEASURED; see the disclosure). Close far: {q('2.28',0,5)} (EXTRACTED), then {q('2.28',6,19)} (EXTRACTED): his appearing and his coming, and the readers' boldness; the {plab(K_KAINYN)} stands at {vl(KAINYN)} (MEASURED), and the vocative form teknia at 2:28 as at 2:1 and 2:12 (census in W1-2, MEASURED). Close seam grade B (hard seam 2:27/28): near face A (the anointing inclusio closed with a full stop in all three, MEASURED for the marks, INFERRED for the inclusio); far face C (2:28 repeats remaining in him from the end of 2:27, and its opening 'and now' is read as drawing a consequence from 2:27, so the onset points back, INFERRED; the vocative is an onset device and the appearing and coming are new, INFERRED).""",
[f"{W('2.18','2.27')} little children, these are the end times; many antichrists have arisen; they went out from us; you have an anointing from the Holy One; who is the liar but he who denies that Jesus is the Christ; let that remain in you which you heard from the beginning; this is the promise; these things I have written to you concerning those who would lead you astray; the anointing which you received from him remains in you",
 f"{q('2.18',0,3)} [WARRANT-onset:near] vocative and the last hour",
 f"{q('2.17',8,18)} [WARRANT-onset:far] remaining for ever, full stop",
 f"{q('2.20',0,6)} the anointing named; inclusio with 2:27",
 f"{q('2.24',0,8)} inner onset with the inferential particle (RP only), kept inside",
 f"{q('2.26',0,5)} retrospective writing formula, kept inside",
 f"{q('2.27',35,41)} [WARRANT-close:near] remaining in him, full stop",
 f"{q('2.28',0,5)} [WARRANT-close:far] and now, vocative, remaining in him resumed"],
f"""One row 2:18-28 ({WW('2.18','2.28')} WEB words, MEASURED), carrying 2:28 as the close of the warning. This rival is live: 2:28 repeats remaining in him from 2:27, the staged SBLGNT reads the same words at the end of 2:27 and at 2:28 (MEASURED), and the opening 'and now' can be read as the conclusion of 2:18-27 (INFERRED). Not taken: 2:28 brings his appearing and coming and the readers' boldness, and 2:29 begins righteousness and birth from him, which run into 3:1-10 (INFERRED); the vocative form at 2:28 is the one that heads units at 2:1 and 2:12 (MEASURED for the places, INFERRED for its force), and the anointing inclusio closes at 2:27 (INFERRED). The end at 2:27 is also the writer-part boundary set by the strategy; this row argues it on the text, and the rival is not refused on the secondary edition's reading (method §7). Second rival: two rows 2:18-23 ({WW('2.18','2.23')} WEB words) and 2:24-27 ({WW('2.24','2.27')} WEB words) (MEASURED), at the WEB paragraph start 2:24. Not taken: the anointing of 2:20 returns at 2:27, and 2:24 draws its consequence from the denial of 2:22-23 (INFERRED). Size is no ground: the row has {WW('2.18','2.27')} WEB words (MEASURED).""",
"Warning about the antichrists who went out, the denial of the Son, and the anointing that teaches", "argument", P05, "medium_low",
f"""Last hour; antichrist and antichrists; going out from us; the anointing from the Holy One; knowing the truth; the liar; denying the Father and the Son; what you heard from the beginning remaining; the promise of eternal life; those who lead astray; the anointing teaching all things (EXTRACTED for the words). The {lab(K_MEN)} stand over 2:6-2:28 at {vl(MEN_P)} (MEASURED, the same in the staged SBLGNT): {N_MEN_19_27} times in 2:19-27, three of them at 2:24, so remaining is the row's word (INFERRED). The {lab(K_PSEU)} stands in 1:1-2:27 at {vl(PSEU_P)} (MEASURED). The {plab(K_APARCHES)} stands at {vl(APARCHES)} (MEASURED). The {lab(K_EPANG)} stand at {vl(EPANG)} only (MEASURED). Confidence @CONF@ because the close seam is graded C on its far face with a live rival (2:18-28), and two inner sentence-safe breaks with WEB paragraph starts (2:24, 2:26) stand inside the row.""")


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
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 27)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:27 exactly once in order")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:27 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()

