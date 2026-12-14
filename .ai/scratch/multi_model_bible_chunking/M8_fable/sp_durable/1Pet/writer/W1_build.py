#!/usr/bin/env python3
"""Writer W1 build: 1 Peter 1:1-2:10 (T748, lean process v1, writer part W1 of 2). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP); every count, and every only/none claim, is computed and asserted here; every stem label in a row is generated
from the exact search key (lab()); every SBLGNT difference inside a quoted RP span is disclosed by collation (disclosure());
a row's stated confidence is generated from its confidence field. Refuses to write on a failed assert.
Template: sp_durable/2Tim/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1Pet_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 105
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
    USED.append((r, a, b)); return f"rp:1Pet.{r} {sl(RP, r, a, b)}"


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
    def __init__(self, keys, a="1.1", b="5.14", mode="starts", wit=None):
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
        r = "RP 1 Peter" if (self.a, self.b) == ("1.1", "5.14") else f"RP {self.a.replace('.', ':')}-{self.b.replace('.', ':')}"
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


B0, B1 = "1.1", "2.10"     # writer part W1
assert rng(B0, B1)[0] == (1, 1) and rng(B0, B1)[-1] == (2, 10) and len(rng(B0, B1)) == 35

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 2), (1, 5), (1, 9), (1, 11), (1, 12), (1, 16), (1, 21), (1, 23), (1, 24), (1, 25), (2, 5), (2, 6),
                    (2, 8), (2, 10)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 2), (1, 5), (1, 7), (1, 9), (1, 12), (1, 13), (1, 16), (1, 21), (1, 25), (2, 3), (2, 6), (2, 8),
                     (2, 10)], SBL_STOPS
RP_QM = [k for k in rng(B0, B1) if QM in RP[k]]; assert RP_QM == []
SBL_QM = [k for k in rng(B0, B1) if QM in SBL[k]]; assert SBL_QM == []
CLOSES = ["1.2", "1.12", "1.21", "1.25", "2.10"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
assert ends(RP, "1.1", ",") and ends(SBL, "1.1", ",") and RP[(1, 2)].split()[13].endswith("·") and SBL[(1, 2)].split()[13].endswith("·")
# the blessing period 1:3-12
RP_ST_1_3_12 = stops(RP, "1.3", "1.12"); assert RP_ST_1_3_12 == [(1, 5), (1, 9), (1, 11), (1, 12)]
SBL_ST_1_3_12 = stops(SBL, "1.3", "1.12"); assert SBL_ST_1_3_12 == [(1, 5), (1, 7), (1, 9), (1, 12)]
assert ends(RP, "1.7", "·") and ends(SBL, "1.7", ".") and ends(RP, "1.10", "·") and ends(SBL, "1.10", ",") and ends(SBL, "1.11", "·")
assert ends(RP, "1.3", ",") and ends(RP, "1.4", ",") and SBL[(1, 4)][-1].isalpha()
REL_ONSETS = {k: first_word(k) for k in [(1, 6), (1, 8), (1, 10), (1, 12)]}
assert REL_ONSETS == {(1, 6): "εν", (1, 8): "ον", (1, 10): "περι", (1, 12): "οισ"}, REL_ONSETS
assert norm(RP[(1, 6)].split()[1]) == "ω" and norm(RP[(1, 10)].split()[1]) == "ησ" and norm(RP[(1, 10)].split()[2]) == "σωτηριασ"
assert norm(RP[(1, 9)].split()[6]) == "σωτηριαν"
assert first_word((1, 3)) == "ευλογητοσ" and first_word((1, 13)) == "διο" and first_word((1, 17)) == "και" and first_word((2, 1)) == "αποθεμενοι"
assert norm(RP[(2, 1)].split()[1]) == "ουν" and first_word((2, 4)) == "προσ" and norm(RP[(2, 4)].split()[1]) == "ον"
assert first_word((2, 9)) == "υμεισ" and norm(RP[(2, 9)].split()[1]) == "δε" and first_word((2, 11)) == "αγαπητοι"
assert first_word((2, 7)) == "υμιν" and norm(RP[(2, 7)].split()[1]) == "ουν" and first_word((2, 6)) == "διοτι"
CONNECTIVES = {"δε", "γαρ", "ουν", "και", "διο", "αλλα", "τε", "ωστε", "διοτι", "οτι"}
OPEN_1_22 = [norm(w) for w in RP[(1, 22)].split()[:4]]; assert not CONNECTIVES & set(OPEN_1_22), OPEN_1_22
OPEN_1_22_S = [norm(w) for w in SBL[(1, 22)].split()[:4]]; assert OPEN_1_22 == OPEN_1_22_S
OPEN_2_11 = [norm(w) for w in RP[(2, 11)].split()[:2]]; assert not CONNECTIVES & set(OPEN_2_11) and OPEN_2_11 == ["αγαπητοι", "παρακαλω"]
OPEN_1_3 = [norm(w) for w in RP[(1, 3)].split()[:3]]; assert not CONNECTIVES & set(OPEN_1_3)
# 1:13-21, 1:22-25, 2:1-10
RP_ST_1_13_21 = stops(RP, "1.13", "1.21"); assert RP_ST_1_13_21 == [(1, 16), (1, 21)]
SBL_ST_1_13_21 = stops(SBL, "1.13", "1.21"); assert SBL_ST_1_13_21 == [(1, 13), (1, 16), (1, 21)]
assert ends(RP, "1.13", "·") and ends(RP, "1.14", ",") and ends(RP, "1.15", "·") and ends(SBL, "1.15", ",") and ends(RP, "1.17", "·")
assert ends(RP, "1.18", ",") and ends(RP, "1.19", ",") and ends(RP, "1.20", ",") and SBL[(1, 20)][-1].isalpha()
assert ends(RP, "1.16", ".") and ends(SBL, "1.16", ".")
RP_ST_1_22_25 = stops(RP, "1.22", "1.25"); assert RP_ST_1_22_25 == [(1, 23), (1, 24), (1, 25)]
SBL_ST_1_22_25 = stops(SBL, "1.22", "1.25"); assert SBL_ST_1_22_25 == [(1, 25)]
assert RP[(1, 24)].count(".") == 1 and RP[(1, 24)].split()[11].endswith(".") and RP[(1, 25)].count(".") == 2 and SBL[(1, 25)].count(".") == 2
assert ends(RP, "1.22", "·") and ends(SBL, "1.22", ",") and ends(SBL, "1.23", "·") and ends(RP, "1.24", "·") and ends(SBL, "1.24", "·")
RP_ST_2_1_10 = stops(RP, "2.1", "2.10"); assert RP_ST_2_1_10 == [(2, 5), (2, 6), (2, 8), (2, 10)]
SBL_ST_2_1_10 = stops(SBL, "2.1", "2.10"); assert SBL_ST_2_1_10 == [(2, 3), (2, 6), (2, 8), (2, 10)]
assert ends(RP, "2.1", ",") and ends(RP, "2.2", ",") and ends(RP, "2.3", "·") and ends(SBL, "2.3", ".") and ends(RP, "2.4", ",")
assert SBL[(2, 4)][-1].isalpha() and ends(SBL, "2.5", "·") and ends(RP, "2.5", ".") and ends(RP, "2.7", ",") and SBL[(2, 7)][-1].isalpha()
assert ends(RP, "2.9", "·") and ends(SBL, "2.9", "·")

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
DIO = C(("διο",), mode="eq"); assert DIO.hits == [(1, 13)]
DIOTI = C(("διοτι",), mode="eq"); assert DIOTI.hits == [(1, 16), (1, 24), (2, 6)]
DIOTI_S = C(("διοτι",), mode="eq", wit=SBL); assert DIOTI_S.hits == [(1, 16), (1, 24), (2, 6)]
OUN = C(("ουν",), mode="eq"); assert OUN.hits == [(2, 1), (2, 7), (2, 13), (4, 1), (4, 7), (5, 6)]
AGAPETOI = C(("αγαπητοι",), mode="eq"); assert AGAPETOI.hits == [(2, 11), (4, 12)]
PARAKALO = C(("παρακαλω",), mode="eq"); assert PARAKALO.hits == [(2, 11), (5, 1)]
PAREPID = C(("παρεπιδημ",)); assert PAREPID.hits == [(1, 1), (2, 11)]
PAROIK = C(("παροικ",)); assert PAROIK.hits == [(1, 17), (2, 11)]
EKLEKT = C(("εκλεκτ",)); assert EKLEKT.hits == [(1, 1), (2, 4), (2, 6), (2, 9)]
ANAGENN = C(("αναγενν", "αναγεγενν")); assert ANAGENN.hits == [(1, 3), (1, 23)]
ARTIGENN = C(("αρτιγενν",)); assert ARTIGENN.hits == [(2, 2)]
SOTER = C(("σωτηρ",)); assert SOTER.hits == [(1, 5), (1, 9), (1, 10)]
SOTER_S = C(("σωτηρ",), wit=SBL); assert SOTER_S.hits == [(1, 5), (1, 9), (1, 10), (2, 2)]
APOKAL = C(("αποκαλυ", "απεκαλυ")); assert APOKAL.hits == [(1, 5), (1, 7), (1, 12), (1, 13), (4, 13), (5, 1)]
ELP = C(("ελπ",)); assert ELP.hits == [(1, 3), (1, 13), (1, 21), (3, 5), (3, 15)]
AGALLI = C(("αγαλλι",)); assert AGALLI.hits == [(1, 6), (1, 8), (4, 13)]
PIST_3_12 = C(("πιστ",), "1.3", "1.12"); assert PIST_3_12.hits == [(1, 5), (1, 7), (1, 8), (1, 9)]
PROPHET = C(("προφητ",)); assert PROPHET.hits == [(1, 10), (1, 10)]
HAGI_13_21 = C(("αγι",), "1.13", "1.21"); assert HAGI_13_21.hits == [(1, 15), (1, 15), (1, 16), (1, 16)]
HYPAKO = C(("υπακο",)); assert HYPAKO.hits == [(1, 2), (1, 14), (1, 22)]
ANASTROPH = C(("αναστροφ", "αναστραφ")); assert ANASTROPH.hits == [(1, 15), (1, 17), (1, 18), (2, 12), (3, 1), (3, 2), (3, 16)]
PHTHART = C(("φθαρτ", "αφθαρτ")); assert PHTHART.hits == [(1, 4), (1, 18), (1, 23), (1, 23), (3, 4)]
KALES = C(("καλεσ",)); assert KALES.hits == [(1, 15), (2, 9), (5, 10)]
ELE = C(("ελεο", "ηλεημ", "ελεηθ")); assert ELE.hits == [(1, 3), (2, 10), (2, 10)]
LITH = C(("λιθ",)); assert LITH.hits == [(2, 4), (2, 5), (2, 6), (2, 7), (2, 8)]
LITH_S = C(("λιθ",), wit=SBL); assert LITH_S.hits == [(2, 4), (2, 5), (2, 6), (2, 7), (2, 8)]
LAOS = C(("λαοσ",), mode="eq"); assert LAOS.hits == [(2, 9), (2, 10), (2, 10)]
HIERAT = C(("ιερατ",)); assert HIERAT.hits == [(2, 5), (2, 9)]
APEITH = C(("απειθ",)); assert APEITH.hits == [(2, 7), (2, 8), (3, 1), (3, 20), (4, 17)]
LOG_22_10 = C(("λογ",), "1.22", "2.10"); assert LOG_22_10.hits == [(1, 23), (2, 2), (2, 8)]
RHEMA = C(("ρημα",), mode="eq"); assert RHEMA.hits == [(1, 25), (1, 25)]
ZONT = C(("ζωντ",)); assert ZONT.hits == [(1, 23), (2, 4), (2, 5), (4, 5)]
MEN = C(("μενοντοσ", "μενει"), mode="eq"); assert MEN.hits == [(1, 23), (1, 25)]
EUANGEL = C(("ευαγγελ",)); assert EUANGEL.hits == [(1, 12), (1, 25), (4, 17)]
AGAP_22 = C(("αγαπ", "φιλαδελφ"), "1.22", "1.25"); assert AGAP_22.hits == [(1, 22), (1, 22)]
CHRESTOS = C(("χρηστοσ",), mode="eq"); assert CHRESTOS.hits == [(2, 3)]
KYRIOS_1_25_2_10 = C(("κυριοσ", "κυριου"), "1.25", "2.10", "eq"); assert KYRIOS_1_25_2_10.hits == [(1, 25), (2, 3)]
PNEUM_3_12 = C(("πνευμ",), "1.3", "1.12"); assert PNEUM_3_12.hits == [(1, 11), (1, 12)]

# ---- WEB words of rows and rivals, and WEB sentence ends ----
WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.2"), ("1.3", "1.12"), ("1.3", "1.9"), ("1.10", "1.12"), ("1.3", "1.5"),
                                            ("1.6", "1.9"), ("1.13", "1.21"), ("1.13", "1.16"), ("1.17", "1.21"), ("1.22", "1.25"),
                                            ("1.13", "1.25"), ("2.1", "2.10"), ("1.22", "2.10"), ("1.22", "2.3"), ("2.4", "2.10"),
                                            ("1.1", "1.12"), ("1.3", "1.21"), ("2.1", "2.5"), ("2.6", "2.10"),
                                            ("2.1", "2.8"), ("2.9", "2.10")]}
assert WEB_WORDS == {("1.1", "1.2"): 57, ("1.3", "1.12"): 266, ("1.3", "1.9"): 169, ("1.10", "1.12"): 97, ("1.3", "1.5"): 72,
                     ("1.6", "1.9"): 97, ("1.13", "1.21"): 193, ("1.13", "1.16"): 76, ("1.17", "1.21"): 117, ("1.22", "1.25"): 91,
                     ("1.13", "1.25"): 284, ("2.1", "2.10"): 217, ("1.22", "2.10"): 308, ("1.22", "2.3"): 129, ("2.4", "2.10"): 179,
                     ("1.1", "1.12"): 323, ("1.3", "1.21"): 459, ("2.1", "2.5"): 81, ("2.6", "2.10"): 136,
                     ("2.1", "2.8"): 158, ("2.9", "2.10"): 59}, WEB_WORDS
WEB_END_1_3_12 = web_ends("1.3", "1.12"); assert WEB_END_1_3_12 == [(1, 5), (1, 9), (1, 11), (1, 12)], WEB_END_1_3_12
WEB_END_1_13_21 = web_ends("1.13", "1.21"); assert WEB_END_1_13_21 == [(1, 16), (1, 21)], WEB_END_1_13_21
WEB_END_1_22_25 = web_ends("1.22", "1.25"); assert WEB_END_1_22_25 == [(1, 23), (1, 25)], WEB_END_1_22_25
WEB_END_2_1_10 = web_ends("2.1", "2.10"); assert WEB_END_2_1_10 == [(2, 3), (2, 4), (2, 5), (2, 6), (2, 8), (2, 9), (2, 10)], WEB_END_2_1_10
assert WEB[(1, 13)].count(".") == 1 and WEB[(1, 7)].rstrip().endswith("—") and WEB[(1, 13)].rstrip().endswith("—")

ELP_13 = C(("ελπ",), "1.13", "2.10"); assert ELP_13.hits == [(1, 13), (1, 21)]
NEXT_AFTER_STOPS = [KEYS[KEYS.index(k) + 1] for k in RP_ST_1_3_12[:-1]]; assert NEXT_AFTER_STOPS == [(1, 6), (1, 10), (1, 12)]
assert all(k in REL_ONSETS for k in NEXT_AFTER_STOPS) and (1, 8) in REL_ONSETS and RP_ST_2_1_10[0] == (2, 5)
assert ends(RP, "2.8", ".") and ends(SBL, "2.8", ".")


def signs(a, b):
    return vl([k for k in rng(a, b) if any(c in SBL[k] for c in SIGNS)])


# ---- WEB paragraph starts (PARA) and marks standing inside a verse (MID) ----
PARA, MID = set(), set(); ch = None; flag = False; cur = None
for line in (SRC / "1Pet_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 PETER (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        cur = (ch, int(m.group(1)))
        if flag: PARA.add(cur); flag = False
    elif line.strip() and flag:
        MID.add(cur); flag = False
PARA_W1 = sorted(k for k in PARA if k <= (2, 11))
assert PARA_W1 == [(1, 1), (1, 3), (1, 10), (1, 13), (1, 17), (1, 22), (2, 1), (2, 7), (2, 8), (2, 11)], PARA_W1
MID_W1 = sorted(k for k in MID if k <= (2, 11)); assert MID_W1 == [(1, 25), (2, 8)], MID_W1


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
    return f"rp:1Pet.{r} {sl(RP, r, a, b)} against sbl:1Pet.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP 1:3-1:7') searched only those verses, and"
              " 'in RP 1 Peter' means all 105 verses; a list with a verse twice shows its count, e.g. 1:15 (2); WEB word counts are"
              " whitespace tokens of 1Pet_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
              " ending, and every antecedent of a relative or demonstrative, is the writer's reading (INFERRED).")


RATING = re.compile(r"\b(high|medium|medium_low|low)( rating| confidence)")


def emit(span, rationale, refs, rejected, lit, unit, parent, conf, devices, continuation=False):
    global USED
    assert conf in ("high", "medium", "medium_low", "low")
    # a confidence stated in a row's text is generated from the confidence field (James review lesson)
    rationale, rejected, devices = (t.replace("@CONF@", conf) for t in (rationale, rejected, devices))
    for t in (rationale, rejected, devices):
        assert all(m.group(1) == conf for m in RATING.finditer(t)), (span, [m.group(0) for m in RATING.finditer(t)])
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
              + (", ".join(f"1Pet.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1Pet_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and the verse after the end "
              f"{'is' if nxt in PARA else 'is not'} one; WEB paragraph marks standing inside a verse of the span (MEASURED): {vl([k for k in ks if k in MID])} (rows end only at verse ends, so no such mark can be a seam); no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1Pet.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "1Pet", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"1Pet.{a}-1Pet.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


# WEB full stops standing inside verses whose Greek clause runs on (no seam possible there)
assert "love." in WEB[(1, 8)] and RP[(1, 8)].split()[3].endswith(",") and SBL[(1, 8)].split()[3].endswith(",")
assert "diligently." in WEB[(1, 10)] and "." not in RP[(1, 10)] and "." not in SBL[(1, 10)]
assert "action." in WEB[(1, 13)] and RP[(1, 13)].split()[6].endswith(",")

P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Blessing: new birth, salvation, the prophets, 1:3-12)"
P3 = "P03 (Holiness; love and the word, 1:13-25)"
P4 = "P04 (Living stones and chosen people, 2:1-10)"
W = lambda a, b: f"web:1Pet.{a}-1Pet.{b}"
WW = WEB_WORDS

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,3)} (EXTRACTED), and the addressees {q('1.1',4,6)} (EXTRACTED); onset seam grade A, the letter opening. Inside: RP and the staged SBLGNT end 1:1 with a comma (MEASURED), and 1:2 continues with three prepositional phrases, {q('1.2',0,3)}, {q('1.2',4,6)}, {q('1.2',7,13)} (EXTRACTED), so 1:1-2 is one verbless address (INFERRED). Close near: the greeting {q('1.2',14,18)}, {stop('1.2')} (EXTRACTED; set off from the address by a raised point in both editions, MEASURED). Close far: {q('1.3',0,9)} (EXTRACTED): a blessing formula opens the body with no connective among its first three words (MEASURED, connective list in W1_build.py), heading a new period (INFERRED). Close seam grade A: near face A (the greeting closed by a full stop in both editions, MEASURED; the wish formula ends the prescript, INFERRED); far face A (the blessing formula is a recognised letter-body opening, INFERRED). The Father named in 1:2 is named again in 1:3 (EXTRACTED); the writer reads that as the blessing taking up the prescript's address, not as a tie that crosses a period (INFERRED).""",
[f"{W('1.1','1.2')} Peter, apostle of Jesus Christ, to the chosen foreigners of the Dispersion in Pontus, Galatia, Cappadocia, Asia and Bithynia, by the foreknowledge of God the Father, in sanctification of the Spirit, for obedience and sprinkling; grace and peace be multiplied",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.2',0,3)} address continues, inside the row",
 f"{q('1.2',14,18)} [WARRANT-close:near] greeting, full stop",
 f"{q('1.3',0,9)} [WARRANT-close:far] blessing formula opens the body"],
