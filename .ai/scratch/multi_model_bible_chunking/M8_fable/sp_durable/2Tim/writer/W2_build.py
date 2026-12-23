#!/usr/bin/env python3
"""Writer W2 build: 2 Timothy 2:14-4:22 (T744, lean process v1, writer part W2 of two). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated
from the exact search key it names; every SBLGNT difference inside a quoted span is disclosed by collation. Refuses to write on a
failed assert. Template: sp_durable/1Tim/writer/W2_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W2.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"2Tim_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:2Tim.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:2Tim.{r} {sl(SBL, r, a, b)}"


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


BK0, BK1 = "1.1", "4.22"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "2.14", "4.22"    # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (4, 22) and len(KEYS) == 83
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
RP_STOPS = stops(RP, P0, P1)
assert RP_STOPS == [(2, 14), (2, 15), (2, 18), (2, 19), (2, 20), (2, 21), (2, 22), (2, 23), (2, 26), (3, 1), (3, 5), (3, 7), (3, 8), (3, 9),
                    (3, 11), (3, 12), (3, 13), (3, 15), (3, 17), (4, 2), (4, 4), (4, 5), (4, 6), (4, 8), (4, 10), (4, 11), (4, 12), (4, 13),
                    (4, 15), (4, 16), (4, 17), (4, 18), (4, 19), (4, 20), (4, 21), (4, 22)], RP_STOPS
SBL_STOPS = stops(SBL, P0, P1)
assert SBL_STOPS == [(2, 14), (2, 15), (2, 18), (2, 19), (2, 21), (2, 22), (2, 26), (3, 5), (3, 7), (3, 8), (3, 9), (3, 11), (3, 13), (3, 17),
                     (4, 2), (4, 4), (4, 5), (4, 6), (4, 8), (4, 11), (4, 12), (4, 13), (4, 15), (4, 17), (4, 18), (4, 19), (4, 20), (4, 21),
                     (4, 22)], SBL_STOPS
RP_QM = [k for k in KEYS if QM in RP[k]]; assert RP_QM == []
SBL_QM = [k for k in KEYS if QM in SBL[k]]; assert SBL_QM == []
CLOSES = ["2.13", "2.19", "2.26", "3.9", "3.17", "4.8", "4.15", "4.18", "4.22"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
assert ends(RP, "2.21", ".") and ends(SBL, "2.21", ".") and ends(RP, "3.13", ".") and ends(SBL, "3.13", ".")
assert ends(RP, "4.5", ".") and ends(SBL, "4.5", ".") and ends(RP, "4.16", ".") and ends(SBL, "4.16", "—")
assert ends(RP, "3.1", ".") and ends(SBL, "3.1", "·") and ends(RP, "3.16", "·") and ends(SBL, "3.16", ",")
assert ends(RP, "4.9", "·") and ends(RP, "2.16", ",") and ends(RP, "2.17", "·") and ends(SBL, "2.17", ",")
assert ends(RP, "2.20", ".") and ends(SBL, "2.20", "·") and ends(RP, "2.23", ".") and ends(SBL, "2.23", "·")
assert RP[(2, 22)].split()[4].endswith("·") and SBL[(2, 22)].split()[4].endswith(",")
RP_STOPS_2_14_19 = stops(RP, "2.14", "2.19"); assert RP_STOPS_2_14_19 == [(2, 14), (2, 15), (2, 18), (2, 19)]
RP_STOPS_3_1_9 = stops(RP, "3.1", "3.9"); assert RP_STOPS_3_1_9 == [(3, 1), (3, 5), (3, 7), (3, 8), (3, 9)]
RP_STOPS_4_1_8 = stops(RP, "4.1", "4.8"); assert RP_STOPS_4_1_8 == [(4, 2), (4, 4), (4, 5), (4, 6), (4, 8)]
N_STOP_4_18 = RP[(4, 18)].count("."); assert N_STOP_4_18 == 2 and SBL[(4, 18)].count(".") == 1
N_STOP_4_22 = RP[(4, 22)].count("."); assert N_STOP_4_22 == 3 and SBL[(4, 22)].count(".") == 2
N_STOP_4_21 = RP[(4, 21)].count("."); assert N_STOP_4_21 == 2 and SBL[(4, 21)].count(".") == 2
assert RP[(4, 21)].split()[3].endswith(".") and RP[(4, 11)].split()[4].endswith(".")

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_TAUTA = ("ταυτα",); TAUTA = hits(K_TAUTA, BK0, BK1, "eq"); assert TAUTA == [(1, 12), (2, 2), (2, 14)]
K_PISTOS = ("πιστοσ",); PISTOS = hits(K_PISTOS, BK0, BK1, "eq"); assert PISTOS == [(2, 11), (2, 13)]
K_PISTOS_LOG = ("πιστοσ", "ο", "λογοσ"); PISTOS_LOG = phrase(BK0, BK1, K_PISTOS_LOG); assert PISTOS_LOG == [(2, 11)]
K_DIAMART = ("διαμαρτυρ",); DIAMART = hits(K_DIAMART, BK0, BK1); assert DIAMART == [(2, 14), (4, 1)]
K_MACH = ("μαχ", "λογομαχ"); MACH = hits(K_MACH, BK0, BK1); assert MACH == [(2, 14), (2, 23), (2, 24)]
K_LOG = ("λογ",); LOG_2 = hits(K_LOG, "2.14", "2.19"); assert LOG_2 == [(2, 14), (2, 15), (2, 17)]
K_PROKOP = ("προκοψ", "προκοπ"); PROKOP = hits(K_PROKOP, BK0, BK1); assert PROKOP == [(2, 16), (3, 9), (3, 13)]
K_EPI_PLEION = ("επι", "πλειον"); EPI_PLEION = phrase(BK0, BK1, K_EPI_PLEION); assert EPI_PLEION == [(2, 16), (3, 9)]
K_ALETH = ("αληθει",); ALETH = hits(K_ALETH, BK0, BK1); assert ALETH == [(2, 15), (2, 18), (2, 25), (3, 7), (3, 8), (4, 4)]
K_EPIGN = ("επιγνωσιν", "αληθειασ"); EPIGN = phrase(BK0, BK1, K_EPIGN); assert EPIGN == [(2, 25), (3, 7)]
K_OPP = ("αντιδιατιθ", "αντεστ", "ανθιστ", "ανθεστ"); OPP = hits(K_OPP, BK0, BK1); assert OPP == [(2, 25), (3, 8), (3, 8), (4, 15)]
K_THEMEL = ("θεμελ",); THEMEL = hits(K_THEMEL, BK0, BK1); assert THEMEL == [(2, 19)]
K_OIK = ("οικ",); OIK = hits(K_OIK, BK0, BK1); assert OIK == [(1, 16), (2, 20), (3, 6), (4, 19)]
K_SKEU = ("σκευ",); SKEU = hits(K_SKEU, BK0, BK1); assert SKEU == [(2, 20), (2, 21)]
K_KATHAR = ("καθαρ", "εκκαθαρ"); KATHAR = hits(K_KATHAR, BK0, BK1); assert KATHAR == [(1, 3), (2, 21), (2, 22)]
K_DESPOT = ("δεσποτ",); DESPOT = hits(K_DESPOT, BK0, BK1); assert DESPOT == [(2, 21)]
K_DOUL = ("δουλ",); DOUL = hits(K_DOUL, BK0, BK1); assert DOUL == [(2, 24)]
K_ERGON = ("παν", "εργον", "αγαθον"); ERGON = phrase(BK0, BK1, K_ERGON); assert ERGON == [(2, 21), (3, 17)]
K_TOUTO_DE = ("τουτο", "δε"); TOUTO_DE = phrase(BK0, BK1, K_TOUTO_DE); assert TOUTO_DE == [(3, 1)]
K_TOUTON = ("τουτουσ", "τουτων"); TOUTON = hits(K_TOUTON, BK0, BK1, "eq"); assert TOUTON == [(2, 21), (3, 5), (3, 6)]
K_HEMER = ("ημερ",); HEMER = hits(K_HEMER, BK0, BK1); assert HEMER == [(1, 3), (1, 12), (1, 18), (3, 1), (4, 8)]
K_EUSEB = ("ευσεβ",); EUSEB = hits(K_EUSEB, BK0, BK1); assert EUSEB == [(3, 5), (3, 12)]
K_ASEB = ("ασεβ",); ASEB = hits(K_ASEB, BK0, BK1); assert ASEB == [(2, 16)]
K_DOKIM = ("δοκιμ", "αδοκιμ"); DOKIM = hits(K_DOKIM, BK0, BK1); assert DOKIM == [(2, 15), (3, 8)]
K_SY_DE = ("συ", "δε"); SY_DE = phrase(BK0, BK1, K_SY_DE); assert SY_DE == [(3, 10), (3, 14), (4, 5)]
K_SY_OUN = ("συ", "ουν"); SY_OUN = phrase(BK0, BK1, K_SY_OUN); assert SY_OUN == [(2, 1), (2, 3)]
K_DIOK = ("διωγμ", "διωχθ", "διωκ"); DIOK = hits(K_DIOK, BK0, BK1); assert DIOK == [(2, 22), (3, 11), (3, 11), (3, 12)]
K_DIDASKAL = ("διδασκαλ",); DIDASKAL = hits(K_DIDASKAL, BK0, BK1); assert DIDASKAL == [(1, 11), (3, 10), (3, 16), (4, 3), (4, 3)]
K_GRAPH = ("γραφ", "γραμματ"); GRAPH = hits(K_GRAPH, BK0, BK1); assert GRAPH == [(3, 15), (3, 16)]
K_EPIPHAN = ("επιφαν",); EPIPHAN = hits(K_EPIPHAN, BK0, BK1); assert EPIPHAN == [(1, 10), (4, 1), (4, 8)]
K_KRI = ("κριν", "κριτ"); KRI = hits(K_KRI, BK0, BK1); assert KRI == [(4, 1), (4, 8)]
K_BASIL = ("βασιλει",); BASIL = hits(K_BASIL, BK0, BK1); assert BASIL == [(4, 1), (4, 18)]
K_EKEINE = ("εν", "εκεινη", "τη", "ημερα"); EKEINE = phrase(BK0, BK1, K_EKEINE); assert EKEINE == [(1, 18), (4, 8)]
K_MYTH = ("μυθ",); MYTH = hits(K_MYTH, BK0, BK1); assert MYTH == [(4, 4)]
K_KAKOPATH = ("κακοπαθ",); KAKOPATH = hits(K_KAKOPATH, BK0, BK1); assert KAKOPATH == [(2, 3), (2, 9), (4, 5)]
KAKOPATH_S = hits(K_KAKOPATH, BK0, BK1, wit=SBL); assert KAKOPATH_S == [(2, 9), (4, 5)]
K_STEPH = ("στεφαν",); STEPH = hits(K_STEPH, BK0, BK1); assert STEPH == [(2, 5), (4, 8)]
K_SPOUD = ("σπουδασον",); SPOUD = hits(K_SPOUD, BK0, BK1, "eq"); assert SPOUD == [(2, 15), (4, 9), (4, 21)]
K_ELTH = ("ελθειν",); ELTH = hits(K_ELTH, BK0, BK1, "eq"); assert ELTH == [(3, 7), (4, 9), (4, 21)]
K_EGKAT = ("εγκατελιπ",); EGKAT = hits(K_EGKAT, BK0, BK1); assert EGKAT == [(4, 10), (4, 16)]
K_APOLOG = ("απολογ",); APOLOG = hits(K_APOLOG, BK0, BK1); assert APOLOG == [(4, 16)]
K_RHY = ("ερρυσ", "ρυσε"); RHY = hits(K_RHY, BK0, BK1); assert RHY == [(3, 11), (4, 17), (4, 18)]
K_DOXA = ("δοξα",); DOXA = hits(K_DOXA, BK0, BK1, "eq"); assert DOXA == [(4, 18)]
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(4, 18), (4, 22)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == [(4, 18)]
K_ASPA = ("ασπα",); ASPA = hits(K_ASPA, BK0, BK1); assert ASPA == [(4, 19), (4, 21)]
K_CHARIS = ("χαρισ",); CHARIS = hits(K_CHARIS, BK0, BK1, "eq"); assert CHARIS == [(1, 2), (4, 22)]
K_PRON2 = ("συ", "σου", "σοι", "σε"); K_SEAUT = ("σεαυτ",)
PRON2_2_11_13 = hits(K_PRON2, "2.11", "2.13", "eq") + hits(K_SEAUT, "2.11", "2.13"); assert PRON2_2_11_13 == []
PRON2_2_14_26 = sorted(hits(K_PRON2, "2.14", "2.26", "eq") + hits(K_SEAUT, "2.14", "2.26")); assert PRON2_2_14_26 == [(2, 15)]
PRON2_3_1_9 = hits(K_PRON2, "3.1", "3.9", "eq") + hits(K_SEAUT, "3.1", "3.9"); assert PRON2_3_1_9 == []
PRON2_3_10_17 = sorted(hits(K_PRON2, "3.10", "3.17", "eq") + hits(K_SEAUT, "3.10", "3.17")); assert PRON2_3_10_17 == [(3, 10), (3, 14), (3, 15)]
PRON2_4_16_18 = hits(K_PRON2, "4.16", "4.18", "eq") + hits(K_SEAUT, "4.16", "4.18"); assert PRON2_4_16_18 == []
PRON2_4_9_15 = sorted(hits(K_PRON2, "4.9", "4.15", "eq") + hits(K_SEAUT, "4.9", "4.15")); assert PRON2_4_9_15 == [(4, 11), (4, 15)]
K_PRON1 = ("εγω", "μου", "μοι", "με", "εμου", "εμοι", "εμε"); PRON1_4_16_18 = hits(K_PRON1, "4.16", "4.18", "eq")
assert PRON1_4_16_18 == [(4, 16), (4, 16), (4, 16), (4, 17), (4, 17), (4, 17), (4, 18)]

K_SP_EL = ("σπουδασον", "ελθειν"); SP_EL = phrase(BK0, BK1, K_SP_EL); assert SP_EL == [(4, 9)]
assert ends(RP, "2.22", ".") and ends(RP, "3.2", ",") and ends(RP, "3.3", ",") and ends(RP, "3.4", ",") and ends(RP, "4.10", ".") and ends(SBL, "4.10", "·")

# ---- head words, asserted ----
assert first_word((2, 14)) == "ταυτα" and first_word((2, 15)) == "σπουδασον" and first_word((2, 19)) == "ο" and norm(RP[(2, 19)].split()[1]) == "μεντοι"
assert first_word((2, 20)) == "εν" and norm(RP[(2, 20)].split()[2]) == "δε" and first_word((2, 21)) == "εαν" and norm(RP[(2, 21)].split()[1]) == "ουν"
assert first_word((2, 22)) == "τασ" and norm(RP[(2, 22)].split()[1]) == "δε" and first_word((2, 24)) == "δουλον"
assert first_word((3, 1)) == "τουτο" and first_word((3, 6)) == "εκ" and norm(RP[(3, 6)].split()[2]) == "γαρ" and first_word((3, 10)) == "συ"
assert first_word((3, 14)) == "συ" and first_word((3, 16)) == "πασα" and first_word((3, 17)) == "ινα"
assert first_word((4, 1)) == "διαμαρτυρομαι" and norm(RP[(4, 1)].split()[1]) == "ουν" and first_word((4, 6)) == "εγω" and norm(RP[(4, 6)].split()[1]) == "γαρ"
assert first_word((4, 9)) == "σπουδασον" and first_word((4, 10)) == "δημασ" and norm(RP[(4, 10)].split()[1]) == "γαρ"
assert first_word((4, 16)) == "εν" and first_word((4, 17)) == "ο" and first_word((4, 19)) == "ασπασαι"
assert norm(SBL[(4, 1)].split()[1]) == "ενωπιον" and norm(SBL[(4, 18)].split()[0]) == "ρυσεται"
SBL_CAPS = [k for k in rng(P0, P1) if SBL[k][0].isupper()]
assert SBL_CAPS == [(2, 14), (2, 20), (3, 1), (3, 10), (4, 6), (4, 9), (4, 10), (4, 11), (4, 12), (4, 14), (4, 16), (4, 19), (4, 20), (4, 21), (4, 22)], SBL_CAPS

WEB_SPANS = [("2.14", "2.19"), ("2.20", "2.26"), ("2.14", "2.21"), ("2.22", "2.26"), ("2.20", "2.21"), ("2.14", "2.26"), ("3.1", "3.9"),
             ("3.1", "3.13"), ("3.1", "3.5"), ("3.6", "3.9"), ("3.10", "3.17"), ("3.10", "3.13"), ("3.14", "3.17"), ("4.1", "4.8"),
             ("4.1", "4.5"), ("4.6", "4.8"), ("4.6", "4.15"), ("4.9", "4.15"), ("4.9", "4.18"), ("4.9", "4.21"), ("4.16", "4.18"),
             ("4.16", "4.22"), ("4.19", "4.22")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {("2.14", "2.19"): 129, ("2.20", "2.26"): 147, ("2.14", "2.21"): 185, ("2.22", "2.26"): 91, ("2.20", "2.21"): 56,
                     ("2.14", "2.26"): 276, ("3.1", "3.9"): 149, ("3.1", "3.13"): 214, ("3.1", "3.5"): 68, ("3.6", "3.9"): 81,
                     ("3.10", "3.17"): 144, ("3.10", "3.13"): 65, ("3.14", "3.17"): 79, ("4.1", "4.8"): 176, ("4.1", "4.5"): 106,
                     ("4.6", "4.8"): 70, ("4.6", "4.15"): 168, ("4.9", "4.15"): 98, ("4.9", "4.18"): 182, ("4.9", "4.21"): 220,
                     ("4.16", "4.18"): 84, ("4.16", "4.22"): 135, ("4.19", "4.22"): 51}, WEB_WORDS
WEB_END_2_20_21 = web_ends("2.20", "2.21"); assert WEB_END_2_20_21 == [(2, 20), (2, 21)], WEB_END_2_20_21

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "2Tim_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 2 TIMOTHY (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
assert flag is False
PARA_PART = sorted(k for k in PARA if k >= (2, 14))
assert PARA_PART == [(2, 14), (2, 15), (2, 20), (2, 22), (3, 1), (3, 10), (4, 1), (4, 6), (4, 9), (4, 16), (4, 19), (4, 22)], PARA_PART

def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:2Tim.{r} {sl(RP, r, a, b)} against sbl:2Tim.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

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
    return f"rp:2Tim.{r} {sl(RP, r, a, b)} against sbl:2Tim.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 3:11 (2); WEB word counts are whitespace tokens of 2Tim_web.txt; no morphology layer stands"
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
    notes = devices.strip() + f" WEB words in the span: {web_words(a, b)} (MEASURED)." + COUNT_NOTE
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, are not contiguous, or carry a critical sign): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign (MEASURED by the same collation)."
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"2Tim.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 2Tim_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 2Tim.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "2Tim", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"2Tim.{a}-2Tim.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})







P05 = "P05 (The approved worker and false teachers, 2:14-26)"
P06 = "P06 (The last days, 3:1-9)"
P07 = "P07 (Timothy's example and Scripture, 3:10-17)"
P08 = "P08 (The charge and Paul's departure, 4:1-8)"
P09 = "P09 (Personal notes, first defence, greetings and grace, 4:9-22)"
W = lambda a, b: f"web:2Tim.{a}-2Tim.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W2-1  2:14-19 =================
emit(("2.14", "2.19"),
f"""Onset near: {q('2.14',0,1)} (EXTRACTED): an imperative headed by the neuter plural pronoun, the {lab(K_TAUTA, 'eq')} standing in RP 2 Timothy at {vl(TAUTA)} only (MEASURED), here read as pointing back to the saying of 2:11-13 (INFERRED); then {q('2.14',2,7)} (EXTRACTED), the {lab(K_DIAMART)} standing at {vl(DIAMART)} only (MEASURED). Onset far: the faithful saying, opened by {q('2.11',0,2)} (EXTRACTED; the {plab(K_PISTOS_LOG)} at {vl(PISTOS_LOG)} only, the {lab(K_PISTOS, 'eq')} at {vl(PISTOS)} only, MEASURED), closes {q('2.13',5,8)}, {stop('2.13')} (EXTRACTED and MEASURED). No second-person singular pronoun stands in RP 2:11-13 ({lab(K_PRON2, 'eq')} and {lab(K_SEAUT)}: {vl(PRON2_2_11_13)}, MEASURED); the saying's verbs are read as first person plural and 2:14 as an address to Timothy (INFERRED from endings). Onset seam grade B (the part seam 2:13/14 named in the strategy): near face B, because the head pronoun points back (INFERRED); far face A (a closed saying with a full stop in both editions). Inside: {q('2.15',0,3)} ... {q('2.15',8,12)} (EXTRACTED); {q('2.16',0,4)} (EXTRACTED), whose ground with gar runs through the raised point of 2:17 (RP ends 2:16 with a comma and 2:17 with a raised point, MEASURED) to {q('2.17',8,12)} and the relative {q('2.18',0,4)}, {q('2.18',5,9)} (EXTRACTED). The row is held together by speech about words: the {lab(K_LOG)} stands in RP 2:14-19 at {vl(LOG_2)} (MEASURED), word-fighting (2:14), the word of truth (2:15), their word like gangrene (2:17) (INFERRED). RP full stops in 2:14-19 stand at {vl(RP_STOPS_2_14_19)} only (MEASURED). Then the contrast {q('2.19',0,6)} (EXTRACTED), {q('2.19',7,10)}, with the two inscriptions {q('2.19',11,15)} and {q('2.19',17,25)} (EXTRACTED; the strategy records 2:19 as citing Scripture, REPORTED; this row keeps both citations whole with their formula). Close near: the second inscription ends 2:19, {stop('2.19')}. Close far: {q('2.20',0,3)} (EXTRACTED): a new image with de. Close seam grade B (hard seam 2:19/20): near face A (the sealed citations close the answer to the false teachers, full stop in both editions); far face B, because the {lab(K_THEMEL)} ({vl(THEMEL)} only) and the {lab(K_OIK)} ({vl(OIK)}) put foundation and house side by side (MEASURED for the stems; that the house image grows out of the foundation is INFERRED).""",
[f"{W('2.14','2.19')} remind them; do not fight about words; present yourself approved, handling the word of truth; shun empty chatter; Hymenaeus and Philetus; God's firm foundation stands with this seal",
 f"{q('2.14',0,1)} [WARRANT-onset:near] imperative headed by an anaphoric pronoun",
 f"{q('2.13',5,8)} [WARRANT-onset:far] the faithful saying closed, full stop",
 f"{q('2.16',0,4)} command against empty chatter, inside the row",
 f"{q('2.18',0,4)} relative naming the error, inside the row",
 f"{q('2.19',17,25)} [WARRANT-close:near] the second inscription, full stop",
 f"{q('2.20',0,3)} [WARRANT-close:far] the great house image with de"],
