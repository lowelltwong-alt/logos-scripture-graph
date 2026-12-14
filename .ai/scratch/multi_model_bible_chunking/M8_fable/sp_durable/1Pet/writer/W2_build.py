#!/usr/bin/env python3
"""Writer W2 build: 1 Peter 2:11-5:14 (T748, lean process v1, writer part W2 of two). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated
from the exact search key it names; every SBLGNT difference inside a quoted span is disclosed by collation. Refuses to write on a
failed assert. Template: sp_durable/2Tim/writer/W2_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W2.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1Pet_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:1Pet.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:1Pet.{r} {sl(SBL, r, a, b)}"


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


BK0, BK1 = "1.1", "5.14"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "2.11", "5.14"    # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (5, 14) and len(KEYS) == 105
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
assert RP_STOPS == [(2, 12), (2, 14), (2, 16), (2, 17), (2, 18), (2, 19), (2, 20), (2, 24), (2, 25), (3, 2), (3, 4), (3, 6), (3, 7), (3, 9),
                    (3, 11), (3, 12), (3, 16), (3, 17), (3, 22), (4, 2), (4, 5), (4, 6), (4, 11), (4, 13), (4, 14), (4, 16), (4, 19),
                    (5, 3), (5, 4), (5, 5), (5, 7), (5, 9), (5, 10), (5, 11), (5, 12), (5, 13), (5, 14)], RP_STOPS
RP_QM = [k for k in rng(P0, P1) if QM in RP[k]]; assert RP_QM == [(2, 20), (3, 13), (4, 17), (4, 18)], RP_QM
CLOSES = ["2.17", "2.25", "3.7", "3.12", "3.17", "3.22", "4.6", "4.11", "4.19", "5.5", "5.11", "5.14"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
assert ends(RP, "2.10", ".") and ends(SBL, "2.10", ".")
assert ends(RP, "2.11", "·") and ends(RP, "3.13", QM) and ends(SBL, "3.13", QM) and ends(RP, "5.7", ".") and ends(SBL, "5.7", ".")
assert ends(RP, "2.12", ".") and ends(SBL, "2.12", ".") and ends(RP, "3.20", "·") and ends(SBL, "3.20", ".")
assert ends(RP, "3.18", ",") and ends(RP, "3.19", ",") and ends(RP, "3.21", ",")
RP_STOPS_2_21_25 = stops(RP, "2.21", "2.25"); assert RP_STOPS_2_21_25 == [(2, 24), (2, 25)]
RP_STOPS_3_18_22 = stops(RP, "3.18", "3.22"); assert RP_STOPS_3_18_22 == [(3, 22)]
RP_STOPS_4_7_11 = stops(RP, "4.7", "4.11"); assert RP_STOPS_4_7_11 == [(4, 11)]
SBL_STOPS_4_7_11 = stops(SBL, "4.7", "4.11"); assert SBL_STOPS_4_7_11 == [(4, 7), (4, 11)]
N_STOP_2_17 = RP[(2, 17)].count("."); assert N_STOP_2_17 == 4 and SBL[(2, 17)].count(".") == 1
N_STOP_5_11 = RP[(5, 11)].count("."); assert N_STOP_5_11 == 2
assert RP[(4, 11)].split()[36].endswith(".") and RP[(5, 11)].split()[10].endswith(".")
assert RP[(4, 7)].split()[4].endswith("·") and SBL[(4, 7)].split()[4].endswith(".")

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_AGAPETOI = ("αγαπητοι",); AGAPETOI = hits(K_AGAPETOI, BK0, BK1, "eq"); assert AGAPETOI == [(2, 11), (4, 12)]
AGAPETOI_S = hits(K_AGAPETOI, BK0, BK1, "eq", SBL); assert AGAPETOI_S == [(2, 11), (4, 12)]
K_PARAKAL = ("παρακαλ",); PARAKAL = hits(K_PARAKAL, BK0, BK1); assert PARAKAL == [(2, 11), (5, 1), (5, 12)]
K_HYPOTAG = ("υποταγ", "υποτασσ"); HYPOTAG = hits(K_HYPOTAG, BK0, BK1); assert HYPOTAG == [(2, 13), (2, 18), (3, 1), (3, 5), (3, 22), (5, 5), (5, 5)]
K_HOMOIOS = ("ομοιωσ",); HOMOIOS = hits(K_HOMOIOS, BK0, BK1, "eq"); assert HOMOIOS == [(3, 1), (3, 7), (5, 5)]
K_KAKOPOI = ("κακοποι",); KAKOPOI = hits(K_KAKOPOI, BK0, BK1); assert KAKOPOI == [(2, 12), (2, 14), (3, 16), (3, 17), (4, 15)]
KAKOPOI_S = hits(K_KAKOPOI, BK0, BK1, wit=SBL); assert KAKOPOI_S == [(2, 12), (2, 14), (3, 17), (4, 15)]
K_AGATHOPOI = ("αγαθοποι",); AGATHOPOI = hits(K_AGATHOPOI, BK0, BK1); assert AGATHOPOI == [(2, 14), (2, 15), (2, 20), (3, 6), (3, 17), (4, 19)]
AGATHOPOI_S = hits(K_AGATHOPOI, BK0, BK1, wit=SBL); assert AGATHOPOI_S == AGATHOPOI
K_SLANDER = ("εν", "ω", "καταλαλουσιν", "υμων", "ωσ", "κακοποιων"); SLANDER = phrase(BK0, BK1, K_SLANDER); assert SLANDER == [(2, 12), (3, 16)]
K_KATALAL = ("καταλαλ",); KATALAL = hits(K_KATALAL, BK0, BK1); assert KATALAL == [(2, 1), (2, 12), (3, 16)]
K_BASIL = ("βασιλ",); BASIL = hits(K_BASIL, BK0, BK1); assert BASIL == [(2, 9), (2, 13), (2, 17)]
K_ETHN = ("εθν",); ETHN = hits(K_ETHN, BK0, BK1); assert ETHN == [(2, 9), (2, 12), (4, 3)]
K_PASCH = ("πασχ", "επαθ", "παθ"); PASCH = hits(K_PASCH, BK0, BK1)
assert PASCH == [(1, 11), (2, 19), (2, 20), (2, 21), (2, 23), (3, 14), (3, 17), (3, 18), (4, 1), (4, 1), (4, 13), (4, 15), (4, 19), (5, 1), (5, 9), (5, 10)], PASCH
PASCH_3_8_12 = hits(K_PASCH, "3.8", "3.12"); assert PASCH_3_8_12 == []
PASCH_4_2_11 = hits(K_PASCH, "4.2", "4.11"); assert PASCH_4_2_11 == []
PASCH_5_2_8 = hits(K_PASCH, "5.2", "5.8"); assert PASCH_5_2_8 == []
K_XC = ("οτι", "και", "χριστοσ"); XC = phrase(BK0, BK1, K_XC); assert XC == [(2, 21), (3, 18)]
K_EIS_TOUTO = ("εισ", "τουτο"); EIS_TOUTO = phrase(BK0, BK1, K_EIS_TOUTO); assert EIS_TOUTO == [(2, 21), (3, 9), (4, 6)]
K_EKLETHETE = ("εκληθητε",); EKLETHETE = hits(K_EKLETHETE, BK0, BK1, "eq"); assert EKLETHETE == [(2, 21), (3, 9)]
K_POIM = ("ποιμ", "αρχιποιμ"); POIM = hits(K_POIM, BK0, BK1); assert POIM == [(2, 25), (5, 2), (5, 2), (5, 3), (5, 4)]
K_EPISK = ("επισκοπ",); EPISK = hits(K_EPISK, BK0, BK1); assert EPISK == [(2, 12), (2, 25), (5, 2)]
K_DOUL = ("δουλ", "οικεται", "δεσποτ"); DOUL = hits(K_DOUL, BK0, BK1); assert DOUL == [(2, 16), (2, 18), (2, 18)]
K_GYN = ("γυν",); GYN = hits(K_GYN, BK0, BK1); assert GYN == [(3, 1), (3, 1), (3, 5), (3, 7)]
K_KLER = ("κληρονομ", "συγκληρονομ"); KLER = hits(K_KLER, BK0, BK1); assert KLER == [(1, 4), (3, 7), (3, 9)]
K_TELOS = ("τελοσ",); TELOS = hits(K_TELOS, BK0, BK1, "eq"); assert TELOS == [(1, 9), (3, 8), (4, 7), (4, 17)]
K_EULOG = ("ευλογ",); EULOG = hits(K_EULOG, BK0, BK1); assert EULOG == [(1, 3), (3, 9), (3, 9)]
K_KAK = ("κακ",); KAK_3_8_13 = hits(K_KAK, "3.8", "3.13"); assert KAK_3_8_13 == [(3, 9), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13)]
K_AGATH = ("αγαθ",); AGATH_3_8_13 = hits(K_AGATH, "3.8", "3.13"); assert AGATH_3_8_13 == [(3, 10), (3, 11), (3, 13)]
K_MAKARIOI = ("μακαριοι",); MAKARIOI = hits(K_MAKARIOI, BK0, BK1, "eq"); assert MAKARIOI == [(3, 14), (4, 14)]
K_SYNEID = ("συνειδησ",); SYNEID = hits(K_SYNEID, BK0, BK1); assert SYNEID == [(2, 19), (3, 16), (3, 21)]
K_SARX = ("σαρκ", "σαρξ"); SARX = hits(K_SARX, BK0, BK1); assert SARX == [(1, 24), (2, 11), (3, 18), (3, 21), (4, 1), (4, 1), (4, 2), (4, 6)]
MEN_SARX_PNEUMA = [k for k in KEYS if any(norm(w) == "μεν" for w in RP[k].split()) and any(norm(w).startswith(("σαρκ", "σαρξ")) for w in RP[k].split())
                   and any(norm(w).startswith("πνευμα") for w in RP[k].split())]
assert MEN_SARX_PNEUMA == [(3, 18), (4, 6)]
K_NEKR = ("νεκρ",); NEKR = hits(K_NEKR, BK0, BK1); assert NEKR == [(1, 3), (1, 21), (4, 5), (4, 6)]
K_KRI = ("κρι",); KRI = hits(K_KRI, BK0, BK1); assert KRI == [(1, 17), (2, 23), (4, 5), (4, 6), (4, 17)]
K_NEPS = ("νηψ", "νηφ"); NEPS = hits(K_NEPS, BK0, BK1); assert NEPS == [(1, 13), (4, 7), (5, 8)]
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(4, 11), (5, 11), (5, 14)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == [(4, 11), (5, 11)]
K_KRATOS = ("κρατοσ",); KRATOS = hits(K_KRATOS, BK0, BK1, "eq"); assert KRATOS == [(4, 11), (5, 11)]
K_AIONAS = ("εισ", "τουσ", "αιωνασ"); AIONAS = phrase(BK0, BK1, K_AIONAS); assert AIONAS == [(4, 11), (5, 11)]
K_XENIZ = ("ξενιζ",); XENIZ = hits(K_XENIZ, BK0, BK1); assert XENIZ == [(4, 4), (4, 12)]
K_PATHEMA = ("παθημα",); PATHEMA = hits(K_PATHEMA, BK0, BK1); assert PATHEMA == [(1, 11), (4, 13), (5, 1), (5, 9)]
K_HOSTE = ("ωστε",); HOSTE = hits(K_HOSTE, BK0, BK1, "eq"); assert HOSTE == [(1, 21), (4, 19)]
K_PRESB = ("πρεσβυτ", "συμπρεσβυτ"); PRESB = hits(K_PRESB, BK0, BK1); assert PRESB == [(5, 1), (5, 1), (5, 5)]
K_TAPEIN = ("ταπειν",); TAPEIN = hits(K_TAPEIN, BK0, BK1); assert TAPEIN == [(5, 5), (5, 5), (5, 6)]
TAPEIN_S = hits(K_TAPEIN, BK0, BK1, wit=SBL); assert TAPEIN_S == [(3, 8), (5, 5), (5, 5), (5, 6)]
K_OUN = ("ουν",); OUN = hits(K_OUN, BK0, BK1, "eq"); assert OUN == [(2, 1), (2, 7), (2, 13), (4, 1), (4, 7), (5, 6)]
OUN_S = hits(K_OUN, BK0, BK1, "eq", SBL); assert OUN_S == [(2, 1), (2, 7), (4, 1), (4, 7), (5, 1), (5, 6)]
K_DIABOL = ("διαβολ", "αντιδικ"); DIABOL = hits(K_DIABOL, BK0, BK1); assert DIABOL == [(5, 8), (5, 8)]
K_GRAPH = ("γραφ", "γεγραπτ", "εγραψα"); GRAPH = hits(K_GRAPH, BK0, BK1); assert GRAPH == [(1, 16), (2, 6), (5, 12)]
K_ASPA = ("ασπα",); ASPA = hits(K_ASPA, BK0, BK1); assert ASPA == [(5, 13), (5, 14)]
K_CHARIS = ("χαρισ", "χαριτοσ", "χαριν"); CHARIS = hits(K_CHARIS, BK0, BK1, "eq")
assert CHARIS == [(1, 2), (1, 10), (1, 13), (2, 19), (2, 20), (3, 7), (4, 10), (5, 5), (5, 10), (5, 12)]
K_EIRENE = ("ειρηνη",); EIRENE = hits(K_EIRENE, BK0, BK1, "eq"); assert EIRENE == [(1, 2), (5, 14)]
K_EUANG = ("ευαγγελ", "ευηγγελ"); EUANG = hits(K_EUANG, BK0, BK1); assert EUANG == [(1, 12), (1, 25), (4, 6), (4, 17)]

PASCH_3_17_4_1 = hits(K_PASCH, "3.17", "4.1"); assert PASCH_3_17_4_1 == [(3, 17), (3, 18), (4, 1), (4, 1)]
PASCH_3_13_17 = hits(K_PASCH, "3.13", "3.17"); assert PASCH_3_13_17 == [(3, 14), (3, 17)]
assert "“" in WEB[(3, 10)] and "”" in WEB[(3, 12)] and "“" not in WEB[(3, 11)] + WEB[(3, 12)] and "”" not in WEB[(3, 10)] + WEB[(3, 11)]
assert ends(RP, "4.17", QM) and ends(RP, "4.18", QM) and WEB[(3, 13)].rstrip().endswith("?")

assert "Ἰησοῦ" in RP[(5, 10)] and "Ἰησοῦ" not in SBL[(5, 10)] and "δόξα" in RP[(5, 11)] and "δόξα" not in SBL[(5, 11)]
assert norm(RP[(3, 8)].split()[8]) == "φιλοφρονεσ" and "⸀ταπεινόφρονες" in SBL[(3, 8)]
# ---- head words, asserted ----
assert first_word((2, 11)) == "αγαπητοι" and first_word((2, 13)) == "υποταγητε" and norm(RP[(2, 13)].split()[1]) == "ουν"
assert norm(SBL[(2, 13)].split()[1]) == "παση"   # the staged SBLGNT has no oun at 2:13
assert first_word((2, 18)) == "οι" and norm(RP[(2, 18)].split()[1]) == "οικεται" and first_word((2, 21)) == "εισ" and norm(RP[(2, 21)].split()[2]) == "γαρ"
assert [first_word(k) for k in [(2, 22), (2, 23), (2, 24)]] == ["οσ", "οσ", "οσ"] and first_word((2, 25)) == "ητε"
assert first_word((3, 1)) == "ομοιωσ" and first_word((3, 3)) == "ων" and first_word((3, 7)) == "οι" and norm(RP[(3, 7)].split()[2]) == "ομοιωσ"
assert first_word((3, 8)) == "το" and norm(RP[(3, 8)].split()[1]) == "δε" and first_word((3, 10)) == "ο" and norm(RP[(3, 10)].split()[1]) == "γαρ"
assert first_word((3, 13)) == "και" and first_word((3, 14)) == "αλλ" and first_word((3, 17)) == "κρειττον" and first_word((3, 18)) == "οτι"
assert first_word((3, 19)) == "εν" and first_word((3, 21)) == "ο" and first_word((3, 22)) == "οσ"
assert first_word((4, 1)) == "χριστου" and norm(RP[(4, 1)].split()[1]) == "ουν" and first_word((4, 6)) == "εισ" and first_word((4, 7)) == "παντων"
assert first_word((4, 12)) == "αγαπητοι" and first_word((4, 17)) == "οτι" and first_word((4, 18)) == "και" and first_word((4, 19)) == "ωστε"
assert first_word((5, 1)) == "πρεσβυτερουσ" and norm(RP[(5, 1)].split()[1]) == "τουσ" and norm(SBL[(5, 1)].split()[1]) == "ουν"
assert first_word((5, 5)) == "ομοιωσ" and first_word((5, 6)) == "ταπεινωθητε" and norm(RP[(5, 6)].split()[1]) == "ουν"
assert first_word((5, 8)) == "νηψατε" and first_word((5, 10)) == "ο" and first_word((5, 11)) == "αυτω" and first_word((5, 12)) == "δια"
assert WEB[(5, 1)].split()[0] == "Therefore"
WEB_QUOTE = [k for k in rng(P0, P1) if "“" in WEB[k] or "”" in WEB[k]]
assert WEB_QUOTE == [(2, 22), (3, 10), (3, 12), (3, 14), (4, 18), (5, 5)], WEB_QUOTE

WEB_SPANS = [("2.11", "2.17"), ("2.11", "2.12"), ("2.13", "2.17"), ("2.18", "2.25"), ("2.18", "3.7"), ("3.1", "3.7"), ("3.1", "3.6"),
             ("3.8", "3.12"), ("3.8", "3.13"), ("3.8", "3.17"), ("3.13", "3.17"), ("3.14", "3.17"), ("3.13", "3.22"), ("3.18", "3.22"),
             ("3.18", "4.6"), ("4.1", "4.6"), ("4.1", "4.11"), ("4.7", "4.11"), ("4.12", "4.19"), ("5.1", "5.5"), ("5.1", "5.7"),
             ("5.6", "5.11"), ("5.8", "5.11"), ("5.12", "5.14")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {("2.11", "2.17"): 137, ("2.11", "2.12"): 49, ("2.13", "2.17"): 88, ("2.18", "2.25"): 170, ("2.18", "3.7"): 349,
                     ("3.1", "3.7"): 179, ("3.1", "3.6"): 139, ("3.8", "3.12"): 106, ("3.8", "3.13"): 120, ("3.8", "3.17"): 220,
                     ("3.13", "3.17"): 114, ("3.14", "3.17"): 100, ("3.13", "3.22"): 245, ("3.18", "3.22"): 131, ("3.18", "4.6"): 282,
                     ("4.1", "4.6"): 151, ("4.1", "4.11"): 268, ("4.7", "4.11"): 117, ("4.12", "4.19"): 209, ("5.1", "5.5"): 123,
                     ("5.1", "5.7"): 151, ("5.6", "5.11"): 111, ("5.8", "5.11"): 83, ("5.12", "5.14"): 66}, WEB_WORDS
WEB_END_5_7 = web_ends("5.7", "5.7"); assert WEB_END_5_7 == [(5, 7)]
WEB_END_3_13 = web_ends("3.13", "3.13"); assert WEB_END_3_13 == [(3, 13)]


# ---- WEB paragraph starts ----
PARA = set(); MID = set(); ch = None; flag = False; last_v = None
for line in (SRC / "1Pet_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 PETER (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m: last_v = int(m.group(1))
    if m and flag: PARA.add((ch, last_v)); flag = False
    elif flag and line.strip(): MID.add((ch, last_v)); flag = False   # a mark standing inside a verse (before a later line of it)
assert flag is False
MID_PART = sorted(k for k in MID if k >= (2, 11)); assert MID_PART == [(5, 14)], MID_PART
PARA_PART = sorted(k for k in PARA if k >= (2, 11))
assert PARA_PART == [(2, 11), (2, 13), (2, 17), (2, 18), (3, 1), (3, 7), (3, 8), (3, 13), (4, 1), (4, 7), (4, 12), (5, 1), (5, 5), (5, 8), (5, 12)], PARA_PART


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:1Pet.{r} {sl(RP, r, a, b)} against sbl:1Pet.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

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
    return f"rp:1Pet.{r} {sl(RP, r, a, b)} against sbl:1Pet.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 5:5 (2); WEB word counts are whitespace tokens of 1Pet_web.txt; no morphology layer stands"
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
              + (", ".join(f"1Pet.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1Pet_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1Pet.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "1Pet", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"1Pet.{a}-1Pet.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})








P05 = "P05 (Conduct among the nations; submission to authorities, 2:11-17)"
P06 = "P06 (Household code: slaves and Christ's example; wives and husbands, 2:18-3:7)"
P07 = "P07 (Unity; suffering for righteousness; Christ's suffering and baptism, 3:8-22)"
P08 = "P08 (Arm yourselves; the end is near, 4:1-11)"
P09 = "P09 (The fiery trial, 4:12-19)"
P10 = "P10 (Elders and the young; humility and the adversary, 5:1-11)"
P11 = "P11 (Closing, 5:12-14)"
W = lambda a, b: f"web:1Pet.{a}-1Pet.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W2-1  2:11-17 =================
emit(("2.11", "2.17"),
f"""Onset near: {q('2.11',0,1)} (EXTRACTED): a vocative and a first-person verb of exhortation; the {lab(K_AGAPETOI, 'eq')} stands in RP 1 Peter at {vl(AGAPETOI)} only (MEASURED, the same two places in the staged SBLGNT) and the {lab(K_PARAKAL)} at {vl(PARAKAL)} only (MEASURED), so the letter's two vocatives each open a new movement (INFERRED). Onset far: {q('2.10',8,13)}, {stop('2.10')} (EXTRACTED and MEASURED): the people-of-God sayings of 2:9-10 close the address on identity. Onset seam grade A (the part seam 2:10/11 named in the strategy): near face A (vocative plus parakal- verb, nothing pointing back), far face A (a closed antithesis with a full stop in both editions). Inside: {q('2.11',2,5)} ... {q('2.11',6,9)} (EXTRACTED); RP ends 2:11 with a raised point and runs the sentence on through the participle {q('2.12',0,7)} to the purpose {q('2.12',8,14)} ... {q('2.12',19,25)}, {stop('2.12')} (EXTRACTED and MEASURED). Inner hard seam 2:12/13, argued and kept inside: {q('2.13',0,4)} (EXTRACTED) opens the first application of the conduct of 2:12 (INFERRED); the inferential particle stands in RP 2:13 and not in the staged SBLGNT (see the disclosure below), so the joining argument does not rest on it. It rests on words both editions carry: the slander of 2:12 is answered by the will of God in {q('2.15',0,6)}, {q('2.15',7,13)} (EXTRACTED): the {lab(K_AGATHOPOI)} stands at {vl(AGATHOPOI)} (MEASURED, the same places in the staged SBLGNT) and the {lab(K_KAKOPOI)} at {vl(KAKOPOI)} (MEASURED; in the staged SBLGNT at {vl(KAKOPOI_S)}), so evildoers (2:12) and the punishment of evildoers and praise of well-doers (2:14) and the silencing by well-doing (2:15) are one line of thought (INFERRED). Then {q('2.16',0,1)} ... {q('2.16',11,14)} (EXTRACTED). Close near: four short commands {q('2.17',0,1)} ... {q('2.17',8,10)} (EXTRACTED); RP 2:17 holds {N_STOP_2_17} full stops and the staged SBLGNT one (MEASURED), and the row ends {stop('2.17')}; the {lab(K_BASIL)} stands at {vl(BASIL)} only (MEASURED), so the king of 2:13 returns in the last command (INFERRED). Close far: {q('2.18',0,1)}, {q('2.18',2,7)} (EXTRACTED): a new group of addressees named in head position. Close seam grade B (hard seam 2:17/18): near face A (a closed series of commands with an inclusio on the king); far face B, because the participle of 2:18 repeats the subordination verb of 2:13 (the {lab(K_HYPOTAG)} at {vl(HYPOTAG)}, MEASURED) and is read by the writer as carrying on that command (INFERRED).""",
[f"{W('2.11','2.17')} beloved, I beg you as foreigners and pilgrims; good behavior among the nations; subject yourselves to every ordinance of man; the will of God that by well-doing you silence the ignorant; live as free people; honor all, love the brotherhood, fear God, honor the king",
 f"{q('2.11',0,1)} [WARRANT-onset:near] vocative and exhortation verb",
 f"{q('2.10',8,13)} [WARRANT-onset:far] the people-of-God antithesis closed, full stop",
 f"{q('2.13',0,4)} inner command of subordination, kept inside the row",
 f"{q('2.15',7,13)} the answer to the slander of 2:12, inside the row",
 f"{q('2.17',8,10)} [WARRANT-close:near] last of four commands, the king again, full stop",
 f"{q('2.18',0,1)} [WARRANT-close:far] new addressees in head position"],
