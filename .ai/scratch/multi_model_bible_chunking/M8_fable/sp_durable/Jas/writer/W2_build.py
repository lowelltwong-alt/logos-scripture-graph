#!/usr/bin/env python3
"""Writer W2 build: James 3:1-5:20 (T747, lean process v1, writer part W2 of two). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, the primary); every count and every only/none/absent claim is computed and asserted here; every stem label is generated
from the exact search key it names; every SBLGNT difference inside a quoted span is disclosed by collation. Refuses to write on a
failed assert. Template: sp_durable/2Tim/writer/W2_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W2.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Jas_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB)
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—\u037e"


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
    """places in verse order; a verse with more than one hit carries its count, e.g. 3:6 (2)"""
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


BK0, BK1 = "1.1", "5.20"   # whole book: every "only" / "none" claim is made over this range
P0, P1 = "3.1", "5.20"     # this writer part
assert KEYS[0] == (1, 1) and KEYS[-1] == (5, 20) and len(KEYS) == 108
QM = ";"                   # the staged RP carries the Greek question mark as U+003B
QM2 = "\u037e"             # the staged SBLGNT carries it as U+003B in some verses and as U+037E in others (MEASURED below)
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
RP_QM = [k for k in rng(P0, P1) if QM in RP[k]]
assert RP_QM == [(3, 11), (3, 12), (3, 13), (4, 1), (4, 4), (4, 5), (4, 12), (4, 14), (5, 13), (5, 14)], RP_QM
SBL_QM = [k for k in rng(P0, P1) if QM in SBL[k] or QM2 in SBL[k]]
assert SBL_QM == [(3, 11), (3, 12), (3, 13), (4, 1), (4, 4), (4, 5), (4, 12), (5, 6), (5, 13), (5, 14)], SBL_QM
assert QM2 not in "".join(RP.values())
CLOSES = ["2.26", "3.12", "3.18", "4.10", "4.17", "5.11", "5.12", "5.18", "5.20"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
assert ends(RP, "4.12", QM) and ends(SBL, "4.12", QM) and ends(RP, "5.6", ".") and ends(SBL, "5.6", QM2)
assert ends(RP, "3.1", ".") and ends(SBL, "3.1", "·")
assert ends(RP, "3.7", "·") and ends(RP, "3.9", "·") and ends(RP, "4.2", "·") and ends(RP, "4.13", "·") and ends(RP, "5.2", "·") and ends(RP, "5.14", "·")
assert ends(RP, "5.19", ",") and ends(SBL, "5.19", ",")
assert ends(RP, "4.6", ".") and ends(SBL, "4.6", ".") and ends(RP, "3.8", ".") and ends(SBL, "3.8", ".") and ends(RP, "5.8", ".") and ends(SBL, "5.8", ".")
RP_QM_3_1_12 = [k for k in rng("3.1", "3.12") if QM in RP[k]]; assert RP_QM_3_1_12 == [(3, 11), (3, 12)]
RP_QM_4_1_10 = [k for k in rng("4.1", "4.10") if QM in RP[k]]; assert RP_QM_4_1_10 == [(4, 1), (4, 4), (4, 5)]
N_QM_5_13 = RP[(5, 13)].count(QM); assert N_QM_5_13 == 2
N_STOP_5_13 = RP[(5, 13)].count("."); assert N_STOP_5_13 == 2 and SBL[(5, 13)].count(".") == 1

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_ADEL = ("αδελφοι",); ADEL = hits(K_ADEL, BK0, BK1, "eq")
assert ADEL == [(1, 2), (1, 16), (1, 19), (2, 1), (2, 5), (2, 14), (3, 1), (3, 10), (3, 12), (4, 11), (5, 7), (5, 9), (5, 10), (5, 12), (5, 19)], ADEL
ADEL_S = hits(K_ADEL, BK0, BK1, "eq", SBL); assert ADEL_S == ADEL
K_ADEL_MOU = ("αδελφοι", "μου"); ADEL_MOU = phrase(BK0, BK1, K_ADEL_MOU)
assert ADEL_MOU == [(1, 2), (1, 16), (1, 19), (2, 1), (2, 5), (2, 14), (3, 1), (3, 10), (3, 12), (5, 10), (5, 12)], ADEL_MOU
K_GLOSS = ("γλωσσ",); GLOSS = hits(K_GLOSS, BK0, BK1); assert GLOSS == [(1, 26), (3, 5), (3, 6), (3, 6), (3, 8)]
K_DIDASK = ("διδασκαλ",); DIDASK = hits(K_DIDASK, BK0, BK1); assert DIDASK == [(3, 1)]
K_SOPH = ("σοφ",); SOPH = hits(K_SOPH, BK0, BK1); assert SOPH == [(1, 5), (3, 13), (3, 13), (3, 15), (3, 17)]
K_ZEL = ("ζηλ",); ZEL = hits(K_ZEL, BK0, BK1); assert ZEL == [(3, 14), (3, 16), (4, 2)]
K_ERITH = ("εριθει",); ERITH = hits(K_ERITH, BK0, BK1); assert ERITH == [(3, 14), (3, 16)]
K_EIREN = ("ειρην",); EIREN = hits(K_EIREN, BK0, BK1); assert EIREN == [(2, 16), (3, 17), (3, 18), (3, 18)]
K_KARP = ("καρπ",); KARP = hits(K_KARP, BK0, BK1); assert KARP == [(3, 17), (3, 18), (5, 7), (5, 18)]
K_ANO = ("ανωθεν",); ANO = hits(K_ANO, BK0, BK1, "eq"); assert ANO == [(1, 17), (3, 15), (3, 17)]
K_POLEM = ("πολεμ",); POLEM = hits(K_POLEM, BK0, BK1); assert POLEM == [(4, 1), (4, 2)]
K_MACH = ("μαχ",); MACH = hits(K_MACH, BK0, BK1); assert MACH == [(4, 1), (4, 2)]
K_HEDON = ("ηδον",); HEDON = hits(K_HEDON, BK0, BK1); assert HEDON == [(4, 1), (4, 3)]
K_KOSM = ("κοσμ",); KOSM = hits(K_KOSM, BK0, BK1); assert KOSM == [(1, 27), (2, 5), (3, 6), (4, 4), (4, 4)]
K_GRAPH = ("γραφ",); GRAPH = hits(K_GRAPH, BK0, BK1); assert GRAPH == [(2, 8), (2, 23), (4, 5)]
K_TAPEIN = ("ταπειν",); TAPEIN = hits(K_TAPEIN, BK0, BK1); assert TAPEIN == [(1, 9), (1, 10), (4, 6), (4, 10)]
K_OUN = ("ουν",); OUN = hits(K_OUN, BK0, BK1, "eq"); assert OUN == [(4, 4), (4, 7), (4, 17), (5, 7)]
OUN_S = hits(K_OUN, BK0, BK1, "eq", SBL); assert OUN_S == [(4, 4), (4, 7), (4, 17), (5, 7), (5, 16)]
K_KATALAL = ("καταλαλ",); KATALAL = hits(K_KATALAL, BK0, BK1); assert KATALAL == [(4, 11), (4, 11), (4, 11)]
K_NOM = ("νομ",); NOM = hits(K_NOM, BK0, BK1)
assert NOM == [(1, 25), (2, 8), (2, 9), (2, 10), (2, 11), (2, 12), (4, 11), (4, 11), (4, 11), (4, 11), (4, 12)], NOM
K_KRIN = ("κριν", "κριτ", "κριθ"); KRIN = hits(K_KRIN, BK0, BK1)
K_PRON2 = ("συ", "σου", "σοι", "σε"); K_SEAUT = ("σεαυτ",)
PRON2_PART = sorted(hits(K_PRON2, P0, P1, "eq") + hits(K_SEAUT, P0, P1)); assert PRON2_PART == [(4, 12)], PRON2_PART
K_AGE = ("αγε", "νυν"); AGE = phrase(BK0, BK1, K_AGE); assert AGE == [(4, 13), (5, 1)]
K_AYR = ("αυριον",); AYR = hits(K_AYR, BK0, BK1, "eq"); assert AYR == [(4, 13), (4, 14)]
K_KAUCH = ("καυχ", "κατακαυχ"); KAUCH = hits(K_KAUCH, BK0, BK1); assert KAUCH == [(1, 9), (2, 13), (3, 14), (4, 16), (4, 16)]
K_PLOUT = ("πλουσ", "πλουτ"); PLOUT = hits(K_PLOUT, BK0, BK1); assert PLOUT == [(1, 10), (1, 11), (2, 5), (2, 6), (5, 1), (5, 2)]
K_KLAUS = ("κλαυσατε",); KLAUS = hits(K_KLAUS, BK0, BK1, "eq"); assert KLAUS == [(4, 9), (5, 1)]
K_TALAIP = ("ταλαιπωρ",); TALAIP = hits(K_TALAIP, BK0, BK1); assert TALAIP == [(4, 9), (5, 1)]
K_ANTIT = ("αντιτασσεται",); ANTIT = hits(K_ANTIT, BK0, BK1, "eq"); assert ANTIT == [(4, 6), (5, 6)]
K_DIKAI = ("δικαι",); DIKAI = hits(K_DIKAI, BK0, BK1); assert DIKAI == [(1, 20), (2, 23), (2, 24), (3, 18), (5, 6), (5, 16)]
K_MAKRO = ("μακροθυμ",); MAKRO = hits(K_MAKRO, BK0, BK1); assert MAKRO == [(5, 7), (5, 7), (5, 8), (5, 10)]
K_PAROUS = ("παρουσι",); PAROUS = hits(K_PAROUS, BK0, BK1); assert PAROUS == [(5, 7), (5, 8)]
K_HYPOM = ("υπομον", "υπομεν"); HYPOM = hits(K_HYPOM, BK0, BK1); assert HYPOM == [(1, 3), (1, 4), (1, 12), (5, 11), (5, 11)]
K_IDOU = ("ιδου", "ιδε"); IDOU = hits(K_IDOU, BK0, BK1, "eq"); assert IDOU == [(3, 3), (3, 4), (3, 5), (5, 4), (5, 7), (5, 9), (5, 11)]
K_OATH = ("ομνυ", "ορκ"); OATH = hits(K_OATH, BK0, BK1); assert OATH == [(5, 12), (5, 12)]
K_PRO = ("προ", "παντων"); PRO = phrase(BK0, BK1, K_PRO); assert PRO == [(5, 12)]
K_INAME = ("ινα", "μη"); INAME = phrase(BK0, BK1, K_INAME); assert INAME == [(5, 9), (5, 12)], INAME
K_PRAY = ("προσευχ", "προσευξ", "προσηυξ", "ευχ"); PRAY = hits(K_PRAY, BK0, BK1)
assert PRAY == [(5, 13), (5, 14), (5, 15), (5, 16), (5, 17), (5, 17), (5, 18)], PRAY
K_TIS = ("τισ", "εν", "υμιν"); TIS = phrase(BK0, BK1, K_TIS); assert TIS == [(5, 13), (5, 14), (5, 19)], TIS
K_SOS = ("σωσ",); SOS = hits(K_SOS, BK0, BK1); assert SOS == [(1, 21), (2, 14), (4, 12), (5, 15), (5, 20)]
K_HAMART = ("αμαρτ",); HAMART = hits(K_HAMART, BK0, BK1); assert HAMART == [(1, 15), (1, 15), (2, 9), (4, 8), (4, 17), (5, 15), (5, 20), (5, 20)]
HAMART_S = hits(K_HAMART, BK0, BK1, wit=SBL); assert HAMART_S == [(1, 15), (1, 15), (2, 9), (4, 8), (4, 17), (5, 15), (5, 16), (5, 20), (5, 20)]
K_EPISTR = ("επιστρεψ",); EPISTR = hits(K_EPISTR, BK0, BK1); assert EPISTR == [(5, 19), (5, 20)]
K_PLAN = ("πλαν",); PLAN = hits(K_PLAN, BK0, BK1); assert PLAN == [(1, 16), (5, 19), (5, 20)]
K_HYET = ("υετ",); HYET = hits(K_HYET, BK0, BK1); assert HYET == [(5, 7), (5, 18)]
K_EVLOG = ("ευλογ",); EVLOG = hits(K_EVLOG, BK0, BK1); assert EVLOG == [(3, 9), (3, 10)]
K_KATAR = ("καταρ",); KATAR = hits(K_KATAR, BK0, BK1); assert KATAR == [(3, 9), (3, 10)]
K_CHALIN = ("χαλιν",); CHALIN = hits(K_CHALIN, BK0, BK1); assert CHALIN == [(1, 26), (3, 2), (3, 3)]
K_PEG = ("πηγ",); PEG = hits(K_PEG, BK0, BK1); assert PEG == [(3, 11), (3, 12)]
K_SOMA = ("σωμα",); SOMA = hits(K_SOMA, BK0, BK1, "eq"); assert SOMA == [(2, 26), (3, 2), (3, 3), (3, 6)]
assert KRIN == [(2, 4), (2, 6), (2, 12), (4, 11), (4, 11), (4, 11), (4, 11), (4, 12), (5, 9), (5, 9)], KRIN
# claims made in row prose, each checked here
assert [k for k in GLOSS if k > (1, 26)] == [(3, 5), (3, 6), (3, 6), (3, 8)] and not [k for k in GLOSS if k > (3, 8)]
assert not [k for k in SOPH if (3, 1) <= k <= (3, 12)] and [k for k in SOPH if k[0] == 3][0] == (3, 13)
assert [k for k in ADEL if (3, 1) <= k <= (3, 12)] == [(3, 1), (3, 10), (3, 12)]
assert [k for k in ADEL if (3, 12) < k <= (4, 11)] == [(4, 11)]
assert not [k for k in ADEL if (4, 12) <= k <= (5, 6)]
assert [k for k in ADEL if k >= (5, 7)] == [(5, 7), (5, 9), (5, 10), (5, 12), (5, 19)] and ADEL[-1] == (5, 19)
assert [k for k in NOM if k > (2, 12)] == [(4, 11), (4, 11), (4, 11), (4, 11), (4, 12)] and [k for k in NOM if k <= (2, 12)][-1] == (2, 12)
assert all((5, 13) <= k <= (5, 18) for k in PRAY)
assert not [k for k in KATALAL if not (4, 11) <= k <= (4, 12)]
assert RP[(5, 3)].split()[21] == "πῦρ." and SBL[(5, 3)].split()[19] == "ὑμῶν·" and SBL[(5, 3)].split()[20:22] == ["ὡς", "πῦρ"]
K_CLOSE = ("ασπα", "χαρισ", "αμην"); CLOSE = hits(K_CLOSE, BK0, BK1); assert CLOSE == []

# ---- head words, asserted ----
assert first_word((3, 1)) == "μη" and first_word((3, 2)) == "πολλα" and norm(RP[(3, 2)].split()[1]) == "γαρ" and first_word((3, 3)) == "ιδε"
assert first_word((3, 7)) == "πασα" and norm(RP[(3, 7)].split()[1]) == "γαρ" and first_word((3, 9)) == "εν" and norm(RP[(3, 9)].split()[1]) == "αυτη"
assert first_word((3, 13)) == "τισ" and first_word((3, 18)) == "καρποσ" and norm(RP[(3, 18)].split()[1]) == "δε" and first_word((4, 1)) == "ποθεν"
assert first_word((4, 7)) == "υποταγητε" and norm(RP[(4, 7)].split()[1]) == "ουν" and first_word((4, 11)) == "μη" and first_word((4, 13)) == "αγε"
assert first_word((4, 14)) == "οιτινεσ" and first_word((4, 17)) == "ειδοτι" and first_word((5, 1)) == "αγε" and first_word((5, 7)) == "μακροθυμησατε"
assert first_word((5, 9)) == "μη" and first_word((5, 12)) == "προ" and first_word((5, 13)) == "κακοπαθει" and first_word((5, 19)) == "αδελφοι"
assert first_word((5, 20)) == "γινωσκετω" and norm(SBL[(5, 20)].split()[0]) == "γινωσκετω"

WEB_SPANS = [("3.1", "3.12"), ("3.1", "3.8"), ("3.9", "3.12"), ("3.1", "3.18"), ("3.13", "3.18"), ("4.1", "4.10"), ("4.1", "4.6"), ("4.7", "4.10"),
             ("4.1", "4.12"), ("4.11", "4.12"), ("4.13", "4.17"), ("4.13", "5.6"), ("5.1", "5.6"), ("5.7", "5.11"), ("5.7", "5.12"),
             ("5.12", "5.12"), ("5.12", "5.18"), ("5.13", "5.18"), ("5.13", "5.20"), ("5.19", "5.20")]
WEB_WORDS = {sp: web_words(*sp) for sp in WEB_SPANS}
assert WEB_WORDS == {("3.1", "3.12"): 256, ("3.1", "3.8"): 181, ("3.9", "3.12"): 75, ("3.1", "3.18"): 370, ("3.13", "3.18"): 114,
                     ("4.1", "4.10"): 205, ("4.1", "4.6"): 141, ("4.7", "4.10"): 64, ("4.1", "4.12"): 267, ("4.11", "4.12"): 62,
                     ("4.13", "4.17"): 104, ("4.13", "5.6"): 236, ("5.1", "5.6"): 132, ("5.7", "5.11"): 123, ("5.7", "5.12"): 166,
                     ("5.12", "5.12"): 43, ("5.12", "5.18"): 187, ("5.13", "5.18"): 144, ("5.13", "5.20"): 186, ("5.19", "5.20"): 42}, WEB_WORDS

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "Jas_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ JAMES (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
assert flag is False
PARA_PART = sorted(k for k in PARA if k >= (3, 1))
assert PARA_PART == [(3, 1), (3, 13), (4, 1), (4, 11), (4, 13), (5, 1), (5, 7), (5, 9), (5, 12), (5, 13), (5, 19)], PARA_PART

def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    if (r, a, b) in ABSENT:
        for kk0 in KEYS:
            sn0 = [norm(w) for w in SBL[kk0].split()]
            assert not any(sn0[i:i + len(want)] == want for i in range(len(sn0) - len(want) + 1)), (r, a, b, kk0)
        return f"rp:Jas.{r} {sl(RP, r, a, b)} against sbl:Jas.{r}, where the staged SBLGNT has no such words, nor anywhere in the book"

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
    return f"rp:Jas.{r} {sl(RP, r, a, b)} against sbl:Jas.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              " carries its count in brackets, e.g. 3:11 (2); WEB word counts are whitespace tokens of Jas_web.txt; no morphology layer stands"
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
              + (", ".join(f"Jas.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Jas_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Jas.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "Jas", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"Jas.{a}-Jas.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})



P07 = "P07 (The tongue, 3:1-12)"
P08 = "P08 (Wisdom from above, 3:13-18)"
P09 = "P09 (Conflicts, friendship with the world, humility 4:1-10; judging 4:11-12)"
P10 = "P10 (Boasting about tomorrow 4:13-17; the rich 5:1-6)"
P11 = "P11 (Patience 5:7-11; oaths 5:12; prayer and restoring the wanderer 5:13-20)"
W = lambda a, b: f"web:Jas.{a}-Jas.{b}"
WW = lambda a, b: WEB_WORDS[(a, b)]

# ================= W2-1  3:1-12 =================
emit(("3.1", "3.12"),
f"""Onset near: {q('3.1',0,5)} (EXTRACTED): a prohibition with the vocative; the {plab(K_ADEL_MOU)} stands in RP James at {vl(ADEL_MOU)} (MEASURED), and the {lab(K_DIDASK)} at {vl(DIDASK)} only (MEASURED), so the teachers named here are named nowhere else in the book. The ground follows in the same verse, {q('3.1',6,10)} (EXTRACTED); RP ends 3:1 with a full stop and the staged SBLGNT with a raised point (MEASURED). Onset far: {q('2.26',0,16)}, {stop('2.26')} (EXTRACTED and MEASURED): the body-and-spirit comparison closes the faith-and-works argument. Onset seam grade A (hard seam 2:26/3:1, the parent seam between the two writer parts, REPORTED from the strategy): near face A (vocative and prohibition on a new subject, teachers and speech); far face A (a closing comparison with a full stop in both editions). The {lab(K_SOMA, 'eq')} stands at {vl(SOMA)} (MEASURED): a catchword from 2:26 into 3:2-3, which by the strategy's form note does not by itself join two units (REPORTED; that it does not here is INFERRED). Inside: {q('3.2',0,3)} (EXTRACTED) grounds the warning, then {q('3.2',4,12)} (EXTRACTED) and the bridle, {q('3.2',13,18)}; the {lab(K_CHALIN)} stands at {vl(CHALIN)} (MEASURED), carrying the bridle into the horses of {q('3.3',0,4)} (EXTRACTED) and the ships of {q('3.4',0,3)} (EXTRACTED); the {lab(K_IDOU, 'eq')} stands at {vl(IDOU)} (MEASURED). The application {q('3.5',0,8)} (EXTRACTED) names the tongue; the {lab(K_GLOSS)} stands in RP James at {vl(GLOSS)} only (MEASURED), so every use after 1:26 falls in 3:5-8 inside this row. Then fire, {q('3.6',0,7)} (EXTRACTED); the untameable tongue, {q('3.7',0,2)} ... {q('3.8',0,6)} (EXTRACTED); and blessing and cursing, {q('3.9',0,6)} (EXTRACTED), {q('3.10',0,7)} (EXTRACTED): the {lab(K_EVLOG)} at {vl(EVLOG)} only and the {lab(K_KATAR)} at {vl(KATAR)} only (MEASURED). The vocative returns twice, {q('3.10',8,14)} (EXTRACTED) and inside the question {q('3.12',0,9)} (EXTRACTED); RP question marks in 3:1-12 stand at {vl(RP_QM_3_1_12)} only (MEASURED). Close near: {q('3.12',10,17)}, {stop('3.12')} (EXTRACTED and MEASURED): the spring image (the {lab(K_PEG)} at {vl(PEG)} only, MEASURED) is drawn out with Houtōs and closes the blessing-and-cursing argument (INFERRED). Close far: {q('3.13',0,5)} (EXTRACTED), an asyndetic question naming the wise; the {lab(K_SOPH)} stands at {vl(SOPH)} (MEASURED), nowhere inside this row. Close seam grade B (hard seam 3:12/13): near face A (the image is applied and the sentence closes in both editions); far face B, because the wise and understanding person of 3:13 may be the would-be teacher of 3:1 (INFERRED), which keeps one row 3:1-18 a live rival (see below).""",
[f"{W('3.1','3.12')} not many teachers; we all stumble; bits in horses' mouths; a small rudder; the tongue a fire; no one can tame the tongue; blessing and cursing from one mouth; a spring, a fig tree, a vine",
 f"{q('3.1',0,5)} [WARRANT-onset:near] prohibition with the vocative",
 f"{q('2.26',8,16)} [WARRANT-onset:far] closing comparison, full stop",
 f"{q('3.5',0,8)} application naming the tongue, inside the row",
 f"{q('3.9',0,6)} blessing with the tongue, inner seam 3:8/9 not cut",
 f"{q('3.12',10,17)} [WARRANT-close:near] the spring image drawn out, full stop",
 f"{q('3.13',0,5)} [WARRANT-close:far] asyndetic question naming the wise"],