f"""Close at 2:21 instead, one row 2:14-21 ({WW('2.14','2.21')} WEB words, MEASURED): the great house of 2:20 builds on the foundation of 2:19 (see the stems above) and the purging {q('2.21',0,6)} (EXTRACTED) may point back to the men of 2:17-18 (INFERRED), so that 2:20-21 closes the argument against the false teachers. This rival is live. Not taken (MEASURED and INFERRED): 2:20-21 is an image with its application that turns, through the vessel 'useful to the master' and 'prepared for every good work', to the conduct of the Lord's servant in 2:22-26 (the {lab(K_DESPOT)} at {vl(DESPOT)} only and the {lab(K_DOUL)} at {vl(DOUL)} only; the {lab(K_KATHAR)} at {vl(KATHAR)}, MEASURED), and the rival leaves 2:22-26 at {WW('2.22','2.26')} WEB words; 2:14-19 at {WW('2.14','2.19')} sits in the band. Second rival: begin the row at 2:15, since WEB sets paragraph marks at both 2:14 and 2:15 (MEASURED, orientation only), leaving 2:14 to close 2:1-13. Not taken: 2:14 is a fresh imperative whose infinitive of word-fighting is answered inside this part (the {lab(K_MACH)} at {vl(MACH)} only, MEASURED), and the seam 2:13/14 is the parent seam fixed between the two writer parts (REPORTED from the strategy).""",
"Exhortation to the approved worker against false teaching", "exhortation", P05, "medium_low",
f"""Remind and charge; word-fighting; approved workman not ashamed; rightly handling the word of truth; profane empty talk; gangrene; Hymenaeus and Philetus; resurrection already past; firm foundation and seal (EXTRACTED for the words). The {lab(K_PROKOP)} stands in RP 2 Timothy at {vl(PROKOP)} only and the {plab(K_EPI_PLEION)} at {vl(EPI_PLEION)} only (MEASURED): 'they will advance further in ungodliness' (2:16) is answered by 'they will not advance further' (3:9) (INFERRED). The {lab(K_DOKIM)} stands at {vl(DOKIM)} only (MEASURED): approved (2:15) against disqualified (3:8). Second-person singular pronouns in RP 2:14-26: {vl(PRON2_2_14_26)} only (MEASURED). Confidence medium_low because the onset points back and the 2:21 close is a live rival.""")

