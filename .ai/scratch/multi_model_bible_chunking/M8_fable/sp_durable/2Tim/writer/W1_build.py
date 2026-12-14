#!/usr/bin/env python3
"""Writer W1 build: 2 Timothy 1:1-2:13 (T744, lean process v1, writer part W1 of 2). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count, and every only/none claim, is computed and asserted here; every stem label in a row is
generated from the exact search key (lab()). Refuses to write on a failed assert.
Template: sp_durable/1Tim/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"2Tim_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 83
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
    USED.append((r, a, b)); return f"rp:2Tim.{r} {sl(RP, r, a, b)}"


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
    def __init__(self, keys, a="1.1", b="4.22", mode="starts", wit=None):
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
        r = "RP 2 Timothy" if (self.a, self.b) == ("1.1", "4.22") else f"RP {self.a.replace('.', ':')}-{self.b.replace('.', ':')}"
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

B0, B1 = "1.1", "2.13"     # writer part W1
assert rng(B0, B1)[0] == (1, 1) and rng(B0, B1)[-1] == (2, 13) and len(rng(B0, B1)) == 31

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 2), (1, 5), (1, 6), (1, 7), (1, 11), (1, 12), (1, 13), (1, 14), (1, 15), (1, 18), (2, 1), (2, 2), (2, 3), (2, 4),
                    (2, 5), (2, 6), (2, 7), (2, 9), (2, 10), (2, 13)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 2), (1, 5), (1, 7), (1, 11), (1, 12), (1, 14), (1, 15), (1, 18), (2, 2), (2, 3), (2, 6), (2, 7), (2, 9), (2, 10),
                     (2, 13)], SBL_STOPS
RP_QM = [k for k in rng(B0, B1) if QM in RP[k]]; assert RP_QM == []
SBL_QM = [k for k in rng(B0, B1) if QM in SBL[k]]; assert SBL_QM == []
CLOSES = ["1.2", "1.5", "1.14", "1.18", "2.7", "2.13"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
assert ends(RP, "1.1", ",") and SBL[(1, 1)][-1].isalpha()
RP_ST_1_3_7 = stops(RP, "1.3", "1.7"); assert RP_ST_1_3_7 == [(1, 5), (1, 6), (1, 7)]
SBL_ST_1_3_7 = stops(SBL, "1.3", "1.7"); assert SBL_ST_1_3_7 == [(1, 5), (1, 7)]
assert ends(RP, "1.3", ",") and ends(RP, "1.4", ",") and ends(SBL, "1.6", "·")
RP_ST_1_8_14 = stops(RP, "1.8", "1.14"); assert RP_ST_1_8_14 == [(1, 11), (1, 12), (1, 13), (1, 14)]
SBL_ST_1_8_14 = stops(SBL, "1.8", "1.14"); assert SBL_ST_1_8_14 == [(1, 11), (1, 12), (1, 14)]
# fix pass (review M8-2Tim-002/003): seam moved 1:7/8 -> 1:5/6
RP_ST_1_3_5 = stops(RP, "1.3", "1.5"); assert RP_ST_1_3_5 == [(1, 5)]
SBL_ST_1_3_5 = stops(SBL, "1.3", "1.5"); assert SBL_ST_1_3_5 == [(1, 5)]
assert RP[(1, 5)].count(".") == 1 and SBL[(1, 5)].count(".") == 1
assert not any(m in RP[k] or m in SBL[k] for k in rng("1.3", "1.5") for m in ("·", QM))
assert SBL[(1, 3)][-1].isalpha() and SBL[(1, 4)][-1].isalpha()      # the staged SBLGNT sets no mark at the ends of 1:3 and 1:4
RP_ST_1_6_14 = stops(RP, "1.6", "1.14"); assert RP_ST_1_6_14 == [(1, 6), (1, 7), (1, 11), (1, 12), (1, 13), (1, 14)]
SBL_ST_1_6_14 = stops(SBL, "1.6", "1.14"); assert SBL_ST_1_6_14 == [(1, 7), (1, 11), (1, 12), (1, 14)]
assert ends(RP, "1.8", ",") and ends(RP, "1.9", ",") and ends(RP, "1.10", ",") and ends(SBL, "1.13", "·")
RP_ST_1_15_18 = stops(RP, "1.15", "1.18"); assert RP_ST_1_15_18 == [(1, 15), (1, 18)]
assert ends(RP, "1.16", ",") and ends(RP, "1.17", "-") and ends(SBL, "1.17", "—") and RP[(1, 18)].count("-") == 1 and SBL[(1, 18)].count("—") == 1
RP_ST_2_1_7 = stops(RP, "2.1", "2.7"); assert RP_ST_2_1_7 == [(2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7)]
SBL_ST_2_1_7 = stops(SBL, "2.1", "2.7"); assert SBL_ST_2_1_7 == [(2, 2), (2, 3), (2, 6), (2, 7)]
assert ends(SBL, "2.1", ",") and ends(SBL, "2.4", "·") and ends(SBL, "2.5", "·")
RP_ST_2_8_13 = stops(RP, "2.8", "2.13"); assert RP_ST_2_8_13 == [(2, 9), (2, 10), (2, 13)]
SBL_ST_2_8_13 = stops(SBL, "2.8", "2.13"); assert SBL_ST_2_8_13 == [(2, 9), (2, 10), (2, 13)]
assert ends(RP, "2.8", "·") and ends(RP, "2.11", "·") and ends(RP, "2.12", "·") and ends(RP, "2.14", ".")
assert RP[(2, 11)].split()[2] == "λόγος·" and SBL[(2, 11)].split()[2] == "λόγος·"
assert ends(SBL, "2.11", "·") and ends(SBL, "2.12", "·") and RP[(2, 13)].split()[4].endswith("·") and SBL[(2, 13)].split()[4].endswith("·")
assert RP[(2, 9)].count(".") == 1 and SBL[(2, 9)].count(".") == 1 and SBL[(2, 9)].endswith("·")

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
MN = C(("μνει", "μεμνη", "υπομνη", "αναμιμνη", "μνημον", "υπομιμνη")); assert MN.hits == [(1, 3), (1, 4), (1, 5), (1, 6), (2, 8), (2, 14)]
SOI = C(("σοι",), "1.1", "2.13", "eq"); assert SOI.hits == [(1, 5), (1, 5), (1, 6), (2, 7)]
DYNAM = C(("δυναμ",), "1.1", "2.13"); assert DYNAM.hits == [(1, 7), (1, 8)]
DEIL = C(("δειλ",)); assert DEIL.hits == [(1, 7)]
CHARISM = C(("χαρισμ",)); assert CHARISM.hits == [(1, 6)]
MN_3_5 = C(("μνει", "μεμνη", "υπομνη", "αναμιμνη", "μνημον", "υπομιμνη"), "1.3", "1.5"); assert MN_3_5.hits == [(1, 3), (1, 4), (1, 5)]
SOI_3_5 = C(("σοι",), "1.3", "1.5", "eq"); assert SOI_3_5.hits == [(1, 5), (1, 5)]
AISCH = C(("επαισχυν",)); assert AISCH.hits == [(1, 8), (1, 12), (1, 16)]
ANEPAISCH = C(("ανεπαισχ",)); assert ANEPAISCH.hits == [(2, 15)]
PARATHEK = C(("παραθηκ",)); assert PARATHEK.hits == [(1, 12), (1, 14)]
PARATHOU = C(("παραθου",), mode="eq"); assert PARATHOU.hits == [(2, 2)]
DI_HEN = C(("δι", "ην", "αιτιαν"), mode="phrase"); assert DI_HEN.hits == [(1, 6), (1, 12)]
DI_HEN_S = C(("δι", "ην", "αιτιαν"), mode="phrase", wit=SBL); assert DI_HEN_S.hits == [(1, 6), (1, 12)]
KAKOP = C(("κακοπαθ", "συγκακοπαθ")); assert KAKOP.hits == [(1, 8), (2, 3), (2, 9), (4, 5)]
KAKOP_S = C(("κακοπαθ", "συγκακοπαθ"), wit=SBL); assert KAKOP_S.hits == [(1, 8), (2, 3), (2, 9), (4, 5)]
SYNKAK = C(("συγκακοπαθ",)); assert SYNKAK.hits == [(1, 8)]
SYNKAK_S = C(("συγκακοπαθ",), wit=SBL); assert SYNKAK_S.hits == [(1, 8), (2, 3)]
SY_OUN = C(("συ", "ουν"), mode="phrase"); assert SY_OUN.hits == [(2, 1), (2, 3)]
SY_OUN_S = C(("συ", "ουν"), mode="phrase", wit=SBL); assert SY_OUN_S.hits == [(2, 1)]
OUN = C(("ουν",), mode="eq"); assert OUN.hits == [(1, 8), (2, 1), (2, 3), (2, 21), (4, 1)]
TEKN = C(("τεκν",)); assert TEKN.hits == [(1, 2), (2, 1)]
ENOIK = C(("ενωκ", "ενοικ")); assert ENOIK.hits == [(1, 5), (1, 14)]
EI_SAY = C(("ει",), "2.11", "2.13", "eq"); assert EI_SAY.hits == [(2, 11), (2, 12), (2, 12), (2, 13)]
EI_PRE = C(("ει",), "1.1", "2.10", "eq"); assert EI_PRE.hits == []
HYPOMEN = C(("υπομεν",)); assert HYPOMEN.hits == [(2, 10), (2, 12)]
ARN = C(("αρν",)); assert ARN.hits == [(2, 12), (2, 12), (2, 13)]
SYNV = C(("συναπ", "συζ", "συμβασ")); assert SYNV.hits == [(2, 11), (2, 11), (2, 12)]
FAITHFUL = C(("πιστοσ", "ο", "λογοσ"), mode="phrase"); assert FAITHFUL.hits == [(2, 11)]
FAITHFUL_S = C(("πιστοσ", "ο", "λογοσ"), mode="phrase", wit=SBL); assert FAITHFUL_S.hits == [(2, 11)]
PISTOS = C(("πιστοσ",), mode="eq"); assert PISTOS.hits == [(2, 11), (2, 13)]
EUANGEL = C(("ευαγγελ",)); assert EUANGEL.hits == [(1, 8), (1, 10), (2, 8), (4, 5)]
ELEOS = C(("ελεοσ",), mode="eq"); assert ELEOS.hits == [(1, 2), (1, 16), (1, 18)]
DOE = C(("δωη",), mode="eq"); assert DOE.hits == [(1, 16), (1, 18), (2, 7)]
DOE_S = C(("δωη",), mode="eq", wit=SBL); assert DOE_S.hits == [(1, 16), (1, 18), (2, 25)]
DAY_A = C(("εκεινην", "την", "ημεραν"), mode="phrase"); assert DAY_A.hits == [(1, 12)]
DAY_D = C(("εκεινη", "τη", "ημερα"), mode="phrase"); assert DAY_D.hits == [(1, 18), (4, 8)]
ONESIPH = C(("ονησιφ",)); assert ONESIPH.hits == [(1, 16), (4, 19)]
TAUTA = C(("ταυτα",), mode="eq"); assert TAUTA.hits == [(1, 12), (2, 2), (2, 14)]
STRAT = C(("στρατ",)); assert STRAT.hits == [(2, 3), (2, 4), (2, 4)]
EKOUS = C(("ηκουσ",)); assert EKOUS.hits == [(1, 13), (2, 2)]
PAR_EMOU = C(("παρ", "εμου"), mode="phrase"); assert PAR_EMOU.hits == [(1, 13), (2, 2)]
CHARI = C(("χαρι",), "1.1", "2.13"); assert CHARI.hits == [(1, 2), (1, 3), (1, 6), (1, 9), (2, 1)]
PNEUM = C(("πνευμ",)); assert PNEUM.hits == [(1, 7), (1, 14), (4, 22)]
assert first_word((1, 3)) == "χαριν" and first_word((1, 6)) == "δι" and first_word((1, 7)) == "ου" and first_word((1, 8)) == "μη"
assert first_word((1, 12)) == "δι" and first_word((1, 13)) == "υποτυπωσιν" and first_word((1, 15)) == "οιδασ" and first_word((2, 1)) == "συ"
assert first_word((2, 8)) == "μνημονευε" and first_word((2, 11)) == "πιστοσ" and first_word((2, 14)) == "ταυτα" and first_word((2, 3)) == "συ"
assert norm(SBL[(2, 3)].split()[0]) == "συγκακοπαθησον" and norm(RP[(1, 8)].split()[1]) == "ουν" and norm(RP[(1, 7)].split()[1]) == "γαρ"
assert norm(RP[(2, 11)].split()[4]) == "γαρ" and norm(RP[(1, 12)].split()[10]) == "γαρ"

WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.2"), ("1.3", "1.7"), ("1.3", "1.5"), ("1.6", "1.7"), ("1.6", "1.14"),
                                            ("1.6", "1.11"), ("1.12", "1.14"), ("1.8", "1.14"), ("1.8", "1.12"), ("1.13", "1.14"),
                                            ("1.13", "1.18"), ("1.15", "1.18"), ("1.3", "1.14"), ("2.1", "2.7"), ("2.1", "2.2"),
                                            ("2.3", "2.7"), ("1.15", "2.7"), ("2.8", "2.13"), ("2.8", "2.10"), ("2.11", "2.13"),
                                            ("2.1", "2.13"), ("2.8", "2.14"), ("1.3", "1.6"), ("1.6", "1.12")]}
assert WEB_WORDS == {("1.1", "1.2"): 41, ("1.3", "1.7"): 112, ("1.3", "1.5"): 70, ("1.6", "1.7"): 42, ("1.6", "1.14"): 227,
                     ("1.6", "1.11"): 148, ("1.12", "1.14"): 79, ("1.8", "1.14"): 185, ("1.8", "1.12"): 147, ("1.13", "1.14"): 38,
                     ("1.13", "1.18"): 120, ("1.15", "1.18"): 82, ("1.3", "1.14"): 297, ("2.1", "2.7"): 119, ("2.1", "2.2"): 40,
                     ("2.3", "2.7"): 79, ("1.15", "2.7"): 201, ("2.8", "2.13"): 108, ("2.8", "2.10"): 61, ("2.11", "2.13"): 47,
                     ("2.1", "2.13"): 227, ("2.8", "2.14"): 138, ("1.3", "1.6"): 96, ("1.6", "1.12"): 189}, WEB_WORDS
WEB_END_1_3_7 = web_ends("1.3", "1.7"); assert WEB_END_1_3_7 == [(1, 5), (1, 6), (1, 7)], WEB_END_1_3_7
WEB_END_1_3_5 = web_ends("1.3", "1.5"); assert WEB_END_1_3_5 == [(1, 5)], WEB_END_1_3_5
WEB_END_1_6_14 = web_ends("1.6", "1.14"); assert WEB_END_1_6_14 == [(1, 6), (1, 7), (1, 10), (1, 11), (1, 12), (1, 13), (1, 14)], WEB_END_1_6_14
WEB_END_1_8_14 = web_ends("1.8", "1.14"); assert WEB_END_1_8_14 == [(1, 10), (1, 11), (1, 12), (1, 13), (1, 14)], WEB_END_1_8_14
WEB_END_2_8_13 = web_ends("2.8", "2.13"); assert WEB_END_2_8_13 == [(2, 9), (2, 10), (2, 11), (2, 12), (2, 13)], WEB_END_2_8_13
assert ends(RP, "1.10", ",") and ends(SBL, "1.10", ",")

# ---- WEB paragraph starts (PARA) and marks standing inside a verse (MID) ----
PARA, MID = set(), set(); ch = None; flag = False; cur = None
for line in (SRC / "2Tim_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 2 TIMOTHY (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        cur = (ch, int(m.group(1)))
        if flag: PARA.add(cur); flag = False
    elif line.strip() and flag:
        MID.add(cur); flag = False
PARA_W1 = sorted(k for k in PARA if k <= (2, 14))
assert PARA_W1 == [(1, 1), (1, 3), (1, 6), (1, 13), (1, 15), (2, 1), (2, 8), (2, 14)], PARA_W1
MID_W1 = sorted(k for k in MID if k <= (2, 14)); assert MID_W1 == [(1, 12)], MID_W1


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
    return f"rp:2Tim.{r} {sl(RP, r, a, b)} against sbl:2Tim.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP 1:3-1:7') searched only those verses, and"
              " 'in RP 2 Timothy' means all 83 verses; a list with a verse twice shows its count, e.g. 2:12 (2); WEB word counts are"
              " whitespace tokens of 2Tim_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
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
              + (", ".join(f"2Tim.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 2Tim_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and the verse after the end "
              f"{'is' if nxt in PARA else 'is not'} one; WEB paragraph marks standing inside a verse of the span (MEASURED): {vl([k for k in ks if k in MID])} (rows end only at verse ends, so no such mark can be a seam); no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 2Tim.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "2Tim", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"2Tim.{a}-2Tim.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})



P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Thanksgiving and appeal not to be ashamed, 1:3-14)"
P3 = "P03 (Deserters and Onesiphorus, 1:15-18)"
P4 = "P04 (Strength, suffering and the faithful saying, 2:1-13)"
W = lambda a, b: f"web:2Tim.{a}-2Tim.{b}"
WW = WEB_WORDS

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,3)}, with the warrant {q('1.1',4,6)} and {q('1.1',7,13)} (EXTRACTED); onset seam grade A, the letter opening. Inside: RP ends 1:1 with a comma (MEASURED; the staged SBLGNT sets no mark there), and 1:2 names the addressee, {q('1.2',0,2)} (EXTRACTED), so 1:1 and 1:2 are one sentence with no finite verb (INFERRED). Close near: the greeting {q('1.2',3,14)}, {stop('1.2')} (EXTRACTED; RP's first full stop in the book stands at the end of 1:2, MEASURED). Close far: {q('1.3',0,3)} (EXTRACTED): a thanks formula with its own finite verb heads a new period, with no particle tying it to the greeting (INFERRED from the EXTRACTED words). Close seam grade A: near face A (the greeting closed by a full stop in both editions, MEASURED); far face A (the proem thanksgiving opens the body, INFERRED). The shared stem across the seam ({CHARI}, MEASURED: grace in the greeting, thanks in 1:3) is a word-play the writer notes but does not read as a tie (INFERRED).""",
[f"{W('1.1','1.2')} sender Paul, apostle through the will of God; addressee Timothy, beloved child; grace, mercy, peace",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.2',0,2)} addressee, inside the row",
 f"{q('1.2',3,14)} [WARRANT-close:near] greeting, full stop",
 f"{q('1.3',0,3)} [WARRANT-close:far] thanks formula opens the body"],
