#!/usr/bin/env python3
"""Writer W1 build: 2 Peter 1:1-3:18 (T749, lean process v1, one writer part). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index (q = RP,
s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from the
exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/1Pet/writer/W2_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"2Pet_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:2Pet.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:2Pet.{r} {sl(SBL, r, a, b)}"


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


BK0, BK1 = "1.1", "3.18"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "1.1", "3.18"     # this writer part (the whole book)
assert KEYS[0] == (1, 1) and KEYS[-1] == (3, 18) and len(KEYS) == 61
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







# ---- full stops and question marks, asserted ----
RP_STOPS = stops(RP, BK0, BK1)
assert RP_STOPS == [(1, 4), (1, 7), (1, 8), (1, 9), (1, 11), (1, 12), (1, 14), (1, 15), (1, 16), (1, 18), (1, 20), (1, 21), (2, 1), (2, 2), (2, 3),
                    (2, 10), (2, 11), (2, 16), (2, 17), (2, 19), (2, 20), (2, 21), (2, 22), (3, 4), (3, 7), (3, 8), (3, 9), (3, 10), (3, 13), (3, 14),
                    (3, 16), (3, 17), (3, 18)], RP_STOPS
RP_QM = [k for k in KEYS if QM in RP[k]]; assert RP_QM == [(3, 4), (3, 12)], RP_QM
SBL_QM = [k for k in KEYS if QM in SBL[k]]; assert SBL_QM == [(3, 4)], SBL_QM
CLOSES = ["1.11", "1.15", "1.21", "2.11", "2.16", "2.22", "3.7", "3.13", "3.18"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
# 1:2/3: RP raised point, SBLGNT full stop, WEB comma; RP 1:3 opens lower-case, SBLGNT capital
assert ends(RP, "1.1", "·") and ends(RP, "1.2", "·") and ends(SBL, "1.2", ".") and WEB[(1, 2)].rstrip().endswith(",") and ends(RP, "1.3", "·")
assert norm(RP[(1, 3)].split()[0]) == norm(SBL[(1, 3)].split()[0]) == "ωσ" and RP[(1, 3)][0].islower() and SBL[(1, 3)][0].isupper()
# 1:4/5: a full stop in all three
assert ends(RP, "1.4", ".") and ends(SBL, "1.4", ".") and WEB[(1, 4)].rstrip().endswith(".")
RP_STOPS_1_1_3 = stops(RP, "1.1", "1.3"); assert RP_STOPS_1_1_3 == []
RP_STOPS_1_5_7 = stops(RP, "1.5", "1.7"); assert RP_STOPS_1_5_7 == [(1, 7)]
assert ends(RP, "1.10", "·") and ends(SBL, "1.10", "·")
# 1:12-15: RP raised point at 1:13 end, full stop at 1:14 (SBLGNT comma at 1:13, raised point at 1:14)
assert ends(RP, "1.13", "·") and ends(RP, "1.14", ".") and ends(SBL, "1.14", "·")
# 1:16-21
assert ends(RP, "1.17", "·") and ends(SBL, "1.17", "—") and ends(RP, "1.18", ".") and ends(SBL, "1.18", ".") and ends(RP, "1.19", "·")
assert ends(RP, "1.20", ".") and ends(SBL, "1.20", ",")
# 2:1-11: the conditional period 2:4-10a
assert ends(RP, "2.3", ".") and ends(SBL, "2.3", ".") and WEB[(2, 3)].rstrip().endswith(".")
RP_STOPS_2_4_9 = stops(RP, "2.4", "2.9"); assert RP_STOPS_2_4_9 == []
SBL_STOPS_2_4_9 = stops(SBL, "2.4", "2.9"); assert SBL_STOPS_2_4_9 == []
N_STOP_2_10 = RP[(2, 10)].count("."); assert N_STOP_2_10 == 1 and SBL[(2, 10)].count(".") == 1
assert norm(RP[(2, 10)].split()[11]) == norm(SBL[(2, 10)].split()[11]) == "καταφρονουντασ" and RP[(2, 10)].split()[11].endswith(".") and SBL[(2, 10)].split()[11].endswith(".")
N_W_2_10 = len(RP[(2, 10)].split()); assert N_W_2_10 == 18
assert ends(RP, "2.9", "·") and ends(SBL, "2.9", ",") and ends(RP, "2.10", "·") and ends(SBL, "2.10", ",")
assert WEB[(2, 9)].rstrip().endswith(",") and WEB[(2, 10)].rstrip().endswith(",") and WEB[(2, 10)].count(".") == 1
# 2:12-16: one RP sentence
RP_STOPS_2_12_16 = stops(RP, "2.12", "2.16"); assert RP_STOPS_2_12_16 == [(2, 16)]
SBL_STOPS_2_12_16 = stops(SBL, "2.12", "2.16"); assert SBL_STOPS_2_12_16 == [(2, 16)]
assert RP[(2, 16)].count(".") == 1
# 2:17-22
assert ends(RP, "2.19", ".") and ends(SBL, "2.19", ".") and WEB[(2, 19)].rstrip().endswith(".")
# 3:1-7: one RP sentence 3:1-4 (question inside 3:4), then 3:4b, then 3:5-7
RP_STOPS_3_1_7 = stops(RP, "3.1", "3.7"); assert RP_STOPS_3_1_7 == [(3, 4), (3, 7)]
assert RP[(3, 4)].split()[8].endswith(QM) and RP[(3, 4)].count(".") == 1
assert ends(RP, "3.2", "·") and ends(SBL, "3.2", ",") and WEB[(3, 2)].rstrip().endswith(",")
# 3:8-13
assert ends(RP, "3.10", ".") and ends(SBL, "3.10", ".") and WEB[(3, 10)].rstrip().endswith(".")
assert ends(RP, "3.12", QM) and ends(SBL, "3.12", "·") and WEB[(3, 12)].rstrip().endswith("?")
# 3:14-18
assert ends(RP, "3.14", ".") and ends(SBL, "3.14", ",") and ends(RP, "3.16", ".") and ends(SBL, "3.16", ".") and ends(SBL, "3.17", ",")
N_STOP_3_18 = RP[(3, 18)].count("."); assert N_STOP_3_18 == 3

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_AGAPETOI = ("αγαπητοι",); AGAPETOI = hits(K_AGAPETOI, BK0, BK1, "eq"); assert AGAPETOI == [(3, 1), (3, 8), (3, 14), (3, 17)]
AGAPETOI_S = hits(K_AGAPETOI, BK0, BK1, "eq", SBL); assert AGAPETOI_S == AGAPETOI
K_MNE = ("υπομιμν", "υπομνησ", "μνημ", "μνησθ"); MNE = hits(K_MNE, BK0, BK1); assert MNE == [(1, 12), (1, 13), (1, 15), (3, 1), (3, 2)]
MNE_S = hits(K_MNE, BK0, BK1, wit=SBL); assert MNE_S == MNE
K_SPOUD = ("σπουδ",); SPOUD = hits(K_SPOUD, BK0, BK1); assert SPOUD == [(1, 5), (1, 10), (1, 15), (3, 14)]
K_DIO = ("διο",); DIO = hits(K_DIO, BK0, BK1, "eq"); assert DIO == [(1, 10), (1, 12), (3, 14)]
DIO_S = hits(K_DIO, BK0, BK1, "eq", SBL); assert DIO_S == DIO
K_ADELPHOI = ("αδελφοι",); ADELPHOI = hits(K_ADELPHOI, BK0, BK1, "eq"); assert ADELPHOI == [(1, 10)]
K_SG = ("αμελησω", "ηγουμαι", "σπουδασω"); SG = hits(K_SG, BK0, BK1, "eq"); assert SG == [(1, 12), (1, 13), (1, 15)]
SG_S = hits(K_SG, BK0, BK1, "eq", SBL); assert SG_S == [(1, 13), (1, 15)]
K_PL = ("εγνωρισαμεν", "ηκουσαμεν", "εχομεν"); PL = hits(K_PL, BK0, BK1, "eq"); assert PL == [(1, 16), (1, 18), (1, 19)]
PL_S = hits(K_PL, BK0, BK1, "eq", SBL); assert PL_S == PL
K_PROPH = ("προφητ", "ψευδοπροφητ"); PROPH = hits(K_PROPH, BK0, BK1); assert PROPH == [(1, 19), (1, 20), (1, 21), (2, 1), (2, 16), (3, 2)]
K_TOUTO = ("τουτο", "πρωτον", "γινωσκοντεσ"); TOUTO = phrase(BK0, BK1, K_TOUTO); assert TOUTO == [(1, 20), (3, 3)]
TOUTO_S = phrase(BK0, BK1, K_TOUTO, SBL); assert TOUTO_S == TOUTO
K_KRI = ("κρι",); KRI = hits(K_KRI, BK0, BK1); assert KRI == [(2, 3), (2, 4), (2, 9), (2, 11), (3, 7)]
KRI_S = hits(K_KRI, BK0, BK1, wit=SBL); assert KRI_S == KRI
K_APOL = ("απωλ",); APOL = hits(K_APOL, BK0, BK1); assert APOL == [(2, 1), (2, 1), (2, 3), (3, 6), (3, 7), (3, 16)]
K_TER = ("τηρ", "τετηρ"); TER = hits(K_TER, BK0, BK1); assert TER == [(2, 4), (2, 9), (2, 17), (3, 7)]
TER_S = hits(K_TER, BK0, BK1, wit=SBL); assert TER_S == TER
K_EIGAR = ("ει", "γαρ"); EIGAR = phrase(BK0, BK1, K_EIGAR); assert EIGAR == [(2, 4), (2, 20)]
K_HOUTOI = ("ουτοι",); HOUTOI = hits(K_HOUTOI, BK0, BK1, "eq"); assert HOUTOI == [(2, 12), (2, 17)]
HOUTOI_S = hits(K_HOUTOI, BK0, BK1, "eq", SBL); assert HOUTOI_S == HOUTOI
K_BLASPH = ("βλασφημ",); BLASPH = hits(K_BLASPH, BK0, BK1); assert BLASPH == [(2, 2), (2, 10), (2, 11), (2, 12)]
BLASPH_S = hits(K_BLASPH, BK0, BK1, wit=SBL); assert BLASPH_S == BLASPH
K_TOLM = ("τολμητ",); TOLM = hits(K_TOLM, BK0, BK1); assert TOLM == [(2, 10)]
K_MISTHAD = ("μισθον", "αδικιασ"); MISTHAD = phrase(BK0, BK1, K_MISTHAD); assert MISTHAD == [(2, 13), (2, 15)]
MISTHAD_S = phrase(BK0, BK1, K_MISTHAD, SBL); assert MISTHAD_S == MISTHAD
K_DELEAZ = ("δελεαζ",); DELEAZ = hits(K_DELEAZ, BK0, BK1); assert DELEAZ == [(2, 14), (2, 18)]
DELEAZ_S = hits(K_DELEAZ, BK0, BK1, wit=SBL); assert DELEAZ_S == DELEAZ
K_HODO = ("οδον", "οδω", "οδοσ"); HODO = hits(K_HODO, BK0, BK1, "eq"); assert HODO == [(2, 2), (2, 15), (2, 15), (2, 21)]
K_EPISTR = ("επιστρεψ",); EPISTR = hits(K_EPISTR, BK0, BK1); assert EPISTR == [(2, 21), (2, 22)]
EPISTR_S = hits(K_EPISTR, BK0, BK1, wit=SBL); assert EPISTR_S == [(2, 22)]
K_APOPHYG = ("αποφυγ", "αποφευγ"); APOPHYG = hits(K_APOPHYG, BK0, BK1); assert APOPHYG == [(1, 4), (2, 18), (2, 20)]
K_LANTH = ("λανθαν",); LANTH = hits(K_LANTH, BK0, BK1); assert LANTH == [(3, 5), (3, 8)]
LANTH_S = hits(K_LANTH, BK0, BK1, wit=SBL); assert LANTH_S == LANTH
K_EPANG = ("επαγγελ",); EPANG = hits(K_EPANG, BK0, BK1); assert EPANG == [(1, 4), (2, 19), (3, 4), (3, 9), (3, 13)]
EPANG_S = hits(K_EPANG, BK0, BK1, wit=SBL); assert EPANG_S == EPANG
K_LY = ("λυθησ", "λυομεν"); LY = hits(K_LY, BK0, BK1); assert LY == [(3, 10), (3, 11), (3, 12)]
LY_S = hits(K_LY, BK0, BK1, wit=SBL); assert LY_S == LY
K_OUN = ("ουν",); OUN = hits(K_OUN, BK0, BK1, "eq"); assert OUN == [(3, 11), (3, 17)]
OUN_S = hits(K_OUN, BK0, BK1, "eq", SBL); assert OUN_S == [(3, 17)]
K_PROSDOK = ("προσδοκ",); PROSDOK = hits(K_PROSDOK, BK0, BK1); assert PROSDOK == [(3, 12), (3, 13), (3, 14)]
PROSDOK_S = hits(K_PROSDOK, BK0, BK1, wit=SBL); assert PROSDOK_S == PROSDOK
K_OURAN = ("ουραν",); OURAN = hits(K_OURAN, BK0, BK1); assert OURAN == [(1, 18), (3, 5), (3, 7), (3, 10), (3, 12), (3, 13)]
K_HYDAT = ("υδατ",); HYDAT = hits(K_HYDAT, BK0, BK1); assert HYDAT == [(3, 5), (3, 5), (3, 6)]
K_LOGO = ("λογω",); LOGO = hits(K_LOGO, BK0, BK1, "eq"); assert LOGO == [(3, 5), (3, 7)]
K_PAROUS = ("παρουσ",); PAROUS = hits(K_PAROUS, BK0, BK1); assert PAROUS == [(1, 12), (1, 16), (3, 4), (3, 12)]
K_EPICHOR = ("επιχορηγ",); EPICHOR = hits(K_EPICHOR, BK0, BK1); assert EPICHOR == [(1, 5), (1, 11)]
EPICHOR_S = hits(K_EPICHOR, BK0, BK1, wit=SBL); assert EPICHOR_S == EPICHOR
K_AUTOTOUTO = ("αυτο", "τουτο"); AUTOTOUTO = phrase(BK0, BK1, K_AUTOTOUTO); assert AUTOTOUTO == [(1, 5)]
K_EPIGN = ("επιγν", "επεγν"); EPIGN = hits(K_EPIGN, BK0, BK1); assert EPIGN == [(1, 2), (1, 3), (1, 8), (2, 20), (2, 21), (2, 21)]
K_KYSOTER = ("κυριου", "ημων", "και", "σωτηροσ", "ιησου", "χριστου"); KYSOTER = phrase(BK0, BK1, K_KYSOTER); assert KYSOTER == [(1, 11), (3, 18)]
KYSOTER_S = phrase(BK0, BK1, K_KYSOTER, SBL); assert KYSOTER_S == KYSOTER
K_STERIG = ("στηριγ", "εστηριγ", "αστηρικτ"); STERIG = hits(K_STERIG, BK0, BK1); assert STERIG == [(1, 12), (2, 14), (3, 16), (3, 17)]
STERIG_S = hits(K_STERIG, BK0, BK1, wit=SBL); assert STERIG_S == STERIG
K_ATHESM = ("αθεσμ",); ATHESM = hits(K_ATHESM, BK0, BK1); assert ATHESM == [(2, 7), (3, 17)]
K_MAKROTH = ("μακροθυμ",); MAKROTH = hits(K_MAKROTH, BK0, BK1); assert MAKROTH == [(3, 9), (3, 15)]
K_GNOS = ("γνωσ",); GNOS = hits(K_GNOS, BK0, BK1); assert GNOS == [(1, 5), (1, 6), (3, 18)]
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(3, 18)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == [(3, 18)] and SBL[(3, 18)].split()[-1][0] == "⸀"
K_GAR = ("γαρ",); GAR_2_17_22 = hits(K_GAR, "2.17", "2.22"); assert GAR_2_17_22 == [(2, 18), (2, 19), (2, 20), (2, 21)]
GAR_1_16_21 = hits(K_GAR, "1.16", "1.21"); assert GAR_1_16_21 == [(1, 16), (1, 17), (1, 21)]
GAR_3_8_18 = hits(K_GAR, "3.8", "3.18"); assert GAR_3_8_18 == []

# ---- head words, asserted ----
assert first_word((1, 5)) == "και" and first_word((1, 8)) == "ταυτα" and first_word((1, 10)) == "διο" and first_word((1, 11)) == "ουτωσ"
assert first_word((1, 12)) == "διο" and first_word((1, 16)) == "ου" and norm(RP[(1, 16)].split()[1]) == "γαρ" and first_word((1, 19)) == "και"
assert first_word((2, 1)) == "εγενοντο" and first_word((2, 4)) == "ει" and first_word((2, 9)) == "οιδεν" and first_word((2, 12)) == "ουτοι"
assert first_word((2, 17)) == "ουτοι" and norm(RP[(2, 17)].split()[1]) == "εισιν" and first_word((2, 22)) == "συμβεβηκεν"
assert norm(SBL[(2, 22)].split()[1]) == "αυτοισ"   # the staged SBLGNT has no de at 2:22
assert first_word((3, 1)) == "ταυτην" and first_word((3, 8)) == "εν" and first_word((3, 11)) == "τουτων" and first_word((3, 14)) == "διο"
assert first_word((3, 17)) == "υμεισ" and norm(SBL[(3, 11)].split()[1]) == "ουτωσ"
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]
assert WEB_QUOTE == [(1, 17), (2, 22), (3, 4)], WEB_QUOTE
assert "“" in WEB[(1, 17)] and "”" in WEB[(1, 17)] and WEB[(2, 22)].count("“") == 2 and "“" in WEB[(3, 4)] and "”" in WEB[(3, 4)]

WEB_SPANS = [("1.1", "1.11"), ("1.1", "1.2"), ("1.1", "1.4"), ("1.3", "1.11"), ("1.5", "1.11"), ("1.12", "1.15"), ("1.16", "1.21"),
             ("1.12", "1.21"), ("1.16", "1.18"), ("1.19", "1.21"), ("1.19", "2.3"), ("2.1", "2.3"), ("2.4", "2.11"), ("2.1", "2.11"),
             ("2.12", "2.16"), ("2.17", "2.22"), ("2.12", "2.22"), ("2.17", "2.19"), ("2.20", "2.22"), ("3.1", "3.7"), ("3.8", "3.13"),
             ("3.1", "3.13"), ("3.8", "3.10"), ("3.11", "3.18"), ("3.14", "3.18"), ("3.14", "3.16"), ("3.17", "3.18"), ("3.8", "3.18")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {('1.1', '1.11'): 248, ('1.1', '1.2'): 47, ('1.1', '1.4'): 114, ('1.3', '1.11'): 201, ('1.5', '1.11'): 134,
                     ('1.12', '1.15'): 82, ('1.16', '1.21'): 150, ('1.12', '1.21'): 232, ('1.16', '1.18'): 79, ('1.19', '1.21'): 71,
                     ('1.19', '2.3'): 148, ('2.1', '2.3'): 77, ('2.4', '2.11'): 191, ('2.1', '2.11'): 268, ('2.12', '2.16'): 125,
                     ('2.17', '2.22'): 170, ('2.12', '2.22'): 295, ('2.17', '2.19'): 69, ('2.20', '2.22'): 101, ('3.1', '3.7'): 170,
                     ('3.8', '3.13'): 174, ('3.1', '3.13'): 344, ('3.8', '3.10'): 104, ('3.11', '3.18'): 208, ('3.14', '3.18'): 138,
                     ('3.14', '3.16'): 90, ('3.17', '3.18'): 48, ('3.8', '3.18'): 312}, WEB_WORDS
WEB_END_1_2 = web_ends("1.1", "1.3"); assert WEB_END_1_2 == []
WEB_END_2_4_10 = web_ends("2.4", "2.10"); assert WEB_END_2_4_10 == []
WEB_END_2_12_16 = web_ends("2.12", "2.16"); assert WEB_END_2_12_16 == [(2, 14), (2, 16)]


# ---- WEB paragraph starts ----
PARA = set(); MID = set(); ch = None; flag = False; last_v = None
for line in (SRC / "2Pet_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 2 PETER (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m: last_v = int(m.group(1))
    if m and flag: PARA.add((ch, last_v)); flag = False
    elif flag and line.strip(): MID.add((ch, last_v)); flag = False
assert flag is False and MID == set(), MID
PARA_ALL = sorted(PARA)
assert PARA_ALL == [(1, 1), (1, 12), (1, 16), (1, 19), (2, 1), (2, 4), (2, 17), (2, 20), (3, 1), (3, 8), (3, 14)], PARA_ALL


K_PHTHOR = ("φθορ", "καταφθαρ"); PHTHOR = hits(K_PHTHOR, BK0, BK1); assert PHTHOR == [(1, 4), (2, 12), (2, 12), (2, 12), (2, 19)]
PHTHOR_S = hits(K_PHTHOR, BK0, BK1, wit=SBL); assert PHTHOR_S == [(1, 4), (2, 12), (2, 12), (2, 19)]


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:2Pet.{r} {sl(RP, r, a, b)} against sbl:2Pet.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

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
    return f"rp:2Pet.{r} {sl(RP, r, a, b)} against sbl:2Pet.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 2:1 (2); WEB word counts are whitespace tokens of 2Pet_web.txt; no morphology layer stands"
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
              + (", ".join(f"2Pet.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 2Pet_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 2Pet.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "2Pet", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"2Pet.{a}-2Pet.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})










P0102 = "P01-P02 (Opening; growth in virtue, 1:1-11)"
P03 = "P03 (Peter's reminder, the transfiguration and the prophetic word, 1:12-21)"
P04 = "P04 (False teachers: their coming and judgment; their character, 2:1-22)"
P05 = "P05 (The day of the Lord and the scoffers, 3:1-13)"
P06 = "P06 (Closing exhortation and doxology, 3:14-18)"
W = lambda a, b: f"web:2Pet.{a}-2Pet.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W1-1  1:1-11 =================
emit(("1.1", "1.11"),
f"""Onset near: {q('1.1',0,6)} (EXTRACTED): the sender formula that opens the book; there is no far face (book start). Onset seam grade A. Inner seam 1:2/3, argued and kept inside: RP ends 1:1 and 1:2 with a raised point and runs on with the lower-case {q('1.3',0,6)} ... {q('1.3',12,12)} (EXTRACTED); RP has no full stop in 1:1-3 ({vl(RP_STOPS_1_1_3)}, MEASURED) and WEB ends 1:2 with a comma and has no sentence end at a verse end in 1:1-3 ({vl(WEB_END_1_2)}, MEASURED). The staged SBLGNT ends 1:2 with a full stop and opens 1:3 with a capital (MEASURED, disclosure only; method §7: argument runs on the primary). A row ending at 1:2 would cut an RP sentence and a WEB sentence, so the greeting is held with what follows (INFERRED). Inner seam 1:4/5, argued and kept inside: RP, the staged SBLGNT and WEB all end 1:4 with a full stop (MEASURED), but 1:5 opens {q('1.5',0,6)} (EXTRACTED): the {plab(K_AUTOTOUTO)} stands at {vl(AUTOTOUTO)} only (MEASURED) and is read as 'for this very reason', pointing back to the gifts of 1:3-4 (INFERRED); near face C, far face B. The chain {q('1.5',7,13)} ... {q('1.7',6,11)} (EXTRACTED) closes with a full stop in RP (MEASURED; the staged SBLGNT has a raised point there). The {lab(K_EPICHOR)} stands at {vl(EPICHOR)} only (MEASURED, the same in the staged SBLGNT): the supplying asked of the readers in 1:5 is answered by the entrance richly supplied to them in 1:11, which the writer reads as an inclusio closing 1:5-11 (INFERRED). Then {q('1.8',0,5)} and {q('1.9',0,4)} (EXTRACTED) ground the command, and {q('1.10',0,3)} (EXTRACTED) draws the inference with a vocative; the {lab(K_ADELPHOI, 'eq')} stands at {vl(ADELPHOI)} only (MEASURED). Close near: {q('1.11',0,10)} ... {q('1.11',11,17)}, {stop('1.11')} (EXTRACTED and MEASURED): the entrance into the eternal kingdom ends the exhortation on its goal; the {plab(K_KYSOTER)} stands at {vl(KYSOTER)} only (MEASURED, the same in the staged SBLGNT), so the title that closes this row also closes the book (INFERRED). Close far: {q('1.12',0,7)} (EXTRACTED): the {lab(K_DIO, 'eq')} stands at {vl(DIO)} only (MEASURED); the verb is read as a first-person singular future (INFERRED from the ending), so the writer turns from the readers' duty to his own task of reminding. Close seam grade B (hard seam 1:11/12): near face A (a closed clause with a full stop in all three, MEASURED, ending on the goal of the exhortation); far face B (the inferential head word and the phrase about these things point back to 1:3-11, INFERRED).""",
[f"{W('1.1','1.11')} Simon Peter, a servant and apostle; grace and peace multiplied in the knowledge of God; his divine power has granted all things for life and godliness; for this very cause supply virtue upon virtue; be diligent to make your calling and election sure; richly supplied with the entrance into the eternal Kingdom",
 f"{q('1.1',0,6)} [WARRANT-onset:near] sender formula at book start",
 f"{q('1.3',0,6)} RP lower-case continuation after the raised point of 1:2; inner seam kept inside",
 f"{q('1.5',0,6)} inner onset pointing back to 1:3-4, kept inside",
 f"{q('1.11',0,4)} [WARRANT-close:near] the supplying of 1:5 answered, full stop",
 f"{q('1.12',0,7)} [WARRANT-close:far] inferential head word, the writer's own reminding"],
