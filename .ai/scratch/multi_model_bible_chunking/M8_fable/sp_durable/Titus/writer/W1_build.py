#!/usr/bin/env python3
"""Writer W1 build: Titus 1:1-3:15, the whole book (T745, lean process v1, one writer part W1). Writer model claude-opus-5-5
(owner decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word
index (q = RP); every count, and every only/none claim, is computed and asserted here; every stem label in a row is generated
from the exact search key (lab()); every SBLGNT difference inside a quoted span is disclosed by collation (disclosure()).
Refuses to write on a failed assert. Template: sp_durable/2Tim/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Titus_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 46
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—"
QM = ";"                          # the staged texts carry the Greek question mark as U+003B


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
    USED.append((r, a, b)); return f"rp:Titus.{r} {sl(RP, r, a, b)}"


def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]


TL = {"α": "a", "β": "b", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "e", "θ": "th", "ι": "i", "κ": "k", "λ": "l", "μ": "m",
      "ν": "n", "ξ": "x", "ο": "o", "π": "p", "ρ": "r", "σ": "s", "τ": "t", "υ": "u", "φ": "ph", "χ": "ch", "ψ": "ps", "ω": "o"}


def tl(k):
    k = k.replace("γγ", "νγ").replace("γκ", "νκ")
    return "".join(TL[c] for c in k)


def lab(keys, mode="starts"):
    """the label written in a row is generated from the search key itself (review lesson: label must match the key)"""
    if mode == "starts":
        return ("stem " if len(keys) == 1 else "keys ") + " or ".join(tl(k) + "-" for k in keys)
    if mode == "eq":
        return ("form " if len(keys) == 1 else "forms ") + " or ".join(tl(k) for k in keys)
    return "phrase " + " ".join(tl(k) for k in keys)


class C:
    """a census: keys, mode, range and witness, with its hit list (one entry per hit word)"""
    def __init__(self, keys, a="1.1", b="3.15", mode="starts", wit=None):
        self.keys, self.a, self.b, self.mode, self.wit = keys, a, b, mode, wit or RP
        out = []
        for k in rng(a, b):
            n = [norm(w) for w in self.wit[k].split()]
            if mode == "phrase":
                out += [k for i in range(len(n) - len(keys) + 1) if n[i:i + len(keys)] == list(keys)]
            else:
                out += [k for w in n if any((mode == "starts" and w.startswith(x)) or (mode == "eq" and w == x) for x in keys)]
        self.hits = out

    def where(self):
        r = "RP Titus" if (self.a, self.b) == ("1.1", "3.15") else f"RP {self.a.replace('.', ':')}-{self.b.replace('.', ':')}"
        if self.wit is SBL: r = r.replace("RP", "the staged SBLGNT")
        return r

    def __str__(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)}"

    def only(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)} only"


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
    return [k for k in rng(a, b) if WEB[k].rstrip().rstrip("”’\"')").rstrip()[-1] in ".?!"]


def web_words(a, b):
    return sum(len(WEB[k].split()) for k in rng(a, b))


def first_word(k):
    return norm(RP[k].split()[0])


B0, B1 = "1.1", "3.15"     # writer part W1: the whole book
assert rng(B0, B1)[0] == (1, 1) and rng(B0, B1)[-1] == (3, 15) and len(rng(B0, B1)) == 46

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 4), (1, 6), (1, 9), (1, 11), (1, 12), (1, 13), (1, 14), (1, 15), (1, 16), (2, 8), (2, 10), (2, 14), (2, 15),
                    (3, 2), (3, 3), (3, 7), (3, 8), (3, 9), (3, 11), (3, 12), (3, 13), (3, 14), (3, 15)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 4), (1, 6), (1, 9), (1, 11), (1, 13), (1, 14), (1, 15), (1, 16), (2, 1), (2, 2), (2, 5), (2, 8), (2, 10),
                     (2, 14), (2, 15), (3, 2), (3, 3), (3, 7), (3, 8), (3, 9), (3, 11), (3, 12), (3, 13), (3, 14), (3, 15)], SBL_STOPS
RP_QM = [k for k in rng(B0, B1) if QM in RP[k]]; assert RP_QM == []
SBL_QM = [k for k in rng(B0, B1) if QM in SBL[k]]; assert SBL_QM == []
RP_RAISED = [k for k in rng(B0, B1) if "·" in RP[k]]
assert RP_RAISED == [(1, 4), (1, 5), (1, 7), (1, 11), (1, 15), (2, 1), (2, 2), (2, 5), (2, 6), (3, 8), (3, 9), (3, 12)], RP_RAISED
CLOSES = ["1.4", "1.9", "1.16", "2.10", "2.15", "3.11", "3.15"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
# W1-1
RP_ST_1_1_4 = stops(RP, "1.1", "1.4"); assert RP_ST_1_1_4 == [(1, 4)]
assert ends(RP, "1.1", ",") and ends(RP, "1.2", ",") and ends(RP, "1.3", ",") and SBL[(1, 1)][-1].isalpha() and SBL[(1, 2)][-1].isalpha()
assert RP[(1, 4)].split()[5] == "πίστιν·" and RP[(1, 4)].count("·") == 1 and RP[(1, 4)].count(".") == 1
# W1-2
RP_ST_1_5_9 = stops(RP, "1.5", "1.9"); assert RP_ST_1_5_9 == [(1, 6), (1, 9)]
SBL_ST_1_5_9 = stops(SBL, "1.5", "1.9"); assert SBL_ST_1_5_9 == [(1, 6), (1, 9)]
assert ends(RP, "1.5", "·") and ends(SBL, "1.5", ",") and ends(RP, "1.7", ",") and ends(RP, "1.8", ",") and ends(SBL, "1.8", ",")
# W1-3
RP_ST_1_10_16 = stops(RP, "1.10", "1.16"); assert RP_ST_1_10_16 == [(1, 11), (1, 12), (1, 13), (1, 14), (1, 15), (1, 16)]
SBL_ST_1_10_16 = stops(SBL, "1.10", "1.16"); assert SBL_ST_1_10_16 == [(1, 11), (1, 13), (1, 14), (1, 15), (1, 16)]
assert ends(RP, "1.10", ",") and ends(RP, "1.12", ".") and ends(SBL, "1.12", "·") and ends(RP, "1.13", ",") and ends(SBL, "1.13", ",")
assert RP[(1, 13)].split()[4] == "ἀληθής." and SBL[(1, 13)].split()[4] == "ἀληθής."
# W1-4
RP_ST_2_1_10 = stops(RP, "2.1", "2.10"); assert RP_ST_2_1_10 == [(2, 8), (2, 10)]
SBL_ST_2_1_10 = stops(SBL, "2.1", "2.10"); assert SBL_ST_2_1_10 == [(2, 1), (2, 2), (2, 5), (2, 8), (2, 10)]
RP_RA_2_1_10 = [k for k in rng("2.1", "2.10") if "·" in RP[k]]; assert RP_RA_2_1_10 == [(2, 1), (2, 2), (2, 5), (2, 6)]
assert ends(RP, "2.1", "·") and ends(RP, "2.2", "·") and ends(RP, "2.5", "·") and ends(RP, "2.6", "·") and ends(SBL, "2.6", "·")
assert ends(RP, "2.3", ",") and ends(RP, "2.4", ",") and ends(RP, "2.7", ",") and ends(RP, "2.9", ",")
# W1-5
RP_ST_2_11_14 = stops(RP, "2.11", "2.14"); assert RP_ST_2_11_14 == [(2, 14)]
SBL_ST_2_11_14 = stops(SBL, "2.11", "2.14"); assert SBL_ST_2_11_14 == [(2, 14)]
assert ends(RP, "2.11", ",") and ends(RP, "2.12", ",") and ends(RP, "2.13", ",") and SBL[(2, 11)][-1].isalpha()
assert RP[(2, 15)].count(".") == 2 and RP[(2, 15)].split()[8] == "ἐπιταγῆς." and SBL[(2, 15)].split()[8] == "ἐπιταγῆς·"
# W1-6
RP_ST_3_1_11 = stops(RP, "3.1", "3.11"); assert RP_ST_3_1_11 == [(3, 2), (3, 3), (3, 7), (3, 8), (3, 9), (3, 11)]
SBL_ST_3_1_11 = stops(SBL, "3.1", "3.11"); assert SBL_ST_3_1_11 == [(3, 2), (3, 3), (3, 7), (3, 8), (3, 9), (3, 11)]
RP_ST_3_4_7 = stops(RP, "3.4", "3.7"); assert RP_ST_3_4_7 == [(3, 7)]
assert ends(RP, "3.1", ",") and ends(RP, "3.4", ",") and ends(RP, "3.5", ",") and ends(RP, "3.6", ",") and ends(RP, "3.10", ",")
assert ends(RP, "3.8", "·") and ends(SBL, "3.8", "·") and RP[(3, 8)].split()[16] == "θεῷ." and SBL[(3, 8)].split()[16] == "θεῷ."
assert norm(RP[(3, 9)].split()[10]) == norm(SBL[(3, 9)].split()[10]) == "περιιστασο" and RP[(3, 9)].split()[10].endswith("·") and SBL[(3, 9)].split()[10].endswith(",")
# W1-7
RP_ST_3_12_15 = stops(RP, "3.12", "3.15"); assert RP_ST_3_12_15 == [(3, 12), (3, 13), (3, 14), (3, 15)]
RP_END_3_12_15 = [k for k in rng("3.12", "3.15") if RP[k].endswith(".")]; assert RP_END_3_12_15 == [(3, 12), (3, 13), (3, 14), (3, 15)]
assert RP[(3, 15)].count(".") == 4 and SBL[(3, 15)].count(".") == 3

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
UGI = C(("υγιαιν", "υγιη")); assert UGI.hits == [(1, 9), (1, 13), (2, 1), (2, 2), (2, 8)]
LALEI = C(("λαλει",), mode="eq"); assert LALEI.hits == [(2, 1), (2, 15)]
LAL = C(("λαλ",)); assert LAL.hits == [(2, 1), (2, 15)]
ELEGCH = C(("ελεγχ",)); assert ELEGCH.hits == [(1, 9), (1, 13), (2, 15)]
PARAKAL = C(("παρακαλ",)); assert PARAKAL.hits == [(1, 9), (2, 6), (2, 15)]
GAR = C(("γαρ",), mode="eq"); assert GAR.hits == [(1, 7), (1, 10), (2, 11), (3, 3), (3, 9), (3, 12)]
EPIPHAN = C(("επεφαν", "επιφαν")); assert EPIPHAN.hits == [(2, 11), (2, 13), (3, 4)]
SOTER = C(("σωτηρ",)); assert SOTER.hits == [(1, 3), (1, 4), (2, 10), (2, 11), (2, 13), (3, 4), (3, 6)]
KALON_ERGON = C(("καλων", "εργων"), mode="phrase"); assert KALON_ERGON.hits == [(2, 7), (2, 14), (3, 8), (3, 14)]
ERGON_AGATHON = C(("εργον", "αγαθον"), mode="phrase"); assert ERGON_AGATHON.hits == [(1, 16), (3, 1)]
FAITHFUL = C(("πιστοσ", "ο", "λογοσ"), mode="phrase"); assert FAITHFUL.hits == [(3, 8)]
FAITHFUL_S = C(("πιστοσ", "ο", "λογοσ"), mode="phrase", wit=SBL); assert FAITHFUL_S.hits == [(3, 8)]
TAUTA = C(("ταυτα",), mode="eq"); assert TAUTA.hits == [(2, 15), (3, 8)]
TOUT = C(("τουτ",)); assert TOUT.hits == [(1, 5), (3, 8)]
HYPOTASS = C(("υποτασσ",)); assert HYPOTASS.hits == [(2, 5), (2, 9), (3, 1)]
ANYPOTAKT = C(("ανυποτακτ",)); assert ANYPOTAKT.hits == [(1, 6), (1, 10)]
KRET = C(("κρητ",)); assert KRET.hits == [(1, 5), (1, 12)]
ANTILEG = C(("αντιλεγ",)); assert ANTILEG.hits == [(1, 9), (2, 9)]
ELPID = C(("ελπιδ",)); assert ELPID.hits == [(1, 2), (2, 13), (3, 7)]
ZOES = C(("ζωησ", "αιωνιου"), mode="phrase"); assert ZOES.hits == [(1, 2), (3, 7)]
AISCHR = C(("αισχρ",)); assert AISCHR.hits == [(1, 7), (1, 11)]
HOSAUTOS = C(("ωσαυτωσ",), mode="eq"); assert HOSAUTOS.hits == [(2, 3), (2, 6)]
ASPA = C(("ασπα",)); assert ASPA.hits == [(3, 15), (3, 15)]
DIDASKAL = C(("διδασκαλ",)); assert DIDASKAL.hits == [(1, 9), (2, 1), (2, 7), (2, 10)]
APEITH = C(("απειθ",)); assert APEITH.hits == [(1, 16), (3, 3)]
MATAI = C(("μαται",)); assert MATAI.hits == [(1, 10), (3, 9)]
PROIST = C(("προιστ",)); assert PROIST.hits == [(3, 8), (3, 14)]
SU_DE = C(("συ", "δε"), mode="phrase"); assert SU_DE.hits == [(2, 1)]
SOPHR = C(("σωφρ",)); assert SOPHR.hits == [(1, 8), (2, 2), (2, 4), (2, 5), (2, 6), (2, 12)]
ANEGKL = C(("ανεγκλητ",)); assert ANEGKL.hits == [(1, 6), (1, 7)]
PRESB = C(("πρεσβυτ",)); assert PRESB.hits == [(1, 5), (2, 2), (2, 3)]
APEITH_ARN = C(("αρν",)); assert APEITH_ARN.hits == [(1, 16), (2, 12)]
OPHEL = C(("ωφελ", "ανωφελ")); assert OPHEL.hits == [(3, 8), (3, 9)]
HEMEIS = C(("ημεισ",), mode="eq"); assert HEMEIS.hits == [(3, 3), (3, 5)]
POTE = C(("ποτε",), mode="eq"); assert POTE.hits == [(3, 3)]
BLASPH = C(("βλασφημ",)); assert BLASPH.hits == [(2, 5), (3, 2)]
ENDEIKN = C(("ενδεικν",)); assert ENDEIKN.hits == [(2, 10), (3, 2)]
HYPOMIMN = C(("υπομιμν",)); assert HYPOMIMN.hits == [(3, 1)]
LEIP = C(("λειπ",)); assert LEIP.hits == [(1, 5), (3, 13)]
NOMIK = C(("νομικ",)); assert NOMIK.hits == [(3, 9), (3, 13)]
EPITAG = C(("επιταγ",)); assert EPITAG.hits == [(1, 3), (2, 15)]
CHARI = C(("χαρι",)); assert CHARI.hits == [(1, 4), (1, 5), (1, 11), (2, 11), (3, 7), (3, 15)]
AUTOUS = C(("αυτουσ",), mode="eq"); assert AUTOUS.hits == [(1, 13), (3, 1)]
for k, w in [((1, 5), "τουτου"), ((1, 7), "δει"), ((1, 10), "εισιν"), ((1, 12), "ειπεν"), ((1, 13), "η"), ((1, 15), "παντα"),
             ((1, 16), "θεον"), ((2, 1), "συ"), ((2, 6), "τουσ"), ((2, 9), "δουλουσ"), ((2, 11), "επεφανη"), ((2, 15), "ταυτα"),
             ((3, 1), "υπομιμνησκε"), ((3, 3), "ημεν"), ((3, 4), "οτε"), ((3, 8), "πιστοσ"), ((3, 9), "μωρασ"), ((3, 10), "αιρετικον"),
             ((3, 12), "οταν"), ((3, 14), "μανθανετωσαν"), ((3, 15), "ασπαζονται")]:
    assert first_word(k) == w, (k, first_word(k))
assert norm(RP[(1, 7)].split()[1]) == "γαρ" and norm(RP[(1, 10)].split()[1]) == "γαρ" and norm(RP[(2, 11)].split()[1]) == "γαρ"
assert norm(RP[(3, 3)].split()[1]) == "γαρ" and norm(RP[(3, 4)].split()[1]) == "δε" and norm(RP[(3, 9)].split()[1]) == "δε"
assert norm(RP[(3, 14)].split()[1]) == "δε" and norm(RP[(2, 1)].split()[1]) == "δε"
# words between the end of the infinitive list of 2:9-10 and a finite verb: the only finite verb in 2:9-10 stands in the hina clause
assert [norm(w) for w in RP[(2, 10)].split()][7] == "ινα" and norm(RP[(2, 10)].split()[14]) == "κοσμωσιν"

WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.4"), ("1.5", "1.9"), ("1.10", "1.16"), ("2.1", "2.10"), ("2.11", "2.15"),
                                            ("2.11", "2.14"), ("3.1", "3.11"), ("3.12", "3.15"), ("3.1", "3.2"), ("3.3", "3.11"),
                                            ("3.1", "3.9"), ("3.10", "3.11"), ("1.5", "1.16"), ("2.1", "2.15"), ("2.1", "2.8"),
                                            ("2.9", "2.10"), ("3.12", "3.14"), ("3.15", "3.15"), ("3.1", "3.7"), ("3.8", "3.11"),
                                            ("2.15", "3.11"), ("1.10", "2.10"), ("2.1", "2.14"), ("1.1", "1.9"), ("1.10", "1.14"),
                                            ("1.15", "1.16"), ("1.5", "1.6"), ("2.1", "2.5"), ("2.6", "2.10"), ("2.15", "2.15")]}
assert WEB_WORDS == {("1.1", "1.4"): 94, ("1.5", "1.9"): 118, ("1.10", "1.16"): 138, ("2.1", "2.10"): 175, ("2.11", "2.15"): 94,
                     ("2.11", "2.14"): 79, ("3.1", "3.11"): 209, ("3.12", "3.15"): 79, ("3.1", "3.2"): 40, ("3.3", "3.11"): 169,
                     ("3.1", "3.9"): 188, ("3.10", "3.11"): 21, ("1.5", "1.16"): 256, ("2.1", "2.15"): 269, ("2.1", "2.8"): 136,
                     ("2.9", "2.10"): 39, ("3.12", "3.14"): 59, ("3.15", "3.15"): 20, ("3.1", "3.7"): 135, ("3.8", "3.11"): 74,
                     ("2.15", "3.11"): 224, ("1.10", "2.10"): 313, ("2.1", "2.14"): 254, ("1.1", "1.9"): 212, ("1.10", "1.14"): 89,
                     ("1.15", "1.16"): 49, ("1.5", "1.6"): 51, ("2.1", "2.5"): 85, ("2.6", "2.10"): 90, ("2.15", "2.15"): 15}, WEB_WORDS
WEB_END_ALL = web_ends(B0, B1)
assert WEB_END_ALL == [(1, 4), (1, 6), (1, 9), (1, 11), (1, 12), (1, 14), (1, 15), (1, 16), (2, 5), (2, 6), (2, 8), (2, 10), (2, 14),
                       (2, 15), (3, 2), (3, 3), (3, 7), (3, 9), (3, 11), (3, 12), (3, 13), (3, 14), (3, 15)], WEB_END_ALL
WEB_END_1_1_4 = web_ends("1.1", "1.4"); assert WEB_END_1_1_4 == [(1, 4)]
WEB_END_2_11_14 = web_ends("2.11", "2.14"); assert WEB_END_2_11_14 == [(2, 14)]
WEB_END_3_4_9 = web_ends("3.4", "3.9"); assert WEB_END_3_4_9 == [(3, 7), (3, 9)]
assert WEB[(3, 8)].rstrip().endswith(";") and WEB[(2, 1)].rstrip().endswith(",") and WEB[(1, 13)].rstrip().endswith(",")
# both faces at once: verse ends where WEB ends a sentence AND RP sets a full stop (the only places a row may end without a flag)
SAFE = [k for k in WEB_END_ALL if k in RP_STOPS and RP[k].endswith(".")]
assert SAFE == [(1, 4), (1, 6), (1, 9), (1, 11), (1, 12), (1, 14), (1, 15), (1, 16), (2, 8), (2, 10), (2, 14), (2, 15), (3, 2), (3, 3),
                (3, 7), (3, 9), (3, 11), (3, 12), (3, 13), (3, 14), (3, 15)], SAFE

# ---- WEB paragraph starts (PARA) and marks standing inside a verse (MID) ----
PARA, MID = set(), set(); ch = None; flag = False; cur = None
for line in (SRC / "Titus_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ TITUS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        cur = (ch, int(m.group(1)))
        if flag: PARA.add(cur); flag = False
    elif line.strip() and flag:
        MID.add(cur); flag = False
assert sorted(PARA) == [(1, 1), (1, 5), (1, 10), (2, 1), (2, 6), (2, 9), (2, 15), (3, 1), (3, 12), (3, 15)], sorted(PARA)
assert sorted(MID) == [(3, 15)], sorted(MID)


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]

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
    # a sign standing just before the first word belongs to it
    raw = J()
    if kk == k and sn[lo:hi + 1] == want and not any(c in raw for c in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[kk]
    c, v = kk
    return f"rp:Titus.{r} {sl(RP, r, a, b)} against sbl:Titus.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP 1:10-1:16') searched only those verses, and"
              " 'in RP Titus' means all 46 verses; a list with a verse twice shows its count, e.g. 3:15 (2); WEB word counts are"
              " whitespace tokens of Titus_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
              " ending, and every antecedent of a relative or demonstrative, is the writer's reading (INFERRED).")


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
              + (", ".join(f"Titus.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Titus_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and the verse after the end "
              f"{'is' if nxt in PARA else 'is not'} one; WEB paragraph marks standing inside a verse of the span (MEASURED): {vl([k for k in ks if k in MID])} (rows end only at verse ends, so no such mark can be a seam); no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Titus.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Titus", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Titus.{a}-Titus.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Opening, 1:1-4)"
P2 = "P02 (Appointing elders, 1:5-9)"
P3 = "P03 (The Cretan opponents, 1:10-16)"
P4 = "P04 (Household instruction, 2:1-10)"
P5 = "P05 (The grace that trains, 2:11-15)"
P6 = "P06 (Conduct toward rulers and all people, its ground, the faithful saying and charge, 3:1-11)"
P7 = "P07 (Closing, 3:12-15)"
W = lambda a, b: f"web:Titus.{a}-Titus.{b}"
WW = WEB_WORDS

# ================= W1-1  1:1-4 =================
emit(("1.1", "1.4"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,6)}, with its warrant {q('1.1',7,16)} (EXTRACTED); onset seam grade A, the letter opening. Inside: RP ends 1:1, 1:2 and 1:3 with commas and the staged SBLGNT sets no mark at the ends of 1:1 and 1:2 (MEASURED); the only RP verse in 1:1-1:4 holding a full stop is {vl(RP_ST_1_1_4)}, and WEB ends no sentence in 1:1-1:4 before the end of 1:4 (MEASURED: WEB sentence ends in 1:1-1:4 at {vl(WEB_END_1_1_4)} only). The sender's title expands through a relative clause, {q('1.2',4,8)}, and its sequel {q('1.3',0,5)} (EXTRACTED), to the addressee {q('1.4',0,5)} (EXTRACTED), so 1:1-4 is one prescript period with no main verb: its finite verbs stand in the relative clause of 1:2 and its continuation in 1:3 (INFERRED). Close near: the greeting {q('1.4',6,18)}, {stop('1.4')} (EXTRACTED). Close far: {q('1.5',0,5)} (EXTRACTED): the first main verb of the body, a first-person report with 'for this reason' pointing forward to the purpose clause that follows it (INFERRED). Close seam grade A: near face A (the greeting closes the prescript with a full stop in both editions, MEASURED); far face A (the body opens on its own main verb with no particle tying it to the greeting, EXTRACTED; the forward reference of 'this' is INFERRED).""",
[f"{W('1.1','1.4')} Paul, servant of God and apostle, according to faith and knowledge of the truth, in hope of eternal life promised before time and revealed in the proclamation entrusted to him; to Titus, true child; grace, mercy and peace",
 f"{q('1.1',0,6)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.4',0,5)} addressee, inside the row",
 f"{q('1.4',6,18)} [WARRANT-close:near] greeting, full stop in both editions",
 f"{q('1.5',0,5)} [WARRANT-close:far] first main verb of the body"],
