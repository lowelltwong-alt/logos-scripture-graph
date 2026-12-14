#!/usr/bin/env python3
"""Writer W1 build: 1 Timothy 1:1-3:16 (T743, lean process v1, writer part W1 of 2). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count, and every only/none claim, is computed and asserted here; every stem label in a row is
generated from the exact search key (lab()). Refuses to write on a failed assert.
Template: sp_durable/2Thess/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1Tim_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 113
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
    USED.append((r, a, b)); return f"rp:1Tim.{r} {sl(RP, r, a, b)}"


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
    def __init__(self, keys, a="1.1", b="6.21", mode="starts", wit=None):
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
        r = "RP 1 Timothy" if (self.a, self.b) == ("1.1", "6.21") else f"RP {self.a.replace('.', ':')}-{self.b.replace('.', ':')}"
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


B0, B1 = "1.1", "3.16"     # writer part W1
assert rng(B0, B1)[0] == (1, 1) and rng(B0, B1)[-1] == (3, 16) and len(rng(B0, B1)) == 51

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 2), (1, 4), (1, 7), (1, 11), (1, 14), (1, 16), (1, 17), (1, 20), (2, 2), (2, 4), (2, 7), (2, 8), (2, 10), (2, 11),
                    (2, 12), (2, 15), (3, 1), (3, 4), (3, 6), (3, 7), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13), (3, 15), (3, 16)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 2), (1, 7), (1, 11), (1, 14), (1, 16), (1, 17), (1, 20), (2, 2), (2, 4), (2, 7), (2, 8), (2, 10), (2, 12), (2, 14),
                     (2, 15), (3, 1), (3, 6), (3, 7), (3, 9), (3, 10), (3, 11), (3, 13), (3, 16)], SBL_STOPS
RP_QM = [k for k in rng(B0, B1) if QM in RP[k]]; assert RP_QM == [(3, 5)]
SBL_QM = [k for k in rng(B0, B1) if QM in SBL[k]]; assert SBL_QM == [(3, 5)]
CLOSES = ["1.2", "1.11", "1.17", "1.20", "2.7", "2.15", "3.7", "3.13", "3.16"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
assert ends(RP, "1.1", ",")
RP_ST_1_3_11 = stops(RP, "1.3", "1.11"); assert RP_ST_1_3_11 == [(1, 4), (1, 7), (1, 11)]
SBL_ST_1_3_11 = stops(SBL, "1.3", "1.11"); assert SBL_ST_1_3_11 == [(1, 7), (1, 11)]
assert ends(SBL, "1.4", "—") and ends(RP, "1.5", "·") and ends(RP, "1.8", ",") and ends(RP, "1.9", ",") and ends(RP, "1.10", ",")
RP_ST_1_12_17 = stops(RP, "1.12", "1.17"); assert RP_ST_1_12_17 == [(1, 14), (1, 16), (1, 17)]
assert RP[(1, 17)].count(".") == 2 and SBL[(1, 17)].count(".") == 1 and "αἰώνων· ἀμήν." in SBL[(1, 17)]
assert ends(RP, "1.13", "·") and ends(RP, "1.15", "·") and ends(SBL, "1.15", ",")
RP_ST_1_18_20 = stops(RP, "1.18", "1.20"); assert RP_ST_1_18_20 == [(1, 20)]
RP_ST_2_1_7 = stops(RP, "2.1", "2.7"); assert RP_ST_2_1_7 == [(2, 2), (2, 4), (2, 7)]
RP_ST_2_8_15 = stops(RP, "2.8", "2.15"); assert RP_ST_2_8_15 == [(2, 8), (2, 10), (2, 11), (2, 12), (2, 15)]
SBL_ST_2_8_15 = stops(SBL, "2.8", "2.15"); assert SBL_ST_2_8_15 == [(2, 8), (2, 10), (2, 12), (2, 14), (2, 15)]
assert ends(RP, "2.13", "·") and ends(RP, "2.14", "·") and ends(RP, "2.9", ",")
assert RP[(3, 1)].split()[2] == "λόγος·" and SBL[(3, 1)].split()[2] == "λόγος·" and ends(RP, "3.1", ".")
RP_ST_3_1_7 = stops(RP, "3.1", "3.7"); assert RP_ST_3_1_7 == [(3, 1), (3, 4), (3, 6), (3, 7)]
SBL_ST_3_1_7 = stops(SBL, "3.1", "3.7"); assert SBL_ST_3_1_7 == [(3, 1), (3, 6), (3, 7)]
assert ends(RP, "3.2", "·") and ends(RP, "3.3", "·") and SBL[(1, 1)][-1].isalpha() and RP[(3, 1)].count(".") == 1 == SBL[(3, 1)].count(".")
assert ":" in WEB[(3, 1)] and ends(SBL, "3.12", "·")
assert SBL[(3, 5)].startswith("(") and SBL[(3, 5)].endswith(";)") and ends(RP, "3.5", QM)
RP_ST_3_8_13 = stops(RP, "3.8", "3.13"); assert RP_ST_3_8_13 == [(3, 9), (3, 10), (3, 11), (3, 12), (3, 13)]
RP_ST_3_14_16 = stops(RP, "3.14", "3.16"); assert RP_ST_3_14_16 == [(3, 15), (3, 16)]
SBL_ST_3_14_16 = stops(SBL, "3.14", "3.16"); assert SBL_ST_3_14_16 == [(3, 16)]
assert ends(RP, "3.14", "·") and ends(SBL, "3.14", ",") and ends(SBL, "3.15", "·") and ends(RP, "4.1", ",")
assert RP[(3, 16)].split()[7] == "μυστήριον·" and SBL[(3, 16)].split()[7] == "μυστήριον·"

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
FAITHFUL = C(("πιστοσ", "ο", "λογοσ"), mode="phrase"); assert FAITHFUL.hits == [(1, 15), (3, 1), (4, 9)]
FAITHFUL_S = C(("πιστοσ", "ο", "λογοσ"), mode="phrase", wit=SBL); assert FAITHFUL_S.hits == [(1, 15), (3, 1), (4, 9)]
PARANG = C(("παραγγ", "παρηγγ")); assert PARANG.hits == [(1, 3), (1, 5), (1, 18), (4, 11), (5, 7), (6, 13), (6, 17)]
TIMOTH = C(("τιμοθ",)); assert TIMOTH.hits == [(1, 2), (1, 18), (6, 20)]
TEKNON = C(("τεκνον", "τεκνω"), mode="eq"); assert TEKNON.hits == [(1, 2), (1, 18)]
BLASPH = C(("βλασφ",)); assert BLASPH.hits == [(1, 13), (1, 20), (6, 1), (6, 4)]
PARAKAL = C(("παρακαλ", "παρεκαλ")); assert PARAKAL.hits == [(1, 3), (2, 1), (5, 1), (6, 2)]
PROSEUCH = C(("προσευχ",)); assert PROSEUCH.hits == [(2, 1), (2, 8), (5, 5)]
HOSAUTOS = C(("ωσαυτωσ",), mode="eq"); assert HOSAUTOS.hits == [(2, 9), (3, 8), (3, 11), (5, 25)]
GYN = C(("γυν",), "2.8", "3.16"); assert GYN.hits == [(2, 9), (2, 10), (2, 11), (2, 12), (2, 14), (3, 2), (3, 11), (3, 12)]
ANDR = C(("ανδρασ", "ανδροσ", "ανδρα", "ανδρεσ"), "2.1", "3.16", "eq"); assert ANDR.hits == [(2, 8), (2, 12), (3, 2), (3, 12)]
EPISKOP = C(("επισκοπ",)); assert EPISKOP.hits == [(3, 1), (3, 2)]
DIAKON = C(("διακον",)); assert DIAKON.hits == [(1, 12), (3, 8), (3, 10), (3, 12), (3, 13), (4, 6)]
DEI = C(("δει",), mode="eq"); assert DEI.hits == [(3, 2), (3, 7), (3, 15)]
DIABOL = C(("διαβολ",)); assert DIABOL.hits == [(3, 6), (3, 7), (3, 11)]
MYSTER = C(("μυστηρ",)); assert MYSTER.hits == [(3, 9), (3, 16)]
EUSEB = C(("ευσεβ",), "1.1", "3.16"); assert EUSEB.hits == [(2, 2), (3, 16)]
TAUTA = C(("ταυτα",), mode="eq"); assert TAUTA.hits == [(3, 14), (4, 6), (4, 11), (4, 15), (5, 7), (5, 21), (6, 2), (6, 11)]
GRAPH = C(("γραφ",)); assert GRAPH.hits == [(3, 14), (5, 18)]
AMEN = C(("αμην",), mode="eq"); assert AMEN.hits == [(1, 17), (6, 16), (6, 21)]
ELEETH = C(("ηλεηθ",)); assert ELEETH.hits == [(1, 13), (1, 16)]
NOM = C(("νομ", "ανομ"), "1.3", "1.11"); assert NOM.hits == [(1, 7), (1, 8), (1, 8), (1, 9), (1, 9)]
DIDASK = C(("ετεροδιδασκ", "νομοδιδασκ", "διδασκαλι"), "1.3", "1.11"); assert DIDASK.hits == [(1, 3), (1, 7), (1, 10)]
HETERO = C(("ετεροδιδασκ",)); assert HETERO.hits == [(1, 3), (6, 3)]
HYGIAIN = C(("υγιαιν",)); assert HYGIAIN.hits == [(1, 10), (6, 3)]
EUANGEL = C(("ευαγγελ",)); assert EUANGEL.hits == [(1, 11)]
EPISTEUTH = C(("επιστευθ",)); assert EPISTEUTH.hits == [(1, 11), (3, 16)]
CHARI = C(("χαρι",), "1.1", "3.16"); assert CHARI.hits == [(1, 2), (1, 12), (1, 14)]
SYNEID = C(("συνειδ",)); assert SYNEID.hits == [(1, 5), (1, 19), (3, 9), (4, 2)]
TINES = C(("τισιν", "τινεσ"), mode="eq"); assert TINES.hits == [(1, 3), (1, 6), (1, 19), (4, 1), (5, 15), (5, 24), (6, 10), (6, 21)]
SEMN = C(("σεμν",)); assert SEMN.hits == [(2, 2), (3, 4), (3, 8), (3, 11)]
HESYCH = C(("ησυχ",)); assert HESYCH.hits == [(2, 2), (2, 11), (2, 12)]
SOPHROSYN = C(("σωφροσυν",)); assert SOPHROSYN.hits == [(2, 9), (2, 15)]
OIK = C(("οικου", "οικων", "οικω"), "3.1", "3.16", "eq"); assert OIK.hits == [(3, 4), (3, 5), (3, 12), (3, 15)]
EKKLES = C(("εκκλησι",)); assert EKKLES.hits == [(3, 5), (3, 15), (5, 16)]
PNEUM = C(("πνευμ",)); assert PNEUM.hits == [(3, 16), (4, 1), (4, 1), (4, 12)]
SOTER = C(("σωτηρ",)); assert SOTER.hits == [(1, 1), (2, 3), (4, 10)]
SOZ = C(("σωθ", "σωσ", "σωζ")); assert SOZ.hits == [(1, 15), (2, 4), (2, 15), (4, 16)]
OUN = C(("ουν",), mode="eq"); assert OUN.hits == [(2, 1), (2, 8), (3, 2), (5, 14)]
PROT = C(("πρωτ",), "1.1", "3.16"); assert PROT.hits == [(1, 15), (1, 16), (2, 1), (2, 13), (3, 10)]
ADAM = C(("αδαμ",), mode="eq"); assert ADAM.hits == [(2, 13), (2, 14)]
ALETH = C(("αληθει",), "1.1", "3.16"); assert ALETH.hits == [(2, 4), (2, 7), (2, 7), (3, 15)]
PANT_ANTHR = C(("παντων", "ανθρωπων"), mode="phrase"); assert PANT_ANTHR.hits == [(2, 1), (4, 10)]
PANT = C(("παντασ", "παντων"), "2.1", "2.7", "eq"); assert PANT.hits == [(2, 1), (2, 1), (2, 2), (2, 4), (2, 6)]
assert [k for k in GYN.hits if k <= (2, 15)] == [(2, 9), (2, 10), (2, 11), (2, 12), (2, 14)] and [k for k in GYN.hits if k > (2, 15)] == [(3, 2), (3, 11), (3, 12)]
assert [k for k in DIAKON.hits if (3, 1) <= k <= (3, 16)] == [(3, 8), (3, 10), (3, 12), (3, 13)]
ELPIZ = C(("ελπιζ",)); assert ELPIZ.hits == [(3, 14)]
# 3:16: six finite verbs ending -the (writer's reading of the forms, INFERRED); counted by form ending, MEASURED
THE_316 = [norm(w) for w in RP[(3, 16)].split()[8:] if norm(w).endswith("θη")]
assert THE_316 == ["εφανερωθη", "εδικαιωθη", "ωφθη", "εκηρυχθη", "επιστευθη", "ανεληφθη"], THE_316
EN_316 = [norm(w) for w in RP[(3, 16)].split()[8:]].count("εν"); assert EN_316 == 5
assert norm(SBL[(3, 16)].split()[8]) == "οσ" and norm(RP[(3, 16)].split()[8]) == "θεοσ"
assert first_word((1, 3)) == "καθωσ" and first_word((1, 5)) == "το" and first_word((1, 8)) == "οιδαμεν" and first_word((1, 12)) == "και"
assert first_word((2, 1)) == "παρακαλω" and first_word((2, 8)) == "βουλομαι" and first_word((2, 9)) == "ωσαυτωσ" and first_word((3, 1)) == "πιστοσ"
assert first_word((3, 8)) == "διακονουσ" and first_word((3, 14)) == "ταυτα" and first_word((4, 1)) == "το" and first_word((1, 18)) == "ταυτην"
assert norm(SBL[(1, 12)].split()[0]) == "χαριν" and "Καὶ" not in SBL[(1, 12)]
assert all(norm(RP[k].split()[1]) == "δε" for k in [(1, 5), (1, 8), (1, 17), (3, 7), (4, 1)])

WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.2"), ("1.3", "1.11"), ("1.3", "1.7"), ("1.8", "1.11"), ("1.3", "1.4"),
                                            ("1.12", "1.17"), ("1.18", "1.20"), ("1.12", "1.20"), ("1.18", "2.7"), ("2.1", "2.7"),
                                            ("2.8", "2.15"), ("2.1", "2.8"), ("2.9", "2.15"), ("3.1", "3.7"), ("3.8", "3.13"),
                                            ("3.1", "3.13"), ("3.14", "3.16"), ("3.8", "3.16"), ("2.1", "2.15")]}
assert WEB_WORDS == {("1.1", "1.2"): 41, ("1.3", "1.11"): 190, ("1.3", "1.7"): 98, ("1.8", "1.11"): 92, ("1.3", "1.4"): 46,
                     ("1.12", "1.17"): 135, ("1.18", "1.20"): 64, ("1.12", "1.20"): 199, ("1.18", "2.7"): 192, ("2.1", "2.7"): 128,
                     ("2.8", "2.15"): 121, ("2.1", "2.8"): 146, ("2.9", "2.15"): 103, ("3.1", "3.7"): 123, ("3.8", "3.13"): 98,
                     ("3.1", "3.13"): 221, ("3.14", "3.16"): 80, ("3.8", "3.16"): 178, ("2.1", "2.15"): 249}, WEB_WORDS
WEB_END_1_3_11 = web_ends("1.3", "1.11"); assert WEB_END_1_3_11 == [(1, 4), (1, 7), (1, 11)], WEB_END_1_3_11
WEB_END_2_8_15 = web_ends("2.8", "2.15"); assert WEB_END_2_8_15 == [(2, 8), (2, 10), (2, 11), (2, 12), (2, 13), (2, 15)], WEB_END_2_8_15

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "1Tim_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 TIMOTHY (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_W1 = sorted(k for k in PARA if k <= (4, 1))
assert PARA_W1 == [(1, 1), (1, 3), (1, 8), (1, 12), (1, 18), (2, 1), (2, 8), (3, 1), (3, 8), (3, 14), (4, 1)], PARA_W1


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
    return f"rp:1Tim.{r} {sl(RP, r, a, b)} against sbl:1Tim.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP 1:3-1:11') searched only those verses, and"
              " 'in RP 1 Timothy' means all 113 verses; a list with a verse twice shows its count, e.g. 1:8 (2); WEB word counts are"
              " whitespace tokens of 1Tim_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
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
              + (", ".join(f"1Tim.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1Tim_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and the verse after the end "
              f"{'is' if nxt in PARA else 'is not'} one; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1Tim.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "1Tim", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"1Tim.{a}-1Tim.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Charge about false teachers and the law, 1:3-11)"
P3 = "P03 (Paul's thanksgiving and doxology, 1:12-17)"
P4 = "P04 (Charge to Timothy, 1:18-20)"
P5 = "P05 (Prayer and conduct in worship, 2:1-15)"
P6 = "P06 (Overseers and deacons, 3:1-13)"
P7 = "P07 (Purpose and the confession, 3:14-16)"
W = lambda a, b: f"web:1Tim.{a}-1Tim.{b}"
WW = WEB_WORDS

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,3)}, with the warrant {q('1.1',4,8)} (EXTRACTED); onset seam grade A, the letter opening. Inside: RP ends 1:1 with a comma (MEASURED; the staged SBLGNT sets no mark there), and 1:2 names the addressee, {q('1.2',0,4)} (EXTRACTED), so 1:1 and 1:2 are one sentence. Close near: the greeting {q('1.2',5,17)}, {stop('1.2')} (EXTRACTED; RP's first full stop in the book stands at the end of 1:2, MEASURED). Close far: {q('1.3',0,5)} (EXTRACTED): a comparative conjunction heads a new period, with no particle tying it to the greeting (INFERRED from the EXTRACTED words); the main clause the conjunction leads one to expect is not stated (the anacoluthon of 1:3-4 named in the strategy; the reading is INFERRED). Close seam grade A: near face A (the greeting closed by a full stop in both editions); far face A (a fresh period opening the body with the charge, INFERRED).""",
[f"{W('1.1','1.2')} sender Paul, apostle by command of God and Christ Jesus; addressee Timothy, true child in faith; grace, mercy, peace",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.2',0,4)} addressee, inside the row",
 f"{q('1.2',5,17)} [WARRANT-close:near] greeting, full stop",
 f"{q('1.3',0,5)} [WARRANT-close:far] the charge opens the body"],