# ================= W2-2  2:20-26 =================
emit(("2.20", "2.26"),
f"""Onset near: {q('2.20',0,3)} {q('2.20',4,10)} (EXTRACTED). Onset far: {q('2.19',17,25)}, full stop (EXTRACTED). Onset seam grade B (see W2-1): near face B, far face A. Inside: the image ends {q('2.20',16,24)} (EXTRACTED); RP sets a full stop at the end of 2:20, the staged SBLGNT a raised point (MEASURED). Then the application {q('2.21',0,6)}, {q('2.21',7,10)} ... {q('2.21',16,20)} (EXTRACTED): the {lab(K_SKEU)} stands in RP 2 Timothy at {vl(SKEU)} only (MEASURED). Inner hard seam 2:21/22, argued and kept inside: {q('2.22',0,4)} (EXTRACTED) turns the image into imperatives to Timothy; RP sets a raised point after this command and the staged SBLGNT a comma (MEASURED), then {q('2.22',5,10)} (EXTRACTED). The house is carried into the servant: the {lab(K_DESPOT)} at {vl(DESPOT)} only and the {lab(K_DOUL)} at {vl(DOUL)} only (MEASURED) read as master and slave of one household (INFERRED); the {lab(K_KATHAR)} at {vl(KATHAR)} (MEASURED) links the self-purging of 2:21 to the pure heart of 2:22 (INFERRED). Further commands: {q('2.23',0,6)}, {q('2.23',7,10)} (EXTRACTED), and {q('2.24',0,5)} (EXTRACTED); the {lab(K_MACH)} stands at {vl(MACH)} only (MEASURED). The purpose {q('2.25',0,4)}; {q('2.25',5,13)} (EXTRACTED). Close near: {q('2.26',0,6)}, {q('2.26',7,13)}, {stop('2.26')} (EXTRACTED and MEASURED). Close far: {q('3.1',0,2)}, {q('3.1',3,9)} (EXTRACTED): an imperative of knowing whose pronoun points forward to a hoti clause (INFERRED); the {plab(K_TOUTO_DE)} at {vl(TOUTO_DE)} only and the {lab(K_HEMER)} at {vl(HEMER)} (MEASURED). Close seam grade B (hard seam 2:26/3:1): near face A (the hoped-for recovery closes, full stop in both editions); far face B, because the {plab(K_EPIGN)} at {vl(EPIGN)} only and the {lab(K_OPP)} at {vl(OPP)} (MEASURED) carry the opponents of the truth from 2:25 into 3:7-8 (INFERRED).""",
[f"{W('2.20','2.26')} vessels of honour and dishonour in a great house; purge yourself; flee youthful lusts; the Lord's servant must not quarrel; correct opponents in gentleness",
 f"{q('2.20',0,3)} [WARRANT-onset:near] new image with de",
 f"{q('2.19',17,25)} [WARRANT-onset:far] citation closed, full stop",
 f"{q('2.21',0,6)} application of the image with oun, inside the row",
 f"{q('2.22',0,4)} imperative to Timothy, inner hard seam 2:21/22 not cut",
 f"{q('2.26',7,13)} [WARRANT-close:near] purpose closed, full stop",
 f"{q('3.1',0,2)} [WARRANT-close:far] cataphoric imperative, the last days"],
f"""Cut at 2:21/22 (WEB paragraph mark at 2:22, MEASURED, orientation only), giving 2:14-21 ({WW('2.14','2.21')} WEB words) and 2:22-26 ({WW('2.22','2.26')} WEB words) (MEASURED). This rival is live: 2:22 opens a run of commands to Timothy with de, and RP has full stops at the ends of 2:20, 2:21, 2:22 and 2:23 (MEASURED). Not taken (MEASURED and INFERRED): 2:20-21 alone ({WW('2.20','2.21')} WEB words) is too short to stand, and its vessel 'useful to the master, prepared for every good work' is the figure of which 2:22-26 is the plain sense (the master and slave stems and the purity keys above; the {plab(K_ERGON)} at {vl(ERGON)} only, MEASURED); the argument for attaching 2:20-21 backwards is given in W2-1. Second rival: one row 2:14-26 ({WW('2.14','2.26')} WEB words, MEASURED); not taken, far over the band, and 2:19 is a closed answer with a full stop in both editions (MEASURED).""",
"Household image applied to the conduct of the Lord's servant", "exhortation", P05, "medium_low",
f"""Great house; vessels of gold, silver, wood, clay; honour and dishonour; purge oneself; sanctified, useful to the master, prepared for every good work; youthful lusts; righteousness, faith, love, peace; foolish questionings; the Lord's slave; gentleness; repentance; the devil's snare (EXTRACTED for the words). WEB sentence ends in 2:20-21 at {vl(WEB_END_2_20_21)} (MEASURED). Confidence medium_low because the 2:21/22 cut is a live rival with a WEB paragraph start inside the row.""")

