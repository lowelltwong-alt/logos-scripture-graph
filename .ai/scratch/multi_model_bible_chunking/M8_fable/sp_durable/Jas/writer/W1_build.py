#!/usr/bin/env python3
"""Writer W1 build: James 1:1-2:26 (T747, lean process v1, writer part W1 of 2). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP; SBLGNT words appear only in the generated disclosures); every count, and every only/none claim, is computed and
asserted here; every stem label in a row is generated from the exact search key (lab()). Refuses to write on a failed assert.
Template: sp_durable/2Tim/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Jas_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 108
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—\u037e"
QM = ";"                          # the staged texts carry the Greek question mark as U+003B ...
QM2 = "\u037e"                    # ... and the staged SBLGNT also as U+037E at some verses (MEASURED below)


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
    USED.append((r, a, b)); return f"rp:Jas.{r} {sl(RP, r, a, b)}"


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
    def __init__(self, keys, a="1.1", b="5.20", mode="starts", wit=None):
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
        r = "RP James" if (self.a, self.b) == ("1.1", "5.20") else f"RP {self.a.replace('.', ':')}-{self.b.replace('.', ':')}"
        if self.wit is SBL: r = r.replace("RP", "the staged SBLGNT")
        return r

    def __str__(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)}"

    def only(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)} only"


def vl(ks):
    """places in verse order; a verse with more than one hit carries its count, e.g. 1:13 (4)"""
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in seen.items()) if seen else "none"


def endm(r):
    """the mark both editions set at the end of verse r, asserted"""
    a, b = RP[key(r)][-1], SBL[key(r)][-1].replace(QM2, QM)
    assert a == b and a in ".;", (r, a, b)
    return ("with a full stop" if a == "." else "with a question mark") + " in RP (and in the staged SBLGNT)"


def ends(wit, r, ch):
    assert wit[key(r)].endswith(ch), (r, wit[key(r)][-3:])
    return True


def stops(wit, a, b, ch="."):
    return [k for k in rng(a, b) if ch in wit[k] or (ch == QM and QM2 in wit[k])]


def web_ends(a, b):
    return [k for k in rng(a, b) if WEB[k].rstrip().rstrip("”’\"')").rstrip()[-1] in ".?!"]


def web_words(a, b):
    return sum(len(WEB[k].split()) for k in rng(a, b))


def first_word(k, wit=None):
    return norm((wit or RP)[k].split()[0])


B0, B1 = "1.1", "2.26"     # writer part W1
assert rng(B0, B1)[0] == (1, 1) and rng(B0, B1)[-1] == (2, 26) and len(rng(B0, B1)) == 53

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 1), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12), (1, 14), (1, 15), (1, 16), (1, 17),
                    (1, 18), (1, 20), (1, 21), (1, 22), (1, 24), (1, 25), (1, 26), (1, 27), (2, 1), (2, 5), (2, 6), (2, 9), (2, 10),
                    (2, 11), (2, 12), (2, 13), (2, 17), (2, 18), (2, 19), (2, 23), (2, 24), (2, 26)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 1), (1, 4), (1, 8), (1, 10), (1, 11), (1, 12), (1, 13), (1, 15), (1, 16), (1, 17), (1, 18), (1, 19), (1, 20),
                     (1, 21), (1, 22), (1, 24), (1, 25), (1, 26), (1, 27), (2, 5), (2, 6), (2, 9), (2, 10), (2, 11), (2, 12), (2, 13),
                     (2, 17), (2, 18), (2, 19), (2, 23), (2, 24), (2, 26)], SBL_STOPS
RP_QM = stops(RP, B0, B1, QM)
assert RP_QM == [(2, 4), (2, 5), (2, 6), (2, 7), (2, 14), (2, 16), (2, 20), (2, 21), (2, 22), (2, 25)], RP_QM
SBL_QM = stops(SBL, B0, B1, QM)
assert SBL_QM == [(2, 1), (2, 4), (2, 5), (2, 6), (2, 7), (2, 14), (2, 16), (2, 19), (2, 20), (2, 21), (2, 25)], SBL_QM
CLOSES = ["1.1", "1.12", "1.18", "1.27", "2.7", "2.13", "2.17", "2.26"]
for c_ in CLOSES:
    endm(c_)
assert ends(RP, "1.2", ",") and ends(RP, "1.3", "·") and ends(SBL, "1.3", "·") and ends(RP, "1.9", "·") and ends(SBL, "1.9", ",")
assert ends(RP, "1.13", "·") and ends(SBL, "1.14", "·") and ends(RP, "1.19", "·") and ends(SBL, "1.19", ",") and ends(RP, "1.23", "·")
assert ends(RP, "2.2", ",") and ends(RP, "2.3", "·") and ends(SBL, "2.3", ",") and ends(RP, "2.8", "·") and ends(RP, "2.15", ",")
assert ends(SBL, "2.22", ",") and ends(RP, "2.22", QM)
RP_ST_1_2_12 = stops(RP, "1.2", "1.12"); assert RP_ST_1_2_12 == [(1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12)]
SBL_ST_1_2_12 = stops(SBL, "1.2", "1.12"); assert SBL_ST_1_2_12 == [(1, 4), (1, 8), (1, 10), (1, 11), (1, 12)]
RP_ST_1_13_18 = stops(RP, "1.13", "1.18"); assert RP_ST_1_13_18 == [(1, 14), (1, 15), (1, 16), (1, 17), (1, 18)]
SBL_ST_1_13_18 = stops(SBL, "1.13", "1.18"); assert SBL_ST_1_13_18 == [(1, 13), (1, 15), (1, 16), (1, 17), (1, 18)]
assert RP[(1, 19)].count(".") == 0 and SBL[(1, 19)].count(".") == 1    # SBLGNT sets a full stop after the vocative of 1:19
assert norm(SBL[(1, 19)].split()[0]) == "ιστε" and first_word((1, 19)) == "ωστε" and SBL[(1, 19)].startswith("⸀")
RP_ST_1_19_27 = stops(RP, "1.19", "1.27"); assert RP_ST_1_19_27 == [(1, 20), (1, 21), (1, 22), (1, 24), (1, 25), (1, 26), (1, 27)]
RP_ST_2_1_7 = stops(RP, "2.1", "2.7"); assert RP_ST_2_1_7 == [(2, 1), (2, 5), (2, 6)]
RP_QM_2_1_7 = stops(RP, "2.1", "2.7", QM); assert RP_QM_2_1_7 == [(2, 4), (2, 5), (2, 6), (2, 7)]
assert RP[(2, 5)].count(QM) == 1 and RP[(2, 6)].count(QM) == 1 and RP[(2, 7)].count(QM) == 1
RP_ST_2_8_13 = stops(RP, "2.8", "2.13"); assert RP_ST_2_8_13 == [(2, 9), (2, 10), (2, 11), (2, 12), (2, 13)]
RP_ST_2_14_17 = stops(RP, "2.14", "2.17"); assert RP_ST_2_14_17 == [(2, 17)]
RP_QM_2_14_17 = stops(RP, "2.14", "2.17", QM); assert RP_QM_2_14_17 == [(2, 14), (2, 16)]
RP_ST_2_18_26 = stops(RP, "2.18", "2.26"); assert RP_ST_2_18_26 == [(2, 18), (2, 19), (2, 23), (2, 24), (2, 26)]
assert RP[(2, 18)].split()[8].endswith("·") and SBL[(2, 18)].split()[8].endswith(".")   # end of the objector's words, per edition
assert norm(SBL[(2, 18)].split()[8]) == "εχω" and norm(RP[(2, 18)].split()[8]) == "εχω"

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
CHAR = C(("χαιρ", "χαρ")); assert CHAR.hits == [(1, 1), (1, 2), (4, 6), (4, 6), (4, 9)]
LEIP = C(("λειπ",)); assert LEIP.hits == [(1, 4), (1, 5), (2, 15)]
PEIRA = C(("πειρα", "απειρα")); assert PEIRA.hits == [(1, 2), (1, 12), (1, 13), (1, 13), (1, 13), (1, 13), (1, 14)]
HYPOM = C(("υπομ",)); assert HYPOM.hits == [(1, 3), (1, 4), (1, 12), (5, 11), (5, 11)]
DOKIM = C(("δοκιμ",)); assert DOKIM.hits == [(1, 3), (1, 12)]
ADMOU = C(("αδελφοι", "μου"), mode="phrase")
assert ADMOU.hits == [(1, 2), (1, 16), (1, 19), (2, 1), (2, 5), (2, 14), (3, 1), (3, 10), (3, 12), (5, 10), (5, 12)]
ADMOU_W1 = C(("αδελφοι", "μου"), "1.1", "2.26", "phrase"); assert ADMOU_W1.hits == [(1, 2), (1, 16), (1, 19), (2, 1), (2, 5), (2, 14)]
HOUTOS = C(("ουτωσ", "και"), mode="phrase"); assert HOUTOS.hits == [(1, 11), (2, 17), (2, 26), (3, 5)]
HOUTOS_S = C(("ουτωσ", "και"), mode="phrase", wit=SBL); assert HOUTOS_S.hits == HOUTOS.hits
TAPEIN = C(("ταπειν",)); assert TAPEIN.hits == [(1, 9), (1, 10), (4, 6), (4, 10)]
PLOUS = C(("πλουσ",)); assert PLOUS.hits == [(1, 10), (1, 11), (2, 5), (2, 6), (5, 1)]
ANTHOS = C(("ανθοσ",), mode="eq"); assert ANTHOS.hits == [(1, 10), (1, 11)]
APOKY = C(("αποκυ", "απεκυ")); assert APOKY.hits == [(1, 15), (1, 18)]
LOGOS = C(("λογω", "λογον", "λογου"), mode="eq"); assert LOGOS.hits == [(1, 18), (1, 21), (1, 22), (1, 23), (3, 2)]
AKROAT = C(("ακροατ",)); assert AKROAT.hits == [(1, 22), (1, 23), (1, 25)]
AKOU = C(("ακου",)); assert AKOU.hits == [(1, 19), (2, 5)]
LAL = C(("λαλ",), "1.1", "2.26"); assert LAL.hits == [(1, 19), (2, 12)]
GLOSS = C(("γλωσσ",)); assert GLOSS.hits == [(1, 26), (3, 5), (3, 6), (3, 6), (3, 8)]
THRESK = C(("θρησκ",)); assert THRESK.hits == [(1, 26), (1, 26), (1, 27)]
ORG = C(("οργ",)); assert ORG.hits == [(1, 19), (1, 20)]
POIET = C(("ποιητ",)); assert POIET.hits == [(1, 22), (1, 23), (1, 25), (4, 11)]
MAKAR = C(("μακαρ",)); assert MAKAR.hits == [(1, 12), (1, 25), (5, 11)]
STEPH = C(("στεφαν",)); assert STEPH.hits == [(1, 12)]
EPANG = C(("επαγγελ", "επηγγει")); assert EPANG.hits == [(1, 12), (2, 5)]
AITE = C(("αιτ",), "1.1", "2.26"); assert AITE.hits == [(1, 5), (1, 6)]
KOSM = C(("κοσμ",)); assert KOSM.hits == [(1, 27), (2, 5), (3, 6), (4, 4), (4, 4)]
PROSOP = C(("προσωπολ",)); assert PROSOP.hits == [(2, 1), (2, 9)]
PROSOP_S = C(("προσωπολ",), wit=SBL); assert PROSOP_S.hits == [(2, 1), (2, 9)]
PTOCH = C(("πτωχ",)); assert PTOCH.hits == [(2, 2), (2, 3), (2, 5), (2, 6)]
NOM = C(("νομ",)); assert NOM.hits == [(1, 25), (2, 8), (2, 9), (2, 10), (2, 11), (2, 12), (4, 11), (4, 11), (4, 11), (4, 11), (4, 12)]
ELEOS = C(("ελεο", "ελεον", "ανελεο")); assert ELEOS.hits == [(2, 13), (2, 13), (2, 13), (3, 17)]
NEKR = C(("νεκρ",)); assert NEKR.hits == [(2, 17), (2, 20), (2, 26), (2, 26)]
OPHEL = C(("οφελοσ",), mode="eq"); assert OPHEL.hits == [(2, 14), (2, 16)]
SY = C(("συ",), "2.14", "2.26", "eq"); assert SY.hits == [(2, 18), (2, 19)]
GRAPH = C(("γραφ",)); assert GRAPH.hits == [(2, 8), (2, 23), (4, 5)]
ERG_2 = C(("εργ",), "2.14", "2.26"); assert len(ERG_2.hits) == 12
PIST_2 = C(("πιστ",), "2.14", "2.26"); assert len(PIST_2.hits) == 13
DIDASK = C(("διδασκ",)); assert DIDASK.hits == [(3, 1)]
DIPSY = C(("διψυχ",)); assert DIPSY.hits == [(1, 8), (4, 8)]
NOM_2_1_7 = C(("νομ",), "2.1", "2.7"); assert NOM_2_1_7.hits == []
NOM_2_8_13 = C(("νομ",), "2.8", "2.13"); assert NOM_2_8_13.hits == [(2, 8), (2, 9), (2, 10), (2, 11), (2, 12)]
assert [norm(w) for w in RP[(1, 1)].split()] == [norm(w) for w in SBL[(1, 1)].split()] and not any(c in SBL[(1, 1)] for c in SIGNS)
assert ends(SBL, "2.22", ",")
assert first_word((1, 2)) == "πασαν" and first_word((1, 5)) == "ει" and norm(RP[(1, 5)].split()[1]) == "δε"
assert first_word((1, 9)) == "καυχασθω" and norm(RP[(1, 9)].split()[1]) == "δε" and first_word((1, 6)) == "αιτειτω"
assert first_word((1, 12)) == "μακαριοσ" and first_word((1, 13)) == "μηδεισ" and first_word((1, 16)) == "μη"
assert first_word((1, 22)) == "γινεσθε" and first_word((1, 26)) == "ει" and norm(RP[(1, 26)].split()[1]) == "τισ"
assert first_word((2, 1)) == "αδελφοι" and first_word((2, 8)) == "ει" and norm(RP[(2, 8)].split()[1]) == "μεντοι"
assert first_word((2, 12)) == "ουτωσ" and first_word((2, 14)) == "τι" and first_word((2, 18)) == "αλλ"
assert first_word((2, 20)) == "θελεισ" and first_word((3, 1)) == "μη" and norm(RP[(3, 1)].split()[4]) == "αδελφοι"

WEB_WORDS = {sp: web_words(*sp) for sp in [
    ("1.1", "1.1"), ("1.2", "1.12"), ("1.2", "1.11"), ("1.12", "1.18"), ("1.2", "1.8"), ("1.9", "1.12"), ("1.2", "1.4"),
    ("1.13", "1.18"), ("1.13", "1.21"), ("1.22", "1.27"), ("1.19", "1.27"), ("1.19", "1.25"), ("1.26", "1.27"), ("2.1", "2.7"),
    ("2.8", "2.13"), ("2.1", "2.13"), ("2.14", "2.17"), ("2.18", "2.26"), ("2.14", "2.26"), ("2.14", "2.19"), ("2.20", "2.26"),
    ("2.14", "2.18"), ("2.19", "2.26"), ("1.13", "1.15"), ("1.16", "1.27")]}
assert WEB_WORDS == {
    ("1.1", "1.1"): 21, ("1.2", "1.12"): 210, ("1.2", "1.11"): 181, ("1.12", "1.18"): 149, ("1.2", "1.8"): 114, ("1.9", "1.12"): 96,
    ("1.2", "1.4"): 37, ("1.13", "1.18"): 120, ("1.13", "1.21"): 172, ("1.22", "1.27"): 142, ("1.19", "1.27"): 194,
    ("1.19", "1.25"): 141, ("1.26", "1.27"): 53, ("2.1", "2.7"): 153, ("2.8", "2.13"): 122, ("2.1", "2.13"): 275,
    ("2.14", "2.17"): 76, ("2.18", "2.26"): 176, ("2.14", "2.26"): 252, ("2.14", "2.19"): 120, ("2.20", "2.26"): 132,
    ("2.14", "2.18"): 105, ("2.19", "2.26"): 147, ("1.13", "1.15"): 62, ("1.16", "1.27"): 252}, WEB_WORDS
WEB_END_1_2_12 = web_ends("1.2", "1.12")
assert WEB_END_1_2_12 == [(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12)], WEB_END_1_2_12
WEB_END_2_14_26 = web_ends("2.14", "2.26")
assert WEB_END_2_14_26 == [(2, 14), (2, 16), (2, 17), (2, 18), (2, 19), (2, 20), (2, 21), (2, 22), (2, 23), (2, 24), (2, 25), (2, 26)], WEB_END_2_14_26
assert ends(WEB, "1.9", ";") and ends(WEB, "1.19", ";") and ends(WEB, "1.23", ";") and ends(WEB, "2.3", "”")

# ---- WEB paragraph starts (PARA) and marks standing inside a verse (MID) ----
PARA, MID = set(), set(); ch = None; flag = False; cur = None
for line in (SRC / "Jas_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ JAMES (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        cur = (ch, int(m.group(1)))
        if flag: PARA.add(cur); flag = False
    elif line.strip() and flag:
        MID.add(cur); flag = False
PARA_W1 = sorted(k for k in PARA if k <= (3, 1))
assert PARA_W1 == [(1, 1), (1, 2), (1, 5), (1, 9), (1, 12), (1, 13), (1, 19), (1, 22), (1, 26), (2, 1), (2, 8), (2, 14), (2, 19), (3, 1)], PARA_W1
MID_W1 = sorted(k for k in MID if k <= (3, 1)); assert MID_W1 == [], MID_W1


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
    raw = J()
    if kk == k and sn[lo:hi + 1] == want and not any(c in raw for c in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[kk]
    c, v = kk
    return f"rp:Jas.{r} {sl(RP, r, a, b)} against sbl:Jas.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP 1:1-2:26') searched only those verses, and"
              " 'in RP James' means all 108 verses; a list with a verse twice shows its count, e.g. 1:13 (4); WEB word counts are"
              " whitespace tokens of Jas_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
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
              + (", ".join(f"Jas.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Jas_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and the verse after the end "
              f"{'is' if nxt in PARA else 'is not'} one; WEB paragraph marks standing inside a verse of the span (MEASURED): {vl([k for k in ks if k in MID])} (rows end only at verse ends, so no such mark can be a seam); no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Jas.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Jas", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Jas.{a}-Jas.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Address, 1:1)"
P2 = "P02 (Trials, wisdom, the lowly and the rich, 1:2-11)"
P3 = "P03 (Testing and temptation, every good gift, 1:12-18)"
P4 = "P04 (Hearing and doing, 1:19-27)"
P5 = "P05 (Partiality, 2:1-13)"
P6 = "P06 (Faith and works, 2:14-26)"
W = lambda a, b: f"web:Jas.{a}-Jas.{b}"
WW = WEB_WORDS

# ================= W1-1  1:1 =================
emit(("1.1", "1.1"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,6)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.1',7,13)} and the one-word greeting {q('1.1',14,14)} (EXTRACTED): sender, addressee and greeting in one verbless prescript (INFERRED). Close near: the greeting infinitive ends the verse {endm('1.1')} (MEASURED). Close far: {q('1.2',0,4)} (EXTRACTED): a second-person plural imperative with the vocative opens the body (INFERRED as mood; {ADMOU_W1}, MEASURED, so the vocative recurs at the openings the writer uses later). Close seam grade A: near face A (the prescript formula is complete and closed by a full stop in both editions, MEASURED and INFERRED); far face A (imperative and vocative begin the first exhortation, EXTRACTED and INFERRED). Hard seam 1:1/2 argued: the greeting and 'joy' share a stem across the seam ({CHAR}, MEASURED); this is the catchword the strategy names, and a catchword alone does not join two units (strategy form note), so the writer notes it and does not read it as a tie (INFERRED).""",
[f"{W('1.1','1.1')} James, servant of God and of the Lord Jesus Christ, to the twelve tribes in the Dispersion: greetings",
 f"{q('1.1',0,6)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',14,14)} [WARRANT-close:near] greeting, full stop in both editions",
 f"{q('1.2',0,4)} [WARRANT-close:far] imperative with vocative opens the body"],