f"""Two rows, 1:1-2 ({WW('1.1','1.2')} WEB words) and 1:3-11 ({WW('1.3','1.11')} WEB words) (MEASURED): the conventional division of a letter opening and the strategy's orientation units P01 and P02. This rival is live: the staged SBLGNT ends 1:2 with a full stop and opens 1:3 with a capital (MEASURED, disclosure only), and the greeting is complete in sense at 1:2 (INFERRED). Not taken (MEASURED for the marks, INFERRED for the reading): the primary RP has a raised point at 1:2 and runs on with lower-case words at 1:3, and WEB ends 1:2 with a comma, so the cut would fall inside an RP sentence and inside a WEB sentence; the method lets no seam rest on the secondary edition (§7). Second rival: 1:1-4 ({WW('1.1','1.4')} WEB words) and 1:5-11 ({WW('1.5','1.11')} WEB words) (MEASURED), sentence-safe in all three. Not taken: it parts the gifts of 1:3-4 from the exhortation that 1:5 draws from them, and leaves 1:3-4 as a tail of the greeting (INFERRED). Size is no ground either way: the row is {WW('1.1','1.11')} WEB words, above the 100-170 band (MEASURED), and method §4 forbids a size-only seam.""",
"Letter prescript and opening exhortation (gift, chain of virtues, goal)", "letter_opening", P0102, "medium_low",
f"""Prescript (sender, recipients, greeting); divine power and precious promises; partakers of the divine nature; a chain of virtues 1:5-7 ending on love; ground clauses with gar; calling and election; entrance into the eternal kingdom (EXTRACTED for the words). The {lab(K_EPIGN)} stands at {vl(EPIGN)} (MEASURED): knowledge words stand three times in this row, at 1:2, 1:3 and 1:8 (INFERRED that they frame the gift and its fruit). The {lab(K_SPOUD)} stands at {vl(SPOUD)} (MEASURED): diligence words stand at 1:5 and 1:10 in this row and return at 1:15 and 3:14. Confidence @CONF@ because the row joins the prescript to the body against a live conventional rival that the secondary edition's punctuation supports, and its inner seam 1:4/5 is sentence-safe in all three.""")