f"""Two rows, 2:11-12 ({WW('2.11','2.12')} WEB words, MEASURED) and 2:13-17 ({WW('2.13','2.17')} WEB words, MEASURED). This rival is live: 2:11-12 reads as a heading for the conduct sections that follow, not only for 2:13-17 (INFERRED), and 2:13-17 has its own inclusio on the king (the {lab(K_BASIL)} at {vl(BASIL)} only, MEASURED); WEB sets a paragraph mark at 2:13 (MEASURED, orientation only). Not taken (MEASURED for the stems, INFERRED for the reading): the purpose of 2:12, that those who slander the readers as evildoers should see their good works, is taken up and answered within 2:13-17 by the punishment of evildoers and the praise of well-doers (2:14) and the silencing of the ignorant by well-doing (2:15), so 2:12 and 2:15 belong to one argument; the row is not joined on the particle of 2:13, which the staged SBLGNT lacks. Second rival: run on through 2:25 or 3:7, treating the household code as the specific case of 2:13 (the {lab(K_HYPOTAG)} at {vl(HYPOTAG)}, MEASURED). Not taken: 2:18 names new addressees in head position and the commands of 2:17 close with an inclusio (INFERRED).""",
"Exhortation to good conduct among the nations and submission to authorities", "exhortation", P05, "medium_low",
f"""Foreigners and pilgrims; fleshly lusts that war against the soul; good behavior among the nations; day of visitation; every human institution; king and governors; well-doing silences ignorance; free people, bondservants of God; four closing commands (EXTRACTED for the words). The {lab(K_ETHN)} stands at {vl(ETHN)} only (MEASURED): the nations of 2:12 return as the Gentiles of 4:3 (INFERRED). The {plab(K_SLANDER)} stands at {vl(SLANDER)} only (MEASURED): the slander clause of 2:12 recurs verbatim in RP 3:16 (INFERRED that it is a deliberate echo). Confidence @CONF@ because the inner seam 2:12/13 is sentence-safe, carries a WEB paragraph start, and supports a live two-row rival.""")