f"""Join the prescript to the first exhortation, on the catchword between the greeting and 'joy' ({CHAR}, MEASURED), giving 1:1-12 ({WW[('1.1','1.1')] + WW[('1.2','1.12')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 1:1 with a full stop (MEASURED); the prescript is a closed formula with no finite verb (INFERRED); 1:2 opens on an imperative with the vocative (EXTRACTED), the vocative the letter repeats ({ADMOU_W1}, MEASURED); and a catchword alone does not join units (strategy form note). No other rival is live.""",
"Epistolary prescript (sender, addressees, greeting)", "prescript", P1, "high",
f"""Sender named as slave of God and of the Lord Jesus Christ; addressees the twelve tribes in the dispersion; the greeting is the bare infinitive (EXTRACTED for the words). The row is short (see the WEB word count) because the prescript is a one-verse formula; length never licenses a seam or a merge. Witness pair: the staged SBLGNT differs here only in punctuation and capitalisation (MEASURED: the word forms collate once accents, case and punctuation are ignored, and no critical sign stands in the verse).""")

# ================= W1-2  1:2-12 =================
emit(("1.2", "1.12"),
f"""Onset near: {q('1.2',0,4)}, {q('1.2',5,8)} (EXTRACTED). Onset far: the greeting {q('1.1',14,14)}, full stop (EXTRACTED and MEASURED). Onset seam grade A (see W1-1). Inside: the trial chain {q('1.3',0,8)}, {q('1.4',0,5)}, {q('1.4',6,13)} (EXTRACTED): trials, testing, endurance, completeness. Then {q('1.5',0,5)}, {q('1.5',6,10)} (EXTRACTED): the lack of 1:4 becomes the lack of wisdom ({LEIP}, MEASURED; the link is INFERRED), and the request is qualified, {q('1.6',0,5)} (EXTRACTED), with the doubter's portrait in 1:6-8 closed by {q('1.8',0,7)} (EXTRACTED). Then {q('1.9',0,9)} and {q('1.10',0,6)}, {q('1.10',7,11)} (EXTRACTED): the lowly and the rich, closed by {q('1.11',23,31)} (EXTRACTED). The third-person imperatives of 1:5, 1:6 and 1:9 each stand in a sentence that carries the particle de in its first two words (EXTRACTED: {q('1.5',0,1)}, {q('1.6',0,1)}, {q('1.9',0,1)}), so 1:5-11 runs as one chain of commands linked to the trial opening (INFERRED). Close near: the beatitude {q('1.12',0,4)}, {q('1.12',5,12)}, {q('1.12',13,19)} (EXTRACTED), {endm('1.12')}. It takes up three stems of the opening: {PEIRA}, {HYPOM}, and {DOKIM.only()} (MEASURED), so 1:12 closes an inclusio with 1:2-4 (INFERRED), and a beatitude is a closing device in this letter ({MAKAR}, MEASURED: 1:25 closes the mirror simile, INFERRED). Close far: {q('1.13',0,2)} {q('1.13',3,6)} (EXTRACTED): an asyndetic prohibition with its quoted excuse turns from trial endured to temptation blamed on God (INFERRED). Close seam grade B: near face A (inclusio and beatitude, with a full stop in both editions, MEASURED and INFERRED); far face B, because the testing stem crosses the seam (1:12 and four times in 1:13, MEASURED in the census above), though 1:13 opens without connective (EXTRACTED). Hard seam 1:11/12 argued: not taken, because 1:12 is the inclusio's close (above) and opens without connective (EXTRACTED), so it leans back to 1:2-4 rather than forward. Hard seam 1:8/9 argued: not taken (see the rejected alternatives).""",
[f"{W('1.2','1.12')} count it joy when you meet trials, since testing of faith produces endurance; let endurance be complete, lacking nothing; whoever lacks wisdom, ask God in faith without doubting, the doubter is double-minded; let the lowly brother boast in his exaltation and the rich in his humiliation, for the rich fades like a flower; blessed is the one who endures trial, for once approved he will receive the crown of life",
 f"{q('1.2',0,4)} [WARRANT-onset:near] imperative with vocative opens the body",
 f"{q('1.1',14,14)} [WARRANT-onset:far] greeting, full stop",
 f"{q('1.5',0,5)} the lack of 1:4 taken up, inside the row (WEB paragraph at 1:5 not followed)",
 f"{q('1.9',0,9)} third-person imperative with de, inside the row (WEB paragraph at 1:9 not followed)",
 f"{q('1.12',0,4)} [WARRANT-close:near] beatitude closes the inclusio with 1:2-4, full stop",
 f"{q('1.13',0,2)} [WARRANT-close:far] asyndetic prohibition with a quoted excuse"],
f"""End the row at 1:11 and start the next at the beatitude, as the strategy's orientation P02/P03 has it (1:2-11, {WW[('1.2','1.11')]} WEB words; 1:12-18, {WW[('1.12','1.18')]} WEB words; MEASURED): 1:11 closes the simile with {lab(('ουτωσ','και'),'phrase')} ({HOUTOS}, MEASURED; the same phrase closes 2:17 and 2:26, INFERRED as a closing device), 1:12 opens asyndetically (EXTRACTED), and its testing word leads into 1:13 (MEASURED above). This rival is live. Not taken (MEASURED and INFERRED): 1:12 shares three stems with 1:2-4, and {DOKIM.only()} (MEASURED), so 1:12 is the end of the frame rather than the start of a new unit (INFERRED). Second rival: cut at 1:8/9, giving 1:2-8 ({WW[('1.2','1.8')]} WEB words) and 1:9-12 ({WW[('1.9','1.12')]} WEB words) (MEASURED), since 1:8 closes the doubter's portrait with a full stop in both editions and 1:9 brings new participants ({TAPEIN}, MEASURED; {PLOUS}, MEASURED); not taken, because 1:9 opens on de with the same third-person imperative form as 1:5 and 1:6 (EXTRACTED; mood INFERRED) and has no vocative or other onset device (EXTRACTED), which the strategy's form note grades as a weak seam. Third rival: cut at 1:4/5 on the WEB paragraph start, giving 1:2-4 ({WW[('1.2','1.4')]} WEB words, MEASURED); not taken, because 1:5 opens on 'if ... de' and its verb takes up 'lacking' of 1:4 ({LEIP}, MEASURED; the tie is INFERRED). The row is above the band ({WW[('1.2','1.12')]} WEB words, MEASURED); length never licenses a seam. The live rival at 1:11/12 and the weak 1:8/9 are the reason for the medium_low rating.""",
"Epistolary paraenesis: trials and endurance, wisdom asked in faith, the lowly and the rich, framed by a beatitude", "exhortation", P2, "medium_low",
f"""Joy in trials; the testing of faith works endurance; endurance perfect and entire; ask God who gives generously; the doubter like a wave of the sea, double-minded and unstable; the lowly brother and the rich; the flower of the grass withered by the sun; the crown of life promised to those who love him (EXTRACTED for the words). {AITE} (MEASURED): asking stands at 1:5-6 only in W1. {ANTHOS.only()} (MEASURED). {DIPSY} (MEASURED). {STEPH.only()} (MEASURED). {EPANG} (MEASURED): 'promised to those who love him' returns at 2:5 (INFERRED as an echo). The parent for 1:12 is P02/P03 in the strategy's orientation; the writer places 1:12 at the close of the trial unit (see the rationale). WEB ends 1:9 with a semicolon (MEASURED), so no seam can stand at 1:9. Witness pair: in 1:12 the staged SBLGNT lacks 'the Lord' under a critical sign and spells 'will receive' differently (EXTRACTED; see the disclosures below); in 1:5 it carries a critical sign at a place no quotation in this row touches (MEASURED; listed below as a bare location); no seam rests on these words.""")