# ================= W2-3  3:1-9 =================
emit(("3.1", "3.9"),
f"""Onset near: {q('3.1',0,2)} {q('3.1',3,9)} (EXTRACTED); RP ends 3:1 with a full stop, the staged SBLGNT with a raised point (MEASURED). Onset far: {q('2.26',7,13)}, full stop (EXTRACTED). Onset seam grade B (see W2-2): near face B, far face A. Inside: the ground {q('3.2',0,5)} (EXTRACTED) opens a list of vices that RP runs with commas through 3:4 (MEASURED) to {q('3.5',0,2)}, {q('3.5',3,7)} and the command {q('3.5',8,10)} (EXTRACTED). {q('3.6',0,5)} (EXTRACTED) grounds that command: the {lab(K_TOUTON, 'eq')} stands at {vl(TOUTON)} only (MEASURED). The women {q('3.7',3,8)} (EXTRACTED). The comparison {q('3.8',0,7)}, {q('3.8',8,13)} (EXTRACTED), and the verdict {q('3.9',0,4)}; {q('3.9',5,11)} (EXTRACTED). RP full stops in 3:1-9 stand at {vl(RP_STOPS_3_1_9)} only (MEASURED). No second-person singular pronoun stands in RP 3:1-9 ({vl(PRON2_3_1_9)}, MEASURED); the imperatives of 3:1 and 3:5 are second person singular by the writer's reading (INFERRED). Close near: {q('3.9',12,16)}, {stop('3.9')} (EXTRACTED): the simile of Jannes and Jambres is closed. Close far: {q('3.10',0,5)} (EXTRACTED): the {plab(K_SY_DE)} stands in RP 2 Timothy at {vl(SY_DE)} only (MEASURED), and second-person singular pronouns stand in RP 3:10-17 at {vl(PRON2_3_10_17)} (MEASURED). Close seam grade B (hard seam 3:9/10): near face A (a closed comparison, full stop in both editions); far face B, because the contrastive de sets Timothy against the men of 3:1-9 (INFERRED).""",
[f"{W('3.1','3.9')} difficult times in the last days; men lovers of self; a form of godliness; creeping into houses; as Jannes and Jambres opposed Moses; they will not advance further",
 f"{q('3.1',0,2)} [WARRANT-onset:near] cataphoric imperative of knowing",
 f"{q('2.26',7,13)} [WARRANT-onset:far] purpose closed, full stop",
 f"{q('3.5',8,10)} command inside the row",
 f"{q('3.6',0,5)} ground of the command with gar, inside the row",
 f"{q('3.9',12,16)} [WARRANT-close:near] simile closed, full stop",
 f"{q('3.10',0,5)} [WARRANT-close:far] contrastive address to Timothy"],
f"""One row 3:1-13 ({WW('3.1','3.13')} WEB words, MEASURED): {q('3.13',0,8)} (EXTRACTED) returns to the men of 3:1-9, and the {lab(K_PROKOP)} at {vl(PROKOP)} only (MEASURED) ties 3:13 to 3:9 (INFERRED). Not taken (MEASURED and INFERRED): 3:10 begins the contrast with Timothy and his following of Paul, with the first second-person singular pronoun since 2:15 (second-person singular pronouns in RP 2:14-3:9 stand only at {vl(PRON2_2_14_26 + PRON2_3_1_9)}, MEASURED), and 3:13 stands inside 3:10-17 as the foil for the second address in 3:14; the rival is far over the band. Second rival: cut at 3:5/6, giving {WW('3.1','3.5')} and {WW('3.6','3.9')} WEB words (MEASURED); not taken, because 3:6 grounds the command of 3:5 with gar (INFERRED).""",
"Prophecy of the last days with a vice list and a scriptural comparison", "prophetic_warning", P06, "medium",
f"""Last days; difficult times; a list of vices (lovers of self, lovers of money ... lovers of pleasure rather than lovers of God); form of godliness without its power; weak women always learning; Jannes and Jambres; corrupted mind; disqualified concerning the faith; folly made plain (EXTRACTED for the words). The {lab(K_EUSEB)} stands at {vl(EUSEB)} only and the {lab(K_ASEB)} at {vl(ASEB)} only (MEASURED). The vice list ends with the participles of 3:5 before the command (MEASURED for the punctuation in RP).""")