# ================= W1-2  1:12-15 =================
emit(("1.12", "1.15"),
f"""Onset near: {q('1.12',0,7)} (EXTRACTED): an inferential head word and a verb read as first-person singular future (INFERRED from the ending); the {lab(K_SG, 'eq')} stands at {vl(SG)} only (MEASURED; in the staged SBLGNT at {vl(SG_S)}, where 1:12 reads another verb, see the disclosure below), so the writer's first-person singular resolves stand in this row (INFERRED). Onset far: {q('1.11',0,6)}, {stop('1.11')} (EXTRACTED and MEASURED). Onset seam grade B (hard seam 1:11/12): near face B (the head word and {q('1.12',6,7)} point back to 1:3-11, INFERRED), far face A (a closed clause on the goal, full stop in all three). Inside: {q('1.13',0,2)} ... {q('1.13',10,13)}; {q('1.14',0,8)} (EXTRACTED): the tent and its putting off, read as the testament motif (INFERRED). The {lab(K_MNE)} stands at {vl(MNE)} only (MEASURED, the same in the staged SBLGNT): the reminder words stand at 1:12, 1:13 and 1:15 in this row and nowhere else until 3:1-2, so they bind 1:12-15 together (INFERRED). Close near: {q('1.15',0,13)}, {stop('1.15')} (EXTRACTED and MEASURED): the third reminder word closes the resolve. Close far: {q('1.16',0,6)} (EXTRACTED): a negated ground clause with gar; the {lab(K_PL, 'eq')} stands at {vl(PL)} only (MEASURED, the same in the staged SBLGNT): the verbs read as first-person plural (INFERRED from the endings) begin at 1:16, after the singular resolves of this row. Close seam grade B (hard seam 1:15/16): near face A (the resolve closed with a full stop in all three, the reminder cluster ends); far face B (gar ties the apostolic testimony to the reminder as its ground, INFERRED).""",
[f"{W('1.12','1.15')} I will not be negligent to remind you; as long as I am in this tent; the putting off of my tent comes swiftly; I will make every effort that you may remember these things after my departure",
 f"{q('1.12',0,7)} [WARRANT-onset:near] inferential head word and the writer's resolve",
 f"{q('1.11',0,4)} [WARRANT-onset:far] the exhortation closed on its goal, full stop",
 f"{q('1.15',0,13)} [WARRANT-close:near] third reminder word, full stop",
 f"{q('1.16',0,6)} [WARRANT-close:far] gar clause, first-person plural testimony begins"],
f"""One row 1:12-21 ({WW('1.12','1.21')} WEB words, MEASURED). This rival is live: 1:16 opens with gar and grounds the reminder of 1:12-15 in what the apostles saw (INFERRED), and 1:12-21 is often read as one testament with its defence. Not taken: the speaker changes from the singular of 1:12-15 to the plural of 1:16-19 (the verb forms named in the rationale, MEASURED; their person INFERRED from the endings), and the subject changes from the writer's reminding before his departure to the eyewitness of the transfiguration and the prophetic word (INFERRED). Second rival: join 1:12-15 to 1:1-11 because of its inferential head word. Not taken: 1:11 closes the exhortation on its goal with a full stop in all three (MEASURED), and 1:12 turns from the readers' duty to the writer's (INFERRED).""",
"Testamentary statement: the writer's resolve to remind before his departure", "personal_statement", P03, "medium_low",
f"""Reminding, stirring up, the tent of the body and its putting off, departure (EXTRACTED for the words). The {lab(K_SPOUD)} stands at {vl(SPOUD)} (MEASURED): the writer's own effort (1:15) answers the diligence asked of the readers (1:5, 1:10) (INFERRED). The {lab(K_STERIG)} stands at {vl(STERIG)} (MEASURED): the readers established in the truth (1:12) are warned at the book's end not to fall from their own stability (3:17) (INFERRED). Confidence @CONF@ because the onset points back by its head word and the close seam has a live one-row rival 1:12-21; the row is short ({WW('1.12','1.15')} WEB words, MEASURED), and size is no ground.""")