f"""Join the prescript to the mandate that follows (1:1-9, {WW[('1.1','1.9')]} WEB words, MEASURED), since 'for this reason' in 1:5 could be read as pointing back to the commission of 1:3 (INFERRED as a reading). Not taken (MEASURED, EXTRACTED and INFERRED): RP and the staged SBLGNT close 1:4 with a full stop (MEASURED), the prescript is a closed formula of sender, addressee and greeting (INFERRED), and in 1:5 'this' is resolved by the purpose clause that follows it in the same verse, {q('1.5',6,9)} (EXTRACTED; the forward reading is INFERRED). Second rival: end the row inside the prescript at 1:3; not taken, because RP ends 1:3 with a comma, WEB ends 1:3 with a comma, and the addressee stands in 1:4 (MEASURED and EXTRACTED). No other rival is live.""",
"Pauline letter prescript (sender with an expanded title, addressee, greeting)", "prescript", P1, "high",
f"""Sender as servant of God and apostle of Jesus Christ; his apostleship framed by faith, knowledge of the truth, godliness and the hope of eternal life, promised before eternal times and revealed in the entrusted proclamation by command of God our Savior; addressee as true child according to a common faith; a three-member greeting (EXTRACTED for the words). {SOTER} (MEASURED): 'Savior' stands of God in 1:3 and of Christ in 1:4, and returns in 2:10-13 and 3:4-6 (INFERRED as a book-wide pattern). {ZOES.only()} (MEASURED): the hope of eternal life of 1:2 returns at the close of the saving period in 3:7 (INFERRED as a frame; it licenses no seam). {EPITAG} (MEASURED). Witness pair: in the greeting the staged SBLGNT has no 'mercy' (it reads grace and peace) and orders the name as Christ Jesus under critical signs (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-2  1:5-9 =================
emit(("1.5", "1.9"),
f"""Onset near: {q('1.5',0,5)}, {q('1.5',6,9)}, {q('1.5',10,14)} (EXTRACTED): the mandate to set things in order and appoint elders. Onset far: the greeting closed with the full stop of 1:4 (MEASURED). Onset seam grade A (see W1-1). Inside: RP ends 1:5 with a raised point and the qualifications follow as a condition, {q('1.6',0,3)} (EXTRACTED). the RP verses in 1:5-1:9 holding a full stop are {vl(RP_ST_1_5_9)} only, and in the staged SBLGNT {vl(SBL_ST_1_5_9)} only (MEASURED; each at the verse end). The stop at 1:6 is not a seam: 1:7 opens {q('1.7',0,5)} (EXTRACTED), grounding the condition of 1:6 with the same word ({ANEGKL.only()}, MEASURED; the grounding is INFERRED), and RP ends 1:7 and 1:8 with commas, so the vice and virtue lists of 1:7-9 run as one sentence (MEASURED for the marks, INFERRED for the syntax) to the participle {q('1.9',0,6)} (EXTRACTED). Close near: {q('1.9',7,20)}, {stop('1.9')} (EXTRACTED): the qualifications end on the elder's purpose, to exhort in sound teaching and to refute those who contradict (INFERRED). Close far: {q('1.10',0,4)} (EXTRACTED): a new subject, the many insubordinate, with its own finite verb. Close seam grade B: near face A (the list is complete and both editions set a full stop, MEASURED); far face B, because 1:10 opens with 'for', grounding the need for elders able to refute (INFERRED), and {ANTILEG} with {ELEGCH} (MEASURED) tie the refuting of 1:9 to the opponents of 1:10-16 and the rebuke of 1:13 (INFERRED). The 'for' is the cost of this seam.""",
[f"{W('1.5','1.9')} Titus left in Crete to set things in order and appoint elders; the elder blameless, husband of one wife, children believing; the overseer as God's steward, not self-willed, hospitable, self-controlled, holding the faithful word, able to exhort and convict",
 f"{q('1.5',0,5)} [WARRANT-onset:near] first main verb of the body",
 f"{q('1.4',6,18)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.9',7,20)} [WARRANT-close:near] purpose of the elder, full stop in both editions",
 f"{q('1.10',0,4)} [WARRANT-close:far] new subject with 'for' (points back: the cost of this seam)"],