# ================= W2-4  3:10-17 =================
emit(("3.10", "3.17"),
f"""Onset near: {q('3.10',0,5)} (EXTRACTED). Onset far: {q('3.9',12,16)}, full stop (EXTRACTED). Onset seam grade B (see W2-3): near face B, far face A. Inside: a list of datives runs into 3:11 with {q('3.11',13,15)}; {q('3.11',16,22)} (EXTRACTED; the {lab(K_RHY)} at {vl(RHY)} only, MEASURED), the general rule {q('3.12',0,10)} (EXTRACTED; the {lab(K_DIOK)} at {vl(DIOK)}, MEASURED), and the foil {q('3.13',0,8)}, {q('3.13',9,11)} (EXTRACTED), {stop('3.13')}. Inner hard seam 3:13/14, argued and kept inside: {q('3.14',0,7)}, {q('3.14',8,11)} (EXTRACTED). A second 'you but' address heads a fresh sentence (the {plab(K_SY_DE)} at {vl(SY_DE)} only, MEASURED), but the 'from whom you learned' points back to the teacher whose teaching Timothy followed in 3:10 (INFERRED), so 3:10-13 and 3:14-17 are two halves of one appeal; WEB sets no paragraph mark at 3:14 (MEASURED, see below). Then {q('3.15',2,7)} (EXTRACTED) and {q('3.16',0,2)} {q('3.16',3,4)} (EXTRACTED; the {lab(K_GRAPH)} at {vl(GRAPH)} only, MEASURED); RP ends 3:16 with a raised point and the staged SBLGNT with a comma (MEASURED), and 3:17 is its purpose clause {q('3.17',0,6)} (EXTRACTED). The {lab(K_DIDASKAL)} stands at {vl(DIDASKAL)} (MEASURED): Paul's teaching (3:10) and Scripture profitable for teaching (3:16) frame the row (INFERRED). Close near: {q('3.17',7,11)}, {stop('3.17')} (EXTRACTED). Close far: {q('4.1',0,5)} (EXTRACTED): a solemn charge in the first person with an inferential particle (the {lab(K_DIAMART)} at {vl(DIAMART)} only, MEASURED). Close seam grade B (hard seam 3:17/4:1): near face A (the purpose clause completes the statement about Scripture, full stop in both editions); far face B, because oun draws the charge from what precedes (INFERRED).""",
[f"{W('3.10','3.17')} you followed my teaching and persecutions; all who live godly will be persecuted; remain in what you learned; the sacred writings; all Scripture God-breathed",
 f"{q('3.10',0,5)} [WARRANT-onset:near] contrastive address to Timothy",
 f"{q('3.9',12,16)} [WARRANT-onset:far] simile closed, full stop",
 f"{q('3.13',0,8)} foil of the impostors, full stop, inside the row",
 f"{q('3.14',0,7)} second address, inner hard seam 3:13/14 not cut",
 f"{q('3.17',7,11)} [WARRANT-close:near] purpose clause closed, full stop",
 f"{q('4.1',0,5)} [WARRANT-close:far] solemn charge with oun"],
f"""Cut at 3:13/14 into 3:10-13 ({WW('3.10','3.13')} WEB words) and 3:14-17 ({WW('3.14','3.17')} WEB words) (MEASURED): both halves open with the same 'you but' address and the second turns from persecution to Scripture. Not taken (MEASURED and INFERRED): both halves are short, the WEB sets its paragraph mark at 3:10 and none at 3:14 (MEASURED, orientation only), and 3:14 grounds remaining in what was learned on knowing the teacher of 3:10-11 (INFERRED). Second rival: attach 3:10-13 to 3:1-9 (argued in W2-3). Third rival: carry the row on into the charge of 4:1, which oun draws from Scripture; not taken, because 3:17 is a closed purpose clause with a full stop in both editions and 4:1 opens a new first-person performative charge (EXTRACTED and INFERRED).""",
"Appeal to Paul's example and to Scripture", "exhortation", P07, "medium",
f"""Teaching, conduct, purpose, faith, patience, love, endurance; persecutions at Antioch, Iconium, Lystra; the Lord delivered me; evil men and impostors; from childhood the sacred writings; wise for salvation; every Scripture God-breathed and profitable; teaching, reproof, correction, training in righteousness; the man of God equipped (EXTRACTED for the words). The {plab(K_ERGON)} stands at {vl(ERGON)} only (MEASURED): the vessel prepared for every good work (2:21) and the man of God equipped for it (3:17) (INFERRED). Confidence medium: the 3:13/14 cut is a rival, but without a WEB paragraph start at 3:14.""")