# ================= W1-3  1:16-21 =================
emit(("1.16", "1.21"),
f"""Onset near: {q('1.16',0,6)} (EXTRACTED). Onset far: {q('1.15',0,4)} ... {q('1.15',10,13)}, {stop('1.15')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, gar points back; far face A). Inside: {q('1.16',16,21)} (EXTRACTED) states the eyewitness claim, and 1:17-18 give the witness: {q('1.17',8,15)} introduces the voice {q('1.17',16,26)} (EXTRACTED), so the spoken words and their introduction stand in one verse inside the row; WEB marks the speech with quotation marks at 1:17 (MEASURED: WEB quotation marks stand at {vl(WEB_QUOTE)} only). {q('1.18',0,5)} ... {q('1.18',12,16)}, {stop('1.18')} (EXTRACTED and MEASURED). Inner seam 1:18/19, argued and kept inside: sentence-safe in all three, and WEB opens a paragraph at 1:19 (MEASURED, orientation only); but {q('1.19',0,5)} (EXTRACTED) opens with kai and keeps the first-person plural of 1:16 and 1:18 (the {lab(K_PL, 'eq')} at {vl(PL)} only, MEASURED; person INFERRED), and the comparative is read as comparing the prophetic word with the voice just heard (INFERRED); near face C, far face B. {q('1.20',0,5)} (EXTRACTED): the {plab(K_TOUTO)} stands at {vl(TOUTO)} only (MEASURED, the same in the staged SBLGNT), so this row's word on prophecy and the prediction of scoffers in 3:3 share one introductory formula (INFERRED). The {lab(K_PROPH)} stands at {vl(PROPH)} (MEASURED): three times in 1:19-21. Close near: {q('1.21',0,6)} ... {q('1.21',7,15)}, {stop('1.21')} (EXTRACTED and MEASURED): the origin of prophecy in the Holy Spirit closes the claim. Close far: {q('2.1',0,6)} (EXTRACTED): a new subject, false prophets, with the verb in head position; RP ends 2:1 with a full stop (MEASURED). Close seam grade B (hard seam 1:21/2:1): near face A (the gar clause closes with a full stop in all three, MEASURED); far face B (de kai sets the false prophets against the true prophecy of 1:19-21, pointing back by contrast, INFERRED).""",
[f"{W('1.16','1.21')} we didn't follow cunningly devised fables; we were eyewitnesses of his majesty; the voice from the Majestic Glory; we heard this voice on the holy mountain; the more sure word of prophecy; no prophecy of Scripture is of private interpretation; holy men of God spoke, moved by the Holy Spirit",
 f"{q('1.16',0,6)} [WARRANT-onset:near] negated ground clause, first-person plural",
 f"{q('1.15',10,13)} [WARRANT-onset:far] the resolve closed, full stop",
 f"{q('1.17',8,15)} introduction of the voice, with the words spoken, inside the row",
 f"{q('1.19',0,5)} inner onset with kai, kept inside",
 f"{q('1.21',7,15)} [WARRANT-close:near] prophecy from the Holy Spirit, full stop",
 f"{q('2.1',0,6)} [WARRANT-close:far] new subject: false prophets"],
f"""Two rows, 1:16-18 ({WW('1.16','1.18')} WEB words) and 1:19-21 ({WW('1.19','1.21')} WEB words) (MEASURED). This rival is live: 1:18/19 is sentence-safe in all three, WEB opens a paragraph at 1:19, and the row answers two matters in turn, the apostolic witness (1:16-18) and the prophetic word (1:19-21) (INFERRED). Not taken: 1:19 opens with kai and a first-person plural verb continuing the plural of 1:16 and 1:18, and its comparative ties the prophetic word to the voice of 1:17-18 (INFERRED); the two halves are one defence of the message's origin, from God and not from men (1:16 against 1:21, INFERRED). Second rival: 1:19-2:3 ({WW('1.19','2.3')} WEB words, MEASURED), joining true and false prophecy. Not taken: 2:1 opens a new subject and a new time frame (false teachers to come), and 1:21 closes the argument with a full stop in all three (MEASURED for the marks, INFERRED for the reading).""",
"Apologetic testimony: the transfiguration and the prophetic word", "argument", P03, "medium_low",
f"""Cunningly devised myths; power and coming; eyewitnesses of majesty; honour and glory; the voice from the Majestic Glory; the holy mountain; a lamp in a dark place; the morning star; no private interpretation; carried by the Holy Spirit (EXTRACTED for the words). The {lab(K_PAROUS)} stands at {vl(PAROUS)} (MEASURED; at 1:12 the hit is the participle for the 'present' truth, so the noun 'coming' at 1:16, 3:4 and 3:12 is the writer's reading, INFERRED): the coming defended here is the coming the scoffers question in 3:4 (INFERRED). The {lab(K_GAR)} stands in 1:16-21 at {vl(GAR_1_16_21)} (MEASURED). Confidence @CONF@ because the onset points back by gar, and an inner sentence-safe break with a WEB paragraph start (1:19) supports a live two-row rival.""")