f"""Cut inside at 3:8/9, giving 3:1-8 ({WW('3.1','3.8')} WEB words) and 3:9-12 ({WW('3.9','3.12')} WEB words) (MEASURED); RP and the staged SBLGNT both end 3:8 with a full stop (MEASURED). This rival is live because 3:9-12 turns from the tongue's power to its doubleness. Not taken (EXTRACTED and INFERRED): 3:9 opens {q('3.9',0,1)}, a pronoun read as pointing back to the tongue of 3:8 (INFERRED), so the onset depends on the row before it, and 3:9-12 is the last proof of 3:8's restless evil. The row is long ({WW('3.1','3.12')} WEB words, MEASURED) and size does not warrant a seam (method §4). Second rival: one row 3:1-18 ({WW('3.1','3.18')} WEB words, MEASURED), reading the wise of 3:13 as the teachers of 3:1 (INFERRED). Not taken: 3:13 opens with a fresh question and its own third-person imperative, {q('3.13',6,10)} (EXTRACTED), the {lab(K_GLOSS)} does not occur after 3:8 (MEASURED), and the {lab(K_SOPH)} first stands in chapter 3 at 3:13 (MEASURED).""",
"Warning to teachers and discourse on the tongue", "exhortation", P07, "medium",
f"""Teachers; stricter judgment; stumbling in word; perfect man; bridle; horses, ships, rudder; little member, great boasting; fire and forest; the world of iniquity; Gehenna; beasts tamed; deadly poison; blessing God and cursing those made in his likeness; spring, fig, olive, vine (EXTRACTED for the words). Witness pair at quoted places: the staged SBLGNT reads at 3:3 two words under a critical sign where RP has Ide, and at 3:5 a different wording of the boast (disclosed below by collation); no seam rests on either. Confidence medium: both seams hold on form, but the 3:1-18 rival is live and the row is above the size band.""")