# ================= W1-3  1:13-18 =================
emit(("1.13", "1.18"),
f"""Onset near: {q('1.13',0,2)} {q('1.13',3,6)} (EXTRACTED): the prohibition and the excuse it forbids stand together (direct speech kept with its introduction). Onset far: {q('1.12',13,19)}, full stop (EXTRACTED and MEASURED). Onset seam grade B (see W1-2). Inside: the ground {q('1.13',7,12)}, {q('1.13',13,16)} (EXTRACTED); then {q('1.14',0,2)}, {q('1.14',3,9)} (EXTRACTED) and the birth chain {q('1.15',0,5)}, {q('1.15',6,11)} (EXTRACTED). Then {q('1.16',0,4)} (EXTRACTED): the vocative stands inside the row because the warning introduces the counter-statement of 1:17 (INFERRED), {q('1.17',0,8)}, {q('1.17',9,14)} (EXTRACTED). Close near: {q('1.18',0,4)}, {q('1.18',5,13)} (EXTRACTED), {endm('1.18')}: God's birth-giving by the word answers desire's birth-giving of death ({APOKY.only()}, MEASURED; the antithesis is INFERRED), closing the argument that God tempts no one and gives good (INFERRED). RP full stops in 1:13-18 stand at {vl(RP_ST_1_13_18)} only; in the staged SBLGNT at {vl(SBL_ST_1_13_18)} only (MEASURED). Close far: {q('1.19',0,3)}, {q('1.19',4,17)} (EXTRACTED): vocative and imperative open the triad of hearing, speaking and anger. Close seam grade B: near face A (the antithesis closes and both editions set a full stop, MEASURED and INFERRED); far face B, because RP opens 1:19 on the inferential 'so then' (EXTRACTED; {lab(('ωστε',),'eq')} at 1:19 only in RP James, MEASURED: {C(('ωστε',), mode='eq').only()}) and the word stem crosses the seam ({LOGOS}, MEASURED). Hard seam 1:18/19 argued: taken, because the triad of 1:19 announces the topics 1:19-27 work out (see W1-4), while 1:13-18 never uses the hearing or speaking stems ({AKOU}; {LAL}; MEASURED).""",
[f"{W('1.13','1.18')} let no one tempted say he is tempted by God; God tempts no one; each is tempted by his own desire, which conceives sin, and sin brings forth death; do not be deceived; every good gift is from above, from the Father of lights; by his will he brought us forth by the word of truth, a kind of first fruits",
 f"{q('1.13',0,2)} [WARRANT-onset:near] asyndetic prohibition with its quoted excuse",
 f"{q('1.12',13,19)} [WARRANT-onset:far] beatitude closed, full stop",
 f"{q('1.16',0,4)} vocative warning, inside the row (introduces 1:17)",
 f"{q('1.18',0,4)} [WARRANT-close:near] birth by the word of truth, full stop",
 f"{q('1.19',0,3)} [WARRANT-close:far] 'so then' with vocative opens the hearing-speaking triad (points back in RP)"],
f"""Carry the row through 1:21, so that RP's 'so then' of 1:19 and the implanted word of 1:21 stay with the word of truth of 1:18, giving 1:13-21 ({WW[('1.13','1.21')]} WEB words) and 1:22-27 ({WW[('1.22','1.27')]} WEB words) (MEASURED). This rival is live: {LOGOS} (MEASURED). Not taken (MEASURED and INFERRED): the vocative and the imperative of 1:19 head a new triad whose terms run on to 1:26 ({AKOU}; {AKROAT}; {LAL}; {GLOSS}; {ORG.only()}; MEASURED), and 1:21 opens on 'therefore' drawing from 1:19-20 (EXTRACTED: {q('1.21',0,0)}; INFERRED as the antecedent), so 1:21/22 would cut a chain. The staged SBLGNT reads an imperative 'know' with a full stop after the vocative at 1:19 (EXTRACTED; see the disclosures in W1-4); under method §7 the argument runs on RP and the rival is not rejected on the SBLGNT word. Second rival: cut at 1:15/16 at the vocative, giving 1:13-15 ({WW[('1.13','1.15')]} WEB words, MEASURED); not taken, because 1:16 warns against the error that 1:17-18 refute (INFERRED) and the birth stems tie 1:15 to 1:18 across that cut ({APOKY.only()}, MEASURED). The onset that leans on 1:12 and the live 1:18/19 rival are the reason for the medium_low rating.""",
"Epistolary paraenesis: the source of temptation and of every good gift", "exhortation", P3, "medium_low",
f"""Let no one being tempted say 'I am tempted by God'; God cannot be tempted by evil and tempts no one; each is tempted, dragged and enticed by his own desire; desire conceives and bears sin, sin full-grown brings forth death; every good giving and perfect gift is from above; the Father of lights, with whom is no variation or shadow of turning; brought us forth by the word of truth, first fruits of his creatures (EXTRACTED for the words). {PEIRA} (MEASURED). {ADMOU} (MEASURED): of the vocatives in W1, those of 1:16 and 2:5 stand inside rows; at 1:16 it introduces a warning that 1:17-18 answer, not a new topic (INFERRED). RP ends 1:13 with a raised point where the staged SBLGNT sets a full stop, and RP ends 1:14 with a full stop where the staged SBLGNT sets a raised point (MEASURED); no seam stands at either. Witness pair: the collation below lists every quoted place where the staged SBLGNT differs; no seam rests on these words.""")