# ================= W2-2  2:18-25 =================
emit(("2.18", "2.25"),
f"""Onset near: {q('2.18',0,1)}, {q('2.18',2,7)} (EXTRACTED): household slaves named in head position; the {lab(K_DOUL)} stands at {vl(DOUL)} only (MEASURED). Onset far: {q('2.17',8,10)}, full stop (EXTRACTED). Onset seam grade B (see W2-1): near face B, because the participle repeats the subordination verb of 2:13 (INFERRED that it leans on it); far face A. Inside, a chain of grounds: {q('2.19',0,2)} (EXTRACTED), {q('2.20',0,2)} with the question mark in RP 2:20, then {q('2.20',14,17)} (EXTRACTED). The relative-and-ground chain 2:21-25 is not cut: {q('2.21',0,3)} (EXTRACTED) points back to the patient suffering of 2:20 (the {plab(K_EIS_TOUTO)} at {vl(EIS_TOUTO)} only, MEASURED; the pointing back is INFERRED), and {q('2.21',4,7)} (EXTRACTED; the {plab(K_XC)} at {vl(XC)} only, MEASURED) grounds it in Christ, leaving {q('2.21',10,12)} (EXTRACTED). Three relatives follow, each verse 2:22-24 headed by the form hos (MEASURED by head-word asserts): {q('2.22',0,3)}, {q('2.22',4,10)} (EXTRACTED; WEB sets the second clause in quotation marks, MEASURED, and the strategy records 2:22 as a citation, REPORTED; it stands inside the relative chain with no formula and is kept whole), {q('2.23',0,3)} (EXTRACTED), {q('2.24',0,5)} (EXTRACTED). RP full stops in 2:21-25 stand at {vl(RP_STOPS_2_21_25)} only (MEASURED). Close near: {q('2.25',0,4)} {q('2.25',5,15)}, {stop('2.25')} (EXTRACTED and MEASURED): a ground with gar turning back to the readers, the straying sheep returned to the shepherd; the {lab(K_POIM)} stands at {vl(POIM)} and the {lab(K_EPISK)} at {vl(EPISK)} (MEASURED). Close far: {q('3.1',0,6)} (EXTRACTED): the {lab(K_HOMOIOS, 'eq')} stands at {vl(HOMOIOS)} only (MEASURED); it heads the next addressee group and points back to the instruction to slaves (INFERRED). Close seam grade B (hard seam 2:25/3:1): near face A (the christological chain closes on the readers' return, full stop in both editions); far face B (a new addressee group, but likewise links it to what precedes).""",
[f"{W('2.18','2.25')} servants, be in subjection to your masters; commendable if someone endures pain unjustly; for you were called to this, because Christ also suffered for us, leaving you an example; he bore our sins on the tree; you were going astray like sheep but now have returned to the Shepherd and Overseer of your souls",
 f"{q('2.18',0,1)} [WARRANT-onset:near] new addressees in head position",
 f"{q('2.17',8,10)} [WARRANT-onset:far] last of four commands, full stop",
 f"{q('2.21',0,3)} ground pointing back to 2:20, keeps 2:21-25 with 2:18-20",
 f"{q('2.21',4,7)} Christ's suffering as example, inside the row",
 f"{q('2.25',5,15)} [WARRANT-close:near] return to the Shepherd and Overseer, full stop",
 f"{q('3.1',0,6)} [WARRANT-close:far] likewise, wives, new addressee group"],
f"""One row 2:18-3:7 ({WW('2.18','3.7')} WEB words, MEASURED), the whole household code, since likewise at 3:1 and 3:7 ties each group to the one before (the {lab(K_HOMOIOS, 'eq')} at {vl(HOMOIOS)} only, MEASURED). Not taken (INFERRED): each group is named in head position (slaves 2:18, wives 3:1, husbands 3:7) and the address to slaves has its own close in the christological chain of 2:21-25, which ends by turning to the readers; size plays no part in the choice. Second rival: a seam at 2:20/21, giving Christ's example 2:21-25 a row of its own ({WW('2.18','2.25')} WEB words in the kept row, MEASURED). Not taken: 2:21 opens with a phrase pointing back and gar (MEASURED for the words), so the example grounds the command to slaves and cannot open a unit (INFERRED).""",
"Household instruction to slaves grounded in Christ's suffering", "exhortation", P06, "medium",
f"""Slaves and masters, good and gentle and crooked; grace before God; suffering unjustly; Christ's example and steps; no deceit in his mouth; reviled and not reviling; bore our sins on the tree; by whose wound you were healed; sheep going astray; Shepherd and Overseer (EXTRACTED for the words). The {lab(K_PASCH)} stands in RP 1 Peter at {vl(PASCH)} (MEASURED): the suffering vocabulary of 2:19-23 returns through 3:14-4:1, 4:13-19 and 5:1-10 (INFERRED). Confidence @CONF@ because the onset participle leans on 2:13 and the close is followed by a likewise that points back.""")