# ================= W1-4  2:1-11 =================
emit(("2.1", "2.11"),
f"""Onset near: {q('2.1',0,6)}, {q('2.1',7,12)} (EXTRACTED): the subject changes to false prophets of the past and false teachers to come. Onset far: {q('1.21',7,15)}, {stop('1.21')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('2.1',13,16)} ... {q('2.1',23,26)}; {q('2.2',0,5)}; the thesis {q('2.3',7,12)}, {q('2.3',13,18)}, {stop('2.3')} (EXTRACTED and MEASURED). Inner hard seam 2:3/4, argued and kept inside: sentence-safe in all three, and WEB opens a paragraph at 2:4 (MEASURED, orientation only), but {q('2.4',0,7)} (EXTRACTED) opens a conditional with gar that is read as proving the thesis just stated, that their judgment is not idle (INFERRED); the {lab(K_KRI)} stands at {vl(KRI)} (MEASURED, the same in the staged SBLGNT), so the judgment of 2:3 is taken up at 2:4, 2:9 and 2:11 inside this row; the {plab(K_EIGAR)} stands at {vl(EIGAR)} only (MEASURED). Near face C, far face B. The period runs {q('2.5',0,4)} ... {q('2.6',0,7)} ... {q('2.7',0,2)} ... {q('2.7',11,11)}, with the parenthesis {q('2.8',0,5)}, to the apodosis {q('2.9',0,5)}, {q('2.9',6,12)} (EXTRACTED); RP has no full stop in 2:4-9 ({vl(RP_STOPS_2_4_9)}, MEASURED; the staged SBLGNT likewise {vl(SBL_STOPS_2_4_9)}), and WEB has no sentence end at the end of any verse in 2:4-10 ({vl(WEB_END_2_4_10)}, MEASURED). Decision on 2:10 (the strategy's mid-verse turn): {q('2.10',0,11)}, with the full stop in RP and in the staged SBLGNT (EXTRACTED and MEASURED: RP 2:10 holds {N_STOP_2_10} full stop, after word 12 of {N_W_2_10}): these accusatives are read as a second object of the infinitive that ends 2:9, so 2:10a completes the period of 2:4-10a (INFERRED). Then {q('2.10',12,17)} (EXTRACTED) opens a new sentence that RP closes only at 2:11; the {lab(K_TOLM)} stands at {vl(TOLM)} only (MEASURED). Rows end only at verse ends, and RP and WEB end 2:10 with no sentence end (a raised point; a comma, MEASURED), so 2:10 can close no row: it goes with the period it completes, and the row is carried through the sentence 2:10b-11 to its full stop; continuation is false because the row ends at a full stop. Close near: {q('2.11',0,1)} ... {q('2.11',7,14)}, {stop('2.11')} (EXTRACTED and MEASURED): the angels' restraint is set against the insolence of 2:10b. Close far: {q('2.12',0,4)} (EXTRACTED); the {lab(K_HOUTOI, 'eq')} stands at {vl(HOUTOI)} only (MEASURED, the same in the staged SBLGNT). Close seam grade B: near face B (2:10b-11 already begins the portrait of the teachers' character that 2:12 continues; the {lab(K_BLASPH)} stands at {vl(BLASPH)} (MEASURED, the same in the staged SBLGNT), so the slander words of 2:10-11 carry over into 2:12, INFERRED); far face B (the demonstrative with de sets these men against the angels of 2:11 and resumes them as subject, pointing back, INFERRED).""",
[f"{W('2.1','2.11')} false prophets also arose among the people, as false teachers will also be among you; destructive heresies; their sentence doesn't linger; if God didn't spare angels, the ancient world, Sodom and Gomorrah, and delivered Noah and Lot, then the Lord knows how to deliver the godly and keep the unrighteous for the day of judgment; daring, self-willed; angels don't bring a slanderous judgment",
 f"{q('2.1',0,6)} [WARRANT-onset:near] new subject, false prophets",
 f"{q('1.21',7,15)} [WARRANT-onset:far] prophecy from the Holy Spirit, full stop",
 f"{q('2.4',0,7)} inner onset: the conditional period proving 2:3b, kept inside",
 f"{q('2.10',0,11)} 2:10a completes the period of 2:4-9; full stop mid-verse",
 f"{q('2.10',12,17)} 2:10b opens the sentence that closes at 2:11",
 f"{q('2.11',7,14)} [WARRANT-close:near] the angels' restraint, full stop",
 f"{q('2.12',0,4)} [WARRANT-close:far] these men resumed as subject"],
f"""Two rows, 2:1-3 ({WW('2.1','2.3')} WEB words) and 2:4-11 ({WW('2.4','2.11')} WEB words) (MEASURED). This rival is live: 2:3/4 is sentence-safe in all three, WEB opens a paragraph at 2:4, and the examples of 2:4-8 form a set piece of their own (INFERRED). Not taken: the conditional of 2:4 opens with gar and proves the thesis of 2:3b, so the cut would part a claim from its proof; the judgment word of 2:3 is taken up at 2:4 and 2:9 (MEASURED for the stem, INFERRED for the reading). Second rival: end a row at 2:10a and start the next at 2:10b, as the strategy's orientation units have it. Not possible by verse: rows end only at verse ends, and a row ending at 2:9 or 2:10 would end on no sentence end in RP or WEB (MEASURED). Third rival: begin the character row at 2:10 (2:10-22). Not taken: it cuts the period 2:4-10a, which the strategy forbids, and leaves the accusatives of 2:10a without the infinitive of 2:9 that governs them (INFERRED). The row is {WW('2.1','2.11')} WEB words (MEASURED); size is no ground.""",
"Prophetic warning with a historical proof-period (angels, flood, Sodom; Noah and Lot rescued)", "warning", P04, "medium_low",
f"""False prophets and false teachers; destructive heresies; denying the Master who bought them; the way of truth maligned; deceptive words; judgment not idle and destruction not asleep; angels in Tartarus; the ancient world and the flood; Sodom and Gomorrah; Noah and Lot preserved; the Lord knows how to rescue and to keep for judgment; despising authority; slandering glories (EXTRACTED for the words). The {lab(K_APOL)} stands at {vl(APOL)} (MEASURED): destruction words open the chapter (2:1, 2:3) and return at 3:6-7 and 3:16. The {lab(K_TER)} stands at {vl(TER)} (MEASURED, the same in the staged SBLGNT): 'kept' for judgment at 2:4 and 2:9 inside this row (INFERRED that it frames the period). Confidence @CONF@ because the inner seam 2:3/4 is sentence-safe with a WEB paragraph start and a live two-row rival, and the close falls one verse after the strategy's mid-verse turn, by decision under the verse rule.""")