f"""Join the prescript to the thanksgiving that follows (1:1-5, {WW[('1.1','1.2')] + WW[('1.3','1.5')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 1:2 with a full stop (MEASURED), the prescript is a closed formula of sender, addressee and greeting (INFERRED), and 1:3 opens a new period on a thanks formula with its own finite verb (EXTRACTED). Second rival: end the row at 1:1; not taken, because RP ends 1:1 with a comma and 1:2 has no finite verb of its own (MEASURED and INFERRED), and verse numbers never license a seam. No other rival is live.""",
"Pauline letter prescript (sender, addressee, greeting)", "prescript", P1, "high",
f"""Sender named as apostle of Christ Jesus through the will of God, according to the promise of life in Christ Jesus; addressee named as beloved child; a three-member greeting with mercy between grace and peace (EXTRACTED for the words). {'T' + TEKN.only()[1:]} (MEASURED): the address of 1:2 is taken up by the vocative of 2:1 (INFERRED), a tie the writer uses at the 1:18/2:1 seam (W1-5). {'T' + ELEOS.only()[1:]} (MEASURED): mercy of the greeting returns in the wish for Onesiphorus (W1-4). Witness pair: the staged SBLGNT orders the name as Christ Jesus in 1:1 under critical signs (EXTRACTED; see the disclosures below); no seam rests on these words. The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  1:3-5 (fix pass: seam moved 1:7/8 -> 1:5/6, review M8-2Tim-002) =================
BOTH_ST_1_3_6 = [k for k in rng("1.3", "1.6") if k in RP_ST_1_3_7 and k in SBL_ST_1_3_7]; assert BOTH_ST_1_3_6 == [(1, 5)]
emit(("1.3", "1.5"),
f"""Onset near: {q('1.3',0,3)}, {q('1.3',4,10)} (EXTRACTED), with the prayer {q('1.3',11,17)} (EXTRACTED). Onset far: the greeting closed with the full stop of 1:2 (MEASURED). Onset seam grade A (see W1-1). Inside: the period runs on through participles, {q('1.4',0,2)}, {q('1.4',3,6)}, {q('1.4',7,9)} (EXTRACTED; RP ends 1:3 and 1:4 with commas and the staged SBLGNT sets no mark at either verse end, MEASURED), to {q('1.5',0,6)}, {q('1.5',7,19)} (EXTRACTED). RP full stops in 1:3-5 stand at {vl(RP_ST_1_3_5)} only, and in the staged SBLGNT at {vl(SBL_ST_1_3_5)} only; neither edition sets a raised point or question mark anywhere in 1:3-5 (MEASURED), so 1:3-5 is one period under the one main verb that heads it (INFERRED): the proem thanksgiving. The remembrance words carry the period ({MN_3_5}, MEASURED), and Timothy's faith 'in you' opens and closes 1:5 ({SOI_3_5}, MEASURED). Close near: {q('1.5',20,25)}, {stop('1.5')} (EXTRACTED): the thanksgiving ends on Paul's persuasion that the faith is in Timothy also (INFERRED); WEB ends 1:5 with a full stop (MEASURED). Close far: {q('1.6',0,2)} {q('1.6',3,9)} (EXTRACTED): the first main verb of the appeal, 'I remind you to rekindle', turns from thanksgiving to exhortation (INFERRED as a genre shift). Close seam grade B: near face A (the period is complete and both editions set a full stop, MEASURED); far face B, because 1:6 opens on a relative connective that points back to the faith just named ({DI_HEN}, MEASURED; the antecedent is INFERRED), and the remembrance stem and 'in you' cross the stop ({MN}, MEASURED; {SOI}, MEASURED). That back-pointing onset is the cost of this seam and the reason for the medium_low rating. 1:5 is still the only verse in 1:3-1:6 that both editions close with a full stop (MEASURED: RP at {vl(RP_ST_1_3_7)}, the staged SBLGNT at {vl(SBL_ST_1_3_7)}, in 1:3-7).""",
[f"{W('1.3','1.5')} thanks to God, constant remembrance in prayer, longing to see Timothy, remembering his tears, reminded of his sincere faith that lived first in Lois and Eunice and, Paul is persuaded, in him also",
 f"{q('1.3',0,3)} [WARRANT-onset:near] thanks formula opens the period",
 f"{q('1.2',3,14)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.5',20,25)} [WARRANT-close:near] persuaded the faith is in you also, full stop in both editions",
 f"{q('1.6',0,2)} [WARRANT-close:far] relative connective heads the appeal (points back: the cost of this seam)"],
f"""The writer's first draft: keep the thanksgiving and the start of the appeal together and cut at 1:7/1:8, giving 1:3-7 ({WW[('1.3','1.7')]} WEB words) and 1:8-14 ({WW[('1.8','1.14')]} WEB words) (MEASURED). Not taken (EXTRACTED, MEASURED and INFERRED): 1:7 opens {q('1.7',0,1)} (EXTRACTED), grounding the appeal of 1:6, and 1:8 opens {q('1.8',0,1)} (EXTRACTED), drawing its consequence from 1:7: cowardice and power in 1:7 answer shame and the power of God in 1:8 ({DEIL.only()}; {DYNAM}; {AISCH}; MEASURED; the for-then-therefore chain is INFERRED), so 1:7/8 cuts a construction that spans the seam; that cut also ran the thanksgiving across the full stop of 1:5 into the appeal, and size was its only further support, which never licenses a seam. Second rival: one row for the whole parent 1:3-14 ({WW[('1.3','1.14')]} WEB words, MEASURED), on the strength of the back-pointing onset of 1:6 and the dwelling stem that frames 1:5 and 1:14 ({ENOIK.only()}, MEASURED); not taken, because 1:5 closes a complete period with a full stop in both editions and 1:6 turns from thanksgiving to appeal on a new main verb (MEASURED and EXTRACTED; the genre shift is INFERRED). This rival is live and keeps the row at medium_low. Third rival: end at 1:6 (1:3-6, {WW[('1.3','1.6')]} WEB words, MEASURED; RP full stop at 1:6); not taken, because the staged SBLGNT has a raised point there (MEASURED) and 1:7 opens with 'for' grounding 1:6 (EXTRACTED and INFERRED), so it cannot head a row.""",
"Proem thanksgiving: one period of remembrance, longing and Timothy's inherited faith", "thanksgiving", P2, "medium_low",
f"""Thanks to God served with a pure conscience as the forefathers did; unceasing remembrance in prayers night and day; longing to see Timothy, remembering his tears, to be filled with joy; reminded of unfeigned faith that dwelt first in grandmother Lois and mother Eunice; persuaded it is in Timothy also (EXTRACTED for the words). {ENOIK} (MEASURED): the faith that dwelt (1:5) and the Spirit who dwells (1:14) frame the parent P02 across this row's close seam (INFERRED); it is a parent-level tie, weighed in the second rival. The row is under the band (see the WEB word count); length never licenses a seam or a merge. Witness pair: in 1:5 the staged SBLGNT reads an aorist participle for 'receiving' under a critical sign (EXTRACTED; see the disclosures below); no seam rests on it.""")