# ================= W2-3  3:1-7 =================
emit(("3.1", "3.7"),
f"""Onset near: {q('3.1',0,6)} (EXTRACTED), likewise heading a new addressee group. Onset far: {q('2.25',5,15)}, full stop (EXTRACTED). Onset seam grade B (see W2-2): near face B, because likewise points back (INFERRED); far face A. Inside: the purpose {q('3.1',7,13)} ... {q('3.1',19,21)} (EXTRACTED) runs into 3:2, {stop('3.2')}; then {q('3.3',0,6)} (EXTRACTED), a relative pointing back to the wives (INFERRED); {q('3.4',0,5)} (EXTRACTED); {q('3.5',0,6)} (EXTRACTED) and {q('3.6',0,4)} (EXTRACTED), the holy women and Sarah as precedent; the {lab(K_GYN)} stands at {vl(GYN)} only (MEASURED). Inner seam 3:6/7, argued and kept inside: {q('3.7',0,2)}, {q('3.7',3,5)} (EXTRACTED): the husbands are the second half of a pair with the wives, marked by the same likewise (the {lab(K_HOMOIOS, 'eq')} at {vl(HOMOIOS)} only, MEASURED) and by the wife named again in 3:7 (INFERRED). Close near: {q('3.7',13,17)} {q('3.7',18,24)}, {stop('3.7')} (EXTRACTED and MEASURED): co-heirs of grace, and a purpose about prayer that closes the household pair. Close far: {q('3.8',0,4)} (EXTRACTED): the {lab(K_TELOS, 'eq')} stands at {vl(TELOS)} (MEASURED); 'finally, all' turns from the household groups to all the readers (INFERRED). Close seam grade B (hard seam 3:7/8): near face A (the pair of addresses ends with a purpose clause and a full stop in both editions); far face B, because finally marks 3:8 as the end of a series that 3:1-7 belongs to (INFERRED).""",
[f"{W('3.1','3.7')} wives, be in subjection to your own husbands; won without a word; the hidden person of the heart; Sarah obeyed Abraham; husbands, live with your wives according to knowledge, joint heirs of the grace of life, that your prayers may not be hindered",
 f"{q('3.1',0,6)} [WARRANT-onset:near] likewise, wives, new addressee group",
 f"{q('2.25',5,15)} [WARRANT-onset:far] return to the Shepherd and Overseer, full stop",
 f"{q('3.7',0,2)} likewise for husbands, kept inside as the pair's second half",
 f"{q('3.7',18,24)} [WARRANT-close:near] purpose about prayer, full stop",
 f"{q('3.8',0,4)} [WARRANT-close:far] finally, all, turning to the whole community"],
f"""Two rows, 3:1-6 ({WW('3.1','3.6')} WEB words, MEASURED) and 3:7 alone or 3:7 joined to 3:8-12. WEB sets paragraph marks at both 3:7 and 3:8 (MEASURED, orientation only). Not taken (INFERRED): 3:7 is the second half of one address to married couples, marked by the same likewise and by the wife named again, and 3:8 turns with finally to all; a single-verse row of husbands would cut the pair. Second rival: join 3:7 to 3:8-12 as the turn to mutual conduct. Not taken: the head word of 3:8 marks a new and general address (the {lab(K_TELOS, 'eq')} at {vl(TELOS)}, MEASURED; its reading as 'finally' is INFERRED).""",
"Household instruction to wives and husbands", "exhortation", P06, "medium_low",
f"""Likewise; subjection to one's own husband; won without a word; outward adornment against the hidden person of the heart; holy women; Sarah and Abraham; husbands living according to knowledge; the weaker vessel; co-heirs of the grace of life (EXTRACTED for the words). The {lab(K_KLER)} stands at {vl(KLER)} only (MEASURED): co-heirs (3:7) and inherit a blessing (3:9) stand on either side of the seam (INFERRED that the echo is a link, not a ground for joining). Confidence @CONF@ because the onset points back with likewise and a sentence-safe inner break at 3:7 carries a WEB paragraph start.""")