# ================= W1-4  1:19-27 =================
emit(("1.19", "1.27"),
f"""Onset near: {q('1.19',0,3)}, {q('1.19',4,17)} (EXTRACTED): a vocative and a third-person imperative (mood INFERRED) set the triad swift to hear, slow to speak, slow to anger. Onset far: {q('1.18',0,4)}, full stop (EXTRACTED and MEASURED). Onset seam grade B (see W1-3): RP's 'so then' points back (EXTRACTED), and the staged SBLGNT reads 'know' instead under a critical sign (EXTRACTED; see the disclosures below). Inside: anger is grounded, {q('1.20',0,6)} (EXTRACTED; {ORG.only()}, MEASURED); {q('1.21',0,6)}, {q('1.21',7,12)} (EXTRACTED) draws the consequence; {q('1.22',0,3)}, {q('1.22',4,7)} (EXTRACTED) turns 'hear' into hearers and doers ({AKROAT.only()}; {POIET}; MEASURED); the mirror simile {q('1.23',0,8)}, {q('1.23',9,12)} (EXTRACTED) runs to the beatitude {q('1.25',19,25)} (EXTRACTED). Then {q('1.26',0,6)}, {q('1.26',7,10)} (EXTRACTED): the bridled tongue takes up 'slow to speak' of 1:19 ({LAL}; {GLOSS}; MEASURED; the tie is INFERRED), and the definition {q('1.27',0,9)}, {q('1.27',10,17)}, {q('1.27',18,23)} (EXTRACTED) answers the false religion of 1:26 ({THRESK.only()}, MEASURED). RP full stops in 1:19-27 stand at {vl(RP_ST_1_19_27)} (MEASURED). Close near: 1:27 ends the definition {endm('1.27')}: pure religion as visiting orphans and widows and keeping unstained from the world (INFERRED as the doing that the hearer must add). Close far: {q('2.1',0,1)}, {q('2.1',2,7)} (EXTRACTED): vocative and prohibition open the partiality unit; {PROSOP.only()} (MEASURED), so its topic word is new at 2:1. Close seam grade A: near face A (the definition closes the doing theme with a full stop in both editions, MEASURED and INFERRED); far face A (vocative, prohibition and a new topic word, EXTRACTED and MEASURED). Hard seam 1:27/2:1 argued: the world and the poor tie 1:27 to 2:5 ({KOSM}, MEASURED; orphans and widows beside the poor man is INFERRED), a link of theme across a seam, which does not join two units (strategy form note).""",
[f"{W('1.19','1.27')} so, my beloved brothers, be swift to hear, slow to speak, slow to anger; anger does not produce God's righteousness; put away filth and receive the implanted word; be doers of the word and not hearers only; the hearer is like a man who looks at his face in a mirror and forgets; the one who looks into the perfect law of freedom and continues will be blessed in his doing; religion that does not bridle the tongue is worthless; pure religion is to visit orphans and widows and keep oneself unstained by the world",
 f"{q('1.19',0,3)} [WARRANT-onset:near] vocative opens the hearing-speaking triad (RP 'so then' points back)",
 f"{q('1.18',0,4)} [WARRANT-onset:far] birth by the word of truth, full stop",
 f"{q('1.22',0,3)} doers of the word, inside the row (WEB paragraph at 1:22 not followed)",
 f"{q('1.25',19,25)} beatitude closes the mirror simile, inside the row",
 f"{q('1.26',0,6)} religion and the tongue, inside the row (WEB paragraph at 1:26 not followed)",
 f"{q('1.27',18,23)} [WARRANT-close:near] unstained from the world, full stop",
 f"{q('2.1',0,1)} [WARRANT-close:far] vocative and prohibition open the partiality unit"],
f"""Cut at 1:25/26, giving 1:19-25 ({WW[('1.19','1.25')]} WEB words) and 1:26-27 ({WW[('1.26','1.27')]} WEB words) (MEASURED): 1:25 closes the mirror simile with a beatitude, a closing device this writer uses at 1:12 ({MAKAR}, MEASURED), and 1:26 opens without connective on a new word group ({THRESK.only()}, MEASURED) with a WEB paragraph start (MEASURED, orientation only). This rival is live. Not taken (MEASURED and INFERRED): 1:26 measures religion by the bridled tongue, which answers 'slow to speak' of 1:19 ({LAL}; {GLOSS}; MEASURED), and 1:27 defines religion as doing, which answers hearers and doers ({AKROAT.only()}, MEASURED); so 1:26-27 apply the triad and close the frame begun at 1:19 (INFERRED), unlike 1:12, where three stems of the opening return. Second rival: cut at 1:21/22 on the WEB paragraph start; not taken, because 1:22 opens on de and the word stem ties 1:21 to 1:22 ({LOGOS}, MEASURED). Third rival: join 1:19-21 to the row before (argued in W1-3). The row is above the band ({WW[('1.19','1.27')]} WEB words, MEASURED); length never licenses a seam. The onset that points back in RP and the live 1:25/26 rival are the reason for the medium_low rating.""",
"Epistolary paraenesis: hearing and doing the word, with a mirror simile and a definition of pure religion", "exhortation", P4, "medium_low",
f"""Swift to hear, slow to speak, slow to anger; man's anger does not work God's righteousness; put off filthiness and excess of wickedness; receive in meekness the implanted word able to save; doers of the word and not hearers only, deceiving yourselves; the man beholding his natural face in a mirror; the perfect law of liberty; blessed in his doing; bridling the tongue; religion pure and undefiled before God and the Father; orphans and widows in their affliction; unspotted from the world (EXTRACTED for the words). {NOM} (MEASURED): the law of liberty of 1:25 returns in 2:12 (INFERRED as an echo across rows). WEB ends 1:19 and 1:23 with semicolons (MEASURED), so no seam can stand at either. Witness pair: at 1:19 the staged SBLGNT reads 'know' for RP's 'so then' and adds de after the imperative, under critical signs; 1:20, 1:22, 1:26 and 1:27 carry further signs where this row quotes (EXTRACTED; see the disclosures below), and 1:25 carries a sign at a place no quotation in this row touches (MEASURED; listed below as a bare location); the 1:18/19 seam is argued on RP (method §7), and no seam rests on an SBLGNT word.""")