# ================= W1-3  1:6-14 (fix pass: onset moved to 1:6, review M8-2Tim-003) =================
emit(("1.6", "1.14"),
f"""Onset near: {q('1.6',0,2)} {q('1.6',3,9)}, {q('1.6',10,19)} (EXTRACTED): the first main verb of the appeal. Onset far: {q('1.5',20,25)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-2): the relative connective points back to the faith of 1:5 ({DI_HEN}, MEASURED; the antecedent is INFERRED), and the remembrance stem and 'in you' cross the stop ({MN}, MEASURED; {SOI}, MEASURED). Inside: {q('1.7',0,7)}, {q('1.7',8,13)} (EXTRACTED) grounds the appeal with 'for', and {q('1.8',0,7)}, {q('1.8',8,12)}, {q('1.8',13,19)} (EXTRACTED) draws its consequence with oun ({OUN}, MEASURED): cowardice and power in 1:7 answer shame and the power of God in 1:8 ({DEIL.only()}; {DYNAM}; {AISCH}; MEASURED; the for-then-therefore chain is INFERRED), so the chain 1:6-8 stays whole inside the row. The power of God in 1:8 is unfolded by a participle chain, {q('1.9',0,6)} (EXTRACTED), {q('1.10',0,10)}, {q('1.10',11,14)} (EXTRACTED), ending on the gospel, to which Paul was appointed: {q('1.11',0,9)} (EXTRACTED), the first full stop after 1:7 in both editions (MEASURED). Then Paul's own case: {q('1.12',0,5)}, {q('1.12',6,8)}; {q('1.12',9,12)} (EXTRACTED), the relative connective again pointing back (INFERRED; {DI_HEN}, MEASURED) and the shame verb of 1:8 taken up in the first person ({AISCH}, MEASURED; the echo is INFERRED). Then two imperatives to Timothy, {q('1.13',0,7)} (EXTRACTED) and {q('1.14',0,3)} (EXTRACTED). The deposit frames 1:12-14: {PARATHEK.only()} (MEASURED), Paul's deposit guarded by God (1:12) and the good deposit Timothy must guard (1:14) (INFERRED). RP full stops in 1:6-14 stand at {vl(RP_ST_1_6_14)} only; in the staged SBLGNT at {vl(SBL_ST_1_6_14)} only, which ends 1:6 and 1:13 with raised points (MEASURED). No inner seam is taken: 1:7 opens on 'for' and 1:8 on oun (EXTRACTED), 1:12 on a relative connective that points back (EXTRACTED and INFERRED), and 1:13-14 continue the appeal's imperatives with the deposit word tying 1:14 to 1:12 (MEASURED and INFERRED). Close near: {q('1.14',4,10)}, {stop('1.14')} (EXTRACTED): the charge ends on the indwelling Spirit ({ENOIK}, MEASURED; the frame with the faith that dwelt in 1:5 crosses the onset seam and is INFERRED). Close far: {q('1.15',0,1)} {q('1.15',2,9)} (EXTRACTED): an asyndetic verb of knowing turns to a report of desertion (INFERRED). Close seam grade B: near face A (the deposit frame closes and both editions set a full stop, MEASURED and INFERRED); far face B, because the shame verb crosses into 1:16 ({AISCH}, MEASURED) and 1:15-18 works as an example of the appeal (INFERRED), though 1:15 opens without connective (EXTRACTED) and WEB starts a paragraph there (MEASURED, orientation only).""",
[f"{W('1.6','1.14')} therefore Paul reminds Timothy to stir up the gift of God given through the laying on of his hands, for God gave a spirit not of fear but of power, love and self-control; so do not be ashamed of the testimony of the Lord or of Paul his prisoner, but suffer with the Good News by the power of God who saved and called us by his purpose and grace, now revealed by Christ who abolished death; Paul appointed preacher, apostle, teacher; so he suffers but is not ashamed; hold the pattern of sound words; guard the good deposit through the Holy Spirit",
 f"{q('1.6',3,5)} [WARRANT-onset:near] first main verb of the appeal (headed by a relative connective that points back)",
 f"{q('1.5',20,25)} [WARRANT-onset:far] the thanksgiving period closed, full stop in both editions",
 f"{q('1.8',0,1)} prohibition with oun, inside the row (the for-then-therefore chain of 1:7-8 kept whole)",
 f"{q('1.12',6,8)} Paul not ashamed, inside the row",
 f"{q('1.13',0,7)} imperative, inside the row (WEB paragraph at 1:13 not followed)",
 f"{q('1.14',0,3)} [WARRANT-close:near] guard the good deposit, full stop",
 f"{q('1.15',0,1)} [WARRANT-close:far] asyndetic report of desertion"],
f"""Divide at 1:12/1:13 and join 1:13-14 to the report that follows, giving 1:6-12 ({WW[('1.6','1.12')]} WEB words) and 1:13-18 ({WW[('1.13','1.18')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 1:12 (MEASURED), the shame stem frames 1:8 and 1:12 ({AISCH}, MEASURED), 1:13 opens asyndetically on a new imperative (EXTRACTED), and WEB starts a paragraph at 1:13 and marks one inside 1:12 (MEASURED, orientation only). This is a live rival. Not taken (MEASURED and INFERRED): the deposit word ties 1:12 to 1:14 across that seam ({PARATHEK.only()}, MEASURED); 1:13-14 are imperatives to Timothy that close the appeal begun at 1:6, while 1:15 turns to a report about others (INFERRED); and 1:13 'which you heard from me' hands forward to 2:2 rather than to 1:15 ({PAR_EMOU}, MEASURED). Second rival: cut at the full stop of 1:11, giving 1:6-11 ({WW[('1.6','1.11')]} WEB words) and 1:12-14 ({WW[('1.12','1.14')]} WEB words) (MEASURED); not taken, because 1:12 opens on a relative connective that points back to Paul's appointment (EXTRACTED and INFERRED). Third rival, the writer's first draft: 1:3-7 and 1:8-14 ({WW[('1.3','1.7')]} and {WW[('1.8','1.14')]} WEB words, MEASURED); not taken, because 1:7/8 cuts the chain in which {q('1.7',0,1)} grounds 1:6 and {q('1.8',0,1)} draws on 1:7 (EXTRACTED; the chain is INFERRED), and its only further warrant was size (see W1-2). The row is above the band ({WW[('1.6','1.14')]} WEB words, MEASURED); length never licenses a seam, and no inner break is supported by evidence other than size. The live rivals at 1:11/12 and 1:12/13, with the onset at 1:6 that points back, are the reason for the medium_low rating.""",
"Epistolary appeal: rekindle the gift and do not be ashamed, grounded in a confessional summary of the gospel and Paul's example", "exhortation", P2, "medium_low",
f"""Rekindle the gift of God through the laying on of Paul's hands; not a spirit of cowardice but of power, love and self-control; testimony of the Lord; Paul the prisoner; suffer together for the gospel by the power of God; saved and called with a holy calling, not by works but by purpose and grace given before eternal times, revealed now by the appearing of the Saviour; death abolished, life and incorruption brought to light; preacher, apostle and teacher of the nations; I know whom I have believed; able to guard my deposit until that day; pattern of sound words; faith and love in Christ Jesus; the good deposit guarded through the Holy Spirit who dwells in us (EXTRACTED for the words). {CHARISM.only()} (MEASURED). {PNEUM} (MEASURED): the spirit of 1:7 and the Holy Spirit of 1:14 both stand inside the row (INFERRED as a frame of the appeal). {EUANGEL} (MEASURED). {KAKOP} (MEASURED): suffering for the gospel (1:8) returns at 2:3 and 2:9 (INFERRED). {DAY_A} and {DAY_D} (MEASURED): 'that day' ties 1:12 to the wish of 1:18. WEB sets a full stop at the end of 1:10 where RP and the staged SBLGNT set commas (MEASURED); the Greek clause runs on, so 1:10 cannot be a seam. Witness pair: in 1:10 the staged SBLGNT sets critical signs around the name Jesus Christ and in 1:11 lacks 'of the nations' under a critical sign (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-4  1:15-18 =================
emit(("1.15", "1.18"),
f"""Onset near: {q('1.15',0,1)} {q('1.15',2,9)}, {q('1.15',10,14)} (EXTRACTED): an asyndetic verb of knowing opens a report on persons (INFERRED). Onset far: {q('1.14',0,3)}, full stop (EXTRACTED). Onset seam grade B (see W1-3). Inside: the contrast {q('1.16',0,6)}, {q('1.16',7,10)}, {q('1.16',11,16)} (EXTRACTED): Onesiphorus was not ashamed of Paul's chain, the one who did what 1:8 asks ({AISCH}, MEASURED; the reading as example is INFERRED). The narrative runs on through 1:17, {q('1.17',0,8)} (EXTRACTED), which RP ends with a dash and the staged SBLGNT with a dash (MEASURED), into the parenthetic wish {q('1.18',0,11)} (EXTRACTED), closed by a second dash in each edition (MEASURED); RP ends 1:16 with a comma (MEASURED), so 1:16-18 is one sentence broken by the wish (INFERRED). {DOE} (MEASURED): the two wishes for Onesiphorus' house and for him use the same optative (INFERRED as the form's mood). RP full stops in 1:15-18 stand at {vl(RP_ST_1_15_18)} only (MEASURED). Close near: {q('1.18',12,19)} (EXTRACTED), {stop('1.18')}: the report closes on Timothy's own knowledge of Ephesus (INFERRED). Close far: {q('2.1',0,3)}, {q('2.1',4,11)} (EXTRACTED). Close seam grade B: near face A (the report ends on a full stop in both editions and the parenthesis is closed, MEASURED); far face B, because 2:1 opens on 'you therefore', setting Timothy against the deserters and the example of Onesiphorus (INFERRED; {OUN}, MEASURED), though 2:1 heads a new charge with its own imperative and vocative (EXTRACTED). The chapter number at 2:1 is not used as a warrant.""",
[f"{W('1.15','1.18')} all in Asia turned away, Phygelus and Hermogenes among them; mercy on the house of Onesiphorus, who often refreshed Paul and was not ashamed of his chain, sought him in Rome and found him; may he find mercy in that day; his service at Ephesus Timothy knows",
 f"{q('1.15',0,1)} [WARRANT-onset:near] asyndetic report of desertion",
 f"{q('1.14',0,3)} [WARRANT-onset:far] guard the good deposit, full stop",
 f"{q('1.16',11,16)} Onesiphorus not ashamed of the chain, inside the row",
 f"{q('1.18',17,19)} [WARRANT-close:near] Timothy knows better, full stop",
 f"{q('2.1',0,3)} [WARRANT-close:far] 'you therefore, my child' opens the charge to be strong"],
f"""Join the report to the charge that follows, so that 'you therefore' of 2:1 stands with the deserters and Onesiphorus it answers (1:15-2:7, {WW[('1.15','2.7')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): the row would pass the band by a wide margin and merge a report on persons with a charge built on images (INFERRED); 2:1 opens with a vocative that renews the address of 1:2 ({TEKN.only()}, MEASURED) and an imperative of its own (EXTRACTED), and the onset that points back is graded on 2:1's face (W1-5). Second rival: begin the row at 1:13 (1:13-18, {WW[('1.13','1.18')]} WEB words, MEASURED, in the band); argued and not taken in W1-3, because the deposit word ties 1:14 back to 1:12 ({PARATHEK.only()}, MEASURED). The row is under the band ({WW[('1.15','1.18')]} WEB words, MEASURED); length never licenses a seam or a merge.""",
"Epistolary personal report: deserters contrasted with a faithful helper, with a wish-prayer", "personal_report", P3, "medium",
f"""All in Asia turned away; Phygelus and Hermogenes named; mercy on the house of Onesiphorus; he often refreshed Paul; not ashamed of his chain; in Rome he sought diligently and found; may the Lord grant him to find mercy from the Lord in that day; his service in Ephesus (EXTRACTED for the words). {ELEOS} (MEASURED): mercy of the greeting (1:2) returns twice for Onesiphorus. {ONESIPH} (MEASURED): the house greeted at 4:19 is the same family (INFERRED). {DAY_D} (MEASURED): 'that day' of 1:18 recalls 1:12 and returns at 4:8 (INFERRED). WEB 1:17 ends without a sentence mark (MEASURED), so no seam can stand at 1:16 or 1:17. Witness pair: in 1:17 the staged SBLGNT reads the positive adverb 'diligently' for the comparative under a critical sign (EXTRACTED; see the disclosures below); no seam rests on it.""")

# ================= W1-5  2:1-7 =================
emit(("2.1", "2.7"),
f"""Onset near: {q('2.1',0,3)}, {q('2.1',4,11)} (EXTRACTED). Onset far: {q('1.18',17,19)}, full stop (EXTRACTED). Onset seam grade B (see W1-4): the onset points back by 'you therefore' (INFERRED; {OUN}, MEASURED). Inside: {q('2.2',0,7)}, {q('2.2',8,11)}, {q('2.2',12,17)} (EXTRACTED): entrusting to faithful men ({PARATHOU.only()}, MEASURED; the echo of the deposit of 1:12-14 is INFERRED). Then {q('2.3',0,7)} (EXTRACTED), and three images: the soldier {q('2.4',0,6)} (EXTRACTED; {STRAT}, MEASURED), the athlete {q('2.5',0,10)} (EXTRACTED), the farmer {q('2.6',0,7)} (EXTRACTED). In RP the address 'you therefore' recurs at 2:3 ({SY_OUN.only()}, MEASURED); in the staged SBLGNT it stands only at 2:1 ({SY_OUN_S.only()}, MEASURED), where 2:3 opens instead on the compound 'suffer with' (EXTRACTED; {SYNKAK_S}, MEASURED). RP full stops in 2:1-7 stand at {vl(RP_ST_2_1_7)} (MEASURED), every verse; in the staged SBLGNT at {vl(SBL_ST_2_1_7)} only, which ends 2:1 with a comma and 2:4 and 2:5 with raised points (MEASURED). Close near: {q('2.7',0,2)}; {q('2.7',3,10)} (EXTRACTED), {stop('2.7')}: the call to consider closes the images and the wish (RP) gives the Lord as interpreter (INFERRED). Close far: {q('2.8',0,5)}, {q('2.8',9,12)} (EXTRACTED): an asyndetic imperative turns from images to the gospel itself (INFERRED). Close seam grade B: near face A (the summary command closes the images, with a full stop in both editions, MEASURED and INFERRED); far face B, because the suffering stem crosses the seam ({KAKOP}, MEASURED: 2:3 and 2:9), though 2:8 opens without connective on a new main verb (EXTRACTED).""",
[f"{W('2.1','2.7')} be strong in grace; commit what you heard to faithful men who can teach others; endure hardship as a good soldier; the soldier, the athlete crowned by the rules, the hardworking farmer first to share the crops; consider what I say, the Lord will give understanding",
 f"{q('2.1',0,3)} [WARRANT-onset:near] 'you therefore, my child' opens the charge",
 f"{q('1.18',17,19)} [WARRANT-onset:far] Timothy knows better, full stop",
 f"{q('2.3',0,7)} soldier image, inside the row",
 f"{q('2.7',0,2)} [WARRANT-close:near] consider what I say, full stop",
 f"{q('2.8',0,5)} [WARRANT-close:far] asyndetic 'remember Jesus Christ' opens the gospel and endurance"],
f"""One row for the whole charge of 2:1-13 ({WW[('2.1','2.13')]} WEB words, MEASURED), the strategy's parent P04: the suffering stem runs 2:3 to 2:9 ({KAKOP}, MEASURED), and endurance answers it in 2:10 and 2:12 ({HYPOMEN}, MEASURED). Not taken (MEASURED and INFERRED): the row would be well above the band, and 2:7 closes the images with a summary command and a full stop in both editions (MEASURED), so two literary units, the images and the gospel with its saying, would be merged only because the theme runs on (INFERRED). Second rival: cut at 2:2/2:3, giving 2:1-2 ({WW[('2.1','2.2')]} WEB words) and 2:3-7 ({WW[('2.3','2.7')]} WEB words) (MEASURED), since RP repeats 'you therefore' at 2:3 ({SY_OUN.only()}, MEASURED); not taken, because the staged SBLGNT lacks that phrase at 2:3 and ends 2:1 with a comma ({SY_OUN_S.only()}, MEASURED), so the RP repetition is the only signal, and both rows would fall far under the band (INFERRED). The onset that points back is the reason for the medium_low rating.""",
"Epistolary exhortation with three images (soldier, athlete, farmer)", "exhortation", P4, "medium_low",
f"""Be strengthened in the grace in Christ Jesus; what you heard from me through many witnesses; faithful men able to teach others; suffer hardship as a good soldier; no soldier entangles himself in the affairs of life; the athlete is not crowned unless he competes lawfully; the toiling farmer must first share the fruits; consider what I say (EXTRACTED for the words). {EKOUS} and {PAR_EMOU} (MEASURED): 2:2 takes up 1:13 (INFERRED). {DOE} (MEASURED), against {DOE_S.only()} (MEASURED): at 2:7 the staged SBLGNT reads a future indicative (EXTRACTED; see the disclosures below), so the close is a wish in RP and a promise in the SBLGNT (INFERRED as moods); either way 2:7 closes the images. Witness pair: in 2:3 the staged SBLGNT lacks 'you therefore', reads the compound 'suffer with' under a critical sign, and orders the name Christ Jesus under critical signs; in 2:7 it reads a singular relative under a critical sign (EXTRACTED; see the disclosures below); no seam rests on these words, and the 2:7 seam stands on full stops both editions carry (MEASURED).""")

# ================= W1-6  2:8-13 =================
emit(("2.8", "2.13"),
f"""Onset near: {q('2.8',0,5)}, {q('2.8',6,8)}, {q('2.8',9,12)} (EXTRACTED). Onset far: {q('2.7',0,2)}, full stop (EXTRACTED). Onset seam grade B (see W1-5). Inside: {q('2.9',0,6)}; {q('2.9',7,13)} (EXTRACTED), the suffering of Paul for the gospel ({KAKOP}, MEASURED); then {q('2.10',0,6)}, {q('2.10',7,11)} (EXTRACTED): Paul endures for the elect. Then the formula {q('2.11',0,2)} (EXTRACTED; {FAITHFUL.only()}, MEASURED, and the same in the staged SBLGNT, {FAITHFUL_S.only()}), followed by 'for' and four conditions: {q('2.11',3,7)}; {q('2.12',0,3)}; {q('2.12',4,8)}; {q('2.13',0,4)} (EXTRACTED); {EI_SAY} (MEASURED), and the {lab(('ει',), 'eq')} stands nowhere in RP 1:1-2:10 (MEASURED), so the conditional form marks the saying alone in this part (INFERRED as a literary marker). The saying is tied to 2:10 by its endurance verb ({HYPOMEN.only()}, MEASURED; the tie is INFERRED), which binds 2:8-10 and 2:11-13 into one row. RP full stops in 2:8-13 stand at {vl(RP_ST_2_8_13)} only; the staged SBLGNT has them at {vl(SBL_ST_2_8_13)} only (MEASURED); inside the saying the clauses are set off by raised points in both (MEASURED). Close near: {q('2.13',5,8)} (EXTRACTED), {stop('2.13')}: the saying ends on the faithfulness of 'that one' to himself (the referent, Christ Jesus of 2:8-10, is INFERRED; {PISTOS.only()}, MEASURED: the formula's 'faithful' returns as its last predicate, INFERRED as an inclusio). Close far: {q('2.14',0,1)}, {q('2.14',2,7)} (EXTRACTED): a new imperative opens the charge about quarrelling teachers (INFERRED). Close seam grade B: near face A (the saying is whole and both editions set a full stop, MEASURED); far face B, because the demonstrative 'these things' at the head of 2:14 points back to what precedes (EXTRACTED; {TAUTA}, MEASURED; the antecedent is INFERRED), though 2:14 heads a new period with its own imperative and WEB starts a paragraph there (MEASURED, orientation only).""",
[f"{W('2.8','2.13')} remember Jesus Christ raised from the dead, of David's seed, by my gospel, for which Paul suffers to the point of chains, but God's word is not chained; he endures all for the elect; the trustworthy saying: if we died with him we will live with him, if we endure we will reign, if we deny him he will deny us, if we are faithless he remains faithful, for he cannot deny himself",
 f"{q('2.8',0,5)} [WARRANT-onset:near] asyndetic 'remember Jesus Christ'",
 f"{q('2.7',0,2)} [WARRANT-onset:far] consider what I say, full stop",
 f"{q('2.11',0,2)} faithful-saying formula, inside the row (kept whole with its saying)",
 f"{q('2.13',5,8)} [WARRANT-close:near] he cannot deny himself, full stop",
 f"{q('2.14',0,1)} [WARRANT-close:far] 'remind them of these things' opens the next charge"],
f"""Divide at 2:10/2:11, giving the gospel and Paul's endurance 2:8-10 ({WW[('2.8','2.10')]} WEB words) and the faithful saying 2:11-13 ({WW[('2.11','2.13')]} WEB words) a row each (MEASURED): RP and the staged SBLGNT set a full stop at the end of 2:10 (MEASURED), and the saying is a set piece with its own formula and verse form (INFERRED). Not taken (MEASURED and INFERRED): the saying is introduced by 'for' after its formula (EXTRACTED) and its endurance verb takes up 2:10 ({HYPOMEN.only()}, MEASURED), so the saying works as the ground of Paul's endurance (INFERRED); the strategy requires the saying to stay whole with its formula, which both options keep, and two rows far under the band would separate the ground from what it grounds. Second rival: carry the row through 2:14, so that 'these things' stands with what it points to (2:8-14, {WW[('2.8','2.14')]} WEB words, MEASURED); not taken, because 2:14 heads the charge about quarrelling over words that runs on in 2:15-26 (INFERRED; that charge is W2's), and a demonstrative opening a new charge is the normal resumption at a seam (INFERRED). The seam 2:13/14 is the W1/W2 cut set by the strategy at a parent seam; W2 grades it from its own side. Third rival, shared with W1-5: one row for the whole charge 2:1-13 ({WW[('2.1','2.13')]} WEB words, MEASURED), argued and not taken there; it bears on this row's onset 2:7/8 as much as on W1-5's close, and it stays live (INFERRED). That shared merge rival, the live 2:10/11 division, and the 2:8-14 extension are the reason for the medium_low rating; only the sentence-safe seams and the whole faithful-saying formula keep the row above low.""",
"Gospel summary, apostolic suffering, and a faithful saying in four conditional lines", "faithful_saying", P4, "medium_low",
f"""Jesus Christ raised from the dead, of the seed of David, according to my gospel; suffering to the point of bonds as an evildoer; the word of God is not bound; enduring all for the sake of the elect, that they obtain salvation in Christ Jesus with eternal glory; died with, live with; endure, reign with; deny, he will deny; faithless, he remains faithful; he cannot deny himself (EXTRACTED for the words). {SYNV} (MEASURED): the 'with' compounds stand in the first two conditions only (INFERRED as a pattern). {ARN} (MEASURED): the deny stem runs from the third condition to the last line (INFERRED as the turn of the saying). {MN} (MEASURED): 'remember' (2:8) and 'remind' (2:14) stand on each side of the W1/W2 seam. WEB sets 2:11b-13 as poetry lines (MEASURED in 2Tim_web_paras.txt; orientation only). Witness pair: in 2:9 the staged SBLGNT has the unelided 'but', in 2:12 it reads a future for 'deny' under a critical sign, in 2:13 it has a critical sign before the infinitive, and at the far seam in 2:14 it has a critical sign at 'Lord' (EXTRACTED; see the disclosures below); no seam rests on these words.""")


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
        for f in ("boundary_rationale", "strongest_rejected_alternative"):
            if not re.search(r"\b(MEASURED|EXTRACTED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b", r[f]):
                sys.exit(f"{r['decision_id']} no tier word in {f}")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 13)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:13 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:13 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