f"""Join the prescript to the charge that follows as one opening frame (1:1-11, {WW[('1.1','1.2')] + WW[('1.3','1.11')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 1:2 with a full stop (MEASURED), the prescript is a closed formula of sender, addressee and greeting (INFERRED), and 1:3 opens a new period on a comparative conjunction (EXTRACTED). Second rival: end the row at 1:1 and give the addressee and greeting to the next row; not taken, because RP ends 1:1 with a comma and 1:2 has no finite verb of its own (MEASURED and INFERRED), and verse numbers never license a seam. No other rival is live.""",
"Pauline letter prescript (sender, addressee, greeting)", "prescript", P1, "high",
f"""Sender named with apostolic title by command of God our Saviour and Christ Jesus our hope; addressee named as true child in faith; a three-member greeting with mercy between grace and peace (EXTRACTED for the words). {'T' + TIMOTH.only()[1:]} (MEASURED): the name returns in the charge of 1:18 and the closing charge of 6:20; with it {TEKNON.only()} (MEASURED), so 1:18 takes up the address of 1:2 (INFERRED). {SOTER} (MEASURED). Witness pair: the staged SBLGNT orders the name as Christ Jesus in both places in 1:1 under critical signs, and has no 'our' after 'Father' in 1:2 under a critical sign (EXTRACTED; see the disclosures below); no seam rests on these words. The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  1:3-11 =================
emit(("1.3", "1.11"),
f"""Onset near: {q('1.3',0,5)} with the purpose {q('1.3',9,13)} (EXTRACTED). Onset far: the greeting closed with the full stop of 1:2 (MEASURED). Onset seam grade A (see W1-1). Inside: the charge runs on into {q('1.4',0,5)} (EXTRACTED); RP closes 1:4 with a full stop where the staged SBLGNT has a dash (MEASURED), which the writer reads as the end of the broken comparison (INFERRED). Then {q('1.5',0,4)} (EXTRACTED) takes up the charge of 1:3 by its noun ({PARANG}, MEASURED); {q('1.6',0,3)} (EXTRACTED) and {q('1.7',0,2)} (EXTRACTED) describe the would-be teachers, and RP sets a full stop at the end of 1:7 (MEASURED). Then {q('1.8',0,5)} (EXTRACTED) answers them on the law: a verb of knowing with the particle de, not a fresh head (INFERRED), and the subject of the law crosses 1:7/1:8 ({NOM}, MEASURED). The list of 1:9-10 ends on {q('1.10',5,12)} (EXTRACTED). The keys for teaching frame the row: {DIDASK} (MEASURED): a different teaching (1:3) and sound teaching (1:10) bracket the unit (the inclusio is INFERRED; {HETERO.only()}, MEASURED). RP full stops in 1:3-11 stand at {vl(RP_ST_1_3_11)} only; in the staged SBLGNT at {vl(SBL_ST_1_3_11)} only (MEASURED). Close near: {q('1.11',0,7)}, {q('1.11',8,10)}, {stop('1.11')} (EXTRACTED; {EUANGEL.only()}, MEASURED): the sound teaching is measured by the gospel entrusted to Paul (INFERRED). Close far: {q('1.12',0,2)} (EXTRACTED), a thanks formula; the staged SBLGNT has no 'and' before it (see the disclosure below). Close seam grade B: near face B, because the relative clause with the first-person pronoun at the end of 1:11 is the hinge into Paul's own story ({EPISTEUTH}, MEASURED; the hinge is INFERRED); far face B, because RP's opening 'and' ties the thanks back (EXTRACTED), though a thanks formula with its own finite verb heads a new period (INFERRED).""",
[f"{W('1.3','1.11')} charge to stay at Ephesus and command some not to teach otherwise or heed myths and genealogies; the goal of the charge is love; some have strayed into vain talk wanting to be teachers of the law; the law is good if used lawfully, laid down for the lawless, against whatever opposes sound teaching, according to the gospel entrusted to Paul",
 f"{q('1.3',0,5)} [WARRANT-onset:near] the charge opens on a comparative conjunction",
 f"{q('1.2',5,17)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.5',0,4)} the goal of the charge, inside the row (RP full stop at 1:4 not cut)",
 f"{q('1.8',0,5)} answer on the law, inside the row (WEB paragraph at 1:8 not followed)",
 f"{q('1.11',8,10)} [WARRANT-close:near] the gospel entrusted to Paul, full stop",
 f"{q('1.12',0,2)} [WARRANT-close:far] thanks formula opens the autobiography"],
f"""Divide at 1:7/1:8, giving the charge 1:3-7 ({WW[('1.3','1.7')]} WEB words) and the answer on the law 1:8-11 ({WW[('1.8','1.11')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 1:7 (MEASURED), 1:8 brings a new finite verb of knowing (EXTRACTED), and WEB starts a paragraph at 1:8 (MEASURED, orientation only). This is the live conventional rival and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): 1:8 opens on the particle de and answers the claim of 1:7 to be teachers of the law ({NOM}, MEASURED; the answer is INFERRED), so its onset points back; the teaching keys bracket 1:3 and 1:10 ({DIDASK}, MEASURED); and two rows under 100 WEB words would split one argument against the other teachers (INFERRED). Second rival: cut at the RP full stop of 1:4 (1:3-4, {WW[('1.3','1.4')]} WEB words, MEASURED); not taken, because the staged SBLGNT has a dash there and no stop (MEASURED) and 1:5 begins on the article with de and the noun of the charge of 1:3 (EXTRACTED), so it cannot head a unit (INFERRED). The row is longer than the band ({WW[('1.3','1.11')]} WEB words, MEASURED); the writer does not split one literary unit for size.""",
"Epistolary charge against other teachers, with a digression on the use of the law", "charge", P2, "medium_low",
f"""Urging to remain at Ephesus; command that some not teach otherwise nor heed myths and endless genealogies; the goal of the charge is love from a pure heart, good conscience and unfeigned faith; some have turned aside to empty talk, wanting to be teachers of the law; the law is good if used lawfully; a vice list of lawless, ungodly and sinners, killers, the immoral, slave-dealers, liars, perjurers; whatever opposes sound teaching; the gospel of the glory of the blessed God (EXTRACTED for the words). {TINES} (MEASURED): 'some' at 1:3 and 1:6 returns at 1:19 in the charge to Timothy (INFERRED). {SYNEID} (MEASURED): good conscience and faith of 1:5 return together at 1:19 (INFERRED), which binds W1-4 back to this row. {PARAKAL} (MEASURED): the urging of 1:3 returns at 2:1. Witness pair: in 1:4 the staged SBLGNT reads a compound noun for 'disputes' under a critical sign and ends the verse with a dash (EXTRACTED and MEASURED); 1:4 is quoted only in its first six words, which the pair share; no seam rests on the difference.""")

# ================= W1-3  1:12-17 =================
emit(("1.12", "1.17"),
f"""Onset near: {q('1.12',0,2)} {q('1.12',3,10)} (EXTRACTED), with the ground {q('1.12',11,14)} (EXTRACTED). Onset far: {q('1.11',8,10)}, full stop (EXTRACTED). Onset seam grade B (see W1-2): the entrusting of 1:11 and the counting faithful of 1:12 share the pist- root (INFERRED), and RP's opening 'and', absent from the staged SBLGNT (MEASURED, see the disclosure below), points back. Inside: the former life {q('1.13',0,7)} and the turn {q('1.13',8,9)} (EXTRACTED); {q('1.14',0,3)} (EXTRACTED); the faithful saying {q('1.15',0,6)}, {q('1.15',7,15)}, {q('1.15',16,19)} (EXTRACTED): the formula introduces the saying that follows it by the conjunction and stays with it, as the strategy binds ({FAITHFUL}, MEASURED); then {q('1.16',0,3)} (EXTRACTED), which repeats the turn of 1:13 ({ELEETH.only()}, MEASURED). RP full stops in 1:12-17 stand at {vl(RP_ST_1_12_17)} only, two of them in 1:17 (MEASURED). Close near: the doxology {q('1.17',0,9)}, {q('1.17',10,18)} (EXTRACTED), {stop('1.17')}; {AMEN} (MEASURED): the first amen of the letter seals the thanksgiving (INFERRED). Close far: {q('1.18',0,6)} (EXTRACTED). Close seam grade B: near face A (a doxology ending in amen, full stop in both editions); far face B, because the demonstrative 'this charge' points back to the charge of 1:3-5 ({PARANG}, MEASURED; the antecedent is INFERRED), though the verb of committing and the vocative with the name open a fresh address (EXTRACTED).""",
[f"{W('1.12','1.17')} thanks to Christ Jesus who appointed Paul to service though formerly a blasphemer and persecutor; mercy and overflowing grace; the faithful saying that Christ Jesus came to save sinners, of whom Paul is first; mercy shown as a pattern; doxology to the King of the ages",
 f"{q('1.12',0,2)} [WARRANT-onset:near] thanks formula",
 f"{q('1.11',8,10)} [WARRANT-onset:far] the gospel entrusted, full stop",
 f"{q('1.15',0,6)} faithful-saying formula with its saying, inside the row",
 f"{q('1.17',10,18)} [WARRANT-close:near] doxology with amen, full stop",
 f"{q('1.18',0,6)} [WARRANT-close:far] the charge is committed to Timothy by name"],
f"""Carry the thanksgiving on through the charge of 1:18-20 as one unit (1:12-20, {WW[('1.12','1.20')]} WEB words, MEASURED), since {BLASPH} (MEASURED) and the blasphemer of 1:13 has a counterpart in those handed over to learn not to blaspheme in 1:20 (INFERRED). Not taken (MEASURED and INFERRED): the doxology closed by amen and a full stop in both editions (MEASURED) is the strongest close device in the chapter (INFERRED), and 1:18 opens a direct address with a vocative and the name ({TIMOTH}, MEASURED). Second rival: begin the unit at 1:15 with the faithful saying; not taken, because the formula sits inside the account of mercy, which 1:16 resumes with the same verb ({ELEETH.only()}, MEASURED). The onset 'and' points back (EXTRACTED), so the row is rated medium and not high.""",
"Autobiographical thanksgiving with faithful saying and doxology", "thanksgiving", P3, "medium",
f"""Thanks for being strengthened, counted faithful and appointed to service; formerly blasphemer, persecutor and insolent; mercy because done ignorantly in unbelief; grace abounding with faith and love; the faithful saying; Paul first of sinners; display of patience as a pattern for those who would believe; King of the ages, incorruptible, invisible, only God (EXTRACTED for the words). {PROT} (MEASURED): 'first' at 1:15 and 1:16 is the hinge of the saying and its application (INFERRED). {CHARI} (MEASURED; 1:12 is the thanks idiom). {DIAKON} (MEASURED). Witness pair: in 1:12 the staged SBLGNT lacks the opening 'and' (critical sign); in 1:13 it reads the neuter article; in 1:16 it orders the name Christ Jesus and has a longer form of 'all', under critical signs; in 1:17 it lacks 'wise' under a critical sign and sets a raised point, not a full stop, before amen (EXTRACTED and MEASURED; see the disclosures below where quotations touch them). No seam rests on these, but the onset grade notes that the 'and' is RP's alone.""")

# ================= W1-4  1:18-20 =================
emit(("1.18", "1.20"),
f"""Onset near: {q('1.18',0,6)} (EXTRACTED), with the purpose {q('1.18',13,19)} (EXTRACTED). Onset far: {q('1.17',10,18)}, full stop (EXTRACTED). Onset seam grade B (see W1-3): the vocative with the name opens a direct charge (EXTRACTED), while the demonstrative and the noun of the charge point back to 1:3-5 ({PARANG}, MEASURED). Inside: {q('1.19',0,4)} (EXTRACTED), the pair of 1:5 again ({SYNEID}, MEASURED); the relative and the 'some' who made shipwreck ({TINES}, MEASURED); RP sets no full stop in 1:18-20 before the end of 1:20 (RP full stops in the range: {vl(RP_ST_1_18_20)} only, MEASURED), so the three verses are one sentence. Close near: {q('1.20',0,4)}, {q('1.20',5,12)} (EXTRACTED), {stop('1.20')}: the charge ends on the two named and the purpose of their discipline (INFERRED). Close far: {q('2.1',0,3)} (EXTRACTED): a verb of urging with the inferential particle oun and 'first of all' heading a series (the series reading is INFERRED; {OUN}, MEASURED; {PARAKAL}, MEASURED). Close seam grade B: near face A (the one-sentence charge closed by a full stop in both editions); far face B, because oun ties the urging back to the charge (INFERRED), though 2:1 turns from persons to the prayers of the assembly (INFERRED).""",
[f"{W('1.18','1.20')} the charge committed to Timothy according to the prophecies, to fight the good fight holding faith and a good conscience; some have made shipwreck, among them Hymenaeus and Alexander, handed over to Satan",
 f"{q('1.18',0,6)} [WARRANT-onset:near] charge committed to Timothy, vocative with the name",
 f"{q('1.17',10,18)} [WARRANT-onset:far] doxology with amen, full stop",
 f"{q('1.19',0,4)} faith and good conscience, inside the row",
 f"{q('1.20',5,12)} [WARRANT-close:near] handed over to Satan, full stop",
 f"{q('2.1',0,3)} [WARRANT-close:far] urging 'first of all' opens the instructions on prayer"],
f"""Give 1:18-20 to the instructions that follow as the head of the next section (1:18-2:7, {WW[('1.18','2.7')]} WEB words, MEASURED), reading the charge as the heading over chapters 2-3. Not taken (MEASURED and INFERRED): 1:18-20 is one sentence ended by a full stop in both editions (MEASURED), it names persons and a discipline that 2:1-7 does not take up (INFERRED), and 2:1 opens its own series with 'first of all' (EXTRACTED). Second rival: join 1:18-20 to the thanksgiving before it (see W1-3), or to the charge of 1:3-11 which it resumes ({PARANG}; {SYNEID}; MEASURED); not taken, because the doxology with amen at 1:17 stands between them (MEASURED) and a unit is not stretched over a doxology to collect an echo (INFERRED). The row is short ({WW[('1.18','1.20')]} WEB words, MEASURED) because the unit is short; its onset points back, so the row is rated medium.""",
"Personal charge to the delegate with named negative examples", "charge", P4, "medium",
f"""Committing the charge; child Timothy; the prophecies that led the way; the good warfare; faith and good conscience; shipwreck concerning the faith; Hymenaeus and Alexander; handed over to Satan to be taught not to blaspheme (EXTRACTED for the words). {BLASPH} (MEASURED): Paul once a blasphemer (1:13), the two disciplined that they may not blaspheme (1:20) (INFERRED). Witness pair: in 1:18 the staged SBLGNT has a different form of the verb of warfare under a critical sign, and in 1:20 it ends the verb of being taught without the final nu (EXTRACTED; see the disclosures below); no seam rests on them.""")

# ================= W1-5  2:1-7 =================
emit(("2.1", "2.7"),
f"""Onset near: {q('2.1',0,3)}, {q('2.1',4,11)} (EXTRACTED). Onset far: {q('1.20',5,12)}, full stop (EXTRACTED). Onset seam grade B (see W1-4). Inside: the purpose {q('2.2',8,18)} (EXTRACTED); the ground {q('2.3',0,9)} (EXTRACTED; the staged SBLGNT has no 'for' here, see the disclosure below) and its relative {q('2.4',0,4)} (EXTRACTED); the creed-like ground {q('2.5',0,11)} (EXTRACTED) and the ransom {q('2.6',0,5)} (EXTRACTED). The universal scope runs through the row: {PANT} (MEASURED), and {PANT_ANTHR.only()} (MEASURED). {SOTER} and {SOZ} (MEASURED): God our Saviour wills all to be saved (INFERRED). RP full stops in 2:1-7 stand at {vl(RP_ST_2_1_7)} only (MEASURED). Close near: {q('2.7',0,6)}, the oath {q('2.7',7,12)}, and {q('2.7',13,18)} (EXTRACTED), {stop('2.7')}: the relative chain from the ransom ends on Paul's commission to the nations (INFERRED; {ALETH}, MEASURED). Close far: {q('2.8',0,7)} (EXTRACTED): a new finite verb of wishing with oun ({OUN}, MEASURED) and the prayer stem again ({PROSEUCH}, MEASURED). Close seam grade B: near face A (the self-attestation closes the relative chain with a full stop in both editions, INFERRED and MEASURED); far face B, because oun and the prayer stem resume 2:1 across the seam (MEASURED; the resumption is INFERRED), though 2:8 turns to who prays and how (INFERRED).""",
[f"{W('2.1','2.7')} prayers for all people, for kings and those in authority, that we may live quietly in godliness; God our Saviour wants all to be saved; one God and one mediator who gave himself a ransom for all; Paul appointed herald, apostle and teacher of the nations",
 f"{q('2.1',0,3)} [WARRANT-onset:near] urging 'first of all'",
 f"{q('1.20',5,12)} [WARRANT-onset:far] the named two handed over, full stop",
 f"{q('2.5',0,11)} one God, one mediator, inside the row",
 f"{q('2.7',13,18)} [WARRANT-close:near] teacher of the nations in faith and truth, full stop",
 f"{q('2.8',0,7)} [WARRANT-close:far] wish that the men pray in every place"],
f"""Carry the row through 2:8, ending at the wish that the men pray in every place (2:1-8, {WW[('2.1','2.8')]} WEB words, then 2:9-15, {WW[('2.9','2.15')]} WEB words, MEASURED): oun and the prayer stem tie 2:8 back to 2:1 ({PROSEUCH}; {OUN}; MEASURED), and RP and the staged SBLGNT close 2:8 with a full stop (MEASURED). Not taken (MEASURED and INFERRED): 2:9 opens on {q('2.9',0,3)} (EXTRACTED; {HOSAUTOS}, MEASURED) and its infinitive {q('2.9',11,12)} (EXTRACTED) hangs on the verb of wishing in 2:8 (INFERRED), so a seam at 2:8/2:9 would cut a governing verb from its second object; 2:8 heads the instruction on men and women, which is one unit (INFERRED). Second rival: one row for the whole chapter (2:1-15, {WW[('2.1','2.15')]} WEB words, MEASURED); not taken, because the self-attestation and full stop at 2:7 close the argument on prayer for all (INFERRED and MEASURED), and two literary units are not merged only because the prayer theme continues.""",
"Exhortation to universal prayer grounded in a creedal statement", "exhortation", P5, "medium",
f"""Petitions, prayers, intercessions, thanksgivings for all people; kings and all in high position; a quiet and peaceful life in all godliness and dignity; good and acceptable before God our Saviour; knowledge of the truth; one God, one mediator, the man Christ Jesus; ransom for all; the testimony in its own times; herald and apostle; teacher of the nations (EXTRACTED for the words). {HESYCH} (MEASURED): the quiet life of 2:2 and the quietness asked of the woman in 2:11-12 share the stem across the seam (INFERRED as a link; no seam rests on it). {EUSEB} (MEASURED): godliness of 2:2 returns in the mystery of godliness of 3:16. Witness pair: in 2:3 the staged SBLGNT lacks 'for' under a critical sign, and in 2:7 it lacks 'in Christ' and marks the oath with dashes (EXTRACTED; see the disclosures below); the seam at 2:7 rests on the RP and SBLGNT full stops, which both editions carry (MEASURED).""")

# ================= W1-6  2:8-15 =================
emit(("2.8", "2.15"),
f"""Onset near: {q('2.8',0,7)} (EXTRACTED). Onset far: {q('2.7',13,18)}, full stop (EXTRACTED). Onset seam grade B (see W1-5). Inside: {q('2.9',0,3)} (EXTRACTED), whose infinitive {q('2.9',11,12)} hangs on the verb of 2:8 (INFERRED); RP full stops in 2:8-15 stand at {vl(RP_ST_2_8_15)} (MEASURED; the staged SBLGNT at {vl(SBL_ST_2_8_15)}, MEASURED). The instruction {q('2.11',0,6)} (EXTRACTED) and the prohibition {q('2.12',0,4)} (EXTRACTED; the staged SBLGNT orders the words differently under critical signs, see the disclosure below); the ground {q('2.13',0,5)} (EXTRACTED; {ADAM.only()}, MEASURED). The participants are men and women: {GYN} and {ANDR} (MEASURED); every hit of the gyn- stem in 2:8-15 falls in 2:9-14 (MEASURED), and the next are the overseer's and deacons' wives of 3:2, 3:11, 3:12 (MEASURED). Close near: {q('2.15',0,4)}, {q('2.15',5,14)} (EXTRACTED), {stop('2.15')}. {SOPHROSYN.only()} (MEASURED): the modesty of 2:9 returns at 2:15 and frames the instruction to women (the frame is INFERRED). Close far: {q('3.1',0,2)} (EXTRACTED), then a raised point and the saying {q('3.1',3,9)} (EXTRACTED). Close seam grade B: near face A (full stop in both editions at a completed conditional, with the framing stem); far face B, because the faithful-saying formula could look back to 2:15 (the rival below), though RP and the staged SBLGNT set a raised point after it and a full stop only at the end of 3:1 (MEASURED), which the writer reads as joining the formula to the saying on the overseer (INFERRED).""",
[f"{W('2.8','2.15')} men to pray lifting holy hands without anger; women to adorn themselves modestly with good works; a woman to learn in quietness and not to teach or have authority over a man; Adam formed first, Eve deceived; saved through childbearing if they continue in faith, love and holiness with self-control",
 f"{q('2.8',0,7)} [WARRANT-onset:near] wish that the men pray",
 f"{q('2.7',13,18)} [WARRANT-onset:far] self-attestation closed, full stop",
 f"{q('2.9',0,3)} 'likewise' the women, inside the row",
 f"{q('2.13',0,5)} ground from creation, inside the row",
 f"{q('2.15',5,14)} [WARRANT-close:near] continuance in faith, love, holiness with self-control, full stop",
 f"{q('3.1',0,2)} [WARRANT-close:far] faithful-saying formula opens the overseer unit"],
f"""Divide at 2:10/2:11 (2:8-10 and 2:11-15), where the topic turns from adornment to learning and teaching and RP and the staged SBLGNT set a full stop (MEASURED; WEB sentence ends in 2:8-15 at {vl(WEB_END_2_8_15)}, MEASURED). Not taken (INFERRED and MEASURED): the women addressed in 2:9-10 are the subject of 2:11-15, and the modesty stem frames 2:9 and 2:15 ({SOPHROSYN.only()}, MEASURED); the halves would be {WW[('2.8','2.15')]} WEB words cut in two below the band. Second rival, the strategy's hard seam: let the formula of 3:1 close this row as a seal on 2:15, as some readers take it (a reading of the tradition; no witness to it is staged, so its support here is UNAVAILABLE). Not taken here: it would need a row end inside 3:1 with a continuation flag, and RP and the staged SBLGNT set a raised point after the formula and a full stop only at the end of 3:1 (MEASURED); at 1:15 the formula stands with the saying that follows it ({FAITHFUL}, MEASURED). The rival bears on W1-7's onset more than on this row's close.""",
"Instructions on conduct of men and women in worship, with a scriptural ground", "exhortation", P5, "medium_low",
f"""Men praying in every place lifting holy hands without anger and dispute; women in seemly dress with modesty and self-control, not braids, gold, pearls or costly clothing but good works; a woman learning in quietness in all submission; not permitted to teach or to have authority over a man; Adam formed first, then Eve; the woman deceived came into transgression; saved through childbearing (EXTRACTED for the words). {HESYCH} (MEASURED). {PROT} (MEASURED): Adam 'first' in 2:13. {SOZ} (MEASURED): the will that all be saved in 2:4 and the woman saved in 2:15 (INFERRED as a link). Witness pair: in 2:8 the staged SBLGNT marks 'dispute' with a critical sign (its word is the same as RP's) and sets no comma before 'without', in 2:9 no article before 'women' and different forms in the list of ornaments, in 2:12 a different word order, and in 2:14 a compound participle, all under critical signs (EXTRACTED; see the disclosures below where quotations touch them); no seam rests on them.""")

# ================= W1-7  3:1-7 =================
emit(("3.1", "3.7"),
f"""Onset near: the formula {q('3.1',0,2)} (EXTRACTED), followed in RP and the staged SBLGNT by a raised point and the saying {q('3.1',3,9)} (EXTRACTED; RP's first full stop in 3:1 stands at its end, MEASURED). {FAITHFUL} (MEASURED; the same in the staged SBLGNT): the strategy binds the formula to the saying it introduces or follows, and the writer reads 3:1 as introducing (INFERRED). Onset far: {q('2.15',5,14)}, full stop (EXTRACTED). Onset seam grade B (see W1-6). Inside: the inference {q('3.2',0,5)} (EXTRACTED; {OUN}, MEASURED) heads the list of qualities, which runs through 3:3-4 (RP raised points at the ends of 3:2 and 3:3, MEASURED); the question {q('3.5',0,12)} (EXTRACTED), the one question mark in 1:1-3:16 ({vl(RP_QM)}, MEASURED; the staged SBLGNT sets the verse in parentheses, MEASURED); then {q('3.6',0,1)} (EXTRACTED). {EPISKOP.only()} (MEASURED); {DEI} (MEASURED). Close near: {q('3.7',0,9)}, {q('3.7',10,18)} (EXTRACTED), {stop('3.7')}: the second 'lest' clause of 3:6-7, each ending on 'of the devil' ({DIABOL}, MEASURED; at 3:11 the word is a plural meaning slanderers, INFERRED), closes the overseer's qualities (INFERRED). Close far: {q('3.8',0,2)} (EXTRACTED): a new office named verse-initially, with 'likewise' ({HOSAUTOS}, MEASURED). Close seam grade B: near face A (full stop in both editions at a completed purpose clause ending the list); far face B, because the accusative of 3:8 has no verb of its own and is read with 'must' of 3:2 and 3:7 (INFERRED).""",
[f"{W('3.1','3.7')} faithful saying: whoever aspires to oversight desires a good work; the overseer must be above reproach, husband of one wife, sober, hospitable, able to teach, not violent or greedy, managing his household; not a recent convert; well thought of by outsiders",
 f"{q('3.1',0,2)} [WARRANT-onset:near] faithful-saying formula with the saying on oversight",
 f"{q('2.15',5,14)} [WARRANT-onset:far] instruction to women closed, full stop",
 f"{q('3.2',0,5)} the overseer must, inside the row",
 f"{q('3.5',0,12)} parenthetic question, inside the row",
 f"{q('3.7',10,18)} [WARRANT-close:near] snare of the devil, full stop",
 f"{q('3.8',0,2)} [WARRANT-close:far] deacons 'likewise'"],
f"""Start the row after the formula, leaving the formula to close 2:15 (a row 3:1b-7 with a continuation flag on the row before): the strategy's hard seam, a live rival in the reading tradition (no witness to it is staged; its support here is UNAVAILABLE), and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT set a raised point after the formula and no full stop before the end of 3:1 (MEASURED), and WEB joins the formula to the saying with a colon (MEASURED); the saying 'a good work' is the matter the formula vouches for (INFERRED). Second rival: one row for overseers and deacons (3:1-13, {WW[('3.1','3.13')]} WEB words, MEASURED), since 3:8 is read with the 'must' of this row (INFERRED); not taken, because 3:8 names a new office and the full stop at 3:7 closes the overseer list in both editions (MEASURED), and two units are not merged because the verb is shared.""",
"Qualifications list for an office, introduced by a faithful saying", "qualification_list", P6, "medium_low",
f"""Aspiring to oversight; above reproach; husband of one wife; sober, self-controlled, orderly, hospitable, apt to teach; not a drunkard or striker, gentle, not quarrelsome, not a lover of money; ruling his own household with children in submission; not a novice, lest puffed up he fall into the judgment of the devil; a good testimony from outsiders (EXTRACTED for the words). {OIK} (MEASURED): the household of 3:4-5 returns at 3:12 and becomes the household of God at 3:15 (INFERRED). {EKKLES} (MEASURED). {SEMN} (MEASURED). Witness pair: in 3:2 the staged SBLGNT spells 'above reproach' with an added mu; in 3:3 it lacks 'not greedy for gain' under a critical sign; in 3:7 it lacks 'him' and marks the particle with a critical sign (EXTRACTED; see the disclosures below where quotations touch them); no seam rests on them.""")

# ================= W1-8  3:8-13 =================
emit(("3.8", "3.13"),
f"""Onset near: {q('3.8',0,2)} (EXTRACTED): the office named first in its verse, with 'likewise' ({HOSAUTOS}, MEASURED); {DIAKON} (MEASURED), and every hit of the stem in 3:1-3:16 falls in 3:8-13 (MEASURED). Onset far: {q('3.7',10,18)}, full stop (EXTRACTED). Onset seam grade B (see W1-7): the onset points back for its verb (INFERRED). Inside: {q('3.9',0,4)} (EXTRACTED), the testing {q('3.10',0,4)} (EXTRACTED), the women {q('3.11',0,2)} (EXTRACTED; 'likewise' again), and {q('3.12',0,4)} (EXTRACTED). RP full stops in 3:8-13 stand at {vl(RP_ST_3_8_13)} (MEASURED). Close near: the ground {q('3.13',0,7)}, {q('3.13',8,16)} (EXTRACTED), {stop('3.13')}: a gar clause naming the reward of those who served well closes the deacon list (INFERRED). Close far: {q('3.14',0,2)} (EXTRACTED; {GRAPH}, MEASURED): the writer steps out of the instructions to name his purpose in writing (INFERRED). Close seam grade B: near face A (a closing ground with a full stop in both editions); far face B, because 'these things' points back over what has been written (INFERRED; {TAUTA}, MEASURED).""",
[f"{W('3.8','3.13')} deacons likewise dignified, not double-tongued, holding the mystery of the faith with a clear conscience; tested first; women likewise; deacons husbands of one wife managing their households; those who serve well gain good standing and boldness",
 f"{q('3.8',0,2)} [WARRANT-onset:near] deacons 'likewise'",
 f"{q('3.7',10,18)} [WARRANT-onset:far] overseer list closed, full stop",
 f"{q('3.11',0,2)} women 'likewise', inside the row",
 f"{q('3.13',0,7)} [WARRANT-close:near] reward of those who served well, full stop",
 f"{q('3.14',0,2)} [WARRANT-close:far] 'these things I write to you'"],
f"""Join 3:8-13 to the overseer list (3:1-13, {WW[('3.1','3.13')]} WEB words, MEASURED), since the accusative of 3:8 is read with the 'must' of 3:2 and 3:7 (INFERRED). Not taken (MEASURED and INFERRED): 3:8 names a new office first in its verse (EXTRACTED), the deacon stem holds the row ({DIAKON}, MEASURED), and the full stop at 3:7 closes the overseer list in both editions (MEASURED); a shared verb does not merge two units. Second rival: carry the row through 3:14-16 as the close of the church order (3:8-16, {WW[('3.8','3.16')]} WEB words, MEASURED); not taken, because 3:14 opens with the writer's own purpose (EXTRACTED) and the confession of 3:16 is not about deacons (INFERRED). The onset points back for its verb, so the row is rated medium.""",
"Qualifications list for a second office", "qualification_list", P6, "medium",
f"""Dignified; not double-tongued; not given to much wine; not greedy for gain; holding the mystery of the faith in a pure conscience; tested first, then serving if blameless; women dignified, not slanderers, sober, faithful in all things; husbands of one wife, ruling children and households well; good standing and much boldness in the faith in Christ Jesus (EXTRACTED for the words). {MYSTER.only()} (MEASURED): the mystery of the faith (3:9) and the mystery of godliness (3:16) (INFERRED as a link; no seam rests on it). {SYNEID} (MEASURED). {SEMN} (MEASURED). {OIK} (MEASURED). Witness pair: in 3:11 the staged SBLGNT spells 'sober' differently and in 3:12 sets a raised point at the end of the verse (MEASURED); no quoted place in this row differs, see the line below.""")

# ================= W1-9  3:14-16 =================
emit(("3.14", "3.16"),
f"""Onset near: {q('3.14',0,2)}, {q('3.14',3,7)} (EXTRACTED; the staged SBLGNT has a different phrase for 'soon' under critical signs, see the disclosure below; no seam rests on it). Onset far: {q('3.13',8,16)}, full stop (EXTRACTED). Onset seam grade B (see W1-8). Inside: {q('3.15',0,10)} (EXTRACTED), the 'must' of the church order now said of conduct in God's household ({DEI}; {OIK}, MEASURED); {q('3.15',11,20)} (EXTRACTED; {EKKLES}, MEASURED). RP full stops in 3:14-16 stand at {vl(RP_ST_3_14_16)}; the staged SBLGNT has its only one at {vl(SBL_ST_3_14_16)} (MEASURED), so in the staged SBLGNT 3:14-16 is one sentence. Then the confession: {q('3.16',0,7)} (EXTRACTED; raised point in both editions, MEASURED), and six lines, from {q('3.16',8,11)} to {q('3.16',23,25)} (EXTRACTED): six verbs ending -the ({len(THE_316)}, MEASURED by form ending; that they are finite passives is INFERRED), five of them with en ({EN_316}, MEASURED). The confession stays whole, as the strategy binds. Close near: {q('3.16',23,25)}, {stop('3.16')}. Close far: {q('4.1',0,4)}, {q('4.1',5,12)} (EXTRACTED): the Spirit's saying about later times, a new subject with de (INFERRED; {PNEUM}, MEASURED: the stem crosses the seam). Close seam grade B: near face A (the confession closed by a full stop in both editions); far face B, because the de and the Spirit set the apostasy against the confession just made (INFERRED), though 4:1 opens a new topic with its own finite verb (EXTRACTED).""",
[f"{W('3.14','3.16')} Paul writes, hoping to come soon, so that Timothy may know how to behave in the household of God, the church of the living God, pillar and support of the truth; the great mystery of godliness confessed in six lines",
 f"{q('3.14',0,2)} [WARRANT-onset:near] 'these things I write to you'",
 f"{q('3.13',8,16)} [WARRANT-onset:far] deacon list closed, full stop",
 f"{q('3.16',0,7)} confession formula, inside the row",
 f"{q('3.16',23,25)} [WARRANT-close:near] last line of the confession, full stop",
 f"{q('4.1',0,4)} [WARRANT-close:far] the Spirit's saying opens the warning about later times"],
f"""Divide at 3:15/3:16, giving the purpose 3:14-15 and the confession 3:16 as two rows: RP sets a full stop at the end of 3:15 (MEASURED). Not taken (MEASURED and INFERRED): the staged SBLGNT has a raised point there and no full stop in 3:14-16 before the end of 3:16 (MEASURED); 3:16 opens with 'and' (EXTRACTED) and confesses the truth of which 3:15 calls the church the pillar ({ALETH}, MEASURED; the link is INFERRED); and both halves would be short units cut from one. Second rival: join the confession to the warning of 4:1-5 as its foil (the contrast of the de in 4:1); not taken, because the full stop at 3:16 stands in both editions (MEASURED) and 4:1 has its own subject and finite verb (EXTRACTED), and W2 owns 4:1. The row is short ({WW[('3.14','3.16')]} WEB words, MEASURED) because the unit is short; its onset points back, so the row is rated medium.""",
"Statement of purpose with a hymnic confession", "purpose_and_confession", P7, "medium",
f"""Hoping to come soon; if delayed; conduct in the household of God; the church of the living God; pillar and foundation of the truth; confessedly great the mystery of godliness; manifested in flesh, vindicated in spirit, seen by angels, proclaimed among nations, believed in the world, taken up in glory (EXTRACTED for the words). {EUSEB} (MEASURED). {MYSTER.only()} (MEASURED). {EPISTEUTH} (MEASURED). {ELPIZ.only()} (MEASURED). Witness pair: the staged SBLGNT reads a relative pronoun where RP reads 'God' at the head of the confession, under a critical sign, and spells 'taken up' with an added mu (EXTRACTED; see the disclosures below). The confession's six lines stand whole in either reading; no seam rests on the variant.""")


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
        for f in ("boundary_rationale", "strongest_rejected_alternative"):
            if not re.search(r"\b(MEASURED|EXTRACTED|INFERRED|ASSUMED|REPORTED|UNAVAILABLE)\b", r[f]):
                sys.exit(f"{r['decision_id']} no tier word in {f}")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 16)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:16 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:16 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