# ================= W2-4  3:8-12 =================
emit(("3.8", "3.12"),
f"""Onset near: {q('3.8',0,4)} (EXTRACTED) and a run of adjectives to the end of 3:8; the participles {q('3.9',0,4)} and {q('3.9',9,11)} (EXTRACTED). Onset far: {q('3.7',18,24)}, full stop (EXTRACTED). Onset seam grade B (see W2-3): near face B (finally marks the end of a series, INFERRED); far face A. Inside: {q('3.9',12,16)}, {q('3.9',17,19)} (EXTRACTED): the {lab(K_EKLETHETE, 'eq')} stands at {vl(EKLETHETE)} only (MEASURED) and the {lab(K_EULOG)} at {vl(EULOG)} (MEASURED). The citation is introduced by a gar-clause and is kept with its introduction: {q('3.10',0,4)} (EXTRACTED) grounds the call to inherit a blessing (INFERRED); WEB opens a quotation at 3:10 and closes it at the end of 3:12 (MEASURED: WEB quotation marks in this part stand at {vl(WEB_QUOTE)}). The citation runs {q('3.10',9,14)} ... {q('3.11',0,5)} ... {q('3.11',6,10)} (EXTRACTED). Close near: {q('3.12',0,4)} ... {q('3.12',11,16)}, {stop('3.12')} (EXTRACTED and MEASURED): the citation ends on the Lord's face against evildoers. Close far: {q('3.13',0,4)}, {q('3.13',5,9)} (EXTRACTED), a question ending with the Greek question mark in RP. Close seam grade B (hard seam 3:12/13): near face A (the citation is complete and the full stop stands in both editions); far face B, because the question opens with kai and reuses the citation's words: the {lab(K_KAK)} stands in RP 3:8-13 at {vl(KAK_3_8_13)} and the {lab(K_AGATH)} at {vl(AGATH_3_8_13)} (MEASURED), so the question draws on the psalm (INFERRED).""",
[f"{W('3.8','3.12')} finally, all of you be like-minded; not rendering evil for evil; blessing, knowing that you were called to this, that you may inherit a blessing; he who would love life; the eyes of the Lord are on the righteous; the face of the Lord is against those who do evil",
 f"{q('3.8',0,4)} [WARRANT-onset:near] finally, all",
 f"{q('3.7',18,24)} [WARRANT-onset:far] household pair closed, full stop",
 f"{q('3.10',0,4)} gar introducing the citation, kept with it",
 f"{q('3.12',11,16)} [WARRANT-close:near] end of the citation, full stop",
 f"{q('3.13',0,4)} [WARRANT-close:far] question with kai drawing on the psalm"],
f"""Close at 3:13 instead, one row 3:8-13 ({WW('3.8','3.13')} WEB words, MEASURED), so that the question of 3:13 rounds off the psalm with its own words (see the stems above). This rival is live. Not taken (INFERRED): the question is answered at once by 3:14, opened by {q('3.14',0,5)} (EXTRACTED), and question and answer turn to suffering for righteousness: the {lab(K_PASCH)} has no hit in RP 3:8-12 ({vl(PASCH_3_8_12)}, MEASURED) and in RP 3:13-17 stands at {vl(PASCH_3_13_17)} (MEASURED); WEB ends 3:13 with a question mark (MEASURED), so a close at 3:13 is sentence-safe but divides a question from its answer. Second rival: one row 3:8-17 ({WW('3.8','3.17')} WEB words, MEASURED). Not taken: the same onset of the suffering theme at 3:13-14 (INFERRED); size plays no part.""",
"Exhortation to unity and non-retaliation with a psalm citation", "exhortation_with_citation", P07, "medium_low",
f"""Like-minded, compassionate, loving as brothers, tenderhearted, courteous; not returning evil for evil or insult for insult; blessing; called to inherit a blessing; the citation on loving life, guarding the tongue, seeking peace; eyes, ears and face of the Lord (EXTRACTED for the words). Where RP 3:8 has the courteous adjective the staged SBLGNT has a humility adjective under a critical sign (the {lab(K_TAPEIN)} in the staged SBLGNT at {vl(TAPEIN_S)}, in RP at {vl(TAPEIN)}, MEASURED); no seam rests on it. Confidence @CONF@ because the onset marks the end of a series and the close at 3:13 is a live rival.""")

# ================= W2-5  3:13-17 =================
emit(("3.13", "3.17"),
f"""Onset near: {q('3.13',0,4)}, {q('3.13',5,9)} (EXTRACTED): a rhetorical question opening with kai. Onset far: {q('3.12',11,16)}, full stop (EXTRACTED). Onset seam grade B (see W2-4): near face B, because kai and the shared stems tie the question to the psalm (INFERRED); far face A. Inside: {q('3.14',0,5)}, {q('3.14',6,6)} (EXTRACTED): the {lab(K_MAKARIOI, 'eq')} stands at {vl(MAKARIOI)} only (MEASURED); {q('3.14',7,14)} (EXTRACTED; WEB sets it in quotation marks, MEASURED; whether it cites Isaiah is not staged and is UNAVAILABLE here); {q('3.15',0,4)} (EXTRACTED); {q('3.15',9,13)} (EXTRACTED); {q('3.16',0,2)}, {q('3.16',3,9)} (EXTRACTED): the {plab(K_SLANDER)} stands at {vl(SLANDER)} only (MEASURED) and the {lab(K_SYNEID)} at {vl(SYNEID)} (MEASURED). Close near: {q('3.17',0,2)} ... {q('3.17',9,11)}, {stop('3.17')} (EXTRACTED and MEASURED): a maxim with gar that sums up suffering for doing good. Close far: {q('3.18',0,6)} (EXTRACTED): the {plab(K_XC)} stands at {vl(XC)} only (MEASURED). Close seam grade C (hard seam 3:17/18): near face A (a closing maxim with a full stop in both editions); far face C, because 3:18 opens with hoti and grounds the maxim in Christ's suffering, with the {lab(K_PASCH)} in RP 3:17-4:1 at {vl(PASCH_3_17_4_1)} (MEASURED for the stems; the grounding is INFERRED). The seam is placed because 3:18-22 runs as one relative period to the exaltation over the powers and 4:1 resumes it with a drawn inference (argued in W2-6).""",
[f"{W('3.13','3.17')} who will harm you if you become imitators of that which is good; even if you suffer for righteousness you are blessed; sanctify the Lord God in your hearts; always be ready to give an answer; a good conscience; it is better to suffer for doing what is right than for doing evil",
 f"{q('3.13',0,4)} [WARRANT-onset:near] question with kai",
 f"{q('3.12',11,16)} [WARRANT-onset:far] end of the citation, full stop",
 f"{q('3.14',0,5)} the answer: suffering for righteousness",
 f"{q('3.17',0,2)} [WARRANT-close:near] maxim with gar, full stop",
 f"{q('3.18',0,6)} [WARRANT-close:far] hoti and Christ's suffering, a ground pointing back"],
f"""One row 3:13-22 ({WW('3.13','3.22')} WEB words, MEASURED), since 3:18 grounds 3:17 just as 2:21 grounds 2:20, and in W2-2 that ground is kept with its command (the {plab(K_XC)} at {vl(XC)} only, MEASURED). This rival is live. Not taken (INFERRED, with the measured points named): at 2:21 the ground is introduced by a phrase pointing back and the chain returns to the readers in 2:24b-25 to close their address; at 3:18 the chain runs as one RP period to 3:22 (RP full stops in 3:18-22 at {vl(RP_STOPS_3_18_22)} only, MEASURED) and ends on Christ's exaltation over angels and powers, and 4:1 then resumes Christ's suffering with an inferential particle and a command (W2-6, W2-7), so 3:18-22 is read as a christological period standing between the maxim of 3:17 and the application of 4:1. Second rival: begin the row at 3:14, closing 3:8-13 (argued in W2-4).""",
"Exhortation on suffering for righteousness", "exhortation", P07, "medium_low",
f"""Imitators of the good; suffering for righteousness; blessed; fear not their fear; sanctify the Lord in your hearts; an answer for the hope that is in you; gentleness and fear; good conscience; the slandered good conduct in Christ; better to suffer for doing good (EXTRACTED for the words). Witness pair: at 3:15 the staged SBLGNT names Christ where RP names God, and at 3:13 it has a different noun for imitators (disclosed below); no seam rests on either. Confidence @CONF@ because the close is a grade C seam against a live one-row rival 3:13-22 and the onset points back.""")