# ================= W1-5  2:12-16 =================
emit(("2.12", "2.16"),
f"""Onset near: {q('2.12',0,10)} (EXTRACTED): the false teachers resumed as subject and compared to animals. Onset far: {q('2.11',0,6)} ... {q('2.11',13,14)}, {stop('2.11')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face B). Inside: RP runs one sentence from 2:12 to 2:16 (RP full stops in 2:12-16: {vl(RP_STOPS_2_12_16)}, MEASURED; the staged SBLGNT the same, {vl(SBL_STOPS_2_12_16)}), through {q('2.12',15,19)}, the participles {q('2.13',0,2)} ... {q('2.14',0,6)} ... {q('2.14',14,15)} (EXTRACTED), to the Balaam example {q('2.15',0,3)}, {q('2.15',4,10)}, {q('2.15',11,14)} (EXTRACTED). WEB has sentence ends at the end of verses inside this span at {vl(WEB_END_2_12_16)} (MEASURED): the translation divides what RP keeps as one sentence, and no seam is drawn there. The {plab(K_MISTHAD)} stands at {vl(MISTHAD)} only (MEASURED, the same in the staged SBLGNT): the wages of unrighteousness the teachers receive (2:13) are the wages Balaam loved (2:15), which ties the example to the portrait (INFERRED). Close near: {q('2.16',0,4)} {q('2.16',5,15)}, {stop('2.16')} (EXTRACTED and MEASURED): the rebuke of the prophet closes the example and the sentence. Close far: {q('2.17',0,7)} (EXTRACTED): a nominal sentence with no connective, its subject the same demonstrative as at 2:12 (the {lab(K_HOUTOI, 'eq')} at {vl(HOUTOI)} only, MEASURED). Close seam grade B (hard seam 2:16/17): near face A (the one RP sentence 2:12-16 closes on the example with a full stop in all three); far face B (2:17 describes the same men, and the {lab(K_DELEAZ)} stands at {vl(DELEAZ)} only (MEASURED, the same in the staged SBLGNT), crossing the seam, INFERRED).""",
[f"{W('2.12','2.16')} but these, as unreasoning creatures; receiving the wages of unrighteousness; spots and defects; having eyes full of adultery; forsaking the right way, they followed the way of Balaam, who loved the wages of wrongdoing; a speechless donkey stopped the madness of the prophet",
 f"{q('2.12',0,4)} [WARRANT-onset:near] these men resumed as subject",
 f"{q('2.11',13,14)} [WARRANT-onset:far] the angels' restraint, full stop",
 f"{q('2.15',11,14)} the wages of unrighteousness again, inside the row",
 f"{q('2.16',5,15)} [WARRANT-close:near] the example closed, the one RP sentence ends",
 f"{q('2.17',0,7)} [WARRANT-close:far] asyndetic nominal sentence, new images"],
f"""One row 2:12-22 ({WW('2.12','2.22')} WEB words, MEASURED). This rival is live: the subject is the same false teachers throughout, and the enticing word of 2:14 returns at 2:18 (MEASURED for the stem). Not taken: the demonstrative heads a new nominal sentence at 2:17 with no connective after the RP sentence 2:12-16 has closed, and the portrait turns from their greed under the Balaam example to new images (waterless springs, storm-driven mists) and to what their teaching does to those escaping error (2:18-22) (INFERRED); size is no ground. Second rival: begin this row at 2:10b. Not possible by verse; argued in the previous row (MEASURED that RP and WEB end 2:10 with no sentence end).""",
"Invective: portrait of the false teachers with the Balaam example", "invective", P04, "medium_low",
f"""Unreasoning animals born for capture and destruction; destroyed in their destroying; wages of unrighteousness; revelling in daytime; spots and blemishes; eyes full of adultery; a heart trained in greed; accursed children; the way of Balaam son of Bosor; a speechless donkey with a man's voice (EXTRACTED for the words). The {lab(K_PHTHOR)} stands at {vl(PHTHOR)} (MEASURED; in the staged SBLGNT at {vl(PHTHOR_S)}, which reads a simple verb at the end of 2:12): the corruption escaped in 1:4 is the destruction these men meet (2:12) and serve (2:19) (INFERRED). Confidence @CONF@ because the close seam has a live one-row rival 2:12-22 and the onset points back by its contrastive de.""")