# ================= W2-2  3:13-18 =================
emit(("3.13", "3.18"),
f"""Onset near: {q('3.13',0,5)} (EXTRACTED), then the third-person imperative {q('3.13',6,16)} (EXTRACTED; the mood is INFERRED from the ending). Onset far: {q('3.12',10,17)}, full stop (EXTRACTED). Onset seam grade B (see W2-1): near face A, far face B. Inside: {q('3.14',0,4)} ... {q('3.14',11,17)} (EXTRACTED); the {lab(K_ZEL)} stands at {vl(ZEL)} and the {lab(K_ERITH)} at {vl(ERITH)} only (MEASURED), jealousy and rivalry named twice in this row. The two wisdoms are set against each other: {q('3.15',0,6)} (EXTRACTED) and {q('3.17',0,7)} (EXTRACTED), the {lab(K_ANO, 'eq')} standing at {vl(ANO)} (MEASURED); between them the ground {q('3.16',0,6)} (EXTRACTED). Close near: {q('3.18',0,9)}, {stop('3.18')} (EXTRACTED and MEASURED): the fruit of righteousness sown in peace picks up the fruits and the peaceable of 3:17 (the {lab(K_KARP)} at {vl(KARP)} and the {lab(K_EIREN)} at {vl(EIREN)}, MEASURED; the pick-up is INFERRED). Close far: {q('4.1',0,5)} (EXTRACTED): an asyndetic question opening a new subject, wars and fights among the readers; the {lab(K_POLEM)} and the {lab(K_MACH)} stand at {vl(POLEM)} only and {vl(MACH)} only (MEASURED). Close seam grade B (hard seam 3:18/4:1): near face B, because 3:18 opens with de and its peace can be read as the foil that 4:1's wars answer (INFERRED); far face A (a fresh asyndetic question with a new subject).""",
[f"{W('3.13','3.18')} who is wise among you; bitter jealousy and selfish ambition; wisdom not from above; the wisdom from above is pure, peaceful; the fruit of righteousness sown in peace",
 f"{q('3.13',0,5)} [WARRANT-onset:near] asyndetic question naming the wise",
 f"{q('3.12',10,17)} [WARRANT-onset:far] spring image drawn out, full stop",
 f"{q('3.17',0,7)} the wisdom from above, inside the row",
 f"{q('3.18',0,9)} [WARRANT-close:near] fruit of righteousness in peace, full stop",
 f"{q('4.1',0,5)} [WARRANT-close:far] asyndetic question, wars and fights"],
f"""Move 3:18 forward to open the next row, as a bridging saying whose peace is answered by the wars of 4:1 (INFERRED). This rival is live. Not taken (MEASURED and INFERRED): 3:18 is joined to 3:17 by de and by the fruit and peace words counted above, and 4:1 opens with a question of its own that needs no heading. Second rival: one row 3:13-4:10, since the {lab(K_ZEL)} returns at 4:2 (MEASURED) and the jealousy of 3:14-16 may be the root of the fights of 4:1-2 (INFERRED). Not taken: a catchword alone does not join two units (strategy form note, REPORTED), and 4:1 opens with its own question; WEB marks a paragraph at 4:1 (MEASURED, orientation only, not used as a warrant).""",
"Wisdom from above contrasted with earthly wisdom", "exhortation", P08, "medium",
f"""Wise and understanding; good conduct; meekness of wisdom; bitter jealousy, selfish ambition; earthly, unspiritual, demonic; disorder; pure, peaceable, gentle, open to reason, full of mercy and good fruits, impartial, sincere; fruit of righteousness; peacemakers (EXTRACTED for the words). The vice list of 3:15 and the virtue list of 3:17 stand in one row with their ground (3:16). Confidence medium: the onset is clear, and the 3:18 rival is live.""")

