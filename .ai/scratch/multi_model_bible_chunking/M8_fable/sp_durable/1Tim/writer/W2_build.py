#!/usr/bin/env python3
"""Writer W2 build: 1 Timothy 4:1-6:21 (T743, lean process v1, writer part W2 of two). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated
from the exact search key it names. Refuses to write on a failed assert.
Template: sp_durable/2Thess/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W2.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1Tim_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:1Tim.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:1Tim.{r} {sl(SBL, r, a, b)}"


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


BK0, BK1 = "1.1", "6.21"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "4.1", "6.21"     # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (6, 21) and len(KEYS) == 113
QM = ";"                   # the staged texts carry the Greek question mark as U+003B
ABSENT = {("6.5", 14, 17)}  # RP words with no counterpart anywhere in the staged SBLGNT (asserted inside disclosure)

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
assert RP_STOPS == [(4, 3), (4, 5), (4, 6), (4, 7), (4, 8), (4, 9), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 15), (4, 16), (5, 2), (5, 3),
                    (5, 4), (5, 5), (5, 6), (5, 7), (5, 8), (5, 10), (5, 12), (5, 13), (5, 14), (5, 15), (5, 16), (5, 17), (5, 18), (5, 19), (5, 20),
                    (5, 21), (5, 22), (5, 23), (5, 24), (5, 25), (6, 1), (6, 2), (6, 5), (6, 8), (6, 9), (6, 10), (6, 11), (6, 12), (6, 16), (6, 19), (6, 21)], RP_STOPS
SBL_STOPS = stops(SBL, P0, P1)
assert SBL_STOPS == [(4, 3), (4, 5), (4, 7), (4, 8), (4, 10), (4, 11), (4, 12), (4, 13), (4, 14), (4, 16), (5, 2), (5, 3), (5, 4), (5, 6), (5, 8),
                     (5, 10), (5, 13), (5, 15), (5, 16), (5, 18), (5, 20), (5, 21), (5, 22), (5, 23), (5, 25), (6, 1), (6, 2), (6, 5), (6, 8), (6, 10),
                     (6, 11), (6, 12), (6, 16), (6, 19), (6, 21)], SBL_STOPS
RP_QM = [k for k in rng(P0, P1) if QM in RP[k]]; assert RP_QM == []
SBL_QM = [k for k in rng(P0, P1) if QM in SBL[k]]; assert SBL_QM == []
CLOSES = ["4.5", "4.11", "4.16", "5.2", "5.8", "5.16", "5.25", "6.2", "6.10", "6.16", "6.19", "6.21"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
assert ends(RP, "3.16", ".") and ends(SBL, "3.16", ".")
assert ends(RP, "4.4", "·") and ends(SBL, "4.4", ",") and ends(RP, "4.1", ",") and ends(RP, "4.2", ",")
assert ends(RP, "4.9", ".") and ends(SBL, "4.9", ",")
assert ends(RP, "5.1", "·") and ends(SBL, "5.1", ",")
assert ends(RP, "5.7", ".") and ends(SBL, "5.7", "·")
assert ends(RP, "6.3", ",") and ends(RP, "6.4", ",") and ends(RP, "6.6", "·") and ends(RP, "6.7", "·")
assert ends(RP, "6.13", ",") and ends(RP, "6.14", ",") and ends(RP, "6.15", ",")
assert ends(RP, "6.17", "·") and ends(RP, "6.18", ",") and ends(RP, "6.20", "·") and ends(SBL, "6.20", ",")
RP_STOPS_4_1_5 = stops(RP, "4.1", "4.5"); assert RP_STOPS_4_1_5 == [(4, 3), (4, 5)]
RP_STOPS_6_3_10 = stops(RP, "6.3", "6.10"); assert RP_STOPS_6_3_10 == [(6, 5), (6, 8), (6, 9), (6, 10)]
RP_STOPS_6_13_16 = stops(RP, "6.13", "6.16"); assert RP_STOPS_6_13_16 == [(6, 16)]
RP_STOPS_6_17_19 = stops(RP, "6.17", "6.19"); assert RP_STOPS_6_17_19 == [(6, 19)]
N_STOP_6_2 = RP[(6, 2)].count("."); assert N_STOP_6_2 == 2 and SBL[(6, 2)].count(".") == 2
N_STOP_6_16 = RP[(6, 16)].count("."); assert N_STOP_6_16 == 2 and SBL[(6, 16)].count(".") == 1
N_STOP_6_21 = RP[(6, 21)].count("."); assert N_STOP_6_21 == 3 and SBL[(6, 21)].count(".") == 2
assert RP[(6, 2)].split()[21].endswith(".") and RP[(6, 5)].split()[13].endswith(".")
TH_316 = [w for w in RP[(3, 16)].split() if norm(w).endswith("θη")]; assert len(TH_316) == 6

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_PNEUM = ("πνευμ",); PNEUM = hits(K_PNEUM, BK0, BK1); assert PNEUM == [(3, 16), (4, 1), (4, 1), (4, 12)]
PNEUM_S = hits(K_PNEUM, BK0, BK1, wit=SBL); assert PNEUM_S == [(3, 16), (4, 1), (4, 1)]
K_EUCH = ("ευχαριστ",); EUCH = hits(K_EUCH, BK0, BK1); assert EUCH == [(2, 1), (4, 3), (4, 4)]
K_PISTOS = ("πιστοσ", "ο", "λογοσ"); PISTOS = phrase(BK0, BK1, K_PISTOS); assert PISTOS == [(1, 15), (3, 1), (4, 9)]
K_GYMN = ("γυμν",); GYMN = hits(K_GYMN, BK0, BK1); assert GYMN == [(4, 7), (4, 8)]
K_MYTH = ("μυθ",); MYTH = hits(K_MYTH, BK0, BK1); assert MYTH == [(1, 4), (4, 7)]
K_BEBEL = ("βεβηλ",); BEBEL = hits(K_BEBEL, BK0, BK1); assert BEBEL == [(1, 9), (4, 7), (6, 20)]
K_TAUTA = ("ταυτα",); TAUTA = hits(K_TAUTA, BK0, BK1, "eq"); assert TAUTA == [(3, 14), (4, 6), (4, 11), (4, 15), (5, 7), (5, 21), (6, 2), (6, 11)]
K_PARANG = ("παραγγελ",); PARANG = hits(K_PARANG, BK0, BK1); assert PARANG == [(1, 5), (1, 18), (4, 11), (5, 7), (6, 13), (6, 17)]
K_PARANG2 = ("παρηγγελ",); assert hits(K_PARANG2, BK0, BK1) == []
K_DIDASKE = ("διδασκε",); DIDASKE = hits(K_DIDASKE, BK0, BK1, "eq"); assert DIDASKE == [(4, 11), (6, 2)]
K_HETERO = ("ετεροδιδασκαλ",); HETERO = hits(K_HETERO, BK0, BK1); assert HETERO == [(1, 3), (6, 3)]
K_NEOT = ("νεοτ",); NEOT = hits(K_NEOT, BK0, BK1); assert NEOT == [(4, 12)]
K_NEOTER = ("νεωτερ",); NEOTER = hits(K_NEOTER, BK0, BK1); assert NEOTER == [(5, 1), (5, 2), (5, 11), (5, 14)]
K_PRESB = ("πρεσβυτ",); PRESB = hits(K_PRESB, BK0, BK1); assert PRESB == [(4, 14), (5, 1), (5, 2), (5, 17), (5, 19)]
K_HAGNEIA = ("αγνεια",); HAGNEIA = hits(K_HAGNEIA, BK0, BK1, "eq"); assert HAGNEIA == [(4, 12), (5, 2)]
K_PARAKALEI = ("παρακαλει",); PARAKALEI = hits(K_PARAKALEI, BK0, BK1, "eq"); assert PARAKALEI == [(5, 1), (6, 2)]
K_ADELPH = ("αδελφ",); ADELPH = hits(K_ADELPH, BK0, BK1); assert ADELPH == [(4, 6), (5, 1), (5, 2), (6, 2)]
K_CHER = ("χηρ",); CHER = hits(K_CHER, BK0, BK1); assert CHER == [(5, 3), (5, 3), (5, 4), (5, 5), (5, 9), (5, 11), (5, 16), (5, 16)]
K_ONTOS = ("οντωσ",); ONTOS = hits(K_ONTOS, BK0, BK1, "eq"); assert ONTOS == [(5, 3), (5, 5), (5, 16)]
ONTOS_S = hits(K_ONTOS, BK0, BK1, "eq", SBL); assert ONTOS_S == [(5, 3), (5, 5), (5, 16), (6, 19)]
K_EIDETIS = ("ει", "δε", "τισ"); EIDETIS = phrase(BK0, BK1, K_EIDETIS); assert EIDETIS == [(3, 5), (5, 4), (5, 8)]
K_IDI = ("ιδι",); IDI_5 = hits(K_IDI, "5.3", "5.8"); assert IDI_5 == [(5, 4), (5, 8)]
K_EPARK = ("επαρκ", "επηρκ"); EPARK = hits(K_EPARK, BK0, BK1); assert EPARK == [(5, 10), (5, 16), (5, 16)]
K_PARAIT = ("παραιτ",); PARAIT = hits(K_PARAIT, BK0, BK1); assert PARAIT == [(4, 7), (5, 11)]
K_GAM = ("γαμ",); GAM = hits(K_GAM, BK0, BK1); assert GAM == [(4, 3), (5, 11), (5, 14)]
K_EI = ("ει",); EI_510 = hits(K_EI, "5.10", "5.10", "eq"); assert len(EI_510) == 5
K_HAMART = ("αμαρτ",); HAMART = hits(K_HAMART, BK0, BK1); assert HAMART == [(1, 9), (1, 15), (5, 20), (5, 22), (5, 24)]
K_PRODEL = ("προδηλ",); PRODEL = hits(K_PRODEL, BK0, BK1); assert PRODEL == [(5, 24), (5, 25)]
K_ERG = ("εργ",); ERG_5 = hits(K_ERG, "5.17", "5.25"); assert ERG_5 == [(5, 18), (5, 25)]
K_DESPOT = ("δεσποτ",); DESPOT = hits(K_DESPOT, BK0, BK1); assert DESPOT == [(6, 1), (6, 2)]
K_DOUL = ("δουλ",); DOUL = hits(K_DOUL, BK0, BK1); assert DOUL == [(6, 1), (6, 2)]
K_PORISM = ("πορισμ",); PORISM = hits(K_PORISM, BK0, BK1); assert PORISM == [(6, 5), (6, 6)]
K_EUSEB = ("ευσεβ",); EUSEB = hits(K_EUSEB, BK0, BK1); assert EUSEB == [(2, 2), (3, 16), (4, 7), (4, 8), (5, 4), (6, 3), (6, 5), (6, 6), (6, 11)]
K_PLOU = ("πλου",); PLOU = hits(K_PLOU, BK0, BK1); assert PLOU == [(6, 9), (6, 17), (6, 17), (6, 17), (6, 18)]
K_EPILAB = ("επιλαβ",); EPILAB = hits(K_EPILAB, BK0, BK1); assert EPILAB == [(6, 12), (6, 19)]
K_AIONIOU_ZOES = ("αιωνιου", "ζωησ"); AIONIOU_ZOES = phrase(BK0, BK1, K_AIONIOU_ZOES); assert AIONIOU_ZOES == [(6, 12), (6, 19)]
AIONIOU_ZOES_S = phrase(BK0, BK1, K_AIONIOU_ZOES, SBL); assert AIONIOU_ZOES_S == [(6, 12)]
K_HOMOLOG = ("ομολογ", "ωμολογ"); HOMOLOG = hits(K_HOMOLOG, BK0, BK1); assert HOMOLOG == [(3, 16), (6, 12), (6, 12), (6, 13)]
K_KALEN_HOM = ("καλην", "ομολογιαν"); KALEN_HOM = phrase(BK0, BK1, K_KALEN_HOM); assert KALEN_HOM == [(6, 12), (6, 13)]
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(1, 17), (6, 16), (6, 21)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == [(1, 17), (6, 16)]
K_MONOS = ("μονοσ",); MONOS = hits(K_MONOS, BK0, BK1, "eq"); assert MONOS == [(6, 15), (6, 16)]
K_MONO = ("μονω",); MONO = hits(K_MONO, BK0, BK1, "eq"); assert MONO == [(1, 17)]
K_TIMOTHEE = ("τιμοθεε",); TIMOTHEE = hits(K_TIMOTHEE, BK0, BK1, "eq"); assert TIMOTHEE == [(1, 18), (6, 20)]
K_PARATH = ("παραθηκ", "παρατιθ"); PARATH = hits(K_PARATH, BK0, BK1); assert PARATH == [(1, 18), (6, 20)]
K_ASTOCH = ("αστοχ", "ηστοχ"); ASTOCH = hits(K_ASTOCH, BK0, BK1); assert ASTOCH == [(1, 6), (6, 21)]
K_PERI_PISTIN = ("περι", "την", "πιστιν"); PERI_PISTIN = phrase(BK0, BK1, K_PERI_PISTIN); assert PERI_PISTIN == [(1, 19), (6, 21)]
K_CHARIS = ("χαρισ",); CHARIS = hits(K_CHARIS, BK0, BK1, "eq"); assert CHARIS == [(1, 2), (1, 14), (6, 21)]
K_PRON2 = ("συ", "σου", "σοι", "σε"); K_SEAUT = ("σεαυτ",)
PRON2_4_1_5 = hits(K_PRON2, "4.1", "4.5", "eq") + hits(K_SEAUT, "4.1", "4.5"); assert PRON2_4_1_5 == []
PRON2_4_6_16 = sorted(hits(K_PRON2, "4.6", "4.16", "eq") + hits(K_SEAUT, "4.6", "4.16")); assert PRON2_4_6_16 == [(4, 7), (4, 12), (4, 14), (4, 14), (4, 15), (4, 16), (4, 16), (4, 16)], PRON2_4_6_16
PRON2_6_3_10 = hits(K_PRON2, "6.3", "6.10", "eq") + hits(K_SEAUT, "6.3", "6.10"); assert PRON2_6_3_10 == []
PRON2_6_11_16 = hits(K_PRON2, "6.11", "6.16", "eq"); assert PRON2_6_11_16 == [(6, 11), (6, 13), (6, 14)]
PRON2_6_17_19 = hits(K_PRON2, "6.17", "6.19", "eq") + hits(K_SEAUT, "6.17", "6.19"); assert PRON2_6_17_19 == []

# ---- head words, asserted ----
assert first_word((4, 1)) == "το" and norm(RP[(4, 1)].split()[1]) == "δε" and first_word((4, 4)) == "οτι"
assert first_word((4, 6)) == "ταυτα" and first_word((4, 11)) == "παραγγελλε" and first_word((4, 12)) == "μηδεισ"
assert first_word((5, 1)) == "πρεσβυτερω" and first_word((5, 3)) == "χηρασ" and first_word((5, 9)) == "χηρα"
assert first_word((5, 11)) == "νεωτερασ" and norm(RP[(5, 11)].split()[1]) == "δε" and first_word((5, 17)) == "οι"
assert first_word((5, 19)) == "κατα" and first_word((5, 23)) == "μηκετι" and first_word((5, 24)) == "τινων"
assert first_word((6, 1)) == "οσοι" and first_word((6, 3)) == "ει" and first_word((6, 6)) == "εστιν" and norm(RP[(6, 6)].split()[1]) == "δε"
assert first_word((6, 11)) == "συ" and norm(RP[(6, 11)].split()[1]) == "δε" and first_word((6, 17)) == "τοισ" and first_word((6, 20)) == "ω"
assert norm(RP[(6, 2)].split()[22]) == "ταυτα" and norm(RP[(6, 2)].split()[1]) == "δε"
# staged SBLGNT: initial capitals in 4:1-6:21 (a layout fact; read as its paragraph starts only by the writer, INFERRED)
SBL_CAPS = [k for k in rng(P0, P1) if SBL[k][0].isupper()]
assert SBL_CAPS == [(4, 1), (4, 6), (4, 11), (5, 1), (5, 3), (5, 9), (5, 17), (5, 24), (6, 1), (6, 11), (6, 17), (6, 20)], SBL_CAPS
assert SBL[(6, 2)].split()[22] == "Ταῦτα" and SBL[(4, 7)].split()[7] == "γύμναζε" and SBL[(5, 13)].split()[0][0].islower()

WEB_SPANS = [("4.1", "4.5"), ("4.6", "4.11"), ("4.6", "4.10"), ("4.11", "4.16"), ("4.12", "4.16"), ("4.1", "4.11"), ("4.12", "5.2"),
             ("5.1", "5.2"), ("5.1", "5.8"), ("5.3", "5.8"), ("5.9", "5.16"), ("5.3", "5.16"), ("5.9", "5.10"), ("5.11", "5.16"),
             ("5.17", "5.25"), ("5.17", "5.22"), ("5.23", "5.25"), ("5.17", "5.18"), ("5.19", "5.25"), ("6.1", "6.2"), ("5.17", "6.2"),
             ("6.3", "6.10"), ("6.3", "6.5"), ("6.6", "6.10"), ("6.11", "6.16"), ("6.11", "6.12"), ("6.13", "6.16"), ("6.17", "6.19"),
             ("6.20", "6.21"), ("6.17", "6.21"), ("6.11", "6.19"), ("6.1", "6.10")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {("4.1", "4.5"): 97, ("4.6", "4.11"): 119, ("4.6", "4.10"): 114, ("4.11", "4.16"): 117, ("4.12", "4.16"): 112,
                     ("4.1", "4.11"): 216, ("4.12", "5.2"): 140, ("5.1", "5.2"): 28, ("5.1", "5.8"): 138, ("5.3", "5.8"): 110,
                     ("5.9", "5.16"): 171, ("5.3", "5.16"): 281, ("5.9", "5.10"): 59, ("5.11", "5.16"): 112, ("5.17", "5.25"): 187,
                     ("5.17", "5.22"): 131, ("5.23", "5.25"): 56, ("5.17", "5.18"): 53, ("5.19", "5.25"): 134, ("6.1", "6.2"): 64,
                     ("5.17", "6.2"): 251, ("6.3", "6.10"): 168, ("6.3", "6.5"): 75, ("6.6", "6.10"): 93, ("6.11", "6.16"): 133,
                     ("6.11", "6.12"): 47, ("6.13", "6.16"): 86, ("6.17", "6.19"): 79, ("6.20", "6.21"): 37, ("6.17", "6.21"): 116,
                     ("6.11", "6.19"): 212, ("6.1", "6.10"): 232}, WEB_WORDS
WEB_END_4_1_5 = web_ends("4.1", "4.5"); assert WEB_END_4_1_5 == [(4, 3), (4, 4), (4, 5)], WEB_END_4_1_5
WEB_END_6_13_16 = web_ends("6.13", "6.16"); assert WEB_END_6_13_16 == [(6, 15), (6, 16)], WEB_END_6_13_16

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "1Tim_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 TIMOTHY (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_INSIDE_LAST = flag      # a mark after the last numbered line stands inside 6:21 (before the grace)
assert PARA_INSIDE_LAST is True
PARA_PART = sorted(k for k in PARA if k >= (4, 1))
assert PARA_PART == [(4, 1), (4, 6), (4, 12), (5, 1), (5, 3), (5, 9), (5, 11), (5, 17), (5, 19), (5, 23), (5, 24), (6, 1), (6, 3), (6, 6),
                     (6, 11), (6, 17), (6, 20)], PARA_PART

# ---- further claims made in rows, asserted ----
assert len(hits(K_EUSEB, "6.3", "6.10")) == 3
assert len(hits(K_PLOU, "6.17", "6.18")) == 4 and len(PLOU) == 5
assert ends(RP, "6.12", ".") and ends(SBL, "6.12", ".") and ends(RP, "5.10", ".") and ends(RP, "4.15", ".") and ends(SBL, "4.15", "·")
assert RP[(4, 16)].split()[4].endswith(".") and SBL[(4, 16)].split()[4].endswith("·")
for _k in [(6, 1), (6, 2)]:
    assert [norm(w) for w in RP[_k].split()] == [norm(w) for w in SBL[_k].split()], _k
assert norm(SBL[(6, 16)].split()[-1]) == "αμην" and SBL[(6, 16)].split()[-2].endswith("·")

def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:1Tim.{r} {sl(RP, r, a, b)} against sbl:1Tim.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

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
    return f"rp:1Tim.{r} {sl(RP, r, a, b)} against sbl:1Tim.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 5:16 (2); WEB word counts are whitespace tokens of 1Tim_web.txt; no morphology layer stands"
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
              + (", ".join(f"1Tim.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1Tim_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1Tim.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "1Tim", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"1Tim.{a}-1Tim.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})




P08 = "P08 (Apostasy and Timothy's ministry, 4:1-16)"
P09 = "P09 (Groups in the assembly, 5:1-6:2)"
P10 = "P10 (False teachers and riches, 6:3-10)"
P11 = "P11 (Charge to the man of God and doxology, 6:11-16)"
P12 = "P12 (The rich; final charge and grace, 6:17-21)"
W = lambda a, b: f"web:1Tim.{a}-1Tim.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W2-1  4:1-5 =================
emit(("4.1", "4.5"),
f"""Onset near: {q('4.1',0,4)} (EXTRACTED): a speech formula naming the Spirit as speaker, with the particle de, whose content follows in a hoti clause, {q('4.1',9,12)} (EXTRACTED). Onset far: the confession of 3:16 closes {q('3.16',23,25)}, {stop('3.16')} (EXTRACTED and MEASURED); RP 3:16 holds {len(TH_316)} words ending -thē in a row of short clauses (MEASURED; that they are aorist passives is the writer's reading, INFERRED). Onset seam grade B: near face B, because the particle de and the {lab(K_PNEUM)} ({vl(PNEUM)} in RP, MEASURED; the staged SBLGNT lacks the 4:12 hit) tie the prophecy of falling away to the confessed mystery (the contrast is INFERRED); far face A (a closed confession with a full stop in both editions). Inside: the falling away is described by a participle chain running from 4:1 into 4:3 (RP ends 4:1 and 4:2 with commas, MEASURED): {q('4.2',0,2)}, {q('4.3',0,1)}, {q('4.3',2,3)} (EXTRACTED), and the relative {q('4.3',4,7)} (EXTRACTED). RP sets a full stop at the end of 4:3 and then {q('4.4',0,4)} (EXTRACTED): a causal particle grounds the claim about created food (INFERRED), RP ends 4:4 with a raised point (MEASURED), and 4:5 gives the ground of 4:4 with gar. The {lab(K_EUCH)} stands in RP 1 Timothy at {vl(EUCH)} only (MEASURED): the thanksgiving of 4:3 is taken up in 4:4. RP full stops in 4:1-5 stand at {vl(RP_STOPS_4_1_5)} only (MEASURED). Close near: {q('4.5',0,6)}, {stop('4.5')} (EXTRACTED). Close far: {q('4.6',0,6)} (EXTRACTED): an anaphoric pronoun heads a period addressed to Timothy (the {lab(K_TAUTA, 'eq')} stands in RP 1 Timothy at {vl(TAUTA)}, MEASURED). No second-person singular pronoun stands in RP 4:1-5 ({lab(K_PRON2, 'eq')} and {lab(K_SEAUT)}: {vl(PRON2_4_1_5)}, MEASURED), while 4:6-16 has them at {vl(PRON2_4_6_16)} (MEASURED); the person of the verbs is the writer's reading (INFERRED). Close seam grade B: near face A (a ground clause ending on the word of God and prayer, full stop in both editions); far face B, because the onset pronoun of 4:6 points back to 4:1-5 (INFERRED).""",
[f"{W('4.1','4.5')} the Spirit foretells a falling away; liars forbidding marriage and foods; every creature of God is good, received with thanksgiving",
 f"{q('4.1',0,4)} [WARRANT-onset:near] speech formula with de",
 f"{q('3.16',23,25)} [WARRANT-onset:far] the confession closed, full stop",
 f"{q('4.3',4,7)} relative clause on created foods, inside the row (RP full stop at 4:3 not cut)",
 f"{q('4.4',0,4)} causal ground, inside the row",
 f"{q('4.5',0,6)} [WARRANT-close:near] ground clause, full stop",
 f"{q('4.6',0,6)} [WARRANT-close:far] anaphoric pronoun heads the charge to Timothy"],
f"""One row 4:1-11 ({WW('4.1','4.11')} WEB words, MEASURED), because 4:6-10 still sets Timothy against the ascetic teaching: the {lab(K_BEBEL)} ({vl(BEBEL)}) and the {lab(K_MYTH)} ({vl(MYTH)}) in 4:7 and the bodily exercise of 4:8 answer the abstinence of 4:3 (MEASURED for the stems; the link is INFERRED). Not taken (MEASURED and INFERRED): 4:6 turns from a third-person report about 'some' to instruction of Timothy, with second-person singular pronouns from 4:7 on and none in 4:1-5 (MEASURED, see the rationale), and its head pronoun gathers 4:1-5 as a completed matter (INFERRED); a 216-word row would join a prophecy with a charge. Second rival: close at 4:3, where RP and WEB set full stops (WEB sentence ends in 4:1-5 at {vl(WEB_END_4_1_5)}, MEASURED); not taken, because 4:4 opens on a causal particle that grounds the relative clause of 4:3 and 4:5 grounds 4:4 (INFERRED), so a cut would leave the argument about food without its ground.""",
"Prophecy of apostasy with a refutation of ascetic teaching", "prophetic_warning", P08, "medium",
f"""The Spirit's express saying; later times; departure from the faith; deceiving spirits and teachings of demons; liars with seared conscience; forbidding to marry; abstaining from foods God created; everything created by God is good, sanctified by the word of God and prayer (EXTRACTED for the words). The {lab(K_GAM)} stands in RP 1 Timothy at {vl(GAM)} (MEASURED): the forbidding of marriage in 4:3 is answered by the wish that younger widows marry in 5:14 (INFERRED). Witness pair: in 4:2 the staged SBLGNT spells the participle of searing differently, in 4:3 it spells the noun of partaking differently, and it ends 4:4 with a comma where RP has a raised point (EXTRACTED and MEASURED); no seam rests on any of these.""")

# ================= W2-2  4:6-11 =================
emit(("4.6", "4.11"),
f"""Onset near: {q('4.6',0,6)} (EXTRACTED). Onset far: {q('4.5',0,6)}, full stop (EXTRACTED). Onset seam grade B (see W2-1): near face B (the pronoun points back), far face A. Inside: {q('4.6',9,13)} (EXTRACTED); two commands, {q('4.7',0,6)} and {q('4.7',7,11)} (EXTRACTED), with the ground {q('4.8',0,7)} against {q('4.8',8,14)} (EXTRACTED; the {lab(K_GYMN)} stands in RP 1 Timothy at {vl(GYMN)} only, and the {lab(K_EUSEB)} at {vl(EUSEB)}, MEASURED). Then the formula {q('4.9',0,6)} (EXTRACTED): the {plab(K_PISTOS)} stands in RP 1 Timothy at {vl(PISTOS)} only (MEASURED). RP ends 4:9 with a full stop, the staged SBLGNT with a comma (MEASURED), so whether the formula seals the saying of 4:8 or heads 4:10 is open (INFERRED); both lie inside this row, so the strategy's rule that the formula stays with its saying holds either way. {q('4.10',0,4)} (EXTRACTED; the staged SBLGNT differs here, see the disclosure below; no seam rests on it) gives the ground in the first person plural (person read from the ending, INFERRED). Close near: {q('4.11',0,3)}, {stop('4.11')} (EXTRACTED): a summary command on the pronoun of 4:6; the {lab(K_TAUTA, 'eq')} stands at {vl(TAUTA)} (MEASURED), and its two places 4:6 and 4:11 frame the row (the frame is INFERRED). Close far: {q('4.12',0,4)} (EXTRACTED): a new subject, Timothy's youth; the {lab(K_NEOT)} stands in RP 1 Timothy at {vl(NEOT)} only (MEASURED). Close seam grade C: near face C, because a short summary command can as well head what follows as close what precedes (INFERRED); far face B (a fresh negated imperative opens a new topic, but the run of second-person commands goes on, INFERRED).""",
[f"{W('4.6','4.11')} a good servant nourished in the words of the faith; refuse myths, train in godliness; the faithful saying; hope in the living God; command and teach these things",
 f"{q('4.6',0,6)} [WARRANT-onset:near] pronoun heads the charge",
 f"{q('4.5',0,6)} [WARRANT-onset:far] ground clause closed, full stop",
 f"{q('4.9',0,6)} faithful-saying formula, inside the row with both its candidate sayings",
 f"{q('4.11',0,3)} [WARRANT-close:near] summary command on the same pronoun, full stop",
 f"{q('4.12',0,4)} [WARRANT-close:far] new topic, Timothy's youth"],
f"""Close at 4:10 and let 4:11 head the next row (4:6-10 {WW('4.6','4.10')} and 4:11-16 {WW('4.11','4.16')} WEB words, MEASURED). This is the live conventional rival and the reason for the medium_low rating: the staged SBLGNT begins 4:11 with a capital letter, as it begins 4:1 and 4:6, and begins 4:12 with a small one (MEASURED; that its initial capitals mark its paragraph starts is the writer's reading, INFERRED, and it is disclosed here, not argued from), and 4:11 shares its imperative mood with 4:12-16 (INFERRED). Not taken (MEASURED and INFERRED): the pronoun of 4:11 most naturally takes up what 4:6-10 has said (INFERRED), as the {lab(K_PARANG)} command in 5:7 follows its own content (the stem stands at {vl(PARANG)}, MEASURED); the {lab(K_DIDASKE, 'eq')} stands in RP 1 Timothy at {vl(DIDASKE)} only (MEASURED), and in 6:2 the same summary command is read as closing (see W2-8), so the row keeps one convention; and 4:12 opens a new subject. Second rival: one row 4:6-16 ({WW('4.6','4.10') + WW('4.11','4.16')} WEB words, MEASURED) as one charge to Timothy; not taken for the topic change at 4:12 (Timothy's own example), not for size alone.""",
"Pastoral charge with a faithful saying", "charge", P08, "medium_low",
f"""Good servant of Christ Jesus; nourished in the words of the faith and the good teaching; profane and old wives' myths; training in godliness; bodily training of little use, godliness of use for all things with promise of the present and coming life; faithful saying; labour and reproach; hope in the living God, Saviour of all people, especially of believers (EXTRACTED for the words). The {lab(K_HETERO)} at {vl(HETERO)} and the {lab(K_MYTH)} at {vl(MYTH)} (MEASURED) tie this row's opposition to the opening charge of chapter 1 (INFERRED). Witness pair: in 4:6 the staged SBLGNT orders the names Christ Jesus under critical signs; in 4:10 it lacks the first kai, with critical signs at gar and at the second verb (EXTRACTED; see the disclosure); no seam rests on these.""")

# ================= W2-3  4:12-16 =================
emit(("4.12", "4.16"),
f"""Onset near: {q('4.12',0,4)}, {q('4.12',5,9)} (EXTRACTED): a negated third-person imperative on Timothy's youth, then the positive charge to be an example (moods INFERRED). Onset far: {q('4.11',0,3)}, full stop (EXTRACTED). Onset seam grade C (see W2-2): near face B, far face C. Inside: {q('4.13',0,1)} (EXTRACTED), a time-limit on the apostle's coming (cf. 3:14, INFERRED), with {q('4.13',2,4)} (EXTRACTED); {q('4.14',0,5)} (EXTRACTED), the gift given {q('4.14',13,16)} (EXTRACTED; the {lab(K_PRESB)} stands in RP 1 Timothy at {vl(PRESB)}, MEASURED); {q('4.15',0,1)} and the purpose {q('4.15',5,12)} (EXTRACTED; the staged SBLGNT differs, see the disclosure below; no seam rests on it); {q('4.16',0,4)} (EXTRACTED). Close near: {q('4.16',7,16)}, {stop('4.16')} (EXTRACTED): a ground with gar and a promise of salvation for Timothy and his hearers ends the personal charge (INFERRED). Close far: {q('5.1',0,2)} (EXTRACTED): a dative noun naming a class of person heads the clause with no connective (EXTRACTED), and instructions on groups begin (INFERRED). Close seam grade B: near face A (the promise closes the charge, full stop in both editions); far face B, because the address to Timothy runs on, and the {lab(K_HAGNEIA, 'eq')} ({vl(HAGNEIA)} only, MEASURED) and the age words ({lab(K_NEOT)} {vl(NEOT)}; {lab(K_NEOTER)} {vl(NEOTER)}, MEASURED) cross the seam (the links are INFERRED).""",
[f"{W('4.12','4.16')} let no one despise your youth; be an example; reading, exhortation, teaching; do not neglect the gift; progress evident; save yourself and your hearers",
 f"{q('4.12',0,4)} [WARRANT-onset:near] new topic, Timothy's youth",
 f"{q('4.11',0,3)} [WARRANT-onset:far] summary command closed, full stop",
 f"{q('4.14',0,5)} the gift, inside the row",
 f"{q('4.16',7,16)} [WARRANT-close:near] ground and promise, full stop",
 f"{q('5.1',0,2)} [WARRANT-close:far] first class of person opens the instructions on groups"],
f"""Two rivals, both live. (1) Open the row at 4:11 (4:11-16, {WW('4.11','4.16')} WEB words, MEASURED), the conventional division argued in W2-2; not taken for the reasons given there (INFERRED). (2) Run on through 5:2 (4:12-5:2, {WW('4.12','5.2')} WEB words, MEASURED): the {lab(K_HAGNEIA, 'eq')} at {vl(HAGNEIA)} only (MEASURED) could frame an example to all ages, the youth of 4:12 answered by the older and younger of 5:1-2 (INFERRED). Not taken (MEASURED and INFERRED): 4:16 ends on a promise with gar (EXTRACTED) that closes the personal charge, and 5:1-2 heads the instructions on groups whose age and sex classes return in 5:3-16 and 5:17-19 ({lab(K_NEOTER)} {vl(NEOTER)}; {lab(K_PRESB)} {vl(PRESB)}, MEASURED), framed by the {lab(K_PARAKALEI, 'eq')}, which stands in RP 1 Timothy at {vl(PARAKALEI)} only (MEASURED; the frame is INFERRED). Rated medium_low because the onset seam is graded C.""",
"Personal charge to the young delegate", "charge", P08, "medium_low",
f"""Youth; example in word, conduct, love, spirit, faith, purity; until I come; reading, exhortation, teaching; the gift given through prophecy with the laying on of the elders' hands; practise these things; watch yourself and the teaching; save yourself and those who hear you (EXTRACTED for the words). Witness pair: the staged SBLGNT lacks 'in spirit' in 4:12 (the {lab(K_PNEUM)} stands at {vl(PNEUM_S)} in the staged SBLGNT and at {vl(PNEUM)} in RP, MEASURED), lacks 'in' before 'all' in 4:15 under a critical sign, and ends 4:15 and the first clause of 4:16 with raised points where RP has full stops (MEASURED); no seam rests on these.""")

# ================= W2-4  5:1-2 =================
emit(("5.1", "5.2"),
f"""Onset near: {q('5.1',0,2)}, {q('5.1',3,6)} (EXTRACTED). Onset far: {q('4.16',7,16)}, full stop (EXTRACTED). Onset seam grade B (see W2-3): near face B, far face A. Inside: one verb of exhorting governs four classes of person, the last three in verbless members (INFERRED): {q('5.1',7,9)}, {q('5.2',0,2)}, {q('5.2',3,5)} (EXTRACTED). RP ends 5:1 with a raised point and the staged SBLGNT with a comma (MEASURED), so 5:1-2 is one sentence in both editions. The {lab(K_ADELPH)} stands in RP 1 Timothy at {vl(ADELPH)} (MEASURED): the family terms set the assembly as a household (INFERRED). Close near: {q('5.2',6,8)}, {stop('5.2')} (EXTRACTED). Close far: {q('5.3',0,4)} (EXTRACTED): a new class, the widows, heads a fresh imperative with no connective; the {lab(K_CHER)} stands in RP 1 Timothy at {vl(CHER)} only (MEASURED). Close seam grade B: near face A (the four-member list is complete, full stop in both editions); far face B, because the family words go on in 5:4 and the younger women of 5:2 return as younger widows at 5:11 and 5:14 ({lab(K_NEOTER)} {vl(NEOTER)}, MEASURED; the link is INFERRED).""",
[f"{W('5.1','5.2')} exhort an older man as a father, younger men as brothers, older women as mothers, younger women as sisters, in all purity",
 f"{q('5.1',0,2)} [WARRANT-onset:near] dative of a class of person, no connective",
 f"{q('4.16',7,16)} [WARRANT-onset:far] promise closes the personal charge, full stop",
 f"{q('5.2',6,8)} [WARRANT-close:near] the list closes on purity, full stop",
 f"{q('5.3',0,4)} [WARRANT-close:far] the widows, a new class, no connective"],
f"""Join 5:1-2 to the widows (5:1-8, {WW('5.1','5.8')} WEB words, MEASURED), as the heading of the household instructions that the widows' section begins to fill; or join it back to 4:12-16 (4:12-5:2, {WW('4.12','5.2')} WEB words, MEASURED, see W2-3). Both are live, and the row is rated medium_low. Not taken (MEASURED and INFERRED): 5:1-2 is a closed list under one verb (INFERRED), and 5:3 opens with its own imperative on a new object, framed with 5:16 by the {lab(K_ONTOS, 'eq')} ({vl(ONTOS)} in RP, MEASURED); joining 5:1-2 to either neighbour would merge two literary units for size. The {lab(K_PARAKALEI, 'eq')} stands in RP 1 Timothy at {vl(PARAKALEI)} only (MEASURED): the writer reads 5:1-2 as the head of the groups section 5:1-6:2 that the same command closes (INFERRED). The row is short ({WW('5.1','5.2')} WEB words, MEASURED) because the unit is short; length never licenses a seam.""",
"Household-code instruction (treatment of age and sex classes)", "instruction", P09, "medium_low",
f"""Older man, father; younger men, brothers; older women, mothers; younger women, sisters; in all purity (EXTRACTED for the words). The {lab(K_PRESB)} stands at {vl(PRESB)} (MEASURED): the older man of 5:1 and the elders of 5:17-19 share the word (the double sense is INFERRED). Witness pair: the staged SBLGNT punctuates 5:1-2 with commas where RP has raised points (MEASURED); no seam rests on it.""")

# ================= W2-5  5:3-8 =================
emit(("5.3", "5.8"),
f"""Onset near: {q('5.3',0,4)} (EXTRACTED). Onset far: {q('5.2',6,8)}, full stop (EXTRACTED). Onset seam grade B (see W2-4): near face A, far face B. Inside: the condition {q('5.4',0,7)} with {q('5.4',8,13)} and the ground {q('5.4',19,25)} (EXTRACTED); the contrast {q('5.5',0,9)} (EXTRACTED; the staged SBLGNT differs here, see the disclosure below; no seam rests on it) against {q('5.6',0,3)} (EXTRACTED); the command {q('5.7',0,5)} (EXTRACTED; RP ends 5:7 with a full stop, the staged SBLGNT with a raised point, MEASURED); and the general condition {q('5.8',0,10)}, {q('5.8',11,13)} (EXTRACTED). The {plab(K_EIDETIS)} stands in RP 1 Timothy at {vl(EIDETIS)} (MEASURED) and the {lab(K_IDI)} in 5:3-8 at {vl(IDI_5)} (MEASURED): 5:8 takes up the family duty of 5:4 (INFERRED). Close near: {q('5.8',14,17)}, {stop('5.8')} (EXTRACTED): the family duty ends on a verdict (INFERRED). Close far: {q('5.9',0,5)} (EXTRACTED): a third-person imperative on the enrolment of widows heads a new instruction with no connective (mood INFERRED). Close seam grade B: near face A (a verdict closes the condition, full stop in both editions); far face B, because the widows' subject runs on and the {lab(K_ONTOS, 'eq')} frame ({vl(ONTOS)}, MEASURED) crosses the seam (INFERRED).""",
[f"{W('5.3','5.8')} honour real widows; children and grandchildren repay their parents; the real widow hopes in God; the self-indulgent is dead; provide for your own",
 f"{q('5.3',0,4)} [WARRANT-onset:near] the widows, new class",
 f"{q('5.2',6,8)} [WARRANT-onset:far] list closed, full stop",
 f"{q('5.7',0,5)} command inside the row (RP full stop at 5:7 not cut)",
 f"{q('5.8',14,17)} [WARRANT-close:near] verdict, full stop",
 f"{q('5.9',0,5)} [WARRANT-close:far] enrolment rule opens"],
f"""One row for the whole widows' instruction, 5:3-16 ({WW('5.3','5.16')} WEB words, MEASURED), framed by the {lab(K_ONTOS, 'eq')} at {vl(ONTOS)} in RP (MEASURED): a real frame and a live rival. Not taken (MEASURED and INFERRED): 5:9 opens a distinct sub-instruction, the enrolment list and the refusal of younger widows, with its own head and no connective (EXTRACTED), and the parent P09 keeps the two halves together; the split is made on that head, not on size alone. Second rival: close at 5:7, where RP sets a full stop after the command (MEASURED); not taken, because 5:8 repeats the {plab(K_EIDETIS)} of 5:4 and its family duty (MEASURED and INFERRED), so the command of 5:7 stands inside the unit, as the writer reads it.""",
"Church order: support of widows by family", "instruction", P09, "medium",
f"""Honour; real widows; children or grandchildren; piety toward one's own house; repayment to parents; acceptable before God; hope set on God; prayers night and day; self-indulgence as death; without reproach; providing for one's own household; denying the faith; worse than an unbeliever (EXTRACTED for the words). The {lab(K_EUSEB)} stands at {vl(EUSEB)} (MEASURED): the piety of 5:4 is the letter's word for godliness (INFERRED). Witness pair: in 5:5 the staged SBLGNT has no article before 'God' under a critical sign; in 5:7 it spells the adjective differently; in 5:8 it lacks the second article, with critical signs at 'especially' and at the verb (EXTRACTED); no seam rests on these.""")

# ================= W2-6  5:9-16 =================
emit(("5.9", "5.16"),
f"""Onset near: {q('5.9',0,5)}, {q('5.9',6,9)} (EXTRACTED). Onset far: {q('5.8',14,17)}, full stop (EXTRACTED). Onset seam grade B (see W2-5): near face B, far face A. Inside: the attested works, {q('5.10',0,3)}, with {len(EI_510)} conditions headed by the {lab(K_EI, 'eq')} in RP 5:10 (MEASURED), and the full stop at its end (MEASURED); then {q('5.11',0,3)} (EXTRACTED), with de setting the younger widows against the enrolled (INFERRED; the {lab(K_PARAIT)} stands in RP 1 Timothy at {vl(PARAIT)} only, MEASURED), the reason {q('5.11',4,10)} (EXTRACTED), {q('5.13',0,4)} (EXTRACTED), and the wish {q('5.14',0,3)} (EXTRACTED; the {lab(K_GAM)} stands at {vl(GAM)}, MEASURED), grounded by {q('5.15',0,6)} (EXTRACTED). Close near: {q('5.16',0,8)} ... {q('5.16',14,18)}, {stop('5.16')} (EXTRACTED; the staged SBLGNT differs in the first words, see the disclosure below; no seam rests on them): the instruction returns to the real widows of 5:3 (the {lab(K_ONTOS, 'eq')} at {vl(ONTOS)} in RP; {lab(K_EPARK)} at {vl(EPARK)} only, MEASURED; the frame is INFERRED). Close far: {q('5.17',0,6)} (EXTRACTED): a new group, the elders, heads a third-person imperative with no connective (mood INFERRED). Close seam grade A: near face A (the frame word and a full stop in both editions); far face A (a new group, no connective), with one link noted: honour of 5:3 returns in 5:17 (INFERRED).""",
[f"{W('5.9','5.16')} enrolment of widows over sixty with good works; refusal of younger widows who wish to marry; younger women to marry and manage households; believers relieve their own widows so the assembly can relieve real widows",
 f"{q('5.9',0,5)} [WARRANT-onset:near] enrolment rule, no connective",
 f"{q('5.8',14,17)} [WARRANT-onset:far] verdict, full stop",
 f"{q('5.11',0,3)} younger widows set against the enrolled, inside the row (RP full stop at 5:10 not cut)",
 f"{q('5.16',14,18)} [WARRANT-close:near] real widows, frame word, full stop",
 f"{q('5.17',0,6)} [WARRANT-close:far] the elders, a new group"],
f"""Divide at 5:10/11 (5:9-10 {WW('5.9','5.10')} and 5:11-16 {WW('5.11','5.16')} WEB words, MEASURED): RP sets a full stop at the end of 5:10 (MEASURED) and WEB starts a paragraph at 5:11 (MEASURED, orientation only). Not taken (MEASURED and INFERRED): 5:11 opens with de and the {lab(K_PARAIT)} ({vl(PARAIT)} only, MEASURED) to refuse the younger widows from the list of 5:9-10 (INFERRED), so the enrolment age is the hinge of one instruction, and 5:9-10 alone has no closing device. Second rival: one row 5:3-16 ({WW('5.3','5.16')} WEB words, MEASURED), argued and not taken in W2-5. The row sits at the top of the band ({WW('5.9','5.16')} WEB words, MEASURED); it is not split for size.""",
"Church order: the widows' roll", "instruction", P09, "medium",
f"""Enrolment; not under sixty; wife of one man; good works; bringing up children, hospitality, washing the saints' feet, relieving the afflicted; younger widows refused; wanton against Christ; desire to marry; judgment for setting aside the first faith; idle, gossips and busybodies; marry, bear children, manage the house; no occasion for the adversary; some already turned aside after Satan; a believer relieves widows so the assembly is not burdened (EXTRACTED for the words). Witness pair: in 5:16 the staged SBLGNT has 'a believing woman' alone under a critical sign where RP has 'a believing man or woman', and marks the imperative with a critical sign (EXTRACTED); no seam rests on these.""")

# ================= W2-7  5:17-25 =================
emit(("5.17", "5.25"),
f"""Onset near: {q('5.17',0,6)}, {q('5.17',7,13)} (EXTRACTED). Onset far: {q('5.16',14,18)}, full stop (EXTRACTED). Onset seam grade A (see W2-6). Inside: the ground {q('5.18',0,3)}, {q('5.18',4,7)} (EXTRACTED; the strategy names the source as Deut 25:4, REPORTED, not checked here) and a saying {q('5.18',9,14)} (EXTRACTED); the procedure {q('5.19',0,4)} (EXTRACTED) and {q('5.20',0,4)} (EXTRACTED); the adjuration {q('5.21',0,3)} ... {q('5.21',12,16)} (EXTRACTED), whose pronoun points back over 5:17-20 (INFERRED); {q('5.22',0,3)} and {q('5.22',8,10)} (EXTRACTED). The aside {q('5.23',0,1)}, {q('5.23',2,5)} (EXTRACTED) stands between the command to keep pure and the maxim of 5:24-25; the writer reads it as a qualification of that purity, not as a new unit (INFERRED). The maxim {q('5.24',0,5)} (EXTRACTED) returns to sins and judgment: the {lab(K_HAMART)} stands in RP 1 Timothy at {vl(HAMART)} and the {lab(K_PRODEL)} at {vl(PRODEL)} only (MEASURED), so 5:24-25 grounds the caution about hasty laying on of hands in 5:22 (INFERRED). Close near: {q('5.25',7,13)}, {stop('5.25')} (EXTRACTED). Close far: {q('6.1',0,4)} (EXTRACTED): a new group, the slaves, heads a correlative clause with no connective; the {lab(K_DOUL)} and the {lab(K_DESPOT)} each stand in RP 1 Timothy at 6:1 and 6:2 only ({vl(DOUL)}; {vl(DESPOT)}, MEASURED). Close seam grade B: near face B (the row ends on a general maxim rather than a closing formula, INFERRED); far face A (new group, no connective).""",
[f"{W('5.17','5.25')} double honour for elders; Scripture on the ox and the labourer; accusations only on two or three witnesses; rebuke sinners publicly; charge to judge without partiality; no hasty laying on of hands; a little wine; sins and good works become evident",
 f"{q('5.17',0,6)} [WARRANT-onset:near] the elders, a new group",
 f"{q('5.16',14,18)} [WARRANT-onset:far] widows' instruction closed, full stop",
 f"{q('5.21',0,3)} solemn adjuration, inside the row",
 f"{q('5.23',0,1)} personal aside, inside the row (seam 5:22/23 not cut)",
 f"{q('5.24',0,5)} maxim on sins, inside the row (seam 5:23/24 not cut)",
 f"{q('5.25',7,13)} [WARRANT-close:near] maxim closed, full stop",
 f"{q('6.1',0,4)} [WARRANT-close:far] the slaves, a new group"],
f"""Divide at 5:22/23 and give the aside and the maxim a row of their own (5:17-22 {WW('5.17','5.22')} and 5:23-25 {WW('5.23','5.25')} WEB words, MEASURED): WEB starts paragraphs at 5:23 and 5:24 (MEASURED, orientation only) and the staged SBLGNT begins 5:24 with a capital letter (MEASURED; read as its paragraph start, INFERRED; disclosed, not argued from). Not taken (MEASURED and INFERRED): 5:23-25 has no head of its own: the aside qualifies 'keep yourself pure' (INFERRED) and the maxim grounds the caution of 5:22 through the {lab(K_HAMART)} ({vl(HAMART)}, MEASURED), so a seam at 5:22/23 or 5:23/24 would cut the argument on judging elders. Second rival: divide at 5:18/19 (5:17-18 {WW('5.17','5.18')} and 5:19-25 {WW('5.19','5.25')} WEB words, MEASURED), honour and discipline, with a WEB paragraph at 5:19; not taken, because 5:19 continues the same subject with the {lab(K_PRESB)} ({vl(PRESB)}, MEASURED) and the citation of 5:18 closes only the sub-argument on pay (INFERRED). The row is above the band ({WW('5.17','5.25')} WEB words, MEASURED); the writer keeps one literary unit whole.""",
"Church order: honour and discipline of elders, with a personal aside", "instruction", P09, "medium_low",
f"""Elders who lead well; double honour; labour in word and teaching; Scripture citation and saying on wages; two or three witnesses; public rebuke; adjuration before God, Christ and the elect angels; without prejudice or partiality; laying on of hands; others' sins; keep yourself pure; a little wine for the stomach; sins evident before judgment or following after; good works evident or not hidden (EXTRACTED for the words). The {lab(K_ERG)} stands in 5:17-25 at {vl(ERG_5)} (MEASURED). Quotations: 5:18 cites Scripture (Deut 25:4, REPORTED from the strategy) and a saying; both stay inside the row with their introducing formula. Witness pair: in 5:20 the staged SBLGNT marks a critical sign at the first word; in 5:21 it orders Christ Jesus under signs and spells the last noun differently; in 5:23 it lacks 'your' after 'stomach'; in 5:25 it orders the good works differently and lacks the verb (EXTRACTED; see the disclosures); no seam rests on these.""")

# ================= W2-8  6:1-2 =================
emit(("6.1", "6.2"),
f"""Onset near: {q('6.1',0,4)}, {q('6.1',5,11)} (EXTRACTED). Onset far: {q('5.25',7,13)}, full stop (EXTRACTED). Onset seam grade B (see W2-7): near face A, far face B. Inside: the purpose {q('6.1',12,21)}, full stop (EXTRACTED and MEASURED); the second case with de, {q('6.2',0,6)} (EXTRACTED), and its reason ending {q('6.2',18,21)} with a full stop (EXTRACTED and MEASURED). The {lab(K_DESPOT)} and the {lab(K_DOUL)} stand in RP 1 Timothy at 6:1 and 6:2 only (MEASURED). Close near: {q('6.2',22,25)}, {stop('6.2')} (EXTRACTED). RP 6:2 holds {N_STOP_6_2} full stops (MEASURED): the summary command is a sentence of its own inside the verse. The 6:2 decision, made on the Greek: rows end only at verse ends, and the first sentence of 6:2 is the second half of the slaves' instruction (de sets believing masters against the masters of 6:1, INFERRED), so 6:2 cannot go to the row that begins at 6:3; it goes whole with 6:1. The summary command is read as closing (INFERRED): its pronoun points back, as in 4:11 (W2-2) and 5:7 (W2-5), and the {lab(K_PARAKALEI, 'eq')}, at {vl(PARAKALEI)} only in RP 1 Timothy (MEASURED), frames the groups section 5:1-6:2 (INFERRED). Close far: {q('6.3',0,2)} (EXTRACTED): a general condition with an indefinite subject, the teacher of other doctrine; the {lab(K_HETERO)} stands in RP 1 Timothy at {vl(HETERO)} only (MEASURED). Close seam grade B: near face B, because the summary command also faces forward, its {lab(K_DIDASKE, 'eq')} ({vl(DIDASKE)}, MEASURED) answered by the other teaching of 6:3 (INFERRED); far face A (a protasis that reaches forward to its apodosis at 6:4, not back, INFERRED).""",
[f"{W('6.1','6.2')} slaves to count their masters worthy of all honour; with believing masters, serve them the more; teach and exhort these things",
 f"{q('6.1',0,4)} [WARRANT-onset:near] the slaves, a new group",
 f"{q('5.25',7,13)} [WARRANT-onset:far] maxim closed, full stop",
 f"{q('6.2',0,6)} second case with de, inside the row",
 f"{q('6.2',22,25)} [WARRANT-close:near] summary command, full stop at the verse end",
 f"{q('6.3',0,2)} [WARRANT-close:far] the teacher of other doctrine, general condition"],
f"""Let the summary command of 6:2 head the warning about false teachers: end this row at the first full stop inside 6:2 with continuation set, and open the next row inside 6:2. This is the conventional division: the staged SBLGNT capitalises the pronoun inside 6:2 (MEASURED; read as its paragraph start, INFERRED; disclosed, not argued from), and the command to teach is answered by 'other teaching' in 6:3 (INFERRED). Not taken (MEASURED and INFERRED): rows end at verse ends, and the strategy bars ending inside 6:2 without a continuation flag; a mid-verse seam is not warranted here, because the pronoun points back (INFERRED) and the same command closes in 4:11 and 5:7 by this writer's reading. Second rival: join 6:1-2 to the elders (5:17-6:2, {WW('5.17','6.2')} WEB words, MEASURED) or to the false teachers (6:1-10, {WW('6.1','6.10')} WEB words, MEASURED); not taken, because the slaves are a group of their own with their own head (EXTRACTED) and either join would merge two units. The row is short ({WW('6.1','6.2')} WEB words, MEASURED) because the unit is short.""",
"Household-code instruction to slaves, with a summary command", "instruction", P09, "medium_low",
f"""Slaves under the yoke; own masters worthy of all honour; that the name of God and the teaching not be blasphemed; believing masters not despised because they are brothers; serve them the more because the beneficiaries are believing and beloved; teach and exhort these things (EXTRACTED for the words). The {lab(K_ADELPH)} stands at {vl(ADELPH)} (MEASURED): 'brothers' links the slaves' instruction back to 5:1 (INFERRED). Witness pair: the two editions agree in wording in 6:1-2 once accents, case and punctuation are ignored, apart from the capital noted in the rival (MEASURED by the collation below).""")

# ================= W2-9  6:3-10 =================
emit(("6.3", "6.10"),
f"""Onset near: {q('6.3',0,7)} (EXTRACTED), a protasis that runs to its apodosis {q('6.4',0,2)} (EXTRACTED; RP ends 6:3 and 6:4 with commas, MEASURED). Onset far: {q('6.2',22,25)}, full stop (EXTRACTED). Onset seam grade B (see W2-8): near face A, far face B. Inside: the vice list of 6:4-5 runs to {q('6.5',9,13)} with a full stop (EXTRACTED and MEASURED), then {q('6.5',14,17)} (EXTRACTED; see the disclosure below: the staged SBLGNT has no such words). The correction {q('6.6',0,7)} (EXTRACTED) takes up the gain of 6:5 with de (the {lab(K_PORISM)} stands in RP 1 Timothy at {vl(PORISM)} only, MEASURED); its ground {q('6.7',0,5)} (EXTRACTED); and the warning {q('6.9',0,3)} (EXTRACTED; the {lab(K_PLOU)} stands at {vl(PLOU)}, MEASURED). RP full stops in 6:3-10 stand at {vl(RP_STOPS_6_3_10)} (MEASURED). No second-person singular pronoun stands in RP 6:3-10 ({lab(K_PRON2, 'eq')} and {lab(K_SEAUT)}: {vl(PRON2_6_3_10)}, MEASURED). Close near: {q('6.10',0,7)}, a maxim with gar, and {q('6.10',8,14)} (EXTRACTED), {stop('6.10')}. Close far: {q('6.11',0,7)} (EXTRACTED): an emphatic pronoun with de and a vocative turn to Timothy; RP 6:11-16 has second-person singular pronouns at {vl(PRON2_6_11_16)} (MEASURED). Close seam grade B: near face A (a maxim and the report of those who wandered from the faith close the warning, full stop in both editions, INFERRED); far face B, because the vocative is a strong onset device but its object pronoun points back to 6:3-10 (INFERRED).""",
[f"{W('6.3','6.10')} the teacher of other doctrine is conceited, sick over disputes, supposing godliness is gain; godliness with contentment is great gain; those who want to be rich fall into ruin; the love of money is a root of all evils",
 f"{q('6.3',0,7)} [WARRANT-onset:near] general condition on the teacher of other doctrine",
 f"{q('6.2',22,25)} [WARRANT-onset:far] summary command closed, full stop",
 f"{q('6.6',0,7)} correction on gain, inside the row (RP full stop at 6:5 not cut)",
 f"{q('6.10',0,7)} [WARRANT-close:near] maxim with gar, full stop at the verse end",
 f"{q('6.11',0,7)} [WARRANT-close:far] emphatic pronoun and vocative"],
f"""Divide at 6:5/6 (6:3-5 {WW('6.3','6.5')} and 6:6-10 {WW('6.6','6.10')} WEB words, MEASURED): RP sets a full stop at the end of 6:5 and WEB starts a paragraph at 6:6 (MEASURED, orientation only), moving from the false teachers to contentment and riches. Not taken (MEASURED and INFERRED): 6:6 opens with de and the {lab(K_PORISM)}, which stands at {vl(PORISM)} only (MEASURED), correcting the claim of 6:5 (INFERRED), so a cut would split a claim from its correction. Second rival: let the row begin inside 6:2 with the summary command, argued and not taken in W2-8.""",
"Polemic against false teachers and the love of money", "warning", P10, "medium_low",
f"""Other teaching; sound words of the Lord Jesus Christ; teaching according to godliness; conceit; disputes and word-battles; envy, strife, slanders, suspicions; corrupt minds; godliness as gain; contentment; brought nothing in, can carry nothing out; food and covering; the wish to be rich; temptation, snare, desires; ruin and destruction; love of money a root of all evils; wandered from the faith; many pains (EXTRACTED for the words). The {lab(K_EUSEB)} stands at {vl(EUSEB)} (MEASURED), three times in this row. Witness pair: the staged SBLGNT ends 6:5 without the clause 'withdraw from such' (MEASURED, see the disclosure), and in 6:7 it has a critical sign at the hoti and no 'clear' (EXTRACTED); no seam rests on these.""")

# ================= W2-10  6:11-16 =================
emit(("6.11", "6.16"),
f"""Onset near: {q('6.11',0,7)}, {q('6.11',8,10)} (EXTRACTED). Onset far: {q('6.10',8,14)}, full stop (EXTRACTED). Onset seam grade B (see W2-9): near face B, far face A. Inside: {q('6.12',0,5)}, {q('6.12',6,9)}, and the relative clause ending {q('6.12',13,17)} (EXTRACTED), full stop (MEASURED). Then the solemn charge {q('6.13',0,4)} (EXTRACTED), naming Christ Jesus {q('6.13',12,19)} (EXTRACTED): the {plab(K_KALEN_HOM)} stands in RP 1 Timothy at {vl(KALEN_HOM)} only (MEASURED), binding the charge to the confession of 6:12 (INFERRED). The charge runs as one period from 6:13 to the end of 6:16 (RP full stops in 6:13-16 at {vl(RP_STOPS_6_13_16)} only; RP ends 6:13, 6:14 and 6:15 with commas, MEASURED): {q('6.14',0,3)}, {q('6.14',6,13)}, the relative {q('6.15',0,3)} and the titles {q('6.15',4,8)} (EXTRACTED). Close near: {q('6.16',14,19)} (EXTRACTED), a doxology and Amen, with {N_STOP_6_16} full stops in RP 6:16 (MEASURED); the {lab(K_AMEN, 'eq')} stands in RP 1 Timothy at {vl(AMEN)} (MEASURED), so this doxology answers the one of 1:17 (INFERRED). Close far: {q('6.17',0,6)} (EXTRACTED): a dative of a new group with an imperative, no connective. Close seam grade B: near face A (doxology and Amen, full stop in both editions); far face B, because 6:17 resumes the riches of 6:9-10 ({lab(K_PLOU)} {vl(PLOU)}, MEASURED) and the {plab(K_AIONIOU_ZOES)} at {vl(AIONIOU_ZOES)} only (MEASURED) crosses the seam (INFERRED).""",
[f"{W('6.11','6.16')} flee these things, pursue righteousness; fight the good fight; the good confession; charge before God and Christ Jesus to keep the commandment until the appearing; doxology to the only Sovereign; Amen",
 f"{q('6.11',0,7)} [WARRANT-onset:near] emphatic pronoun and vocative",
 f"{q('6.10',8,14)} [WARRANT-onset:far] warning closed, full stop",
 f"{q('6.13',0,4)} solemn charge, inside the row (RP full stop at 6:12 not cut)",
 f"{q('6.16',14,19)} [WARRANT-close:near] doxology and Amen",
 f"{q('6.17',0,6)} [WARRANT-close:far] the rich, a new group"],
f"""Divide at 6:12/13 (6:11-12 {WW('6.11','6.12')} and 6:13-16 {WW('6.13','6.16')} WEB words, MEASURED), separating the exhortation from the solemn charge and doxology; RP and the staged SBLGNT set full stops at the end of 6:12 (MEASURED). Not taken (MEASURED and INFERRED): the charge of 6:13 is addressed to the same 'you' and its {plab(K_KALEN_HOM)} ({vl(KALEN_HOM)} only, MEASURED) restates the confession of 6:12 (INFERRED); a two-verse row of exhortation would leave the charge's basis behind. Second rival: run on through 6:19 (6:11-19, {WW('6.11','6.19')} WEB words, MEASURED), treating the charge to the rich as part of the final charge; not taken, because the Amen of 6:16 closes (MEASURED) and 6:17 opens on a new group (EXTRACTED). WEB sentence ends in 6:13-16 stand at {vl(WEB_END_6_13_16)} (MEASURED); no cut is possible inside the Greek period.""",
"Charge to the man of God with a closing doxology", "charge_doxology", P11, "medium",
f"""Man of God; flee, pursue; righteousness, godliness, faith, love, endurance, gentleness; the good fight of faith; eternal life; the good confession before many witnesses; before God who gives life and Christ Jesus who testified before Pontius Pilate; keep the commandment spotless until the appearing; the blessed and only Sovereign, King of kings and Lord of lords; alone having immortality; unapproachable light; honour and eternal might; Amen (EXTRACTED for the words). The {lab(K_MONOS, 'eq')} stands in RP 1 Timothy at {vl(MONOS)} and the {lab(K_MONO, 'eq')} at {vl(MONO)} (MEASURED): the 'only' God of the 1:17 doxology returns (INFERRED). The {lab(K_HOMOLOG)} stands at {vl(HOMOLOG)} (MEASURED). Witness pair: in 6:11 the staged SBLGNT lacks the article before 'God' and reads another noun for gentleness, in 6:13 another participle for giving life, all under critical signs, and it ends 6:16 with a raised point before the Amen (EXTRACTED and MEASURED); no seam rests on these.""")

# ================= W2-11  6:17-19 =================
emit(("6.17", "6.19"),
f"""Onset near: {q('6.17',0,6)}, {q('6.17',7,8)} (EXTRACTED). Onset far: {q('6.16',14,19)} (EXTRACTED), doxology and Amen. Onset seam grade B (see W2-10): near face B, far face A. Inside: {q('6.17',9,13)} and {q('6.17',14,19)} (EXTRACTED; the staged SBLGNT differs here, see the disclosure below; no seam rests on it); RP ends 6:17 with a raised point and 6:18 with a comma (MEASURED), and the infinitives {q('6.18',0,0)}, {q('6.18',1,4)} (EXTRACTED) depend on the command of 6:17 (INFERRED), so 6:17-19 is one period (RP full stops in 6:17-19 at {vl(RP_STOPS_6_17_19)} only, MEASURED). The {lab(K_PLOU)} stands in RP 1 Timothy at {vl(PLOU)} only (MEASURED): four of its five hits fall in 6:17-18. Close near: {q('6.19',0,6)}, {q('6.19',7,11)}, {stop('6.19')} (EXTRACTED; the staged SBLGNT reads 'real' for 'eternal' here, see the disclosure below; the {plab(K_AIONIOU_ZOES)} stands at {vl(AIONIOU_ZOES)} in RP and at {vl(AIONIOU_ZOES_S)} in the staged SBLGNT, MEASURED). Close far: {q('6.20',0,4)} (EXTRACTED): an interjection with the vocative name; the {lab(K_TIMOTHEE, 'eq')} stands in RP 1 Timothy at {vl(TIMOTHEE)} only (MEASURED). Close seam grade A: near face A (a purpose clause completes the period, full stop in both editions); far face A (vocative with a new imperative and a new object).""",
[f"{W('6.17','6.19')} charge the rich not to be proud or hope in riches but in God; to do good, be rich in good works, generous; laying up a good foundation to take hold of life",
 f"{q('6.17',0,6)} [WARRANT-onset:near] the rich, a new group, no connective",
 f"{q('6.16',14,19)} [WARRANT-onset:far] doxology and Amen",
 f"{q('6.19',7,11)} [WARRANT-close:near] purpose clause, full stop",
 f"{q('6.20',0,4)} [WARRANT-close:far] vocative with the name"],
f"""Join 6:17-19 with the closing 6:20-21 (6:17-21, {WW('6.17','6.21')} WEB words, MEASURED), as the parent P12 groups them: a live rival, since both are closing charges after the doxology (INFERRED). Not taken (MEASURED and INFERRED): 6:20 opens on the vocative name ({lab(K_TIMOTHEE, 'eq')} at {vl(TIMOTHEE)} only, MEASURED) with a new object, and gathers words of chapter 1 (see W2-12), so it is a closing frame of its own; joining would merge two units. Second rival: read 6:17-19 as displaced from 6:9-10 and join it back to 6:11-16 (6:11-19, {WW('6.11','6.19')} WEB words, MEASURED); not taken, because the Amen of 6:16 closes the charge (MEASURED) and 6:17 has its own head (EXTRACTED).""",
"Charge concerning the rich", "instruction", P12, "medium",
f"""The rich in the present age; not high-minded; hope not in uncertain riches but in God who richly provides all things to enjoy; do good; rich in good works; generous, sharing; a good foundation for the future; take hold of life (EXTRACTED for the words). The {lab(K_EPILAB)} stands in RP 1 Timothy at {vl(EPILAB)} only (MEASURED): the charge to Timothy to take hold of eternal life (6:12) is echoed for the rich (INFERRED). No second-person singular pronoun stands in RP 6:17-19 ({vl(PRON2_6_17_19)}, MEASURED). Witness pair: in 6:17 the staged SBLGNT reads 'on God' without 'the living' under critical signs, and in 6:19 'real' life under a sign (EXTRACTED); the {lab(K_ONTOS, 'eq')} stands in the staged SBLGNT at {vl(ONTOS_S)} (MEASURED); no seam rests on these.""")

# ================= W2-12  6:20-21 =================
emit(("6.20", "6.21"),
f"""Onset near: {q('6.20',0,4)} (EXTRACTED). Onset far: {q('6.19',7,11)}, full stop (EXTRACTED). Onset seam grade A (see W2-11). Inside: {q('6.20',5,8)} ... {q('6.20',9,13)} (EXTRACTED), which RP ends with a raised point (MEASURED), and the relative {q('6.21',0,6)}, full stop (EXTRACTED and MEASURED). The closing gathers words of chapter 1 (MEASURED for the stems; the frame is INFERRED): the {lab(K_PARATH)} at {vl(PARATH)} only, the {lab(K_ASTOCH)} at {vl(ASTOCH)} only, the {plab(K_PERI_PISTIN)} at {vl(PERI_PISTIN)} only, the {lab(K_BEBEL)} at {vl(BEBEL)}, and the {lab(K_TIMOTHEE, 'eq')} at {vl(TIMOTHEE)} only. Close near: the grace {q('6.21',7,11)} (EXTRACTED), {stop('6.21')}; RP 6:21 holds {N_STOP_6_21} full stops (MEASURED); the {lab(K_CHARIS, 'eq')} stands at {vl(CHARIS)} (MEASURED), so the grace of the greeting returns at the end (INFERRED). Close far: none; the book ends. Close seam grade A on the near face (the letter ends; the far face is the book's end).""",
[f"{W('6.20','6.21')} Timothy, guard the deposit; avoid profane chatter and falsely named knowledge; some have missed the mark concerning the faith; grace be with you",
 f"{q('6.20',0,4)} [WARRANT-onset:near] vocative with the name and an imperative",
 f"{q('6.19',7,11)} [WARRANT-onset:far] purpose clause closed, full stop",
 f"{q('6.21',0,6)} the relative closes the charge, inside the row",
 f"{q('6.21',7,11)} [WARRANT-close:near] grace and Amen, end of the book"],
f"""Give the grace its own place apart from the final charge: WEB sets a paragraph mark inside 6:21 before 'Grace be with you' (MEASURED, orientation only). Not taken (MEASURED and INFERRED): the grace stands inside the verse after the full stop of the relative clause (MEASURED), rows end at verse ends, and a benediction of a few words is no unit of its own (INFERRED). Second rival: join with 6:17-19, argued and not taken in W2-11. No other rival is live.""",
"Final charge and epistolary benediction", "closing", P12, "high",
f"""Timothy; guard the deposit; turning from profane empty talk and contradictions of falsely called knowledge; some professing it missed the mark concerning the faith; grace with you; Amen (EXTRACTED for the words). Witness pair: the staged SBLGNT reads 'with you' in the plural under critical signs and has no Amen at the end of the book; the {lab(K_AMEN, 'eq')} stands in the staged SBLGNT at {vl(AMEN_S)} (MEASURED); no seam rests on these. The row is short ({WW('6.20','6.21')} WEB words, MEASURED) because the closing is short.""")



# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"1Tim\.(\d+)\.(\d+)-1Tim\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (4, 1) <= k <= (6, 21)]
    if flat != want:
        sys.exit("spans do not tile 4:1-6:21 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):1Tim\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 4:1-6:21 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