# ================= W2-5  4:1-8 =================
emit(("4.1", "4.8"),
f"""Onset near: {q('4.1',0,5)} (EXTRACTED), with {q('4.1',11,16)}, {q('4.1',17,24)} (EXTRACTED). Onset far: {q('3.17',7,11)}, full stop (EXTRACTED). Onset seam grade B (see W2-4): near face B, far face A. Inside: the commands {q('4.2',0,2)} ... (EXTRACTED), grounded by {q('4.3',0,3)} (EXTRACTED) and ending {q('4.4',8,12)} (EXTRACTED; the {lab(K_MYTH)} at {vl(MYTH)} only, MEASURED). Then {q('4.5',0,4)} ... {q('4.5',9,12)}, {stop('4.5')} (EXTRACTED; the {lab(K_KAKOPATH)} stands in RP at {vl(KAKOPATH)}, in the staged SBLGNT at {vl(KAKOPATH_S)}, MEASURED). Inner hard seam 4:5/6, argued and kept inside: {q('4.6',0,3)}, {q('4.6',4,10)} (EXTRACTED). The particle gar grounds the charge on Paul's coming death (INFERRED), the emphatic 'I' answers the 'you' of 4:5 (INFERRED), and the row is closed by words that answer its opening: the {lab(K_EPIPHAN)} stands in RP 2 Timothy at {vl(EPIPHAN)} only, the {lab(K_KRI)} at {vl(KRI)} only, and the {lab(K_BASIL)} at {vl(BASIL)} only (MEASURED), so the judge and his appearing of 4:1 return in 4:8 (INFERRED). Inside 4:6-8: {q('4.7',0,4)} (EXTRACTED) and {q('4.8',1,6)} ... {q('4.8',16,18)} (EXTRACTED; the {plab(K_EKEINE)} at {vl(EKEINE)} only, the {lab(K_STEPH)} at {vl(STEPH)} only, MEASURED). RP full stops in 4:1-8 stand at {vl(RP_STOPS_4_1_8)} only (MEASURED). Close near: {q('4.8',19,30)}, {stop('4.8')} (EXTRACTED). Close far: {q('4.9',0,4)} (EXTRACTED), an asyndetic imperative to come, ended by a raised point in RP (MEASURED). Close seam grade B (hard seam 4:8/9): near face A (the crown promised to all who love his appearing closes the charge, full stop in both editions); far face B, because the haste of 4:9 is read as prompted by the departure of 4:6 (INFERRED).""",
[f"{W('4.1','4.8')} I charge you before God and Christ Jesus who will judge; preach the word; the time will come; be sober; I am already being poured out; I have fought the good fight; the crown of righteousness",
 f"{q('4.1',0,5)} [WARRANT-onset:near] solemn charge, first person, oun",
 f"{q('3.17',7,11)} [WARRANT-onset:far] purpose clause closed, full stop",
 f"{q('4.5',0,4)} renewed address to Timothy, inside the row",
 f"{q('4.6',0,3)} ground with gar, inner hard seam 4:5/6 not cut",
 f"{q('4.8',19,30)} [WARRANT-close:near] the crown for all who love his appearing, full stop",
 f"{q('4.9',0,4)} [WARRANT-close:far] asyndetic imperative to come"],
f"""Cut at 4:5/6 into 4:1-5 ({WW('4.1','4.5')} WEB words) and 4:6-8 ({WW('4.6','4.8')} WEB words) (MEASURED): the charge to Timothy closes with a full stop in both editions at 4:5, WEB sets a paragraph mark at 4:6 (MEASURED, orientation only), and 4:6-8 is the familiar valediction. This rival is live. Not taken (MEASURED and INFERRED): 4:6 opens with gar and is the ground of the charge, and the appearing and the judge of 4:1 return in 4:8 (stems above), so the charge and its ground make one unit; the merged row ({WW('4.1','4.8')} WEB words) is a little over the band. Second rival: 4:1-5 and then 4:6-15 ({WW('4.6','4.15')} WEB words, MEASURED), joining the departure to the call to come quickly; not taken, because 4:9 opens a run of personal notes without a connective (EXTRACTED: {q('4.9',0,4)}) and the inclusio closes at 4:8.""",
"Solemn charge with the apostle's valediction", "charge", P08, "medium_low",
f"""Charge before God and Christ Jesus; judge the living and the dead; appearing and kingdom; preach the word; in season and out; itching ears; myths; be sober, suffer, evangelist, ministry; poured out as a drink offering; departure; the good fight, the course, the faith kept; crown of righteousness; righteous judge; that day; all who have loved his appearing (EXTRACTED for the words). The row is {WW('4.1','4.8')} WEB words (MEASURED), above the 170-word band edge. Confidence medium_low: the onset points back (oun) and the row holds a sentence-safe inner break at 4:5/6 with a WEB paragraph start.""")