# ================= W2-6  3:18-22 =================
emit(("3.18", "3.22"),
f"""Onset near: {q('3.18',0,6)} (EXTRACTED), {q('3.18',7,9)}, {q('3.18',10,14)} (EXTRACTED). Onset far: {q('3.17',9,11)}, full stop (EXTRACTED). Onset seam grade C (see W2-5): near face C (hoti points back); far face A. Inside, one RP period: RP ends 3:18, 3:19 and 3:21 with commas and 3:20 with a raised point (MEASURED; the staged SBLGNT has a full stop at 3:20), and its only full stop in 3:18-22 stands at {vl(RP_STOPS_3_18_22)} (MEASURED). The period runs {q('3.18',15,20)} (EXTRACTED), the relative {q('3.19',0,8)} (EXTRACTED), {q('3.20',0,1)} ... {q('3.20',8,12)} ... {q('3.20',18,22)} (EXTRACTED), the relative {q('3.21',0,6)} (EXTRACTED), {q('3.21',17,20)} (EXTRACTED). Close near: {q('3.22',0,5)}, {q('3.22',6,8)}, {q('3.22',9,15)}, {stop('3.22')} (EXTRACTED and MEASURED): the period ends on the exaltation and the subjection of the powers; the {lab(K_HYPOTAG)} stands at {vl(HYPOTAG)} (MEASURED). Close far: {q('4.1',0,5)}, {q('4.1',6,11)} (EXTRACTED): the {lab(K_OUN, 'eq')} stands in RP at {vl(OUN)} (MEASURED) and is present here in both editions; a genitive absolute resumes Christ's suffering and draws a command (INFERRED from the ending; no morphology layer). Close seam grade B (hard seam 3:22/4:1): near face A (the period is closed, full stop in both editions); far face B, because 4:1 resumes 3:18 (the {lab(K_PASCH)} in RP 3:17-4:1 at {vl(PASCH_3_17_4_1)}, MEASURED) while opening the application with an imperative (INFERRED).""",
[f"{W('3.18','3.22')} Christ also suffered for sins once, the righteous for the unrighteous; put to death in the flesh, made alive in the Spirit; preached to the spirits in prison; the days of Noah; baptism now saves you; at the right hand of God, angels and authorities and powers subject to him",
 f"{q('3.18',0,6)} [WARRANT-onset:near] hoti and Christ's suffering",
 f"{q('3.17',9,11)} [WARRANT-onset:far] end of the maxim, full stop",
 f"{q('3.19',0,8)} relative carrying the period on",
 f"{q('3.22',9,15)} [WARRANT-close:near] the powers subjected, full stop",
 f"{q('4.1',0,5)} [WARRANT-close:far] resumption with oun and a command"],
f"""One row 3:18-4:6 ({WW('3.18','4.6')} WEB words, MEASURED): 4:6 mirrors 3:18, flesh and spirit in a men-de pair (verses of RP 1 Peter holding the form men with the {lab(K_SARX)} and the stem pneuma- together: {vl(MEN_SARX_PNEUMA)} only, MEASURED), so 3:18-4:6 is framed (INFERRED). This rival is live. Not taken (INFERRED): the frame is real, but 4:1 opens a command headed by an inferential particle in both editions and turns from Christ to the readers, while 3:18-22 is a single RP period about Christ; the frame is recorded here as a link between two rows. Second rival: join 3:13-22 (argued in W2-5).""",
"Christological confession of suffering, proclamation and exaltation", "christological_confession", P07, "medium_low",
f"""Once for sins; righteous for unrighteous; bring you to God; put to death in the flesh, made alive in the spirit; spirits in prison; Noah's ark; eight souls saved through water; antitype; baptism not removal of dirt but the appeal of a good conscience; resurrection; right hand of God; angels, authorities and powers (EXTRACTED for the words). The {lab(K_SYNEID)} stands at {vl(SYNEID)} (MEASURED): the good conscience of 3:16 returns in 3:21 (INFERRED). Confidence @CONF@ because the onset is a grade C seam pointing back and the 3:18-4:6 frame is a live rival.""")

# ================= W2-7  4:1-6 =================
emit(("4.1", "4.6"),
f"""Onset near: {q('4.1',0,5)}, {q('4.1',6,11)} (EXTRACTED). Onset far: {q('3.22',9,15)}, full stop (EXTRACTED). Onset seam grade B (see W2-6): near face B (oun and the resumed suffering point back, INFERRED); far face A. Inside: {q('4.1',12,18)} (EXTRACTED) and the purpose {q('4.2',0,4)} ... {q('4.2',5,13)} (EXTRACTED), {stop('4.2')}; the ground {q('4.3',0,5)} (EXTRACTED) on the past life among the Gentiles (the {lab(K_ETHN)} at {vl(ETHN)} only, MEASURED); {q('4.4',0,2)} (EXTRACTED; the {lab(K_XENIZ)} at {vl(XENIZ)} only, MEASURED); {q('4.5',0,2)} ... {q('4.5',6,9)} (EXTRACTED). Close near: {q('4.6',0,5)}, {q('4.6',6,16)}, {stop('4.6')} (EXTRACTED and MEASURED): the {lab(K_NEKR)} stands at {vl(NEKR)} (MEASURED), so the dead of 4:5 are taken up in 4:6 (INFERRED), and the {lab(K_KRI)} at {vl(KRI)} (MEASURED). Close far: {q('4.7',0,4)} (EXTRACTED), then {q('4.7',5,8)} (EXTRACTED): a new statement on the nearness of the end with its own commands; the {lab(K_TELOS, 'eq')} stands at {vl(TELOS)} and the {lab(K_NEPS)} at {vl(NEPS)} only (MEASURED). Close seam grade B (hard seam 4:6/7): near face A (the men-de pair closes the account of judgment, full stop in both editions); far face B, because the end of all things follows on the judge of the living and the dead in 4:5 (INFERRED).""",
[f"{W('4.1','4.6')} since Christ suffered in the flesh, arm yourselves with the same mind; no longer for the lusts of men but for the will of God; enough time doing the desire of the Gentiles; they will give account to him who is ready to judge the living and the dead; the Good News was preached even to the dead",
 f"{q('4.1',6,11)} [WARRANT-onset:near] command to arm yourselves",
 f"{q('3.22',9,15)} [WARRANT-onset:far] the christological period closed, full stop",
 f"{q('4.3',0,5)} ground on the past life, inside the row",
 f"{q('4.6',6,16)} [WARRANT-close:near] men-de pair on judgment and life, full stop",
 f"{q('4.7',0,4)} [WARRANT-close:far] the end of all things is near"],
f"""One row 4:1-11 ({WW('4.1','4.11')} WEB words, MEASURED), reading 4:1-11 as one exhortation that runs to the doxology. Not taken (INFERRED): 4:7 states a new ground, the nearness of the end, and draws its own commands with an inferential particle present in both editions, and RP 4:7-11 is a single sentence (RP full stops in 4:7-11: {vl(RP_STOPS_4_7_11)} only, MEASURED); the suffering stems are absent from RP 4:2-11 ({lab(K_PASCH)}: {vl(PASCH_4_2_11)}, MEASURED), so 4:1-6 and 4:7-11 have different matter. Second rival: one row 3:18-4:6 (argued in W2-6).""",
"Exhortation to arm oneself with Christ's mind against the former life", "exhortation", P08, "medium_low",
f"""Same mind; ceased from sin; the rest of the time in the flesh; the will of God against the desire of the Gentiles; a catalogue of vices; surprised that you do not run with them; account to the judge of living and dead; the gospel preached to the dead (EXTRACTED for the words). The {lab(K_EUANG)} stands at {vl(EUANG)} (MEASURED). Witness pair: the staged SBLGNT has no words for 'for us' at 4:1 and reads differently at several places in 4:3 (disclosed below where quoted); no seam rests on these. Confidence @CONF@ because the onset points back with oun and the 3:18-4:6 frame is a live rival.""")

# ================= W2-8  4:7-11 =================
emit(("4.7", "4.11"),
f"""Onset near: {q('4.7',0,4)}; {q('4.7',5,11)} (EXTRACTED). RP sets a raised point after the opening statement and the staged SBLGNT a full stop (MEASURED; SBLGNT full stops in 4:7-11 at {vl(SBL_STOPS_4_7_11)}). Onset far: {q('4.6',6,16)}, full stop (EXTRACTED). Onset seam grade B (see W2-7): near face B (a new eschatological statement drawing its own commands, but the end of all things follows on the judge of the living and the dead in 4:5, INFERRED); far face A. Inside, one RP sentence (RP full stops in 4:7-11: {vl(RP_STOPS_4_7_11)} only, MEASURED): {q('4.8',0,8)}, {q('4.8',9,13)} (EXTRACTED); {q('4.9',0,4)} (EXTRACTED); {q('4.10',0,7)}, {q('4.10',8,13)} (EXTRACTED); {q('4.11',0,5)} {q('4.11',6,15)} (EXTRACTED). Close near: {q('4.11',16,24)}, {q('4.11',25,36)} {q('4.11',37,37)} (EXTRACTED), {stop('4.11')}: a doxology with amen; the {lab(K_AMEN, 'eq')} stands in RP at {vl(AMEN)} only (MEASURED), the {lab(K_KRATOS, 'eq')} at {vl(KRATOS)} only and the {plab(K_AIONAS)} at {vl(AIONAS)} only (MEASURED). Close far: {q('4.12',0,2)} (EXTRACTED): the {lab(K_AGAPETOI, 'eq')} stands at {vl(AGAPETOI)} only (MEASURED), the second vocative of the book. Close seam grade A (hard seam 4:11/12): near face A (doxology and amen, full stop in both editions); far face A (vocative and a fresh prohibition). The {lab(K_XENIZ)} stands at {vl(XENIZ)} only (MEASURED), a catchword across the seam that the writer reads as a link, not a bond (INFERRED).""",
[f"{W('4.7','4.11')} the end of all things is near; be of sound mind and sober in prayer; above all be earnest in your love; hospitable without grumbling; good managers of the grace of God; if anyone speaks, if anyone serves; that in all things God may be glorified through Jesus Christ, to whom belong the glory and the dominion forever and ever. Amen",
 f"{q('4.7',0,4)} [WARRANT-onset:near] the end of all things is near",
 f"{q('4.6',6,16)} [WARRANT-onset:far] men-de pair closed, full stop",
 f"{q('4.8',9,13)} love covers a multitude of sins, inside the row",
 f"{q('4.11',25,36)} [WARRANT-close:near] doxology",
 f"{q('4.12',0,2)} [WARRANT-close:far] vocative, second in the book"],
f"""One row 4:1-11 (argued in W2-7), reading the doxology as the close of all of 4:1-11. Not taken (INFERRED): 4:1-6 and 4:7-11 have different grounds (Christ's suffering in the flesh; the nearness of the end) and different matter (MEASURED for the suffering stems, see W2-7). Second rival: read 4:11 as the end of the letter's main body and run 4:12-19 on from it as a postscript. This bears on the parent only, not on the row seam, which stands either way (INFERRED).""",
"Eschatological exhortation on love and gifts closing in doxology", "exhortation_with_doxology", P08, "medium",
f"""Sound mind and sobriety for prayer; fervent love; love covers a multitude of sins; hospitality without grumbling; each a gift; stewards of manifold grace; oracles of God; strength God supplies; glorified through Jesus Christ; glory and dominion for ever; amen (EXTRACTED for the words). The {lab(K_CHARIS, 'eq')} stands at {vl(CHARIS)} (MEASURED). Confidence @CONF@ because the onset seam is B on its near face and 4:1-11 as one row is a real rival, though the close is grade A.""")