# ================= W2-3  4:1-10 =================
emit(("4.1", "4.10"),
f"""Onset near: {q('4.1',0,5)} {q('4.1',6,17)} (EXTRACTED): two questions, the second answering the first; the {lab(K_HEDON)} stands at {vl(HEDON)} only (MEASURED). Onset far: {q('3.18',0,9)}, full stop (EXTRACTED). Onset seam grade B (see W2-2): near face A, far face B. Inside: the asyndetic charges {q('4.2',0,3)} ... {q('4.3',0,3)} (EXTRACTED); then the vocative and question {q('4.4',0,13)} (EXTRACTED), the {lab(K_KOSM)} standing at {vl(KOSM)} (MEASURED). The citations stay with their introductions: {q('4.5',0,6)} and the words introduced, {q('4.5',7,15)} (EXTRACTED; the {lab(K_GRAPH)} at {vl(GRAPH)}, MEASURED); and {q('4.6',0,5)} with {q('4.6',6,13)} (EXTRACTED), which the strategy records as a Scripture citation (REPORTED). Inner seam 4:6/7, argued and kept inside: RP ends 4:6 with a full stop in both editions (MEASURED), and 4:7-10 is a run of imperatives; but its head {q('4.7',0,3)} (EXTRACTED) carries oun (the {lab(K_OUN, 'eq')} stands in RP at {vl(OUN)}, MEASURED), read as drawing the commands from the citation (INFERRED). RP question marks in 4:1-10 stand at {vl(RP_QM_4_1_10)} only (MEASURED). Close near: {q('4.10',0,6)}, {stop('4.10')} (EXTRACTED and MEASURED): the command to be humbled answers the humble of the citation, the {lab(K_TAPEIN)} standing at {vl(TAPEIN)} (MEASURED; the answer is INFERRED). Close far: {q('4.11',0,3)} (EXTRACTED): a prohibition with the vocative; the {lab(K_ADEL, 'eq')} stands at {vl(ADEL)} (MEASURED), so 4:11 holds the first adelphoi vocative after 3:12 (the vocatives of 4:4 and 4:8 inside this row are of other words, INFERRED from the forms). Close seam grade B (hard seam 4:10/11): near face A (the promise closes the command series with a full stop in both editions); far face B, because speaking against a brother may be one more instance of the fights of 4:1-2 (INFERRED), which keeps one row 4:1-12 live.""",
[f"{W('4.1','4.10')} where do wars come from; you lust and do not have; friendship with the world; the Scripture says; God resists the proud; submit to God; draw near; humble yourselves",
 f"{q('4.1',0,5)} [WARRANT-onset:near] asyndetic question, wars and fights",
 f"{q('3.18',0,9)} [WARRANT-onset:far] fruit of righteousness in peace, full stop",
 f"{q('4.5',0,6)} citation formula kept with its citation, inside the row",
 f"{q('4.7',0,3)} imperative with oun, inner seam 4:6/7 not cut",
 f"{q('4.10',0,6)} [WARRANT-close:near] humble yourselves and he will exalt you, full stop",
 f"{q('4.11',0,3)} [WARRANT-close:far] prohibition with the vocative"],
f"""Cut inside at 4:6/7, giving 4:1-6 ({WW('4.1','4.6')} WEB words) and 4:7-10 ({WW('4.7','4.10')} WEB words) (MEASURED); this rival is live, since 4:7-10 is a closed series of commands. Not taken (EXTRACTED and INFERRED): the head of 4:7 carries oun and draws on the citation of 4:6, and 4:10 answers that citation; the onset would point back. Second rival: one row 4:1-12 ({WW('4.1','4.12')} WEB words, MEASURED), with judging a brother read as a further case of the community strife of 4:1-2 (INFERRED). Not taken: 4:11 has a vocative and a fresh prohibition on a new subject, speaking against one another (the {lab(K_KATALAL)} at {vl(KATALAL)} only, MEASURED); the case is argued from the other face in W2-4. The row is above the size band ({WW('4.1','4.10')} WEB words) and size does not warrant a seam (method §4).""",
"Rebuke of strife and worldliness with a call to repentance", "exhortation", P09, "medium",
f"""Wars and fights; pleasures warring in your members; murder and covet; asking wrongly; adulteresses; friendship with the world, enmity with God; the spirit that dwells in us yearns; more grace; God resists the proud; submit, resist the devil; draw near; cleanse hands, purify hearts, double-minded; lament, mourn, weep; laughter to mourning (EXTRACTED for the words). The {lab(K_KLAUS, 'eq')} and the {lab(K_TALAIP)} stand at {vl(KLAUS)} only and {vl(TALAIP)} only (MEASURED): the lament of 4:9 returns at 5:1 (INFERRED; no seam rests on it). Witness pair at quoted places: the staged SBLGNT has a single vocative at 4:4 and a critical sign at 4:5 (disclosed below by collation). Confidence medium: the 4:6/7 and 4:1-12 rivals are both live.""")