f"""Merge 1:5-9 with the opponents section, one row 1:5-16 ({WW[('1.5','1.16')]} WEB words, MEASURED), because 1:10 opens with 'for' and grounds the refuting of 1:9 (INFERRED). Not taken (MEASURED, EXTRACTED and INFERRED): 1:9 closes the qualification list with a full stop in both editions and WEB ends a sentence there (MEASURED); 1:10 turns from the qualifications of the elder to a new subject, the many insubordinate, with its own finite verb (EXTRACTED), and 1:10-16 stays on that subject to 1:16 (INFERRED). This rival is live and the 'for' is the reason the close seam is B, but the row keeps a closed unit (mandate, qualifications, purpose) on each side (INFERRED). Second rival: cut at the RP full stop of 1:6 (1:5-6, {WW[('1.5','1.6')]} WEB words, MEASURED); not taken, because 1:7 opens with 'for' and repeats 'blameless' from 1:6 (EXTRACTED and MEASURED), so 1:7 cannot head a row.""",
"Mandate to appoint elders with the qualification list (condition, ground, vice and virtue lists, purpose)", "instruction", P2, "medium_low",
f"""Mandate in 1:5; qualifications in 1:6 (household) and 1:7-9 (overseer: five negatives, then positives, then holding the faithful word) (EXTRACTED for the words). {KRET} (MEASURED): Crete named in the mandate, Cretans named in the quotation of 1:12 (INFERRED as a tie across the close seam). {ANYPOTAKT.only()} (MEASURED): the 'insubordinate' children of 1:6 and the insubordinate men of 1:10 (INFERRED as a link across the close seam). {AISCHR.only()} (MEASURED): 'greedy for base gain' (1:7) answered by 'for base gain' (1:11) across the seam (INFERRED). {UGI} (MEASURED). Elder and overseer are read as one office here (INFERRED; the 'for' of 1:7 joins them). Witness pair: in 1:5 the staged SBLGNT reads a different compound of the verb 'left' under a critical sign, and in 1:10 it has a critical sign at 'and' (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-3  1:10-16 =================
emit(("1.10", "1.16"),
f"""Onset near: {q('1.10',0,4)}, {q('1.10',5,11)} (EXTRACTED). Onset far: {q('1.9',17,20)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-2): the 'for' points back to the refuting of 1:9 (INFERRED). Inside: {q('1.11',0,2)} (EXTRACTED) takes the opponents as its object; the Cretan prophet is quoted whole, {q('1.12',0,6)}, {q('1.12',7,13)} (EXTRACTED), and the next sentence confirms the quotation, {q('1.13',0,4)} (EXTRACTED), so the stop at the end of 1:12 is not a seam (the quotation and its confirmation are one move, INFERRED); the command follows on the same verse, {q('1.13',5,10)} (EXTRACTED), and runs through the participle of 1:14 (RP and the staged SBLGNT end 1:13 with commas, MEASURED). the RP verses in 1:10-1:16 holding a full stop are {vl(RP_ST_1_10_16)}, and in the staged SBLGNT {vl(SBL_ST_1_10_16)} (MEASURED; the stop of 1:13 stands inside the verse, after 'true'). 1:15 opens a maxim, {q('1.15',0,4)} (EXTRACTED), whose 'defiled and unbelieving' are the same opponents (INFERRED), and 1:16 carries on with no new subject named, {q('1.16',0,2)} (EXTRACTED; the subject is INFERRED from 1:10-15). Close near: {q('1.16',7,16)}, {stop('1.16')} (EXTRACTED): the portrait ends on the verdict 'unfit for every good work' (INFERRED). Close far: {q('2.1',0,6)} (EXTRACTED): an imperative to Titus. Close seam grade B: near face A (the portrait is complete and both editions set a full stop, MEASURED); far face B, because the 'but' of 2:1 sets Titus against the opponents just described ({SU_DE.only()}, MEASURED; the contrast is INFERRED), and {UGI} (MEASURED) carries 'sound' from 1:9 and 1:13 into 2:1-2.""",
[f"{W('1.10','1.16')} many insubordinate men, empty talkers and deceivers; their mouths must be stopped; a prophet of their own: Cretans always liars; this testimony is true; reprove them; to the pure all things pure; they profess to know God but deny him by deeds",
 f"{q('1.10',0,4)} [WARRANT-onset:near] new subject (opens with 'for': the cost of the onset seam)",
 f"{q('1.9',17,20)} [WARRANT-onset:far] refuting the contradictors, full stop",
 f"{q('1.13',0,4)} the confirmation keeps the quotation of 1:12 inside the row",
 f"{q('1.16',7,16)} [WARRANT-close:near] verdict on the opponents, full stop in both editions",
 f"{q('2.1',0,6)} [WARRANT-close:far] imperative to Titus with contrastive 'but'"],
f"""Cut inside the row at the RP full stop of 1:14, giving 1:10-14 ({WW[('1.10','1.14')]} WEB words) and 1:15-16 ({WW[('1.15','1.16')]} WEB words) (MEASURED): 1:15 opens without a connective on a maxim (EXTRACTED). Not taken (EXTRACTED and INFERRED): 1:15-16 names no subject of its own, and its 'defiled and unbelieving' who 'profess to know God' are the opponents of 1:10-14 (INFERRED), so 1:15 cannot head a row. Second rival: merge 1:10-16 with the household instruction (1:10-2:10, {WW[('1.10','2.10')]} WEB words, MEASURED), on the strength of the contrastive 'but' of 2:1; not taken, because 1:16 ends the portrait with a full stop in both editions and 2:1 turns to Titus with a new imperative governing the instruction that follows (EXTRACTED and INFERRED). Third rival: merge with 1:5-9 (see W1-2), live, and the reason for the medium_low rating together with the back-pointing onset.""",
"Polemic against the Cretan opponents, with a quoted Cretan prophet and its confirmation", "polemic", P3, "medium_low",
f"""Opponents described (insubordinate, empty talkers, deceivers, of the circumcision); their teaching for base gain; the Cretan prophet quoted (liars, evil beasts, idle bellies) and confirmed; the command to rebuke sharply that they be sound in the faith; the maxim on the pure and the defiled; profession against deeds (EXTRACTED for the words). The quotation of 1:12 and its confirmation of 1:13 stand inside one row. {ELEGCH} (MEASURED): 'convict' (1:9), 'rebuke' (1:13), 'reprove' (2:15) (INFERRED as a thread). {APEITH.only()} (MEASURED): the opponents are 'disobedient' (1:16), and 'we too were once disobedient' (3:3) (INFERRED as a deliberate echo). {ERGON_AGATHON.only()} (MEASURED): 'unfit for every good work' (1:16) against 'ready for every good work' (3:1) (INFERRED). {MATAI} (MEASURED). Witness pair: in 1:10 the staged SBLGNT has critical signs at 'and' and before 'circumcision' (adding the article), in 1:15 it has no 'indeed' after 'all things' under a critical sign (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-4  2:1-10 =================
emit(("2.1", "2.10"),
f"""Onset near: {q('2.1',0,6)} (EXTRACTED): the imperative heads the household instruction. Onset far: {q('1.16',7,16)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-3): the 'but' sets Titus against the opponents (INFERRED). Inside: the groups follow as accusatives with infinitives, {q('2.2',0,2)}, {q('2.3',0,1)}, {q('2.4',0,3)} (EXTRACTED), governed by the imperative of 2:1 (INFERRED); a second imperative stands at {q('2.6',0,4)} (EXTRACTED), and the slaves follow as another accusative with infinitive, {q('2.9',0,3)} (EXTRACTED), with no finite verb in 2:9-10 outside the purpose clause (INFERRED; the hina of 2:10 and its verb are EXTRACTED as {q('2.10',7,14)}). the RP verses in 2:1-2:10 holding a full stop are {vl(RP_ST_2_1_10)} only and sets raised points at the ends of {vl(RP_RA_2_1_10)} (MEASURED); the staged SBLGNT verses holding one are {vl(SBL_ST_2_1_10)} (MEASURED). Close near: {q('2.10',7,16)}, {stop('2.10')} (EXTRACTED): the instruction ends on its purpose, that slaves adorn the teaching (INFERRED). Close far: {q('2.11',0,5)} (EXTRACTED): a new period with its own main verb and a new subject, grace. Close seam grade B: near face A (the list and its purpose are complete, full stop in both editions, MEASURED); far face B, because 2:11 opens with 'for' and grounds the instruction just given (INFERRED), and {SOTER} (MEASURED) carries 'our Savior God' (2:10) into 'saving' grace (2:11).""",
[f"{W('2.1','2.10')} speak what befits sound teaching: older men temperate; older women reverent, teaching the young women; younger men self-controlled; Titus a pattern of good works; slaves subject to their masters, adorning the teaching of God our Savior",
 f"{q('2.1',0,6)} [WARRANT-onset:near] imperative to Titus heads the instruction",
 f"{q('1.16',7,16)} [WARRANT-onset:far] verdict on the opponents, full stop",
 f"{q('2.9',0,3)} slaves: accusative with infinitive, no main verb of its own (keeps 2:9-10 in the row)",
 f"{q('2.10',7,16)} [WARRANT-close:near] purpose clause, full stop in both editions",
 f"{q('2.11',0,5)} [WARRANT-close:far] new period on grace, opens with 'for' (the cost of this seam)"],
f"""Cut at 2:5/2:6, giving 2:1-5 ({WW[('2.1','2.5')]} WEB words) and 2:6-10 ({WW[('2.6','2.10')]} WEB words) (MEASURED): the staged SBLGNT sets a full stop at 2:5, WEB ends a sentence at 2:5 and starts a paragraph at 2:6, and 2:6 has its own imperative (MEASURED and EXTRACTED). Not taken (MEASURED, EXTRACTED and INFERRED): RP, the primary witness, sets a raised point at 2:5, not a full stop (MEASURED); 2:6 joins the younger men to the same list with 'likewise' ({HOSAUTOS.only()}, MEASURED: the same word that brought in the older women at 2:3), and the slaves of 2:9-10 have no governing verb of their own (INFERRED), so the instruction is one list under the programmatic imperative of 2:1. This rival is live and keeps the row at medium_low. Second rival: cut at the RP full stop of 2:8 (2:1-8, {WW[('2.1','2.8')]} WEB words, and 2:9-10, {WW[('2.9','2.10')]} WEB words, MEASURED; WEB starts a paragraph at 2:9); not taken, because it separates the accusative with infinitive of 2:9 from the imperative that governs it (INFERRED). Third rival: merge with the ground that follows (2:1-14, {WW[('2.1','2.14')]} WEB words, or 2:1-15, {WW[('2.1','2.15')]}, MEASURED); not taken here, see W1-5.""",
"Household instruction (station code) under a programmatic command, with a purpose clause for each group", "household_code", P4, "medium_low",
f"""Older men, older women, young women (through the older women), younger men, Titus himself as a pattern, slaves; three purpose clauses that look outward: that the word of God not be blasphemed (2:5), that the opponent be ashamed (2:8), that slaves adorn the teaching (2:10) (EXTRACTED for the words; the outward look is INFERRED). {SOPHR} (MEASURED): the self-control stem runs through the code and into the ground at 2:12 (INFERRED as the thread that joins W1-4 and W1-5). {DIDASKAL} (MEASURED): 'teaching' at 2:1, 2:7 and 2:10 frames the row (INFERRED). {UGI} (MEASURED). {HYPOTASS} (MEASURED). {ANTILEG} (MEASURED). Witness pair: the staged SBLGNT has other spellings or forms at several quoted places in 2:2, 2:4 and 2:10, under critical signs where marked (EXTRACTED; see the disclosures below); no seam rests on these words. WEB paragraph starts at 2:6 and 2:9 stand inside the row (MEASURED; orientation only).""")

# ================= W1-5  2:11-15 =================
emit(("2.11", "2.15"),
f"""Onset near: {q('2.11',0,9)} (EXTRACTED): the main verb 'appeared' with grace as subject. Onset far: {q('2.10',7,16)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-4): the 'for' grounds the household instruction (INFERRED). Inside: one period runs from 2:11 to 2:14, {q('2.12',0,2)}, {q('2.13',0,5)}, {q('2.14',0,4)} (EXTRACTED); RP ends 2:11, 2:12 and 2:13 with commas and the only RP verse in 2:11-2:14 holding a full stop is {vl(RP_ST_2_11_14)}, in the staged SBLGNT likewise {vl(SBL_ST_2_11_14)}, and WEB ends no sentence in 2:11-2:14 before {vl(WEB_END_2_11_14)} (MEASURED). {EPIPHAN} (MEASURED): the grace that appeared (2:11) and the appearing awaited (2:13) hold the period together (INFERRED). Then the summary command, {q('2.15',0,8)}, {q('2.15',9,11)} (EXTRACTED). Close near: {stop('2.15')}: 2:15 closes with 'these things', pointing back to what precedes (INFERRED), and repeats the imperative of 2:1 ({LALEI.only()}, MEASURED), so 2:15 closes the instruction opened at 2:1 (INFERRED). Close far: {q('3.1',0,1)} (EXTRACTED): an asyndetic imperative opens the next charge, on rulers and conduct toward all people. Close seam grade A: near face A (2:15 ends a summary command with a full stop in both editions, MEASURED; the inclusion with 2:1 is INFERRED); far face A (3:1 opens without a connective on its own imperative and a new topic, EXTRACTED; the 'them' of 3:1 is the believers, INFERRED, not anyone named in 2:15).""",
[f"{W('2.11','2.15')} the grace of God appeared, bringing salvation, training us to renounce ungodliness and live soberly, awaiting the blessed hope and appearing of our great God and Savior Jesus Christ, who gave himself to redeem and purify a people zealous for good works; say these things, exhort and reprove; let no one despise you",
 f"{q('2.11',0,9)} [WARRANT-onset:near] new period on grace (opens with 'for': the cost of the onset seam)",
 f"{q('2.10',7,16)} [WARRANT-onset:far] purpose clause, full stop",
 f"{q('2.15',0,8)} summary command; repeats the imperative of 2:1",
 f"{q('2.15',9,11)} [WARRANT-close:near] full stop in both editions",
 f"{q('3.1',0,1)} [WARRANT-close:far] asyndetic imperative opens the next charge"],
f"""Where 2:15 goes. (a) End the row at 2:14 and attach 2:15 to the charge that follows (2:15-3:11, {WW[('2.15','3.11')]} WEB words, MEASURED): WEB starts a paragraph at 2:15 and RP sets a full stop at 2:14 (MEASURED). Not taken (EXTRACTED and INFERRED): 2:15 opens on 'these things' ({TAUTA}, MEASURED), which points back (INFERRED), so it cannot head a row, and its imperative repeats 2:1 ({LALEI.only()}, MEASURED). (b) 2:15 as a row of its own ({WW[('2.15','2.15')]} WEB words, MEASURED): not taken for the same back-pointing onset (INFERRED); length is not the reason. (c) Merge the ground with the household instruction (2:1-15, {WW[('2.1','2.15')]} WEB words, MEASURED), on the strength of the 'for' of 2:11 and the inclusion of 2:1 with 2:15: live, and with the sentence-safe inner break at 2:14/15 under a WEB paragraph start, the reason for the medium_low rating; not taken, because 2:11-14 is one period with its own main verb and subject that grounds the whole code (INFERRED) and the instruction itself is complete at the full stop of 2:10 (MEASURED).""",
"Doctrinal ground (the appearing of grace and the awaited appearing) closed by a summary command", "doctrinal_ground", P5, "medium_low",
f"""Grace appeared bringing salvation to all; training to renounce ungodliness and worldly desires and to live soberly, justly and godly; awaiting the blessed hope and the appearing of the glory of our great God and Savior Jesus Christ; who gave himself to redeem from lawlessness and purify a people of his own, zealous for good works; then speak, exhort, reprove with all authority (EXTRACTED for the words). {SOTER} (MEASURED). {KALON_ERGON} (MEASURED): the phrase runs from Titus's pattern (2:7) through the purified people (2:14) to the charges of 3:8 and 3:14 (INFERRED as a book-wide thread). {PARAKAL} (MEASURED) and {ELEGCH} (MEASURED): the two verbs of the elder's task in 1:9 return as Titus's task in 2:15 (INFERRED). {APEITH_ARN.only()} (MEASURED): the opponents 'deny' God by deeds (1:16), grace trains us 'denying' ungodliness (2:12) (INFERRED). Witness pair: in 2:11 the staged SBLGNT has no article before 'saving' and a critical sign at 'God', and in 2:15 a raised point where RP has its inner full stop (EXTRACTED and MEASURED; the 2:11 difference is in the disclosures below; 2:13 appears only as a bare critical-sign location below, since no word of 2:13 under the sign is quoted); no seam rests on these words.""")

# ================= W1-6  3:1-11 =================
emit(("3.1", "3.11"),
f"""Onset near: {q('3.1',0,1)} {q('3.1',2,5)} (EXTRACTED): the imperative 'remind' ({HYPOMIMN.only()}, MEASURED) with the conduct owed to rulers and to all people. Onset far: {q('2.15',9,11)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade A (see W1-5). Inside: the charge ends {q('3.2',5,10)} (EXTRACTED); its ground follows, {q('3.3',0,4)} (EXTRACTED), 'for we too were once' (INFERRED: the reason to be gentle toward all people is that we were once as they are), then the turn {q('3.4',0,7)} and the main clause {q('3.5',9,15)} (EXTRACTED), one period to 3:7 (RP ends 3:4, 3:5 and 3:6 with commas, and the only RP verse in 3:4-3:7 holding a full stop is {vl(RP_ST_3_4_7)}, MEASURED), ending {q('3.7',5,10)} (EXTRACTED). The faithful-saying formula follows, {q('3.8',0,2)} ({FAITHFUL.only()}, MEASURED; in the staged SBLGNT {vl(FAITHFUL_S.hits)} only), joined by 'and' to the charge {q('3.8',3,8)} (EXTRACTED), whose 'these things' are the saying of 3:4-7 (INFERRED), so the formula stays with the saying it confirms; the verse goes on {q('3.8',9,16)} and, after RP's inner full stop, {q('3.8',17,24)} (EXTRACTED). RP ends 3:8 with a raised point and WEB with a semicolon (MEASURED), and 3:9 sets the foolish questions against the good and profitable, {q('3.9',0,2)} ... {q('3.9',11,15)} (EXTRACTED; {OPHEL}, MEASURED: 'profitable' and 'unprofitable'). The factious man follows, {q('3.10',0,1)} ... {q('3.10',7,7)}, {q('3.11',0,4)} (EXTRACTED), the person who presses the disputes of 3:9 (INFERRED). Close near: {q('3.11',5,8)}, {stop('3.11')} (EXTRACTED). Close far: {q('3.12',0,6)}, {q('3.12',7,12)} (EXTRACTED): a temporal clause and an imperative open the travel instructions of the closing. Close seam grade A: near face A (the charge ends on the verdict 'self-condemned', full stop in both editions, MEASURED); far face A (3:12 opens without a connective on personal plans, a new genre, EXTRACTED and INFERRED). The RP verses in 3:1-3:11 holding a full stop are {vl(RP_ST_3_1_11)}, and in the staged SBLGNT {vl(SBL_ST_3_1_11)} (MEASURED; the stop of 3:8 stands inside the verse, after 'God', and 3:8 ends with a raised point).""",
[f"{W('3.1','3.11')} remind them to be subject to rulers, ready for every good work, gentle toward all; for we too were once foolish; but when the kindness of God our Savior appeared he saved us, that justified by his grace we might be heirs; faithful is the saying; insist on these things; avoid foolish questions; reject a factious man",
 f"{q('3.1',0,1)} [WARRANT-onset:near] asyndetic imperative opens the charge",
 f"{q('2.15',9,11)} [WARRANT-onset:far] full stop in both editions",
 f"{q('3.3',0,4)} ground of the charge (keeps 3:3-7 with 3:1-2)",
 f"{q('3.8',0,2)} faithful-saying formula confirms 3:4-7 (keeps 3:8 with the saying)",
 f"{q('3.11',5,8)} [WARRANT-close:near] full stop in both editions",
 f"{q('3.12',0,6)} [WARRANT-close:far] temporal clause opens the closing"],
f"""Cut at the full stop of 3:2, giving 3:1-2 ({WW[('3.1','3.2')]} WEB words) and 3:3-11 ({WW[('3.3','3.11')]} WEB words) (MEASURED): 3:2 ends the charge with a full stop in both editions and WEB ends a sentence there (MEASURED). Not taken (EXTRACTED and INFERRED): 3:3 opens with 'for' and 'we too' ({HEMEIS}; {POTE.only()}, MEASURED), grounding the gentleness toward all people of 3:2 (INFERRED), so it cannot head a row, and 3:1-2 would stand without its ground; this rival is the most serious and keeps the row from high. Second rival: cut at 3:7/3:8 (3:1-7, {WW[('3.1','3.7')]} WEB words, and 3:8-11, {WW[('3.8','3.11')]} WEB words, MEASURED; RP full stop and WEB sentence end at 3:7); not taken, because the formula of 3:8 confirms the saying of 3:4-7 and its 'these things' point back (INFERRED), as the book strategy also binds (REPORTED). A cut at 3:8/3:9 is not available on either face: RP sets a raised point and WEB a semicolon at the end of 3:8 (MEASURED). Third rival: cut at the full stop of 3:9, leaving 3:10-11 ({WW[('3.10','3.11')]} WEB words, MEASURED) to stand alone or join the closing; not taken, because the factious man of 3:10-11 is the one who presses the disputes of 3:9 (INFERRED) and 3:12 turns to personal plans (EXTRACTED). The row is over the band at {WW[('3.1','3.11')]} WEB words (MEASURED); size never licenses a seam.""",
"Charge on civic conduct with its soteriological ground, a faithful-saying formula, and a charge on disputes and factious people", "exhortation", P6, "medium",
f"""Subjection to rulers, readiness for every good work, gentleness to all (3:1-2); the former life (3:3); the saving appearance of God's kindness, washing of regeneration and renewal of the Holy Spirit poured out through Jesus Christ, justification by grace, heirs according to the hope of eternal life (3:4-7); the faithful saying and the charge to insist on these things that believers devote themselves to good works (3:8); foolish questions, genealogies, strife and quarrels about the law to be avoided (3:9); the factious man rejected after two warnings (3:10-11) (EXTRACTED for the words). {ERGON_AGATHON.only()} and {KALON_ERGON} (MEASURED): ready for every good work (3:1) and devoted to good works (3:8) frame the charge (INFERRED). {EPIPHAN} (MEASURED): 'appeared' in 3:4 echoes 2:11 (INFERRED as a parallel between the two grounds). {ZOES.only()} (MEASURED). {BLASPH} and {ENDEIKN} (MEASURED): 3:2 echoes the household instruction (2:5, 2:10) (INFERRED). {APEITH.only()} (MEASURED). {TAUTA} (MEASURED). {MATAI} (MEASURED). {NOMIK} (MEASURED). {PROIST} (MEASURED). Witness pair: the staged SBLGNT differs at several quoted places (3:1 no 'and' before 'authorities', 3:2 another spelling of 'gentleness', 3:5 another gender of 'mercy' under critical signs, 3:7 another form of 'become', 3:8 no article before 'good'), under critical signs where marked (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-7  3:12-15 =================
emit(("3.12", "3.15"),
f"""Onset near: {q('3.12',0,6)}, {q('3.12',7,12)} (EXTRACTED). Onset far: {q('3.11',5,8)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade A (see W1-6). Inside: the reason {q('3.12',13,16)} (EXTRACTED); the second request {q('3.13',0,6)} (EXTRACTED); then {q('3.14',0,4)} {q('3.14',5,7)} (EXTRACTED): 'and let ours also learn', tied by 'but also' to the help for Zenas and Apollos (INFERRED: provision so that nothing is lacking in 3:13, 'not unfruitful' in 3:14; {LEIP}, MEASURED). Every verse of 3:12-3:15 ends with an RP full stop (MEASURED: {vl(RP_END_3_12_15)}), so the closing has four sentence-safe verse ends and the choice among them rests on the text, not the marks (INFERRED). The greetings follow, {q('3.15',0,5)}, {q('3.15',6,11)} (EXTRACTED), and the grace wish closes the letter. Close near: {q('3.15',12,17)}, {stop('3.15')} (EXTRACTED): the last words of the book. Close far: none (end of the book). Close seam grade A on both faces (the end of the book). Hard inner seam 3:14/3:15: RP full stop and WEB sentence end at 3:14, and WEB starts a paragraph at 3:15 (MEASURED); not taken as a seam, because the closing of a Pauline letter (travel notes, greetings, grace wish) is read here as one unit (INFERRED), and 3:15 alone would be a row of {WW[('3.15','3.15')]} WEB words with no move of its own beyond the formula (INFERRED; length is noted, not used as the warrant).""",
[f"{W('3.12','3.15')} when I send Artemas or Tychicus, come to me at Nicopolis; send Zenas and Apollos on their way; let ours learn to maintain good works; all with me greet you; greet those who love us in faith; grace be with you all",
 f"{q('3.12',0,6)} [WARRANT-onset:near] temporal clause opens the closing",
 f"{q('3.11',5,8)} [WARRANT-onset:far] full stop in both editions",
 f"{q('3.14',0,4)} 'ours also' ties 3:14 to the sending of 3:13",
 f"{q('3.15',12,17)} [WARRANT-close:near] grace wish, end of the book"],
f"""Split the closing at 3:14/3:15, giving 3:12-14 ({WW[('3.12','3.14')]} WEB words) and 3:15 ({WW[('3.15','3.15')]} WEB words) (MEASURED): 3:15 opens without a connective on the greeting verb ({ASPA}, MEASURED) and WEB starts a paragraph there (MEASURED). Not taken (INFERRED): instructions, greetings and grace wish together form the letter closing, the greetings carry no new instruction, and the precedent of the 2 Timothy closing kept as one row (REPORTED from sp_durable/2Tim/rows_reviewed.jsonl, 2Tim.4.19-2Tim.4.22) agrees. This rival is live and, with the sentence-safe inner break under a WEB paragraph start, keeps the row at medium_low. Second rival: attach 3:14 to the charge of 3:8-11, since 'to maintain good works' repeats 3:8 ({PROIST.only()}, MEASURED); not taken, because 3:14 opens with 'but also ours', tying it to the sending of 3:13 (EXTRACTED and INFERRED), and 3:12-13 stands between the two.""",
"Letter closing (travel instructions, a last charge, greetings, grace wish)", "closing", P7, "medium_low",
f"""Artemas or Tychicus to be sent; Titus to come to Nicopolis, where Paul has decided to winter; Zenas the lawyer and Apollos to be sent on with nothing lacking; 'ours' to learn to maintain good works for pressing needs, not unfruitful; greetings from all with Paul; greeting to those who love us in faith; grace with you all, Amen (EXTRACTED for the words). {KALON_ERGON} (MEASURED): the last instance of the phrase (3:14) (INFERRED as the book's closing note). {NOMIK} (MEASURED): 'lawyer' (3:13) after 'about the law' (3:9) (noted only). {CHARI} (MEASURED): the grace of the greeting (1:4) and of the closing wish (3:15) frame the letter (INFERRED). WEB marks a paragraph inside 3:15 before the grace wish (MEASURED; orientation only). Witness pair: in 3:13 the staged SBLGNT spells Apollos with a final nu under a critical sign, and in 3:15 it has a critical sign at 'you' and no 'Amen' (EXTRACTED; see the disclosures below); no seam rests on these words.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Titus\.(\d+)\.(\d+)-Titus\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
        for f in ("boundary_rationale", "strongest_rejected_alternative"):
            if not re.search(r"\b(MEASURED|EXTRACTED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b", r[f]):
                sys.exit(f"{r['decision_id']} no tier word in {f}")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 15)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:15 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):Titus\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
    n = 0
    for r in ROWS:
        for s_ in [x for x in r.values() if isinstance(x, str)] + [x for x in r["boundary_evidence_refs"]]:
            for m in cite.finditer(s_):
                wit = RP if m.group(1) == "rp" else SBL
                txt = m.group(4).strip().rstrip(PUNCT + "·").strip()
                if txt not in wit[(int(m.group(2)), int(m.group(3)))]:
                    sys.exit(f"{r['decision_id']} citation does not collate: {m.group(0)[:80]}")
                n += 1
    if n == 0:
        sys.exit("re-check found no citations")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:15 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