# ================= W2-9  4:12-19 =================
emit(("4.12", "4.19"),
f"""Onset near: {q('4.12',0,2)} {q('4.12',3,10)} (EXTRACTED), the vocative and a prohibition. Onset far: {q('4.11',25,36)} {q('4.11',37,37)} (EXTRACTED), doxology with amen, full stop. Onset seam grade A (see W2-8). Inside: {q('4.13',0,7)}, {q('4.13',8,17)} (EXTRACTED): the {lab(K_PATHEMA)} stands at {vl(PATHEMA)} (MEASURED); {q('4.14',0,5)} (EXTRACTED; the {lab(K_MAKARIOI, 'eq')} at {vl(MAKARIOI)} only, MEASURED). RP 4:14 holds {len(RP[(4, 14)].split())} words and the staged SBLGNT {len(SBL[(4, 14)].split())} (MEASURED); RP's last clause of 4:14 is not quoted here and its content in the other edition is UNAVAILABLE beyond the staged texts. Then {q('4.15',0,6)} (EXTRACTED) and {q('4.16',0,5)}, {q('4.16',6,9)} (EXTRACTED). The ground {q('4.17',0,11)} (EXTRACTED) asks a question that the next verse completes: {q('4.18',0,5)}, {q('4.18',6,11)} (EXTRACTED; RP ends both 4:17 and 4:18 with the Greek question mark, MEASURED; WEB sets 4:18 in quotation marks, MEASURED, and the strategy records 4:18 as a citation, REPORTED; it is introduced by kai and kept with 4:17). Close near: {q('4.19',0,8)}, {q('4.19',9,17)}, {stop('4.19')} (EXTRACTED and MEASURED): the {lab(K_HOSTE, 'eq')} stands at {vl(HOSTE)} only (MEASURED); a consequence that sums up suffering by God's will. Close far: {q('5.1',0,4)}, {q('5.1',5,8)} (EXTRACTED): elders named as a new group in head position. Where RP has the article after the noun at 5:1 the staged SBLGNT has an inferential particle (disclosed below; the {lab(K_OUN, 'eq')} stands in the staged SBLGNT at {vl(OUN_S)}, MEASURED), and WEB opens 5:1 with 'Therefore' (MEASURED). Close seam grade B (hard seam 4:19/5:1): near face A (hoste sums up, full stop in both editions); far face B, because the {lab(K_PATHEMA)} carries the sufferings of Christ across the seam (at {vl(PATHEMA)}, MEASURED) and the household of God (4:17) is taken up as the flock of God (5:2) (INFERRED); the particle of the secondary edition and WEB's 'Therefore' at 5:1 are disclosed and not used as a warrant.""",
[f"{W('4.12','4.19')} beloved, don't be astonished at the fiery trial; partakers of Christ's sufferings, rejoice; insulted for the name of Christ, you are blessed; suffering as a Christian; judgment begins with the household of God; if it is hard for the righteous to be saved; let them who suffer according to the will of God entrust their souls to a faithful Creator",
 f"{q('4.12',0,2)} [WARRANT-onset:near] vocative, second in the book",
 f"{q('4.11',25,36)} [WARRANT-onset:far] doxology with amen, full stop",
 f"{q('4.17',0,11)} ground on judgment, kept with the question of 4:18",
 f"{q('4.19',0,8)} [WARRANT-close:near] hoste, the consequence, full stop",
 f"{q('5.1',0,4)} [WARRANT-close:far] elders named in head position"],
f"""Two rows, 4:12-16 and 4:17-19, taking the judgment from the household of God as a new unit. Not taken (INFERRED): 4:17 opens with hoti and grounds the call to glorify God when suffering as a Christian (4:16), and 4:19 draws the consequence for all of 4:12-18 with hoste; a seam at 4:16/17 would cut a ground from its claim. Second rival: run on into 5:1-11, since suffering returns at 5:9-10 (the {lab(K_PASCH)} at {vl(PASCH)}, MEASURED) and the secondary edition links 5:1 with a particle. Not taken: the elders of 5:1 are a new addressee group in head position, and RP 5:1 carries no particle there (MEASURED for the words); the rejection does not rest on the particle alone, since the turn to a named group is witness-neutral (INFERRED).""",
"Exhortation on the fiery trial and suffering as a Christian", "exhortation_with_citation", P09, "high",
f"""Fiery trial; strange thing; sharing Christ's sufferings; joy at the revelation of his glory; reproached for the name of Christ; the Spirit of glory; murderer, thief, evildoer, meddler; as a Christian; judgment from the household of God; the gospel disobeyed; the righteous scarcely saved; faithful Creator (EXTRACTED for the words). The {lab(K_EUANG)} stands at {vl(EUANG)} (MEASURED). Confidence @CONF@: onset grade A on both faces and close near face A; the far face of the close is B, and the row is long ({WW('4.12','4.19')} WEB words, MEASURED), which is not a reason for a seam.""")

# ================= W2-10  5:1-5 =================
emit(("5.1", "5.5"),
f"""Onset near: {q('5.1',0,4)}, {q('5.1',5,8)} ... {q('5.1',13,19)} (EXTRACTED). Onset far: {q('4.19',9,17)}, full stop (EXTRACTED). Onset seam grade B (see W2-9): near face B (the sufferings of Christ and the household of God carry across, INFERRED; the particle of the secondary edition at 5:1 is disclosed in W2-9 and not used as a warrant); far face A. Inside: {q('5.2',0,6)}, {q('5.2',7,11)} (EXTRACTED); {q('5.3',0,4)}, {q('5.3',5,9)} (EXTRACTED); {q('5.4',0,3)}, {q('5.4',4,9)} (EXTRACTED): the {lab(K_POIM)} stands at {vl(POIM)} (MEASURED), so the flock, the shepherding and the chief shepherd run through 5:2-4 (INFERRED). Inner seam 5:4/5, argued and kept inside: {q('5.5',0,3)} (EXTRACTED): the {lab(K_HOMOIOS, 'eq')} stands at {vl(HOMOIOS)} only and the {lab(K_PRESB)} at {vl(PRESB)} (MEASURED), so the younger are paired with the elders of 5:1 (INFERRED). Then {q('5.5',4,10)} (EXTRACTED), the turn to all. The citation is introduced by hoti and kept with its introduction: {q('5.5',11,19)}, {stop('5.5')} (EXTRACTED and MEASURED; WEB sets it in quotation marks, MEASURED, and the strategy records 5:5 as a citation, REPORTED). Close near: the citation ends 5:5. Close far: {q('5.6',0,7)} (EXTRACTED): an imperative with oun drawn from the citation; the {lab(K_TAPEIN)} stands in RP at {vl(TAPEIN)} only (MEASURED). Close seam grade C (hard seam 5:5/6): near face A (the citation is complete, full stop in both editions); far face C, because 5:6 draws its command from the citation's word humble with an inferential particle present in both editions (MEASURED for the words; the drawing is INFERRED).""",
[f"{W('5.1','5.5')} I exhort the elders among you as a fellow elder; shepherd the flock of God; not lording it but making yourselves examples; when the chief Shepherd is revealed, the crown of glory; likewise, you younger ones, be subject to the elder; clothe yourselves with humility; God resists the proud, but gives grace to the humble",
 f"{q('5.1',0,4)} [WARRANT-onset:near] elders named in head position",
 f"{q('4.19',9,17)} [WARRANT-onset:far] hoste consequence closed, full stop",
 f"{q('5.5',0,3)} likewise, younger ones, paired with the elders",
 f"{q('5.5',11,19)} [WARRANT-close:near] citation with hoti, full stop",
 f"{q('5.6',0,7)} [WARRANT-close:far] humble yourselves therefore"],
f"""Close at 5:7 instead, one row 5:1-7 ({WW('5.1','5.7')} WEB words, MEASURED), with 5:8-11 ({WW('5.8','5.11')} WEB words, MEASURED) beginning at the asyndetic commands {q('5.8',0,1)} (EXTRACTED), where WEB sets a paragraph mark (MEASURED, orientation only); RP and WEB both end 5:7 with a full stop (MEASURED). This rival is live: 5:6 takes its verb from the citation, and the participle of 5:7 depends on 5:6 (INFERRED). Not taken (INFERRED): the call of 5:6 is to humility under God's hand with the promise of exaltation in due time, and that promise is answered in 5:10 by God who restores after a little suffering, closing in the doxology of 5:11; 5:1-5 is addressed to named groups and then to all, and the citation closes it. Witness-neutral: RP and the staged SBLGNT both carry the particle at 5:6 (MEASURED). Second rival: a seam at 5:4/5 so that 5:5 opens with likewise (WEB sets a mark at 5:5, MEASURED, orientation only). Not taken: 5:5 pairs the younger with the elders (INFERRED).""",
"Exhortation to elders and the younger closing with a citation", "exhortation_with_citation", P10, "medium_low",
f"""Fellow elder and witness of Christ's sufferings; shepherd the flock; oversight, not under compulsion, not for gain, not lording it; examples to the flock; chief Shepherd; unfading crown of glory; younger subject to elders; clothe yourselves with humility; God opposes the proud (EXTRACTED for the words). The suffering stems are absent from RP 5:2-8 ({lab(K_PASCH)}: {vl(PASCH_5_2_8)}, MEASURED). Confidence @CONF@ because the close is a grade C seam and the close at 5:7 is a live rival.""")