f"""Join the prescript to the blessing that follows (1:1-12, {WW[('1.1','1.12')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 1:2 with a full stop (MEASURED); the prescript is a closed formula of sender, addressees and greeting (INFERRED); and 1:3 opens on a blessing formula with no connective (EXTRACTED and MEASURED). Second rival: end a row at 1:1; not taken, because RP and the staged SBLGNT end 1:1 with a comma and 1:2 carries no finite verb before its greeting (MEASURED and INFERRED), and verse numbers never license a seam. No other rival is live; @CONF@ confidence.""",
"Letter prescript (sender, addressees, greeting)", "prescript", P1, "high",
f"""Sender named as apostle of Jesus Christ; addressees named as chosen sojourners of the Dispersion in five regions; election by the foreknowledge of God the Father, sanctification of the Spirit, obedience and sprinkling with the blood of Jesus Christ; a two-member greeting with the optative 'be multiplied' (EXTRACTED for the words; the mood is INFERRED). {EKLEKT} (MEASURED): 'chosen' of the address returns at the stone and the people of 2:4-9 (INFERRED as a frame of W1). {HYPAKO.only()[0].upper() + HYPAKO.only()[1:]} (MEASURED): obedience of the address returns in 1:14 and 1:22 (INFERRED). {PAREPID.only()[0].upper() + PAREPID.only()[1:]} (MEASURED): 'sojourners' of 1:1 is taken up by the address of 2:11, the far face of this part's last seam (INFERRED). The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  1:3-12 =================
emit(("1.3", "1.12"),
f"""Onset near: {q('1.3',0,9)}, {q('1.3',10,17)} {q('1.3',18,20)} (EXTRACTED). Onset far: the greeting closed with the full stop of 1:2 (MEASURED). Onset seam grade A (see W1-1). Inside: the period runs on through participles and prepositional phrases (RP ends 1:3 and 1:4 with commas, MEASURED) to {q('1.5',0,4)} {q('1.5',5,13)} (EXTRACTED). RP full stops in 1:3-12 stand at {vl(RP_ST_1_3_12)} only, and in the staged SBLGNT at {vl(SBL_ST_1_3_12)} only (MEASURED); but every verse after an RP full stop in the row, and 1:8 after the raised point of 1:7, opens on a relative: {q('1.6',0,2)}, {q('1.8',0,3)}, {q('1.10',0,6)}, {q('1.12',0,1)} (EXTRACTED; the verse-initial words are MEASURED, their reading as relatives and their antecedents are INFERRED). 1:10 repeats the very noun that ends 1:9, {q('1.9',6,7)} then {q('1.10',0,2)} (EXTRACTED), so the prophets' search is bound to the salvation the blessing praises ({SOTER.only()}, MEASURED: the stem stands in this row and nowhere else in the RP book). The writer reads 1:3-12 as one blessing period linked by relatives, with editorial full stops inside it (INFERRED). Close near: {q('1.12',23,27)}, {stop('1.12')} (EXTRACTED): the relative chain ends on the angels' longing (INFERRED). Close far: {q('1.13',0,0)} {q('1.13',1,6)}, {q('1.13',7,7)} {q('1.13',8,14)} (EXTRACTED): an inferential particle ({DIO.only()}, MEASURED) heads a participle and an imperative of address (the mood of the imperative is INFERRED from its ending; the writer reads the verbs of 1:6 and 1:8 as indicatives, INFERRED, a form that is the same in both moods, so no seam rests on the mood). Close seam grade B: near face A (the relative chain stops, both editions set a full stop, and 1:13 opens on no relative, MEASURED and INFERRED); far face B, because 'therefore' points back to the blessing (INFERRED) and the revelation and hope stems cross the seam ({APOKAL}; {ELP}; MEASURED).""",
[f"{W('1.3','1.12')} blessed be God who caused us to be born again to a living hope through the resurrection; an incorruptible inheritance reserved in heaven; guarded through faith for salvation; rejoicing though grieved by trials, faith tested by fire; loving him unseen; receiving the salvation of souls; the prophets searched concerning this salvation and the Spirit of Christ predicted the sufferings and glories; revealed that they served you; things angels desire to look into",
 f"{q('1.3',0,9)} [WARRANT-onset:near] blessing formula opens the period",
 f"{q('1.2',14,18)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.10',0,6)} relative onset repeating 'salvation', inside the row (WEB paragraph at 1:10 not followed)",
 f"{q('1.12',23,27)} [WARRANT-close:near] angels long to look into these things, full stop in both editions",
 f"{q('1.13',0,6)} [WARRANT-close:far] 'therefore' with participle and imperative opens the exhortation (points back: the cost of this seam)"],
f"""Divide at 1:9/1:10, giving the blessing proper 1:3-9 ({WW[('1.3','1.9')]} WEB words) and the prophets and angels 1:10-12 ({WW[('1.10','1.12')]} WEB words) (MEASURED): RP and the staged SBLGNT both set a full stop at the end of 1:9, WEB ends a sentence there (MEASURED), WEB starts a paragraph at 1:10 (MEASURED, orientation only), and new participants enter, the prophets ({PROPHET.only()}, MEASURED) and the angels (EXTRACTED). This rival is live and is the main reason for the @CONF@ rating. Not taken (EXTRACTED, MEASURED and INFERRED): 1:10 opens on a relative that repeats the noun ending 1:9 ({q('1.10',0,2)}, EXTRACTED), so its onset is bound to 1:9 (INFERRED); {SOTER.only()} (MEASURED), so the salvation stem runs across the proposed seam; and the strategy warns not to cut the blessing period. Second rival: divide at 1:5/1:6 (1:3-5, {WW[('1.3','1.5')]} WEB words, MEASURED), where both editions set a full stop; not taken, because 1:6 opens {q('1.6',0,2)} (EXTRACTED), a relative whose antecedent lies in 1:3-5 (INFERRED), and the rejoicing stem ties 1:6 to 1:8 ({AGALLI}, MEASURED). Third rival: three rows 1:3-5, 1:6-9, 1:10-12; not taken for both reasons. The row is above the band ({WW[('1.3','1.12')]} WEB words, MEASURED); size never licenses a seam, and the strategy forbids cutting a period or merging only because a period runs on, and this row does neither.""",
"Opening blessing (eulogy): new birth, guarded inheritance, joy in trials, and the prophets' search for the salvation", "blessing", P2, "medium_low",
f"""Blessed be the God and Father; born again to a living hope through the resurrection; inheritance incorruptible, undefiled, unfading, kept in the heavens; guarded by the power of God through faith for a salvation ready to be revealed; grieved for a little in various trials; the proving of faith more precious than gold tested by fire; loving him not seen; joy unspeakable; the end of faith, salvation of souls; the prophets searched and inquired; the Spirit of Christ testifying beforehand the sufferings and the glories after these; announced by those who preached the good news by the Holy Spirit sent from heaven; angels desire to look into (EXTRACTED for the words). {ANAGENN} (MEASURED): the new birth of 1:3 returns at 1:23 (INFERRED as a link between P02 and P03). {PIST_3_12} (MEASURED). {ELE} (MEASURED): mercy of 1:3 returns twice in 2:10 at the close of W1 (INFERRED as a frame). {PNEUM_3_12} (MEASURED). WEB sets a full stop inside 1:8 and inside 1:10 where RP and the staged SBLGNT have none (MEASURED); the Greek clause runs on, so neither can be a seam. WEB ends 1:7 with a dash, RP with a raised point and the staged SBLGNT with a full stop (MEASURED); 1:8 opens on a relative (EXTRACTED), so 1:7/8 is no seam. Witness pair: the staged SBLGNT carries critical signs at {signs('1.3','1.12')} and reads 'having seen' for 'having known' in 1:8 and a variant spelling of 'searched' in 1:10 (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-3  1:13-21 =================
emit(("1.13", "1.21"),
f"""Onset near: {q('1.13',0,6)}, {q('1.13',7,7)} {q('1.13',8,14)} (EXTRACTED). Onset far: {q('1.12',23,27)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-2): 'therefore' points back (INFERRED; {DIO.only()}, MEASURED). Inside: {q('1.14',0,2)}, {q('1.14',3,4)} (EXTRACTED), then {q('1.15',0,12)} (EXTRACTED), grounded by a citation that stays with its introduction: {q('1.16',0,1)}, {q('1.16',2,7)} (EXTRACTED; {DIOTI.only()}, MEASURED, and the same in the staged SBLGNT, {DIOTI_S.only()}; each introduces a Scripture citation, INFERRED). Then {q('1.17',0,3)} ... {q('1.17',11,18)} (EXTRACTED), grounded in redemption: {q('1.18',0,7)}, {q('1.19',0,2)} (EXTRACTED), the Christ foreknown and revealed {q('1.20',0,4)}, {q('1.20',5,12)} (EXTRACTED), for those who believe through him in God. RP full stops in 1:13-21 stand at {vl(RP_ST_1_13_21)} only; the staged SBLGNT has them at {vl(SBL_ST_1_13_21)} only (MEASURED). Close near: {q('1.21',15,23)}, {stop('1.21')} (EXTRACTED): a result clause closes the period on faith and hope directed to God (INFERRED); hope opens and closes the row ({ELP_13.only()}, MEASURED; the inclusio is INFERRED). Close far: {q('1.22',0,3)} ... {q('1.22',14,19)} (EXTRACTED): a fronted object and a perfect participle lead to a new imperative of mutual love, with no connective among the first four words in either edition (MEASURED; mood and tense INFERRED from endings). Close seam grade B: near face A (the result clause completes the period, full stop in both editions, MEASURED and INFERRED); far face B, because the participle 'having purified' presupposes the redemption just narrated (INFERRED), and the obedience and corruptible stems cross the seam ({HYPAKO}; {PHTHART}; MEASURED).""",
[f"{W('1.13','1.21')} therefore prepare your minds, be sober, hope fully on the grace to be brought at the revelation; as obedient children be holy as he who called you is holy, for it is written 'be holy, for I am holy'; if you call on him as Father who judges impartially, live in fear during your sojourning, knowing you were redeemed not with silver or gold but with the precious blood of Christ, foreknown before the foundation of the world, revealed for you who believe in God, so that your faith and hope are in God",
 f"{q('1.13',0,6)} [WARRANT-onset:near] 'therefore' with participle and imperative opens the exhortation",
 f"{q('1.12',23,27)} [WARRANT-onset:far] blessing period closed, full stop",
 f"{q('1.16',0,1)} citation formula, inside the row (the citation stays with its introduction)",
 f"{q('1.17',0,3)} conditional opening with 'and', inside the row (WEB paragraph at 1:17 not followed)",
 f"{q('1.21',15,23)} [WARRANT-close:near] result clause on faith and hope in God, full stop",
 f"{q('1.22',0,3)} [WARRANT-close:far] connective-free participle opening the command to love"],
f"""Divide at 1:16/1:17, giving holiness with its citation 1:13-16 ({WW[('1.13','1.16')]} WEB words) and fear and redemption 1:17-21 ({WW[('1.17','1.21')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 1:16 (MEASURED), the citation closes a unit of command and proof (INFERRED), 1:17 opens a new conditional with its own imperative (EXTRACTED; mood INFERRED), and WEB starts a paragraph at 1:17 (MEASURED, orientation only). This rival is live and is the reason for the @CONF@ rating. Not taken (MEASURED and INFERRED): 1:17 opens with 'and' ({q('1.17',0,1)}, EXTRACTED), adding to the command of 1:15 rather than starting afresh (INFERRED); the conduct stem binds the two halves ({ANASTROPH}, MEASURED: 1:15, 1:17, 1:18 in this row); the Father who judges (1:17) answers the holy one who called (1:15) (INFERRED); and hope frames 1:13 and 1:21 (MEASURED and INFERRED). Second rival: one row for the strategy's whole parent 1:13-25 ({WW[('1.13','1.25')]} WEB words, MEASURED), keeping 1:22-25 with the holiness exhortation; not taken, because 1:21 completes a period with a full stop in both editions and 1:22 opens connective-free on a new imperative with a new theme, mutual love (MEASURED, EXTRACTED and INFERRED). Size is not an argument for or against either rival.""",
"Exhortation to hope, holiness and reverent conduct, grounded in Scripture and in redemption by Christ's blood", "exhortation", P3, "medium_low",
f"""Gird up the loins of your mind; be sober; hope fully on the grace brought at the revelation of Jesus Christ; children of obedience not conformed to former desires; be holy in all conduct, as the one who called you is holy; it is written, be holy for I am holy (a citation the writer identifies with Leviticus, INFERRED; no cross-reference layer is staged, so the source text is UNAVAILABLE here); call on the Father who judges impartially; conduct yourselves in fear in the time of sojourning; redeemed not with perishable silver or gold from the futile conduct inherited from the fathers, but with precious blood as of a lamb without blemish; foreknown before the foundation of the world, manifested at the last times; God raised him and gave him glory (EXTRACTED for the words). {HAGI_13_21} (MEASURED): the holy stem stands four times in 1:15-16 and nowhere else in the row. {KALES} (MEASURED): the one who called (1:15) and the one who called out of darkness (2:9) (INFERRED as an echo). {PAROIK} (MEASURED): sojourning (1:17) is taken up at 2:11 (INFERRED). WEB sets a full stop inside 1:13 where RP and the staged SBLGNT set a comma (MEASURED); the Greek clause runs on, so no seam can stand there. WEB ends 1:13 with a dash and RP with a raised point, while the staged SBLGNT sets a full stop (MEASURED); 1:14 continues the address with 'as children' (EXTRACTED), so 1:13/14 is no seam. Witness pair: the staged SBLGNT carries critical signs at {signs('1.13','1.21')}, and in 1:16 reads 'that' before the citation and 'you shall be' for 'become' (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-4  1:22-25 =================
emit(("1.22", "1.25"),
f"""Onset near: {q('1.22',0,3)} {q('1.22',4,8)} ... {q('1.22',14,19)} (EXTRACTED): no connective among the first four words in either edition (MEASURED). Onset far: {q('1.21',15,23)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-3). Inside: the command is grounded by a participle of new birth, {q('1.23',0,0)} {q('1.23',1,6)}, {q('1.23',7,15)} (EXTRACTED; {ANAGENN}, MEASURED: the new birth of the blessing returns, INFERRED), and that word is proved by a citation kept with its introduction: {q('1.24',0,0)} {q('1.24',1,11)} {q('1.24',12,19)} {q('1.25',0,7)} (EXTRACTED; the source the writer identifies as Isaiah 40, INFERRED; no cross-reference layer is staged, UNAVAILABLE). The abiding of the word frames the citation ({MEN.only()}, MEASURED; the frame is INFERRED). RP full stops in 1:22-25 stand at {vl(RP_ST_1_22_25)}, one of them inside the citation in 1:24 and two in 1:25; the staged SBLGNT has them at {vl(SBL_ST_1_22_25)} only (MEASURED), so in the secondary witness 1:22-25 is a single period (INFERRED). Close near: {q('1.25',8,16)}, {stop('1.25')} (EXTRACTED): an explanatory sentence applies the cited word to the gospel preached to the readers and closes the unit (INFERRED); {RHEMA.only()} (MEASURED). Close far: {q('2.1',0,1)} {q('2.1',2,3)} ... {q('2.2',0,2)}, {q('2.2',3,7)} (EXTRACTED). Close seam grade B: near face A (the citation and its application are complete, full stop in both editions, MEASURED and INFERRED); far face B, because 2:1 opens with 'therefore' ({OUN}, MEASURED) and its newborn image takes up the new birth of 1:23 ({ARTIGENN.only()}; {ANAGENN}; MEASURED; the echo is INFERRED), while the word stem and 'living' also cross ({LOG_22_10}; {ZONT}; MEASURED).""",
[f"{W('1.22','1.25')} having purified your souls in obedience to the truth for unfeigned brotherly love, love one another fervently from the heart, born again of incorruptible seed through the living and abiding word of God; for all flesh is like grass, the grass withers and the flower falls, but the word of the Lord endures forever; this is the word of good news preached to you",
 f"{q('1.22',0,3)} [WARRANT-onset:near] connective-free participle opening the command to love",
 f"{q('1.21',15,23)} [WARRANT-onset:far] result clause on faith and hope in God, full stop",
 f"{q('1.24',0,0)} citation introduction, inside the row (the citation stays with it)",
 f"{q('1.25',8,16)} [WARRANT-close:near] the word applied to the gospel preached to you, full stop",
 f"{q('2.1',0,1)} [WARRANT-close:far] 'putting away therefore' opens the newborn command (points back: the cost of this seam)"],
f"""Carry the row through 2:3, giving 1:22-2:3 ({WW[('1.22','2.3')]} WEB words, MEASURED), so that the newborn image of 2:2 stands with the new birth of 1:23 it answers (INFERRED; {ARTIGENN.only()}, MEASURED) and the 'therefore' of 2:1 with what it draws on; the staged SBLGNT sets a full stop at the end of 2:3 and WEB ends a sentence there (MEASURED). This rival is live and keeps the row at @CONF@. Not taken (MEASURED and INFERRED): RP ends 2:3 with a raised point, and 2:4 opens on a relative, {q('2.4',0,2)} (EXTRACTED), whose antecedent is the Lord of 2:3 (INFERRED; {KYRIOS_1_25_2_10}, MEASURED), so 2:1-5 is one RP period whose first full stop stands at 2:5 (MEASURED: RP full stops in 2:1-10 at {vl(RP_ST_2_1_10)}); a close at 2:3 would cut that period against the primary witness and need a continuation flag, and the secondary's full stop cannot decide a seam (method §7). Second rival: one row 1:22-2:10 ({WW[('1.22','2.10')]} WEB words, MEASURED), honouring the 'therefore' tie; not taken, because 2:1 heads its own participle-and-imperative period on a new image, milk and the living stone (EXTRACTED and INFERRED), and 1:25 closes on an application sentence with a full stop in both editions (MEASURED). Third rival: join 1:22-25 to 1:13-21, argued and not taken in W1-3. The row is under the band ({WW[('1.22','1.25')]} WEB words, MEASURED); length never licenses a seam or a merge.""",
"Exhortation to mutual love grounded in new birth by the abiding word, with a Scripture citation and its application", "exhortation", P3, "medium_low",
f"""Purified souls; obedience to the truth; unfeigned brotherly love; love one another earnestly from a pure heart; born again not of perishable seed but imperishable; the living and abiding word of God; all flesh as grass, all its glory as the flower of grass; the grass withered and the flower fell; the word of the Lord abides forever; this is the word preached as good news to you (EXTRACTED for the words). {AGAP_22} (MEASURED): brotherly love and the love command stand together in 1:22. {PHTHART} (MEASURED): perishable and imperishable seed (1:23) answer perishable silver and gold (1:18) (INFERRED). {EUANGEL} (MEASURED): the good news preached (1:25) recalls 1:12 (INFERRED). WEB sets 1:24-25 as poetry lines and marks a paragraph inside 1:25 before its application sentence (MEASURED, orientation only; the row ends at the verse end, so the mark cannot be a seam). Witness pair: the staged SBLGNT carries critical signs at {signs('1.22','1.25')}, lacks 'pure' and 'through the Spirit' in 1:22, lacks 'forever' in 1:23, and reads 'its' for 'of man' and lacks 'its' after 'flower' in 1:24 (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-5  2:1-10 =================
emit(("2.1", "2.10"),
f"""Onset near: {q('2.1',0,1)} {q('2.1',2,13)} (EXTRACTED), then {q('2.2',0,2)}, {q('2.2',3,7)} (EXTRACTED): a participle and an imperative (mood INFERRED from the ending). Onset far: {q('1.25',8,16)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-4): 'therefore' points back ({OUN}, MEASURED). Inside: {q('2.3',0,5)} (EXTRACTED; {CHRESTOS.only()}, MEASURED); then {q('2.4',0,4)} (EXTRACTED), the relative carrying the period on to {q('2.5',0,5)} {q('2.5',6,9)} (EXTRACTED), RP's first full stop in 2:1-10 at the end of 2:5 (MEASURED). The stone is proved by a citation kept with its introduction, {q('2.6',0,4)}, {q('2.6',5,20)} (EXTRACTED; {DIOTI.only()}, MEASURED), and applied to two groups, {q('2.7',0,5)} and {q('2.7',6,7)} (EXTRACTED), each with its text: {q('2.7',8,17)}, {q('2.8',0,5)} {q('2.8',6,10)}, {q('2.8',11,14)} (EXTRACTED). The stone stem stands in 2:4-8 and nowhere else in the RP book ({LITH.only()}, MEASURED; the same verses in the staged SBLGNT, {LITH_S.only()}). Then the contrast {q('2.9',0,10)}, {q('2.9',11,24)} (EXTRACTED), whose 'but you' answers the disobedient of 2:7-8 (INFERRED; {APEITH}, MEASURED). Close near: {q('2.10',0,13)}, {stop('2.10')} (EXTRACTED): the once-now antithesis closes the people-of-God titles ({LAOS.only()}, MEASURED; the closure is INFERRED). Close far: {q('2.11',0,1)} {q('2.11',2,5)} (EXTRACTED): a vocative and a verb of appeal open with no connective (MEASURED; {AGAPETOI.only()}; {PARAKALO.only()}; MEASURED), and the address takes up 'sojourners' of 1:1 and 'sojourning' of 1:17 ({PAREPID.only()}; {PAROIK.only()}; MEASURED; the resumption as a new part is INFERRED). Close seam grade A: near face A (the antithesis is complete and both editions set a full stop, MEASURED and INFERRED); far face A (vocative and appeal formula open the next part, INFERRED). This seam is the W1/W2 cut set by the strategy at a parent seam; W2 grades it from its own side.""",
[f"{W('2.1','2.10')} putting away all wickedness, deceit, hypocrisy, envy and slander, as newborn babies long for the pure spiritual milk, if you have tasted that the Lord is good; coming to him, a living stone rejected by men but chosen and precious to God, you as living stones are built up a spiritual house, a holy priesthood, to offer spiritual sacrifices; because Scripture says, behold I lay in Zion a chosen precious cornerstone, the one who believes will not be put to shame; honour to you who believe, but to the disobedient the rejected stone has become the head of the corner, and a stone of stumbling; but you are a chosen race, a royal priesthood, a holy nation, a people for possession, to proclaim his excellencies; once not a people, now God's people; once without mercy, now shown mercy",
 f"{q('2.1',0,1)} [WARRANT-onset:near] participle with 'therefore' opens the newborn command",
 f"{q('1.25',8,16)} [WARRANT-onset:far] the word applied to the gospel preached to you, full stop",
 f"{q('2.6',0,4)} citation formula, inside the row (the citation stays with its introduction and with the stone of 2:4-5 it grounds)",
 f"{q('2.9',0,1)} contrast with the disobedient of 2:7-8, inside the row",
 f"{q('2.10',0,13)} [WARRANT-close:near] once not a people, now God's people; full stop",
 f"{q('2.11',0,1)} [WARRANT-close:far] vocative and appeal formula open the next part"],
f"""Divide at 2:5/2:6, giving the newborn command and the living stones 2:1-5 and the stone texts with the people of God 2:6-10 ({WW[('2.1','2.5')]} and {WW[('2.6','2.10')]} WEB words, MEASURED; RP sets a full stop at the end of 2:5, MEASURED). Not taken (EXTRACTED, MEASURED and INFERRED): 2:6 opens {q('2.6',0,1)} (EXTRACTED), grounding the stone of 2:4-5 in Scripture, and a citation never leaves its introduction nor the claim it proves (strategy); the staged SBLGNT has only a raised point at the end of 2:5 (MEASURED; disclosure only). Second rival: divide at 2:8/2:9, giving 2:1-8 ({WW[('2.1','2.8')]} WEB words) and the people of God 2:9-10 ({WW[('2.9','2.10')]} WEB words) a row each (MEASURED; both editions set a full stop at the end of 2:8, MEASURED); not taken, because 2:9 opens on 'but you' (EXTRACTED), the second half of the contrast with the disobedient that 2:7 begins (INFERRED), and it reuses 'chosen' and 'priesthood' from 2:4-6 ({EKLEKT}; {HIERAT.only()}; MEASURED). Third rival, shared with W1-4: begin the row at 2:4 after a row 1:22-2:3 ({WW[('2.4','2.10')]} WEB words for 2:4-10, MEASURED); argued and not taken there, because 2:4 opens on a relative and RP ends 2:3 with a raised point (MEASURED and INFERRED). That live rival at the onset, and the onset that points back by 'therefore', are the reasons for the @CONF@ rating. The row is above the band ({WW[('2.1','2.10')]} WEB words, MEASURED); size never licenses a seam.""",
"Exhortation built on a catena of stone texts and the titles of God's people", "exhortation", P4, "medium_low",
f"""Put away malice, deceit, hypocrisies, envies and slanders; as newborn infants long for the pure spiritual milk, that by it you may grow; you have tasted that the Lord is good (an allusion the writer identifies with Psalm 34, INFERRED); a living stone rejected by men, chosen and precious with God; built up a spiritual house, a holy priesthood, spiritual sacrifices acceptable through Jesus Christ; behold, I lay in Zion a chosen, precious cornerstone; the stone the builders rejected became the head of the corner; a stone of stumbling and rock of offence; a chosen race, royal priesthood, holy nation, people for possession; called out of darkness into his marvellous light; once not a people, now God's people; not shown mercy, now shown mercy (EXTRACTED for the words; the sources of the citations, which the writer identifies with Isaiah 28, Psalm 118, Isaiah 8, Exodus 19 and Hosea, are INFERRED; no cross-reference layer is staged, UNAVAILABLE). {ZONT} (MEASURED): the living word (1:23) and the living stone and stones (2:4-5) (INFERRED as a catchword link across the onset seam). {ELE} (MEASURED): mercy in 1:3 and twice in 2:10 frames W1 after the prescript (INFERRED). {KALES} (MEASURED). {SOTER_S} (MEASURED): the staged SBLGNT adds 'to salvation' in 2:2 under critical signs, where RP has no salvation stem ({SOTER}, MEASURED). WEB sets the citations of 2:6-8 as poetry lines, starts paragraphs at 2:7 and 2:8 and marks one inside 2:8 (MEASURED, orientation only; none is used as a seam, because the citations and their application form one argument, INFERRED). WEB ends 2:3 and 2:4 with full stops where RP sets a raised point and a comma (MEASURED); the Greek period runs on through 2:5, so neither is a seam. Witness pair: the staged SBLGNT carries critical signs at {signs('2.1','2.10')}, reads 'if' for 'if indeed' in 2:3, lacks the article in 'in Scripture' in 2:6, reads 'unbelieving' for 'disobedient' and the nominative 'stone' in 2:7 (EXTRACTED; see the disclosures below); no seam rests on these words.""")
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
        for f in ("boundary_rationale", "strongest_rejected_alternative"):
            if not re.search(r"\b(MEASURED|EXTRACTED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b", r[f]):
                sys.exit(f"{r['decision_id']} no tier word in {f}")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 10)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:10 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:10 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