# ================= W2-4  4:11-12 =================
emit(("4.11", "4.12"),
f"""Onset near: {q('4.11',0,3)} (EXTRACTED): a prohibition with the vocative on a new subject. Onset far: {q('4.10',0,6)}, full stop (EXTRACTED). Onset seam grade B (see W2-3): near face A, far face B. Inside: {q('4.11',4,16)} (EXTRACTED); the {lab(K_KATALAL)} stands in RP James at {vl(KATALAL)} only (MEASURED), and the {lab(K_NOM)} at {vl(NOM)} (MEASURED), so the law, last named in 2:12, returns only here, in this row. The conditional {q('4.11',17,26)} (EXTRACTED) leads to {q('4.12',0,8)} (EXTRACTED). Close near: the question {q('4.12',9,16)} (EXTRACTED), ending with the question mark in RP and in the staged SBLGNT (MEASURED); the only second-person singular pronoun in RP 3:1-5:20 ({lab(K_PRON2, 'eq')} and {lab(K_SEAUT)}) stands at {vl(PRON2_PART)} (MEASURED): the row closes by turning on the single reader (INFERRED). Close far: {q('4.13',0,3)} (EXTRACTED): the summons, the {plab(K_AGE)} standing at {vl(AGE)} only (MEASURED), opening on a new addressee. Close seam grade A (hard seam 4:12/13): near face A (the rhetorical question closes the argument in both editions); far face A (the summons and a new addressee, named in the strategy's form note as a marker, REPORTED).""",
[f"{W('4.11','4.12')} do not speak against one another; he who judges his brother judges the law; one lawgiver who is able to save and destroy; who are you to judge another",
 f"{q('4.11',0,3)} [WARRANT-onset:near] prohibition with the vocative",
 f"{q('4.10',0,6)} [WARRANT-onset:far] promise closing the command series, full stop",
 f"{q('4.12',9,16)} [WARRANT-close:near] rhetorical question to the single reader",
 f"{q('4.13',0,3)} [WARRANT-close:far] the summons Age nun"],
f"""Join 4:11-12 to 4:1-10 as one row 4:1-12 ({WW('4.1','4.12')} WEB words, MEASURED): speaking against a brother may be read as one more form of the pride of 4:6 or the strife of 4:1-2, and the strategy groups 4:1-10 and 4:11-12 under one parent (REPORTED). This rival is live. Not taken (EXTRACTED and INFERRED): 4:11 opens with a vocative and a prohibition on a subject not named in 4:1-10 (the {lab(K_KATALAL)} and the {lab(K_NOM)} counted above), and 4:10 closes with a promise. The row is short ({WW('4.11','4.12')} WEB words, MEASURED) because the unit is short; size neither makes nor unmakes a seam (method §4). Second rival: join 4:11-12 forward to 4:13-17; not taken, because the summons of 4:13 is the strongest onset marker in the part (form note, REPORTED).""",
"Prohibition of slander and judging", "exhortation", P09, "medium_low",
f"""Speaking against a brother; judging the law; doer of the law, not a judge; one lawgiver; able to save and destroy; your neighbour (EXTRACTED for the words). The {lab(K_KRIN)} stands at {vl(KRIN)} (MEASURED). Witness pair at quoted places: the staged SBLGNT carries critical signs and different words at 4:11-12 (disclosed below by collation); no seam rests on them. Confidence medium_low: a short row whose attachment to 4:1-10 is a live rival.""")