# ================= W1-5  2:1-7 =================
emit(("2.1", "2.7"),
f"""Onset near: {q('2.1',0,1)}, {q('2.1',2,14)} (EXTRACTED): vocative and prohibition. Onset far: {q('1.27',18,23)}, full stop (EXTRACTED and MEASURED). Onset seam grade A (see W1-4). Inside: 2:2 grounds the prohibition with a case, {q('2.2',0,8)}, {q('2.2',12,18)} (EXTRACTED), and the case runs on through the two speeches of 2:3, {q('2.3',9,15)}, {q('2.3',16,29)} (EXTRACTED; each speech kept with its introduction), to the question {q('2.4',0,9)} (EXTRACTED). RP ends 2:2 with a comma and 2:3 with a raised point (MEASURED), so 2:2-4 is one conditional period ending on a question (INFERRED). Then {q('2.5',0,3)}. {q('2.5',4,14)} (EXTRACTED): a second vocative opens three questions on the poor and the rich, {q('2.6',5,9)} and {q('2.7',0,9)} (EXTRACTED), with the charge {q('2.6',0,4)} (EXTRACTED) between them. {PTOCH.only()} (MEASURED): the poor man of the case is answered by the poor God chose (INFERRED). RP question marks in 2:1-7 stand at {vl(RP_QM_2_1_7)} (MEASURED). Close near: the last question ends 2:7 {endm('2.7')}: the rich blaspheme the name called over you (INFERRED as the climax of the three questions). Close far: {q('2.8',0,7)}, {q('2.8',8,13)}, {q('2.8',14,15)} (EXTRACTED): the argument from the royal law, with its citation kept whole with its introduction. Close seam grade B: near face A (the series of questions closes with a question mark in both editions, MEASURED and INFERRED); far face B, because 2:8 opens on mentoi 'however' (EXTRACTED), which answers 2:1-7, and the partiality stem crosses the seam ({PROSOP.only()}, MEASURED).""",
[f"{W('2.1','2.7')} my brothers, do not hold the faith of our glorious Lord with partiality; if a rich man in fine clothing and a poor man in filthy clothing come in, and you seat the one and tell the other to stand, have you not become judges with evil thoughts; listen: did not God choose the poor to be rich in faith; you dishonoured the poor; do not the rich oppress you and blaspheme the honourable name",
 f"{q('2.1',0,1)} [WARRANT-onset:near] vocative and prohibition",
 f"{q('1.27',18,23)} [WARRANT-onset:far] pure religion defined, full stop",
 f"{q('2.3',9,15)} speech kept with its introduction, inside the row",
 f"{q('2.5',0,3)} second vocative, inside the row",
 f"{q('2.7',0,9)} [WARRANT-close:near] last of three questions, question mark in both editions",
 f"{q('2.8',0,7)} [WARRANT-close:far] 'however' turns to the royal law and its citation"],
f"""One row for the whole partiality unit 2:1-13 ({WW[('2.1','2.13')]} WEB words, MEASURED), the strategy's P05, framed by the partiality stem ({PROSOP.only()}, MEASURED). This rival is live. Not taken (MEASURED and INFERRED): 2:1-7 is case and questions, and 2:8 turns on 'however' to an argument from the law that the case did not use: the {lab(('νομ',))} stands nowhere in {NOM_2_1_7.where()} (MEASURED), against {NOM_2_8_13} (MEASURED), so the two halves are two movements with distinct means of argument (INFERRED), and the closing question of 2:7 has both editions' question mark (MEASURED); size is no part of this answer. Second rival: cut at 2:4/5 at the second vocative, giving 2:1-4 and 2:5-7; not taken, because 2:5-7 answer the case of 2:2-4 with the poor word running across ({PTOCH.only()}, MEASURED; the answer is INFERRED). The live whole-unit rival keeps the row at medium_low (as row W1-6, which shares the 2:7/8 seam; review change).""",
"Epistolary paraenesis with an illustrative case and rhetorical questions: partiality in the assembly", "exhortation", P5, "medium_low",
f"""Do not hold the faith with acts of partiality; a man with gold rings in bright clothing; a poor man in filthy clothing; sit here well, stand there, sit under my footstool; judges with evil reasonings; listen, my beloved brothers; the poor of the world rich in faith and heirs of the kingdom; you dishonoured the poor; the rich oppress you and drag you to courts; they blaspheme the good name (EXTRACTED for the words). {PLOUS} (MEASURED): the rich of 1:10-11 return at 2:5-6 (INFERRED). {KOSM} (MEASURED). WEB 2:3 ends on a closing quotation mark with no sentence mark (MEASURED), so no seam can stand at 2:3. The {lab(('προσωπολ',))} counts identically in the staged SBLGNT ({PROSOP_S}, MEASURED), though the spelling differs (see the disclosures below). Witness pair: the staged SBLGNT sets a question mark at 2:1 where RP sets a full stop, and carries critical signs at 2:2, 2:3, 2:4 and 2:5 (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-6  2:8-13 =================
emit(("2.8", "2.13"),
f"""Onset near: {q('2.8',0,7)}, {q('2.8',8,13)}, {q('2.8',14,15)} (EXTRACTED): the royal law and its citation, which stays with 'according to the Scripture' that introduces it. Onset far: {q('2.7',0,9)}, question mark (EXTRACTED and MEASURED). Onset seam grade B (see W1-5): 'however' points back (EXTRACTED; INFERRED as its reach). Inside: {q('2.9',0,4)}, {q('2.9',5,10)} (EXTRACTED) names partiality as transgression; {q('2.10',0,12)} (EXTRACTED) grounds it; {q('2.11',0,8)} (EXTRACTED: the two commandments stand with 'he who said ... said also'), {q('2.11',9,17)} (EXTRACTED). Then {q('2.12',0,4)}, {q('2.12',5,9)} (EXTRACTED): an asyndetic double command draws the conclusion under the law of liberty (INFERRED). Close near: {q('2.13',0,7)}, {q('2.13',8,10)} (EXTRACTED), {endm('2.13')}: a ground and a maxim close the unit ({ELEOS}, MEASURED: mercy stands three times in 2:13 and nowhere else in W1, INFERRED as a closing cluster). RP full stops in 2:8-13 stand at {vl(RP_ST_2_8_13)} (MEASURED). Close far: {q('2.14',0,4)}, {q('2.14',5,13)}, {q('2.14',14,19)} (EXTRACTED): vocative and question open the faith-and-works unit. Close seam grade A: near face A (the maxim closes, with a full stop in both editions, MEASURED and INFERRED); far face A (vocative, rhetorical question and a new topic pair faith and works, EXTRACTED; {OPHEL.only()}, MEASURED, frames 2:14-16). Hard seam 2:13/14 argued: doing mercy (2:13) and having works (2:14) is a link of theme across the seam (INFERRED), which does not join two units.""",
[f"{W('2.8','2.13')} if you fulfil the royal law, love your neighbour as yourself, you do well; if you show partiality you sin and are convicted by the law; whoever keeps the whole law and stumbles in one point is guilty of all; he who said do not commit adultery said also do not murder; so speak and so act as those to be judged by the law of freedom; judgment is without mercy to the merciless; mercy triumphs over judgment",
 f"{q('2.8',0,7)} [WARRANT-onset:near] 'however' with the royal law; citation kept with its introduction",
 f"{q('2.7',0,9)} [WARRANT-onset:far] last of three questions, question mark",
 f"{q('2.11',0,8)} two commandments kept with their introduction, inside the row",
 f"{q('2.13',8,10)} [WARRANT-close:near] maxim, full stop",
 f"{q('2.14',0,4)} [WARRANT-close:far] vocative and question open faith and works"],
f"""One row for 2:1-13 (argued and not taken in W1-5; it stays live, {WW[('2.1','2.13')]} WEB words, MEASURED). Second rival: cut at 2:11/12, giving 2:8-11 and 2:12-13; not taken, because 2:12 opens without connective on a conclusion drawn from the law argument ({q('2.12',0,0)}, EXTRACTED; INFERRED as conclusion) and its 'law of freedom' answers the law of 2:8-11 ({NOM}, MEASURED), while 2:13 grounds 2:12 with 'for' (EXTRACTED). Third rival: join 2:12-13 to the faith-and-works unit as its preface; not taken, because 2:14 opens with a vocative and a question of its own (EXTRACTED) and 2:13 ends on a maxim with a full stop in both editions (MEASURED). The onset that points back and the live whole-unit rival are the reason for the medium_low rating.""",
"Epistolary argument from the law, with Scripture citations, closing on a maxim", "argument", P5, "medium_low",
f"""The royal law according to the Scripture; love your neighbour as yourself; partiality is sin, convicted by the law as transgressors; keep the whole law, stumble in one, guilty of all; do not commit adultery, do not murder; speak and act as those to be judged by the law of liberty; judgment without mercy; mercy boasts over judgment (EXTRACTED for the words). {GRAPH} (MEASURED): Scripture is named at 2:8 and 2:23 in W1, each time with its citation inside the same row (INFERRED). Witness pair: the staged SBLGNT spells the partiality verb differently in 2:9, reads other verb forms under critical signs in 2:10 and 2:11, and reads a different form of 'mercy' at 2:13 under a critical sign (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-7  2:14-17 =================
emit(("2.14", "2.17"),
f"""Onset near: {q('2.14',0,4)}, {q('2.14',5,13)}, {q('2.14',14,19)} (EXTRACTED). Onset far: {q('2.13',8,10)}, full stop (EXTRACTED and MEASURED). Onset seam grade A (see W1-6). Inside: the case {q('2.15',0,12)} (EXTRACTED) runs on, RP ending 2:15 with a comma (MEASURED), into {q('2.16',0,5)}, {q('2.16',6,11)} (EXTRACTED; the speech kept with its introduction), and the question returns, {q('2.16',20,22)} (EXTRACTED; {OPHEL.only()}, MEASURED: the opening question closes the case, INFERRED as inclusio). Close near: {q('2.17',0,11)} (EXTRACTED), {endm('2.17')}: the application of the case with {lab(('ουτωσ','και'),'phrase')} ({HOUTOS}, MEASURED; the same phrase closes the simile at 1:11 and the unit at 2:26, INFERRED as a closing device). RP full stops in 2:14-17 stand at {vl(RP_ST_2_14_17)} only, and question marks at {vl(RP_QM_2_14_17)} (MEASURED). Close far: {q('2.18',0,2)}, {q('2.18',3,8)} (EXTRACTED): the objector's formula opens a dialogue, with the objection kept with its introduction. Close seam grade B: near face A (the 'so also' application closes the case with a full stop in both editions, MEASURED and INFERRED); far face B, because 2:18 opens on 'but' answering 2:17 (EXTRACTED; INFERRED as its reach) and faith, works and 'dead' run on ({NEKR}, MEASURED).""",
[f"{W('2.14','2.17')} what use is it if someone says he has faith but has no works; can that faith save him; if a brother or sister lacks clothing and food and one of you says go in peace, be warmed and filled, but gives nothing, what use is it; so faith without works is dead by itself",
 f"{q('2.14',0,4)} [WARRANT-onset:near] vocative and question open faith and works",
 f"{q('2.13',8,10)} [WARRANT-onset:far] maxim, full stop",
 f"{q('2.16',0,5)} speech kept with its introduction, inside the row",
 f"{q('2.17',0,11)} [WARRANT-close:near] 'so also' applies the case, full stop",
 f"{q('2.18',0,2)} [WARRANT-close:far] objector formula opens a dialogue"],
f"""One row for the whole faith-and-works unit 2:14-26 ({WW[('2.14','2.26')]} WEB words, MEASURED), the strategy's P06: the thesis that faith without works is dead stands at 2:17, 2:20 and 2:26 ({NEKR}, MEASURED), so the refrain frames the whole (INFERRED). This rival is live. Not taken (MEASURED and INFERRED): 2:14-17 is a complete case framed by its opening question ({OPHEL.only()}, MEASURED) and applied with 'so also' (EXTRACTED), and 2:18 changes the mode from case to dialogue with an imagined objector (EXTRACTED: {q('2.18',0,2)}; INFERRED as diatribe), so the refrain marks the end of each movement rather than tying them into one (INFERRED); size is no part of this answer. Second rival: carry the row through 2:18 and start the next at 2:19, as the WEB paragraph start at 2:19 would suggest (2:14-18, {WW[('2.14','2.18')]} WEB words; 2:19-26, {WW[('2.19','2.26')]} WEB words; MEASURED); not taken, because 2:19 answers the objector in the second person singular ({SY}, MEASURED; the address is INFERRED), so a cut at 2:18/19 would part the objection from its answer, and the WEB paragraph is orientation only. The live whole-unit rival and the onset of 2:18 that answers this row are the reason for the medium_low rating.""",
"Epistolary diatribe: a case of empty words to the needy, applied to faith without works", "argument", P6, "medium_low",
f"""What profit; faith claimed without works; can faith save him; a brother or sister naked and lacking daily food; go in peace, be warmed and filled; not giving what the body needs; faith without works is dead in itself (EXTRACTED for the words). {LEIP} (MEASURED): 'lacking' of 2:15 echoes 1:4-5 (INFERRED). Faith and works in 2:14-26: {lab(('πιστ',))} {len(PIST_2.hits)} times and {lab(('εργ',))} {len(ERG_2.hits)} times in RP 2:14-26 (MEASURED; place lists: {vl(PIST_2.hits)}; {vl(ERG_2.hits)}). WEB 2:15 ends with a comma (MEASURED), so no seam can stand at 2:15. Witness pair: the staged SBLGNT lacks the article before 'profit' at 2:14 and 2:16 under critical signs, carries signs at 2:15, and orders 'has works' differently at 2:17 under critical signs (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-8  2:18-26 =================
emit(("2.18", "2.26"),
f"""Onset near: {q('2.18',0,2)}, {q('2.18',3,8)} (EXTRACTED): the objector's formula and objection stand together; the reply {q('2.18',9,17)}, {q('2.18',18,27)} (EXTRACTED) follows in the same verse. Where the objector's words end is an editorial judgement: RP sets a raised point and the staged SBLGNT a full stop after the same word 'I have' (MEASURED); either way the whole exchange stands inside this row, so no seam depends on it (INFERRED). Onset far: {q('2.17',0,11)}, full stop (EXTRACTED and MEASURED). Onset seam grade B (see W1-7). Inside: {q('2.19',0,6)}, {q('2.19',7,8)}, {q('2.19',9,14)} (EXTRACTED) answers the objector in the second person singular ({SY}, MEASURED); {q('2.20',0,5)}, {q('2.20',6,13)} (EXTRACTED) keeps the same addressee with a vocative and restates the thesis; then the two proofs, Abraham {q('2.21',0,7)} (EXTRACTED) with the Scripture fulfilled, {q('2.23',0,15)} (EXTRACTED: the citation stays with 'the Scripture saying' that introduces it), the conclusion {q('2.24',0,11)} (EXTRACTED), and Rahab {q('2.25',0,9)} (EXTRACTED). RP full stops in 2:18-26 stand at {vl(RP_ST_2_18_26)} (MEASURED). Close near: {q('2.26',0,16)} (EXTRACTED), {endm('2.26')}: a simile closed with {lab(('ουτωσ','και'),'phrase')} ({HOUTOS}, MEASURED) restates the thesis a third time ({NEKR}, MEASURED; INFERRED as the closing refrain). Close far: {q('3.1',0,5)}, {q('3.1',6,10)} (EXTRACTED): vocative and prohibition open the teachers-and-tongue unit; {DIDASK.only()} (MEASURED), so its topic word is new at 3:1. Close seam grade A: near face A (the refrain closes in a simile, with a full stop in both editions, MEASURED and INFERRED); far face A (vocative, prohibition and a new topic word, EXTRACTED and MEASURED). Hard seam 2:26/3:1 argued: taken; this is also the W1/W2 cut set by the strategy at a parent seam, and W2 grades it from its own side.""",
[f"{W('2.18','2.26')} someone will say you have faith and I have works; show me your faith without works and I will show you my faith by my works; you believe God is one, the demons also believe and shudder; do you want to know that faith without works is dead; Abraham was justified by works when he offered Isaac; faith worked with his works; the Scripture was fulfilled, Abraham believed God and it was counted to him as righteousness, and he was called God's friend; a man is justified by works and not by faith only; Rahab likewise; as the body without the spirit is dead, so faith without works is dead",
 f"{q('2.18',0,2)} [WARRANT-onset:near] objector formula; objection kept with its introduction",
 f"{q('2.17',0,11)} [WARRANT-onset:far] 'so also' application, full stop",
 f"{q('2.20',0,5)} same addressee with vocative, inside the row (no cut at 2:19/20)",
 f"{q('2.23',0,15)} citation kept with its introduction, inside the row",
 f"{q('2.26',0,16)} [WARRANT-close:near] simile and refrain, full stop",
 f"{q('3.1',0,5)} [WARRANT-close:far] vocative and prohibition open the teachers unit"],
f"""Cut at 2:19/20, giving the dialogue 2:14-19 ({WW[('2.14','2.19')]} WEB words) and the scriptural proofs 2:20-26 ({WW[('2.20','2.26')]} WEB words) (MEASURED), since 2:20 restates the thesis as a question and introduces the proofs (INFERRED). Not taken (MEASURED and INFERRED): 2:20 opens on de and addresses with a vocative the same 'you' answered in 2:18-19 ({SY}, MEASURED; the identity of the addressee is INFERRED), so the cut would divide one exchange, and it would also move the 2:17/18 seam that W1-7 argues. Second rival: one row for 2:14-26 (argued in W1-7; it stays live). Third rival: start the row at 2:19 on the WEB paragraph start; not taken (see W1-7: it parts the objection from its answer). The onset that answers the previous row and the live whole-unit rival are the reason for the medium_low rating.""",
"Epistolary diatribe: dialogue with an objector and proofs from Abraham and Rahab", "argument", P6, "medium_low",
f"""You have faith and I have works; show me your faith; God is one; the demons believe and shudder; O empty man; Abraham our father justified by works, offering Isaac on the altar; faith worked with his works and was perfected by works; Abraham believed God and it was reckoned to him for righteousness; called friend of God; justified by works and not by faith only; Rahab the harlot received the messengers and sent them out another way; the body without spirit is dead (EXTRACTED for the words). {GRAPH} (MEASURED). {HOUTOS_S} (MEASURED): the closing phrase counts identically in the staged SBLGNT. The staged SBLGNT ends 2:22 with a comma where RP sets a question mark (MEASURED); the sentence runs on inside the row. Witness pair: the staged SBLGNT carries critical signs at 2:18, 2:19, 2:20, 2:24 and 2:26 (among them 'without' for 'from' in the objector's reply at 2:18, a different order at 2:19, 'useless' for 'dead' at 2:20, and no 'then' at 2:24; EXTRACTED; see the disclosures below); no seam rests on these words.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Jas\.(\d+)\.(\d+)-Jas\.(\d+)\.(\d+)", r["span"])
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
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 26)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:26 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):Jas\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:26 in order; every close ends a WEB sentence and an RP full stop or question mark; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