# ================= W2-6  4:9-15 =================
emit(("4.9", "4.15"),
f"""Onset near: {q('4.9',0,4)} (EXTRACTED); the {plab(K_SP_EL)} at {vl(SP_EL)} only, the {lab(K_SPOUD, 'eq')} at {vl(SPOUD)} and the {lab(K_ELTH, 'eq')} at {vl(ELTH)} (MEASURED). Onset far: {q('4.8',19,30)}, full stop (EXTRACTED). Onset seam grade B (see W2-5): near face B, far face A. Inside: {q('4.10',0,3)}, {q('4.10',4,7)} (EXTRACTED), {q('4.11',0,4)} (EXTRACTED; RP 4:11 holds a full stop after this clause, MEASURED), {q('4.12',0,4)} (EXTRACTED), {q('4.13',0,9)} (EXTRACTED), and {q('4.14',0,6)}; {q('4.14',7,14)} (EXTRACTED): a run of short notes on companions, errands and an opponent. Second-person singular pronouns in RP 4:9-15: {vl(PRON2_4_9_15)} (MEASURED). Close near: {q('4.15',0,3)}, {q('4.15',4,9)}, {stop('4.15')} (EXTRACTED). Close far: {q('4.16',0,4)} (EXTRACTED): a dated narrative of a past event (the {lab(K_APOLOG)} at {vl(APOLOG)} only, MEASURED). Close seam grade B (hard seam 4:15/16): near face A (the warning about Alexander closes with a full stop in both editions); far face B, because the {lab(K_EGKAT)} stands at {vl(EGKAT)} only (MEASURED), so the desertion at the first defence echoes the desertion of Demas (INFERRED).""",
[f"{W('4.9','4.15')} come to me quickly; Demas has left me; only Luke is with me; bring Mark, the cloak and the books; Alexander the coppersmith did me much harm",
 f"{q('4.9',0,4)} [WARRANT-onset:near] asyndetic imperative to come",
 f"{q('4.8',19,30)} [WARRANT-onset:far] charge closed, full stop",
 f"{q('4.10',0,3)} ground with gar, inside the row",
 f"{q('4.15',4,9)} [WARRANT-close:near] ground of the warning, full stop",
 f"{q('4.16',0,4)} [WARRANT-close:far] narrative of the first defence"],
f"""One row 4:9-18 ({WW('4.9','4.18')} WEB words, MEASURED): the deserters of 4:10 and 4:16 share one verb stem (above), and the Lord's repaying of Alexander (4:14) is answered by the Lord standing by Paul (4:17) (INFERRED). Not taken (MEASURED and INFERRED): 4:16 opens a narrative with its own time phrase and closes in a doxology with Amen (the {lab(K_AMEN, 'eq')} stands in RP at {vl(AMEN)}, MEASURED), a unit of its own; the merged row is over the band. Second rival: one row 4:9-21 ({WW('4.9','4.21')} WEB words, MEASURED), framed by the two calls to come (the {lab(K_SPOUD, 'eq')} and {lab(K_ELTH, 'eq')} counts above); not taken, because it would swallow the first defence and the greetings and is far over the band.""",
"Personal notes on companions, errands and an opponent", "personal_notes", P09, "medium",
f"""Demas, Crescens, Titus, Luke, Mark, Tychicus, Carpus, Alexander the coppersmith; Thessalonica, Galatia, Dalmatia, Ephesus, Troas; the cloak, the books, the parchments (EXTRACTED for the words). RP 4:10 ends with a full stop after a list of destinations that the staged SBLGNT ends with a raised point (MEASURED). The row is short ({WW('4.9','4.15')} WEB words, MEASURED) because the notes are short.""")