# ================= W2-5  4:13-17 =================
emit(("4.13", "4.17"),
f"""Onset near: {q('4.13',0,3)} (EXTRACTED), the summons ({plab(K_AGE)} at {vl(AGE)} only, MEASURED), and the speech it introduces, {q('4.13',4,20)} (EXTRACTED), which ends with a raised point in RP (MEASURED) and is kept whole with its introduction. Onset far: {q('4.12',9,16)}, question mark (EXTRACTED). Onset seam grade A (see W2-4). Inside: the relative {q('4.14',0,5)} (EXTRACTED) continues the address; the {lab(K_AYR, 'eq')} stands at {vl(AYR)} only (MEASURED). Then {q('4.14',6,10)} and {q('4.14',11,21)} (EXTRACTED). The counter-speech stays with its introduction: {q('4.15',0,3)} {q('4.15',4,14)} (EXTRACTED). Then {q('4.16',0,6)} (EXTRACTED), the {lab(K_KAUCH)} at {vl(KAUCH)} (MEASURED). Close near: {q('4.17',0,9)}, {stop('4.17')} (EXTRACTED and MEASURED): a general maxim drawn with oun (the {lab(K_OUN, 'eq')} at {vl(OUN)}, MEASURED). Close far: {q('5.1',0,5)} (EXTRACTED): the summons repeated with a new addressee, the rich (the {lab(K_PLOUT)} at {vl(PLOUT)}, MEASURED). Close seam grade B (hard seam 4:17/5:1): near face B, because 4:17 is a general maxim that can be read as standing apart from 4:13-16 or as a bridge (INFERRED); far face A (the summons with a new addressee).""",
[f"{W('4.13','4.17')} come now, you who say today or tomorrow we will go; you are a vapour; if the Lord wills; you boast; to him who knows to do good and does not, it is sin",
 f"{q('4.13',0,3)} [WARRANT-onset:near] the summons Age nun",
 f"{q('4.12',9,16)} [WARRANT-onset:far] rhetorical question",
 f"{q('4.13',4,20)} direct speech kept with its introduction",
 f"{q('4.15',4,14)} counter-speech kept with its introduction",
 f"{q('4.17',0,9)} [WARRANT-close:near] maxim drawn with oun, full stop",
 f"{q('5.1',0,5)} [WARRANT-close:far] the summons repeated, the rich"],
f"""One row 4:13-5:6 ({WW('4.13','5.6')} WEB words, MEASURED), since both parts open with the same summons and both speak of the rich and their plans (INFERRED). This rival is live. Not taken (MEASURED and INFERRED): the repeated summons marks two parallel onsets, each with its own addressee (the traders who say, 4:13; the rich, 5:1), and 4:13-17 corrects speech with a model of what to say while 5:1-6 pronounces judgment with no call to change (INFERRED). Second rival: set 4:17 apart, or with 5:1-6; not taken, because its oun draws on the knowing of 4:14-16 (INFERRED) and a one-verse maxim makes no unit of its own here.""",
"Rebuke of presumptuous planning", "exhortation", P10, "medium",
f"""Today or tomorrow; this city; trade and profit; a vapour; if the Lord wills; arrogance and boasting; knowing the good and not doing it (EXTRACTED for the words). Witness pair at quoted places: the staged SBLGNT reads 4:13-15 with critical signs on several verbs and words (disclosed below by collation); no seam rests on them. Confidence medium: the onset is strong, the close has a live rival.""")

# ================= W2-6  5:1-6 =================
emit(("5.1", "5.6"),
f"""Onset near: {q('5.1',0,5)} (EXTRACTED), the summons and imperative to the rich; the {lab(K_KLAUS, 'eq')} at {vl(KLAUS)} only and the {lab(K_TALAIP)} at {vl(TALAIP)} only (MEASURED). Onset far: {q('4.17',0,9)}, full stop (EXTRACTED). Onset seam grade B (see W2-5): near face A, far face B. Inside: the riches, garments, gold and silver of {q('5.2',0,3)} and {q('5.3',0,6)} (EXTRACTED); the {lab(K_PLOUT)} stands at {vl(PLOUT)} (MEASURED). Then {q('5.3',20,25)} (EXTRACTED), the withheld wages {q('5.4',0,4)} ... {q('5.4',15,25)} (EXTRACTED), {q('5.5',0,5)} (EXTRACTED), and the charge {q('5.6',0,3)} (EXTRACTED). Close near: {q('5.6',4,6)} (EXTRACTED): RP ends 5:6 with a full stop and the staged SBLGNT with a question mark (MEASURED); the {lab(K_ANTIT, 'eq')} stands at {vl(ANTIT)} only (MEASURED), the verb of God's resisting the proud (4:6) returning for the righteous one who does not resist (INFERRED). Close far: {q('5.7',0,7)} (EXTRACTED): an imperative with oun and the vocative ({lab(K_ADEL, 'eq')} at {vl(ADEL)}, MEASURED); the {lab(K_OUN, 'eq')} stands at {vl(OUN)} (MEASURED). Close seam grade B (hard seam 5:6/7): near face A (the charge ends the woe in both editions, whether read as statement or question); far face B, because oun is read as drawing patience from the coming judgment of the rich (INFERRED), so 5:7 points back.""",
[f"{W('5.1','5.6')} come now, you rich, weep and howl; your riches are corrupted; the wages you kept back cry out; you lived in luxury; you condemned and murdered the righteous one",
 f"{q('5.1',0,5)} [WARRANT-onset:near] the summons to the rich with an imperative",
 f"{q('4.17',0,9)} [WARRANT-onset:far] maxim drawn with oun, full stop",
 f"{q('5.4',15,25)} the cries in the ears of the Lord of hosts, inside the row",
 f"{q('5.6',4,6)} [WARRANT-close:near] he does not resist you",
 f"{q('5.7',0,7)} [WARRANT-close:far] patience with oun and the vocative"],
f"""One row 5:1-11, reading the patience of 5:7-11 as the believers' side of the judgment pronounced on the rich (oun, INFERRED). This rival is live. Not taken (MEASURED and INFERRED): 5:1-6 addresses the rich in the second person plural with no vocative of the brothers, and 5:7 turns to the brothers with a vocative and a new command; the {lab(K_ADEL, 'eq')} stands nowhere in 4:12-5:6 (see the list above, MEASURED). Second rival: one row 4:13-5:6, argued and rejected in W2-5.""",
"Prophetic denunciation of the rich", "woe", P10, "medium",
f"""Weep and howl; miseries coming; riches rotted; moth-eaten garments; gold and silver rusted; treasure in the last days; wages of the labourers; Lord of hosts; luxury and self-indulgence; day of slaughter; the righteous one (EXTRACTED for the words). Witness pair, punctuation only (MEASURED by assert in W2_build.py; the collation below ignores punctuation and so does not list these): at 5:3 RP sets a full stop after 'like fire', where the staged SBLGNT sets a raised point before it, so that 'like fire' goes with the hoarding; at 5:6 RP ends with a full stop and the staged SBLGNT with a question mark. No seam rests on either. Confidence medium: both seams are B.""")