# ================= W2-11  5:6-11 =================
emit(("5.6", "5.11"),
f"""Onset near: {q('5.6',0,7)}, {q('5.6',8,12)} (EXTRACTED). Onset far: {q('5.5',11,19)}, full stop (EXTRACTED). Onset seam grade C (see W2-10): near face C (oun and the word humble point back to the citation, INFERRED); far face A. Inside: {q('5.7',0,6)}, {q('5.7',7,11)}, {stop('5.7')} (EXTRACTED and MEASURED). Inner seam 5:7/8, argued and kept inside: {q('5.8',0,1)} (EXTRACTED), two asyndetic commands; the {lab(K_NEPS)} stands at {vl(NEPS)} only (MEASURED); then {q('5.8',2,8)} (EXTRACTED; the {lab(K_DIABOL)} at {vl(DIABOL)} only, MEASURED) and {q('5.9',0,4)} (EXTRACTED). Close near: {q('5.10',0,4)}, {q('5.10',5,7)} ... {q('5.10',16,23)} (EXTRACTED): God who called you will restore after a little suffering, which the writer reads as answering 5:6 (INFERRED); then the doxology {q('5.11',0,10)} {q('5.11',11,11)}, {stop('5.11')} (EXTRACTED and MEASURED); RP 5:11 holds {N_STOP_5_11} full stops (MEASURED); the {lab(K_AMEN, 'eq')} stands in RP at {vl(AMEN)} only and in the staged SBLGNT at {vl(AMEN_S)} only (MEASURED). Close far: {q('5.12',0,5)} ... {q('5.12',8,10)} (EXTRACTED): the letter names its bearer and its writing; the {lab(K_GRAPH)} stands at {vl(GRAPH)} only (MEASURED). Close seam grade A (hard seam 5:11/12): near face A (doxology with amen, full stop in both editions); far face A (the epistolary close begins, naming the letter itself).""",
[f"{W('5.6','5.11')} humble yourselves under the mighty hand of God, that he may exalt you in due time; casting all your worries on him; be sober, be watchful; your adversary the devil like a roaring lion; withstand him steadfast; the God of all grace will perfect, establish, strengthen and settle you; to him be the glory and the power forever. Amen",
 f"{q('5.6',0,7)} [WARRANT-onset:near] humble yourselves with oun",
 f"{q('5.5',11,19)} [WARRANT-onset:far] citation closed, full stop",
 f"{q('5.8',0,1)} asyndetic commands, kept inside",
 f"{q('5.11',0,10)} [WARRANT-close:near] doxology",
 f"{q('5.12',0,5)} [WARRANT-close:far] the letter names its bearer"],
f"""Two rows, 5:6-7 joined to 5:1-5 and 5:8-11 on its own (argued in W2-10; {WW('5.8','5.11')} WEB words, MEASURED). This rival is live. Not taken (INFERRED): humility under God's hand (5:6) and the God who restores after a little suffering (5:10) frame 5:6-10, and the doxology of 5:11 closes it; 5:8 adds the adversary without a connective but still under that frame. Second rival: begin at 5:5, where WEB sets a paragraph mark (MEASURED, orientation only). Not taken: rows end at verse ends, and 5:5 holds both the younger with the elders and the citation, which are not to be separated from what precedes (INFERRED).""",
"Exhortation to humility and vigilance ending in doxology", "exhortation_with_doxology", P10, "medium_low",
f"""Mighty hand of God; exalt in due time; cast all anxiety on him; sober and watchful; the adversary, the devil, a roaring lion; resist, firm in faith; the same sufferings among the brotherhood; God of all grace; eternal glory in Christ; restore, establish, strengthen, settle; glory and dominion; amen (EXTRACTED for the words). Witness pair: the staged SBLGNT has no glory in the doxology of 5:11 (MEASURED) and lacks the name Jesus at 5:10, a critical-sign verse (MEASURED; that phrase is not quoted here); no seam rests on these. Confidence @CONF@ because the onset is a grade C seam and the 5:7/8 rival is live, though the close is grade A.""")

# ================= W2-12  5:12-14 =================
emit(("5.12", "5.14"),
f"""Onset near: {q('5.12',0,5)}, {q('5.12',6,7)}, {q('5.12',8,10)} (EXTRACTED). Onset far: {q('5.11',0,10)} {q('5.11',11,11)}, full stop (EXTRACTED). Onset seam grade A (see W2-11). Inside: {q('5.12',11,22)}, {stop('5.12')} (EXTRACTED and MEASURED); {q('5.13',0,5)}, {q('5.13',6,10)} (EXTRACTED); the {lab(K_ASPA)} stands at {vl(ASPA)} only (MEASURED). Close near: {q('5.14',0,4)} {q('5.14',5,11)} (EXTRACTED), {stop('5.14')}; the {lab(K_EIRENE, 'eq')} stands at {vl(EIRENE)} only (MEASURED), so the peace of the opening greeting returns at the end (INFERRED); RP ends 5:14 with amen and the staged SBLGNT does not (the {lab(K_AMEN, 'eq')} in RP at {vl(AMEN)}, in the staged SBLGNT at {vl(AMEN_S)}, MEASURED). WEB sets a paragraph mark inside 5:14, before its peace-wish (MEASURED: mid-verse WEB marks in this part at {vl(MID_PART)}, orientation only). Close far: none; the book ends. Close seam grade A on the near face (the letter ends; the far face is the book's end).""",
[f"{W('5.12','5.14')} through Silvanus I have written to you briefly, testifying that this is the true grace of God; she who is in Babylon greets you, and Mark my son; greet one another with a kiss of love; peace be to all of you who are in Christ Jesus",
 f"{q('5.12',0,5)} [WARRANT-onset:near] the letter names its bearer",
 f"{q('5.11',0,10)} [WARRANT-onset:far] doxology with amen, full stop",
 f"{q('5.13',0,5)} greeting, inside the row",
 f"{q('5.14',5,11)} [WARRANT-close:near] peace-wish, end of the book"],
f"""Give 5:12 to the preceding row as the last word of the exhortation, since it calls the letter an exhortation (the {lab(K_PARAKAL)} at {vl(PARAKAL)} only, MEASURED). Not taken (INFERRED): 5:12 speaks about the letter from outside it, naming the bearer and the act of writing, which begins the epistolary close; the doxology of 5:11 ends the exhortation. Second rival: set 5:14b, the peace-wish, apart (WEB sets a mid-verse mark there, MEASURED, orientation only). Not taken: rows end at verse ends and the greetings and the peace-wish together form the close. The row is short ({WW('5.12','5.14')} WEB words, MEASURED) because the closing is short.""",
"Epistolary closing with greetings and peace-wish", "closing", P11, "high",
f"""Silvanus, faithful brother; written briefly; exhorting and testifying; the true grace of God; she in Babylon, chosen together; Mark my son; kiss of love; peace in Christ (EXTRACTED for the words). The {lab(K_CHARIS, 'eq')} stands at {vl(CHARIS)} (MEASURED): grace in the opening (1:2) and in 5:12. Confidence @CONF@: both seams grade A and no live rival.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"1Pet\.(\d+)\.(\d+)-1Pet\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (2, 11) <= k <= (5, 14)]
    if flat != want:
        sys.exit("spans do not tile 2:11-5:14 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):1Pet\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 2:11-5:14 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()