# ================= W1-6  2:17-22 =================
emit(("2.17", "2.22"),
f"""Onset near: {q('2.17',0,7)} (EXTRACTED). Onset far: {q('2.16',5,15)}, {stop('2.16')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, the same subject carried over; far face A, the RP sentence 2:12-16 closed). Inside: {q('2.17',8,15)} (EXTRACTED), with a full stop; then {q('2.18',0,4)} (EXTRACTED) grounds with gar: the {lab(K_GAR)} stands in 2:17-22 at {vl(GAR_2_17_22)} (MEASURED), so 2:18-21 is a chain of ground clauses hanging on the portrait of 2:17 (INFERRED). {q('2.19',0,7)}; {q('2.19',8,14)}, {stop('2.19')} (EXTRACTED and MEASURED). Inner seam 2:19/20, argued and kept inside: sentence-safe in all three and a WEB paragraph start at 2:20 (MEASURED, orientation only), but {q('2.20',0,6)} (EXTRACTED) opens with if and gar (the {plab(K_EIGAR)} at {vl(EIGAR)} only, MEASURED) and its participle takes up the escaping of 2:18 (the {lab(K_APOPHYG)} at {vl(APOPHYG)}, MEASURED); near face C, far face B. {q('2.21',0,9)} (EXTRACTED). Close near: the proverb with its introduction, {q('2.22',0,6)}, {q('2.22',7,12)}, {q('2.22',13,18)}, {stop('2.22')} (EXTRACTED and MEASURED): the citation and the formula that introduces it stand in one verse, inside the row; WEB sets both sayings in quotation marks (MEASURED). The {lab(K_EPISTR)} stands at {vl(EPISTR)} only in RP (MEASURED; in the staged SBLGNT at {vl(EPISTR_S)} only, where 2:21 reads another compound, see the disclosure below): in RP the turning back of 2:21 is pictured by the dog's turning in 2:22 (INFERRED). Close far: {q('3.1',0,6)} (EXTRACTED): a statement about the letter itself with a vocative; the {lab(K_AGAPETOI, 'eq')} stands at {vl(AGAPETOI)} only (MEASURED, the same in the staged SBLGNT), so 3:1 holds the first of the book's four vocatives of this form (INFERRED that they head movements). Close seam grade A (hard seam 2:22/3:1): near face A (a proverb citation closes the portrait, full stop in all three); far face A (vocative and letter-writing statement, nothing pointing back to chapter 2).""",
[f"{W('2.17','2.22')} these are wells without water, clouds driven by a storm; uttering great swelling words of emptiness; promising them liberty; the last state has become worse than the first; better not to have known the way of righteousness; it has happened to them according to the true proverb",
 f"{q('2.17',0,7)} [WARRANT-onset:near] asyndetic nominal sentence",
 f"{q('2.16',5,15)} [WARRANT-onset:far] the Balaam example closed, full stop",
 f"{q('2.20',0,6)} inner onset with if and gar, kept inside",
 f"{q('2.22',0,6)} introduction of the proverb, inside with the citation",
 f"{q('2.22',13,18)} [WARRANT-close:near] the proverb closes the portrait, full stop",
 f"{q('3.1',0,6)} [WARRANT-close:far] vocative and letter-writing statement"],
f"""Two rows, 2:17-19 ({WW('2.17','2.19')} WEB words) and 2:20-22 ({WW('2.20','2.22')} WEB words) (MEASURED). This rival is live in form: 2:19/20 is sentence-safe in all three and WEB opens a paragraph at 2:20 (MEASURED). Not taken: 2:20 opens with gar and its escaping participle takes up 2:18, so 2:20-22 grounds the portrait of 2:17-19 and states the end of those whom the teachers entice (INFERRED). Second rival: one row 2:12-22, argued in the previous row and not taken there (INFERRED).""",
"Invective and warning on apostasy, closed by a proverb citation", "invective", P04, "medium_low",
f"""Wells without water; clouds driven by a storm; the blackness of darkness reserved; swelling words of emptiness; promising freedom while slaves of corruption; the last state worse than the first; the way of righteousness; the holy commandment; the dog and the sow (EXTRACTED for the words). The {lab(K_HODO, 'eq')} stands at {vl(HODO)} (MEASURED): the way of truth (2:2), the straight way and Balaam's way (2:15), the way of righteousness (2:21) (INFERRED that the image runs through the chapter). Confidence @CONF@ because the inner seam 2:19/20 is sentence-safe with a WEB paragraph start, and the onset carries the same subject over from 2:16.""")

# ================= W1-7  3:1-7 =================
emit(("3.1", "3.7"),
f"""Onset near: {q('3.1',0,6)} (EXTRACTED): vocative and letter-writing statement, argued in the previous row (grade A, near face A, far face A). Onset far: {q('2.22',13,18)}, {stop('2.22')} (EXTRACTED and MEASURED). Inside: {q('3.1',7,15)}, {q('3.2',0,7)} ... {q('3.2',8,17)} (EXTRACTED): the reminder words of 1:12-15 return (the {lab(K_MNE)} at {vl(MNE)} only, MEASURED). RP runs one sentence from 3:1 through the participles {q('3.3',0,9)} and {q('3.4',0,1)} into the scoffers' words {q('3.4',2,8)} (EXTRACTED); RP marks their question with the Greek question mark (MEASURED), and the speech runs on {q('3.4',9,20)}, with the full stop in RP (EXTRACTED and MEASURED; RP full stops in 3:1-7: {vl(RP_STOPS_3_1_7)}). The speech and its introduction (the participle of saying in 3:4, hung on the scoffers of 3:3) stand inside the row; WEB sets the speech in quotation marks at 3:4 (MEASURED). The answer follows at once: {q('3.5',0,4)} (EXTRACTED), with gar; {q('3.6',0,7)} (EXTRACTED); the {lab(K_HYDAT)} stands at {vl(HYDAT)} only and the {lab(K_LOGO, 'eq')} at {vl(LOGO)} only (MEASURED): water and the word of God in 3:5-6 are matched by fire and the same word in 3:7 (INFERRED). Close near: {q('3.7',0,11)}, {q('3.7',12,21)}, {stop('3.7')} (EXTRACTED and MEASURED): the present heavens and earth kept for the day of judgment answer the claim that all things continue (INFERRED). Close far: {q('3.8',0,6)} (EXTRACTED): the vocative again and a third-person imperative addressed to the readers (INFERRED from the ending). Close seam grade B (hard seam 3:7/8): near face A (the answer to the scoffers' claim closes with a full stop in all three); far face B (the {lab(K_LANTH)} stands at {vl(LANTH)} only (MEASURED, the same in the staged SBLGNT): 'let this not escape you' answers 'this escapes them' of 3:5, so the onset points back, INFERRED).""",
[f"{W('3.1','3.7')} this is now, beloved, the second letter; remember the words spoken before by the holy prophets; in the last days mockers will come, saying, Where is the promise of his coming?; they willfully forget; the world that existed then perished; the heavens and the earth that exist now are stored up for fire",
 f"{q('3.1',0,6)} [WARRANT-onset:near] vocative and letter-writing statement",
 f"{q('2.22',13,18)} [WARRANT-onset:far] the proverb closes chapter 2, full stop",
 f"{q('3.4',0,8)} the scoffers' words with their introduction, inside the row",
 f"{q('3.7',12,21)} [WARRANT-close:near] kept for the day of judgment, full stop",
 f"{q('3.8',0,6)} [WARRANT-close:far] vocative and imperative to the readers"],
f"""One row 3:1-13 ({WW('3.1','3.13')} WEB words, MEASURED). This rival is live: the scoffers ask about the promise of his coming (3:4), and 3:8-13 answers that question (the {lab(K_EPANG)} at {vl(EPANG)}, MEASURED: 3:4, 3:9 and 3:13 in this chapter), so 3:1-13 can be read as one argument (INFERRED). Not taken: 3:5-7 answers the scoffers' ground (that all things continue) with creation, flood and fire, and closes; 3:8 turns from the scoffers in the third person to the readers with a vocative and an imperative, and answers the delay with a new argument from God's time and patience (INFERRED). Second rival: 3:1-2 as a head of its own. Not possible: RP ends 3:2 with a raised point and WEB with a comma (MEASURED).""",
"Letter statement and prophecy of scoffers, with their quoted words and the first answer (creation, flood, fire)", "argument", P05, "medium",
f"""Second letter; sincere mind stirred up; the holy prophets and the commandment of the apostles; scoffers in the last days; the promise of his coming; the fathers fell asleep; heavens and earth from water and through water by the word; the world deluged; stored up for fire; the day of judgment (EXTRACTED for the words). The {plab(K_TOUTO)} stands at {vl(TOUTO)} only (MEASURED): the formula that introduces the word on prophecy in 1:20 introduces the prophecy of scoffers in 3:3 (INFERRED). The {lab(K_PROPH)} stands at {vl(PROPH)} (MEASURED). The {lab(K_OURAN)} stands at {vl(OURAN)} (MEASURED): heavens at 3:5 and 3:7 here and at 3:10, 3:12 and 3:13 in the next row. Confidence @CONF@: the onset is A on both faces, the close is B, no WEB paragraph start stands inside the span, and a one-row rival 3:1-13 stays live.""")