# ================= W2-7  5:7-11 =================
emit(("5.7", "5.11"),
f"""Onset near: {q('5.7',0,7)} (EXTRACTED): imperative, oun and the vocative. Onset far: {q('5.6',4,6)} (EXTRACTED). Onset seam grade B (see W2-6): near face B (the onset points back), far face A. Inside: the farmer, {q('5.7',8,16)} (EXTRACTED); then {q('5.8',0,6)} and {q('5.8',7,12)} (EXTRACTED). The {lab(K_MAKRO)} stands in RP James at {vl(MAKRO)} only and the {lab(K_PAROUS)} at {vl(PAROUS)} only (MEASURED): patience and the coming hold 5:7-10 together. Inner seam 5:8/9, argued and kept inside (WEB marks a paragraph at 5:9, MEASURED, orientation only): {q('5.9',0,7)} (EXTRACTED) is a fresh prohibition with the vocative, but its ground {q('5.9',8,14)} (EXTRACTED) restates the nearness of the coming in 5:8 (INFERRED), and patience returns in {q('5.10',0,8)} (EXTRACTED). Close near: {q('5.11',0,3)} and {q('5.11',4,17)}, {stop('5.11')} (EXTRACTED and MEASURED); the {lab(K_HYPOM)} stands at {vl(HYPOM)} (MEASURED), the endurance of 1:3-12 returning here (INFERRED). Close far: {q('5.12',0,6)} (EXTRACTED): a prohibition with the vocative headed by the {plab(K_PRO)} ({vl(PRO)} only, MEASURED). Close seam grade B (hard seam 5:11/12): near face A (the Job example and the Lord's compassion close the call to patience, full stop in both editions); far face B, because 5:12 may continue the warnings against judgment (the {plab(K_INAME)} stands at {vl(INAME)} only, MEASURED) or open the closing section (INFERRED).""",
[f"{W('5.7','5.11')} be patient until the coming of the Lord; the farmer waits; establish your hearts; do not grumble; the judge stands at the door; the prophets as example; the endurance of Job",
 f"{q('5.7',0,7)} [WARRANT-onset:near] imperative with oun and the vocative",
 f"{q('5.6',4,6)} [WARRANT-onset:far] the woe ends",
 f"{q('5.9',0,7)} prohibition with the vocative, inner seam 5:8/9 not cut",
 f"{q('5.11',4,17)} [WARRANT-close:near] Job and the Lord's compassion, full stop",
 f"{q('5.12',0,6)} [WARRANT-close:far] prohibition headed Pro pantōn"],
f"""Close at 5:12 instead, one row 5:7-12 ({WW('5.7','5.12')} WEB words, MEASURED): the vocatives run through 5:7, 5:9, 5:10 and 5:12 (MEASURED, list above), and the purpose clause of 5:12 echoes that of 5:9 (the phrase count above). This rival is live. Not taken (EXTRACTED and INFERRED): the echo of judgment in 5:12 depends on the reading, since RP has {q('5.12',27,31)} where the staged SBLGNT has two words under a critical sign (disclosed below); a rival is not rejected on a secondary reading and a seam is not built on one (method §7), so the judgment echo carries no weight either way. What decides is form: 5:12 opens with the heading Pro pantōn de and a new subject, oaths, which 5:7-11 does not name (the {lab(K_OATH)} at {vl(OATH)} only, MEASURED). Second rival: cut at 5:8/9 (WEB paragraph mark at 5:9); not taken, because 5:9-11 keeps the coming judge and patience counted above.""",
"Exhortation to patience until the Lord's coming", "exhortation", P11, "medium_low",
f"""Patience; the coming of the Lord; the farmer and the early and late rain; establish your hearts; grumbling; the judge at the door; the prophets; suffering; Job's endurance; compassionate and merciful (EXTRACTED for the words). The {lab(K_HYET)} stands at {vl(HYET)} only (MEASURED): the rain of 5:7 returns in the Elijah example of 5:18 (INFERRED; no seam rests on it). Confidence medium_low: the onset points back (oun), and the 5:7-12 rival is live.""")

# ================= W2-8  5:12 =================
emit(("5.12", "5.12"),
f"""Onset near: {q('5.12',0,6)} (EXTRACTED): the heading phrase ({plab(K_PRO)} at {vl(PRO)} only, MEASURED), the vocative and a prohibition. Onset far: {q('5.11',4,17)}, full stop (EXTRACTED). Onset seam grade B (see W2-7): near face A, far face B. Inside: the list {q('5.12',7,16)} (EXTRACTED), the {lab(K_OATH)} standing at {vl(OATH)} only (MEASURED), then the third-person imperative {q('5.12',17,26)} (EXTRACTED; mood INFERRED from the ending). Close near: {q('5.12',27,31)}, {stop('5.12')} (EXTRACTED and MEASURED). Close far: {q('5.13',0,7)} (EXTRACTED): asyndetic questions each answered by a third-person imperative (moods INFERRED); RP 5:13 holds {N_QM_5_13} question marks and {N_STOP_5_13} full stops (MEASURED); the {plab(K_TIS)} stands at {vl(TIS)} only (MEASURED). Close seam grade B (hard seam 5:12/13): near face A (the purpose clause closes the prohibition, full stop in both editions); far face B, because 5:13 has no vocative and its new subject, suffering and prayer, is marked by form (question and command) rather than by a heading (INFERRED), and the third-person imperative of 5:12 is matched in 5:13-14 (INFERRED).""",
[f"{W('5.12','5.12')} above all, my brothers, do not swear, by heaven or earth or any oath; let your yes be yes and your no no",
 f"{q('5.12',0,6)} [WARRANT-onset:near] heading phrase, vocative, prohibition",
 f"{q('5.11',4,17)} [WARRANT-onset:far] the call to patience closed, full stop",
 f"{q('5.12',27,31)} [WARRANT-close:near] purpose clause, full stop",
 f"{q('5.13',0,7)} [WARRANT-close:far] asyndetic questions and commands"],
f"""Join 5:12 forward to 5:13-18 as one row 5:12-18 ({WW('5.12','5.18')} WEB words, MEASURED): Pro pantōn may head the whole closing section, and true speech under oath may lead into speech to God in prayer (INFERRED). This rival is live, as is the backward join 5:7-12 argued in W2-7. Not taken (MEASURED and INFERRED): 5:12 has its own heading, vocative, prohibition and purpose clause, a complete unit on one subject (oaths, counted above), and neither neighbour names it; the forward join rests on the third-person imperatives, a match of form only. The row is one verse ({WW('5.12','5.12')} WEB words, MEASURED) because the unit is one verse; size neither makes nor unmakes a seam (method §4).""",
"Prohibition of oaths", "exhortation", P11, "medium_low",
f"""Above all; do not swear; heaven, earth, any other oath; yes, yes and no, no; fall into hypocrisy or under judgment (EXTRACTED for the words; the last phrase differs between the two staged editions, disclosed below). Confidence medium_low: both seams are B and each neighbour offers a live join.""")