# ================= W2-7  4:16-18 =================
emit(("4.16", "4.18"),
f"""Onset near: {q('4.16',0,4)} {q('4.16',5,7)}, {q('4.16',8,11)} (EXTRACTED); RP ends 4:16 with a full stop after the wish {q('4.16',12,14)} (EXTRACTED), where the staged SBLGNT sets a dash (MEASURED). Onset far: {q('4.15',4,9)}, full stop (EXTRACTED). Onset seam grade B (see W2-6): near face B, far face A. Inside: {q('4.17',0,4)} (EXTRACTED), the purpose {q('4.17',8,13)} (EXTRACTED), and {q('4.17',19,23)} (EXTRACTED); then {q('4.18',0,8)} (EXTRACTED). The {lab(K_RHY)} stands in RP 2 Timothy at {vl(RHY)} only (MEASURED): the deliverance of 4:17 grounds the confidence of 4:18 (INFERRED). First-person singular pronouns in RP 4:16-18 ({lab(K_PRON1, 'eq')}): {vl(PRON1_4_16_18)} (MEASURED); second-person singular pronouns: {vl(PRON2_4_16_18)} (MEASURED). Close near: the doxology {q('4.18',17,25)} (EXTRACTED), {stop('4.18')}; RP 4:18 holds {N_STOP_4_18} full stops (MEASURED); the {lab(K_DOXA, 'eq')} at {vl(DOXA)} only (MEASURED). Close far: {q('4.19',0,3)} {q('4.19',4,7)} (EXTRACTED): an asyndetic imperative of greeting (the {lab(K_ASPA)} at {vl(ASPA)} only, MEASURED). Close seam grade A (hard seam 4:18/19): near face A (a doxology with Amen and a full stop in both editions); far face A (the greetings begin without connective).""",
[f"{W('4.16','4.18')} at my first defence no one stood with me; the Lord stood by me and strengthened me; delivered from the lion's mouth; to him be the glory for ever, Amen",
 f"{q('4.16',0,4)} [WARRANT-onset:near] dated narrative of the first defence",
 f"{q('4.15',4,9)} [WARRANT-onset:far] warning closed, full stop",
 f"{q('4.17',0,4)} the Lord's help, inside the row",
 f"{q('4.18',17,25)} [WARRANT-close:near] doxology with Amen, full stop",
 f"{q('4.19',0,3)} [WARRANT-close:far] asyndetic greeting"],
f"""One row 4:16-22 ({WW('4.16','4.22')} WEB words, MEASURED, inside the band): the narrative and the closing greetings would form one final section. Not taken (MEASURED and INFERRED): the doxology with Amen closes 4:16-18 (above), and 4:19 turns to commands of greeting and travel notes addressed to Timothy without a connective. Second rival: join 4:16-18 to 4:9-15 (argued in W2-6).""",
"Narrative of the first defence ending in doxology", "narrative_with_doxology", P09, "medium",
f"""First defence; no one came to my side; may it not be counted against them; the Lord stood by me and strengthened me; the proclamation fulfilled; all the Gentiles; the lion's mouth; every evil work; his heavenly kingdom; glory for ever and ever, Amen (EXTRACTED for the words). The {lab(K_BASIL)} stands at {vl(BASIL)} only (MEASURED): the kingdom of 4:1 returns as the heavenly kingdom of 4:18 (INFERRED).""")

# ================= W2-8  4:19-22 =================
emit(("4.19", "4.22"),
f"""Onset near: {q('4.19',0,3)}, {q('4.19',4,7)} (EXTRACTED). Onset far: {q('4.18',17,25)}, full stop (EXTRACTED). Onset seam grade A (see W2-7). Inside: {q('4.20',0,3)}; {q('4.20',4,9)} (EXTRACTED); {q('4.21',0,3)} (EXTRACTED), the second call to come (see W2-6 for the {lab(K_SPOUD, 'eq')}), and {q('4.21',4,6)} ... (EXTRACTED); RP 4:21 holds {N_STOP_4_21} full stops (MEASURED). Close near: the wish {q('4.22',0,7)} and the grace {q('4.22',8,12)} (EXTRACTED), {stop('4.22')}; RP 4:22 holds {N_STOP_4_22} full stops (MEASURED); the {lab(K_CHARIS, 'eq')} stands at {vl(CHARIS)} only (MEASURED), so the grace of the greeting returns at the end (INFERRED). Close far: none; the book ends. Close seam grade A on the near face (the letter ends; the far face is the book's end).""",
[f"{W('4.19','4.22')} greet Prisca and Aquila; Erastus stayed at Corinth; come before winter; greetings from Eubulus and all the brothers; the Lord with your spirit; grace with you",
 f"{q('4.19',0,3)} [WARRANT-onset:near] asyndetic greeting",
 f"{q('4.18',17,25)} [WARRANT-onset:far] doxology with Amen, full stop",
 f"{q('4.21',0,3)} second call to come, inside the row",
 f"{q('4.22',8,12)} [WARRANT-close:near] grace, end of the book"],
f"""Give 4:22 its own place apart from the greetings (WEB sets a paragraph mark at 4:22, MEASURED, orientation only). Not taken (INFERRED): a two-clause wish and grace is no unit of its own, and the greetings and the benediction together form the letter's closing. Second rival: move 4:21a, the call to come before winter, back to the notes of 4:9-15, which it echoes (the {lab(K_SPOUD, 'eq')} at {vl(SPOUD)}, MEASURED); not taken, because rows end only at verse ends and 4:21 holds the call and the greetings in one verse (MEASURED for the two full stops). The row is short ({WW('4.19','4.22')} WEB words, MEASURED) because the closing is short.""",
"Final greetings and epistolary benediction", "closing", P09, "medium",
f"""Prisca and Aquila; the house of Onesiphorus (the {lab(K_OIK)} at {vl(OIK)}, MEASURED: the household of 1:16 returns here, INFERRED); Erastus, Corinth; Trophimus, Miletus; before winter; Eubulus, Pudens, Linus, Claudia, all the brothers; the Lord with your spirit; grace with you; Amen (EXTRACTED for the words). Witness pair: the staged SBLGNT has 'the Lord' without 'Jesus Christ' under a critical sign and no Amen at the end of the book; the {lab(K_AMEN, 'eq')} stands in the staged SBLGNT at {vl(AMEN_S)} only (MEASURED); no seam rests on these. Confidence medium: a short row whose second rival (4:21a with 4:9-15) is real but blocked by the verse-end rule.""")

# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"2Tim\.(\d+)\.(\d+)-2Tim\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (2, 14) <= k <= (4, 22)]
    if flat != want:
        sys.exit("spans do not tile 2:14-4:22 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):2Tim\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 2:14-4:22 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