# ================= W1-8  3:8-13 =================
emit(("3.8", "3.13"),
f"""Onset near: {q('3.8',0,6)} (EXTRACTED). Onset far: {q('3.7',12,21)}, {stop('3.7')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('3.8',7,20)}, {stop('3.8')}; {q('3.9',0,5)} ... {q('3.9',10,13)} (EXTRACTED): the delay of the promise answered by patience; {q('3.10',0,8)} (EXTRACTED): the day comes as a thief; {q('3.10',9,14)} ... {q('3.10',15,18)} (EXTRACTED), and RP and the staged SBLGNT end 3:10 with a full stop (MEASURED). Inner hard seam 3:10/11, argued and kept inside: sentence-safe in all three (MEASURED), and WEB opens no paragraph there; but {q('3.11',0,3)} (EXTRACTED) is a genitive absolute read as taking up the dissolving just foretold (the {lab(K_LY)} at {vl(LY)} only, MEASURED, the same in the staged SBLGNT), so 3:11 does not stand without 3:10 (INFERRED). The inferential particle stands in RP 3:11 and not in the staged SBLGNT (the {lab(K_OUN, 'eq')} at {vl(OUN)} in RP and at {vl(OUN_S)} in the staged SBLGNT, MEASURED; see the disclosure below), so the joining argument does not rest on it. Near face C, far face B. {q('3.11',4,7)} ... {q('3.12',0,8)} (EXTRACTED): RP ends 3:12 with the Greek question mark and WEB with a question mark; the staged SBLGNT has a raised point there (MEASURED). Close near: {q('3.13',0,10)}, {q('3.13',11,14)}, {stop('3.13')} (EXTRACTED and MEASURED): new heavens and a new earth according to his promise answer the scoffers' question about the promise (the {lab(K_EPANG)} at {vl(EPANG)}, MEASURED; INFERRED for the reading). Close far: {q('3.14',0,4)} (EXTRACTED): inferential head word, the vocative, and a participle that takes up the verb of 3:13 (the {lab(K_PROSDOK)} at {vl(PROSDOK)} only, MEASURED, the same in the staged SBLGNT). Close seam grade B (hard seam 3:13/14): near face A (the promise statement closes with a full stop in all three and answers 3:4); far face C (the inferential head word, the demonstrative and the repeated looking-for point straight back to 3:11-13, INFERRED).""",
[f"{W('3.8','3.13')} don't forget this one thing, beloved; one day is with the Lord as a thousand years; the Lord is not slow concerning his promise; the day of the Lord will come as a thief; since all these things will be destroyed, what kind of people ought you to be; we look for new heavens and a new earth",
 f"{q('3.8',0,6)} [WARRANT-onset:near] vocative and imperative to the readers",
 f"{q('3.7',12,21)} [WARRANT-onset:far] kept for the day of judgment, full stop",
 f"{q('3.11',0,3)} inner genitive absolute taking up 3:10, kept inside",
 f"{q('3.13',0,10)} [WARRANT-close:near] the promise answered, full stop",
 f"{q('3.14',0,4)} [WARRANT-close:far] inferential head word, vocative, looking-for taken up"],
f"""Two rows, 3:8-10 ({WW('3.8','3.10')} WEB words) and 3:11-18 ({WW('3.11','3.18')} WEB words) (MEASURED). This rival is live: 3:10/11 is sentence-safe in all three, and 3:11 begins the moral consequence (what kind of people ought you to be) that 3:14-18 continues, so 3:11-18 can be read as one exhortation (INFERRED). Not taken: 3:11 opens with a genitive absolute that rests on the dissolving of 3:10, and 3:13 answers the question of 3:11-12 with de and closes the answer to the scoffers' question about the promise (INFERRED); the cut is not refused on the particle of 3:11, which the staged SBLGNT lacks. Second rival: one row 3:8-18 ({WW('3.8','3.18')} WEB words, MEASURED). Not taken: 3:14 opens with the inferential head word and a vocative (the {lab(K_DIO, 'eq')} at {vl(DIO)} only; the vocative form at {vl(AGAPETOI)} only, MEASURED), which the writer reads as the start of the closing exhortation (INFERRED).""",
"Reply to the scoffers: the Lord's time and patience, the day of the Lord, and the moral consequence", "argument", P05, "medium_low",
f"""One day as a thousand years; the Lord not slow but patient; repentance; the day of the Lord as a thief; the heavens passing away, the elements dissolved, the earth and its works; holy living and godliness; looking for and hastening the day of God; new heavens and a new earth where righteousness dwells (EXTRACTED for the words). The {lab(K_MAKROTH)} stands at {vl(MAKROTH)} only (MEASURED): the patience of 3:9 is named again in 3:15 (INFERRED that the closing row takes it up). The {lab(K_GAR)} stands nowhere in 3:8-18 ({vl(GAR_3_8_18)}, MEASURED). Confidence @CONF@ because the inner seam 3:10/11 is sentence-safe and supports a live rival, and the close seam is graded C on its far face.""")

# ================= W1-9  3:14-18 =================
emit(("3.14", "3.18"),
f"""Onset near: {q('3.14',0,4)} (EXTRACTED). Onset far: {q('3.13',0,10)}, {stop('3.13')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face C, far face A). Inside: {q('3.14',4,11)}, with the full stop in RP (EXTRACTED and MEASURED; the staged SBLGNT has a comma there and runs on); {q('3.15',0,7)}, {q('3.15',8,14)} (EXTRACTED): the patience of the Lord and Paul's letters; {q('3.16',11,21)} ... {q('3.16',27,31)}, {stop('3.16')} (EXTRACTED and MEASURED). Inner seam 3:16/17, argued and kept inside: sentence-safe in all three, with no WEB paragraph start; {q('3.17',0,4)} (EXTRACTED) has a vocative and an inferential particle, but the warning not to fall from their own stability takes up the unstable who twist the Scriptures in 3:16 (the {lab(K_STERIG)} at {vl(STERIG)}, MEASURED; INFERRED for the reading), so 3:17 draws its conclusion from 3:15-16; near face C, far face B. Close near: {q('3.18',0,12)} (EXTRACTED) and the doxology {q('3.18',13,22)} (EXTRACTED), {stop('3.18')}: RP 3:18 holds {N_STOP_3_18} full stops (MEASURED); the {lab(K_AMEN, 'eq')} stands at {vl(AMEN)} only (MEASURED; the staged SBLGNT carries a critical sign on it). The {plab(K_KYSOTER)} stands at {vl(KYSOTER)} only (MEASURED, the same in the staged SBLGNT): the full title that closes the first row (1:11) closes the book (INFERRED inclusio); the {lab(K_GNOS)} at {vl(GNOS)} only (MEASURED) returns from the chain of virtues of 1:5-6. Close seam: book end, no far face; grade A.""",
[f"{W('3.14','3.18')} therefore, beloved, seeing that you look for these things, be diligent; regard the patience of our Lord as salvation; our beloved brother Paul; some things hard to understand; beware, lest you fall from your own steadfastness; grow in grace and knowledge; to him be the glory; Amen",
 f"{q('3.14',0,4)} [WARRANT-onset:near] inferential head word and vocative",
 f"{q('3.13',11,14)} [WARRANT-onset:far] new heavens and earth where righteousness dwells, full stop",
 f"{q('3.17',0,4)} inner vocative drawing the conclusion from 3:16, kept inside",
 f"{q('3.18',13,22)} [WARRANT-close:near] doxology and Amen at book end"],
f"""Two rows, 3:14-16 ({WW('3.14','3.16')} WEB words) and 3:17-18 ({WW('3.17','3.18')} WEB words) (MEASURED), with 3:17 heading the final charge with a vocative. Not taken: 3:17 draws its conclusion from the twisting of the Scriptures by the unstable in 3:16 (the stability words at 3:16 and 3:17, MEASURED), so the cut would part a conclusion from its ground; the vocative stands inside the closing exhortation as at 3:14 (INFERRED). Second rival: 3:11-18 ({WW('3.11','3.18')} WEB words, MEASURED), argued in the previous row and not taken there (INFERRED).""",
"Closing exhortation, note on Paul's letters, final warning and doxology", "letter_closing", P06, "medium_low",
f"""Without spot and blameless; in peace; the Lord's patience as salvation; our beloved brother Paul; things hard to understand; the ignorant and unstable twist them; the error of the lawless; grow in grace and knowledge; glory now and to the day of eternity; Amen (EXTRACTED for the words). The {lab(K_ATHESM)} stands at {vl(ATHESM)} only (MEASURED): the lawless of Lot's day (2:7) and the lawless whose error the readers must avoid (3:17) (INFERRED). The {lab(K_SPOUD)} stands at {vl(SPOUD)} (MEASURED): the last diligence command (3:14) answers the first (1:5, 1:10) (INFERRED). Confidence @CONF@: the close is the book end (A); the onset points back by its head word, and the inner seam 3:16/17 is sentence-safe but carries no WEB paragraph start.""")


def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"2Pet\.(\d+)\.(\d+)-2Pet\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 18)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:18 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):2Pet\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:18 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()