# ================= W2-9  5:13-18 =================
emit(("5.13", "5.18"),
f"""Onset near: {q('5.13',0,7)} (EXTRACTED), see W2-8. Onset far: {q('5.12',27,31)}, full stop (EXTRACTED). Onset seam grade B (see W2-8): near face B, far face A. Inside: {q('5.14',0,8)} (EXTRACTED) and the elders' prayer and anointing to {q('5.14',9,20)} (EXTRACTED); {q('5.15',0,7)} ... {q('5.15',13,18)} (EXTRACTED); {q('5.16',0,9)} and {q('5.16',10,14)} (EXTRACTED). The {lab(K_PRAY)} stands in RP James at {vl(PRAY)} only (MEASURED): every hit of these keys in the book falls inside this row. The Elijah example {q('5.17',0,4)} (EXTRACTED) and {q('5.18',0,2)} (EXTRACTED) proves the claim of 5:16b (INFERRED). Close near: {q('5.18',3,14)}, {stop('5.18')} (EXTRACTED and MEASURED): the rain and fruit close the example. Close far: {q('5.19',0,5)} (EXTRACTED): the vocative heading a conditional; the {lab(K_ADEL, 'eq')} stands at {vl(ADEL)} (MEASURED), 5:19 being its last place. Close seam grade B (hard seam 5:18/19): near face A (the example ends with its full stop in both editions); far face B, because 5:19 repeats the {plab(K_TIS)} of 5:13-14 (MEASURED above) and its saving and sins pick up 5:15 (the {lab(K_SOS)} at {vl(SOS)} and the {lab(K_HAMART)} at {vl(HAMART)}, MEASURED), so the restoration of a wanderer may close this unit (INFERRED).""",
[f"{W('5.13','5.18')} is any suffering, let him pray; is any sick, let him call the elders; the prayer of faith will heal; confess to one another; Elijah prayed and it did not rain; he prayed again",
 f"{q('5.13',0,7)} [WARRANT-onset:near] asyndetic questions and commands",
 f"{q('5.12',27,31)} [WARRANT-onset:far] purpose clause, full stop",
 f"{q('5.16',10,14)} the prayer of the righteous, proved by the example",
 f"{q('5.18',3,14)} [WARRANT-close:near] rain and fruit, full stop",
 f"{q('5.19',0,5)} [WARRANT-close:far] vocative heading a conditional"],
f"""One row 5:13-20 ({WW('5.13','5.20')} WEB words, MEASURED), with the restoring of the wanderer as the last case of mutual care, sharing the phrase for 'anyone among you', saving and sins (MEASURED above; the link is INFERRED). This rival is live. Not taken (MEASURED and INFERRED): 5:19 opens with the vocative, the book's marker for a new turn (form note, REPORTED), and turns from prayer, whose keys are counted above and do not occur in 5:19-20, to bringing back one who wanders (the {lab(K_EPISTR)} at {vl(EPISTR)} only and the {lab(K_PLAN)} at {vl(PLAN)}, MEASURED). Second rival: one row 5:12-18, argued and rejected in W2-8.""",
"Instruction on prayer in suffering, sickness and sin", "exhortation", P11, "medium",
f"""Suffering, cheerful, sick; pray, sing praise; elders of the church; anointing with oil in the name of the Lord; the prayer of faith; raised up; sins forgiven; confess to one another; the prayer of a righteous man; Elijah; three years and six months; rain and fruit (EXTRACTED for the words). Witness pair: at 5:16 the staged SBLGNT has oun after the first verb (the {lab(K_OUN, 'eq')} in the staged SBLGNT at {vl(OUN_S)}, MEASURED) and a sin word where RP has trespasses (the {lab(K_HAMART)} in the staged SBLGNT at {vl(HAMART_S)}, MEASURED); no seam rests on either. Confidence medium: the onset seam is B and the 5:13-20 rival is live.""")

# ================= W2-10  5:19-20 =================
emit(("5.19", "5.20"),
f"""Onset near: {q('5.19',0,5)} (EXTRACTED): the vocative heading a conditional. Onset far: {q('5.18',3,14)}, full stop (EXTRACTED). Onset seam grade B (see W2-9): near face A, far face B. Inside: the protasis runs to {q('5.19',9,12)} (EXTRACTED), and RP and the staged SBLGNT both end 5:19 with a comma (MEASURED); the apodosis {q('5.20',0,1)} (EXTRACTED) follows in 5:20, so the row keeps the one sentence whole. The {lab(K_EPISTR)} stands at {vl(EPISTR)} only and the {lab(K_PLAN)} at {vl(PLAN)} (MEASURED). Close near: {q('5.20',2,16)}, {stop('5.20')} (EXTRACTED and MEASURED). Close far: none; the book ends. Close seam grade A on the near face (the letter ends; the far face is the book's end). No epistolary closing stands in RP James: the {lab(K_CLOSE)} give {vl(CLOSE)} in the whole book (MEASURED).""",
[f"{W('5.19','5.20')} if any among you wanders from the truth and someone turns him back, he will save a soul from death and cover a multitude of sins",
 f"{q('5.19',0,5)} [WARRANT-onset:near] vocative heading a conditional",
 f"{q('5.18',3,14)} [WARRANT-onset:far] the Elijah example closed, full stop",
 f"{q('5.20',0,1)} apodosis kept with its protasis across the verse end",
 f"{q('5.20',2,16)} [WARRANT-close:near] the book's last sentence"],
f"""Join 5:19-20 to the prayer unit as one row 5:13-20 ({WW('5.13','5.20')} WEB words, MEASURED), reading restoration as the last of the cases of mutual care (INFERRED). This rival is live. Not taken (MEASURED and INFERRED): the vocative at 5:19 is the marker that stands in the opening clause of 4:11, 5:7 and 5:12 in this part (the {lab(K_ADEL, 'eq')} list in W2-9, MEASURED), and the subject turns from prayer to turning back a wanderer (keys counted above). The row is short ({WW('5.19','5.20')} WEB words, MEASURED) because the unit is one sentence.""",
"Closing exhortation to restore the wanderer", "closing", P11, "medium_low",
f"""Wandering from the truth; turning back a sinner; the error of his way; saving a soul from death; covering a multitude of sins (EXTRACTED for the words). Witness pair: the staged SBLGNT adds a possessive after the vocative at 5:19 and after soul at 5:20, under critical signs (disclosed below by collation); no seam rests on either. Confidence medium_low: a short row whose join to 5:13-18 is live.""")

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
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM) or SBL[b].endswith(QM2)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (3, 1) <= k <= (5, 20)]
    if flat != want:
        sys.exit("spans do not tile 3:1-5:20 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 3:1-5:20 in order; every close ends a WEB sentence and an RP full stop or question mark; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
