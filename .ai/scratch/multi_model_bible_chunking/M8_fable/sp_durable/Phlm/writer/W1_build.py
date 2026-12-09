#!/usr/bin/env python3
"""Writer W1 build: Philemon 1-25 (T746, lean process v1, the one writer part). Writer model claude-opus-5-5 (owner
decision 2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP); every count, and every only/none claim, is computed and asserted here; every stem label in a row is generated from
the exact search key (lab()); every SBLGNT difference inside a quoted RP span is disclosed by collation (disclosure()).
Refuses to write on a failed assert. Template: sp_durable/2Tim/writer/W1_build.py.
Philemon has one chapter: refs are Phlm.1.N; prose names places by verse number alone."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Phlm_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 25 and KEYS == [(1, v) for v in range(1, 26)]
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;··:-—"
QM = ";"                          # the staged texts carry the Greek question mark as U+003B
assert not any(QM in RP[k] or QM in SBL[k] for k in KEYS)   # no question mark anywhere in either edition of Philemon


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
    USED.append((r, a, b)); return f"rp:Phlm.{r} {sl(RP, r, a, b)}"


def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]


TL = {"α": "a", "β": "b", "γ": "g", "δ": "d", "ε": "e", "ζ": "z", "η": "e", "θ": "th", "ι": "i", "κ": "k", "λ": "l", "μ": "m",
      "ν": "n", "ξ": "x", "ο": "o", "π": "p", "ρ": "r", "σ": "s", "τ": "t", "υ": "u", "φ": "ph", "χ": "ch", "ψ": "ps", "ω": "o"}


def tl(k):
    k = k.replace("γγ", "νγ").replace("γκ", "νκ").replace("γχ", "νχ")
    return "".join(TL[c] for c in k)


def lab(keys, mode="starts"):
    """the label written in a row is generated from the search key itself (review lesson: label must match the key)"""
    if mode == "starts":
        return ("stem " if len(keys) == 1 else "keys ") + " or ".join(tl(k) + "-" for k in keys)
    if mode == "eq":
        return ("form " if len(keys) == 1 else "forms ") + " or ".join(tl(k) for k in keys)
    return "phrase " + " ".join(tl(k) for k in keys)


def vl(ks):
    """places in verse order; a verse with more than one hit carries its count, e.g. 22 (2) (review fix)"""
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in seen.items()) if seen else "none"


class C:
    """a census: keys, mode, range and witness, with its hit list (one entry per hit word)"""
    def __init__(self, keys, a="1.1", b="1.25", mode="starts", wit=None):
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
        r = "RP Philemon" if (self.a, self.b) == ("1.1", "1.25") else f"RP verses {key(self.a)[1]}-{key(self.b)[1]}"
        if self.wit is SBL: r = r.replace("RP", "the staged SBLGNT")
        return r

    def __str__(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)}"

    def only(self):
        return f"the {lab(self.keys, self.mode)} stands in {self.where()} at {vl(self.hits)} only"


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


def first_word(k, wit=None):
    return norm((wit or RP)[k].split()[0])


def second_word(k, wit=None):
    return norm((wit or RP)[k].split()[1])


B0, B1 = "1.1", "1.25"     # writer part W1: the whole letter
assert len(rng(B0, B1)) == 25

# ---- punctuation censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, v) for v in (3, 6, 7, 9, 14, 16, 17, 19, 20, 21, 22, 24, 25)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, v) for v in (3, 7, 16, 17, 19, 20, 21, 22, 24, 25)], SBL_STOPS
CLOSES = ["1.3", "1.7", "1.16", "1.20", "1.25"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
RP_ST_1_3 = stops(RP, "1.1", "1.3"); assert RP_ST_1_3 == [(1, 3)]
SBL_ST_1_3 = stops(SBL, "1.1", "1.3"); assert SBL_ST_1_3 == [(1, 3)]
assert ends(RP, "1.1", ",") and SBL[(1, 1)][-1].isalpha() and ends(RP, "1.2", "·") and ends(SBL, "1.2", "·")
RP_ST_4_7 = stops(RP, "1.4", "1.7"); assert RP_ST_4_7 == [(1, 6), (1, 7)]
SBL_ST_4_7 = stops(SBL, "1.4", "1.7"); assert SBL_ST_4_7 == [(1, 7)]
assert ends(RP, "1.4", ",") and ends(RP, "1.5", ",") and ends(SBL, "1.4", ",") and ends(SBL, "1.5", ",") and ends(SBL, "1.6", "·")
assert RP[(1, 7)].count(".") == 1 and SBL[(1, 7)].count(".") == 1
RP_ST_8_16 = stops(RP, "1.8", "1.16"); assert RP_ST_8_16 == [(1, 9), (1, 14), (1, 16)]
SBL_ST_8_16 = stops(SBL, "1.8", "1.16"); assert SBL_ST_8_16 == [(1, 16)]
BOTH_ST_8_16 = [k for k in RP_ST_8_16 if k in SBL_ST_8_16]; assert BOTH_ST_8_16 == [(1, 16)]
assert ends(SBL, "1.9", "—") and first_word((1, 10), SBL) == "παρακαλω" and SBL[(1, 10)][0] == "π" and RP[(1, 10)][0] == "Π"
assert ends(RP, "1.11", "·") and ends(RP, "1.12", "·") and ends(RP, "1.13", "·") and ends(RP, "1.15", "·")
assert ends(SBL, "1.14", "·") and ends(SBL, "1.13", ",") and ends(SBL, "1.15", ",") and ends(RP, "1.8", ",") and ends(RP, "1.10", ",")
RP_ST_17_20 = stops(RP, "1.17", "1.20"); assert RP_ST_17_20 == [(1, 17), (1, 19), (1, 20)]
SBL_ST_17_20 = stops(SBL, "1.17", "1.20"); assert SBL_ST_17_20 == [(1, 17), (1, 19), (1, 20)]
assert ends(RP, "1.18", "·") and ends(SBL, "1.18", "·")
RP_ST_8_20 = stops(RP, "1.8", "1.20"); assert RP_ST_8_20 == [(1, 9), (1, 14), (1, 16), (1, 17), (1, 19), (1, 20)]
SBL_ST_8_20 = stops(SBL, "1.8", "1.20"); assert SBL_ST_8_20 == [(1, 16), (1, 17), (1, 19), (1, 20)]
RP_ST_21_25 = stops(RP, "1.21", "1.25"); assert RP_ST_21_25 == [(1, 21), (1, 22), (1, 24), (1, 25)]
SBL_ST_21_25 = stops(SBL, "1.21", "1.25"); assert SBL_ST_21_25 == [(1, 21), (1, 22), (1, 24), (1, 25)]
assert ends(RP, "1.23", ",") and ends(SBL, "1.23", ",") and RP[(1, 25)].count(".") == 2 and SBL[(1, 25)].count(".") == 1
assert RP[(1, 20)].count("·") == 1 and RP[(1, 22)].count("·") == 1 and SBL[(1, 22)].count("·") == 0

# ---- verse-initial words (the onset devices), asserted ----
assert first_word((1, 4)) == "ευχαριστω" and first_word((1, 7)) == "χαριν" and second_word((1, 7)) == "γαρ"
assert first_word((1, 8)) == "διο" and first_word((1, 9)) == "δια" and first_word((1, 10)) == "παρακαλω"
assert first_word((1, 12)) == "συ" and second_word((1, 12)) == "δε" and first_word((1, 14)) == "χωρισ" and second_word((1, 14)) == "δε"
assert first_word((1, 15)) == "ταχα" and second_word((1, 15)) == "γαρ" and first_word((1, 15), SBL) == "ταχα" and second_word((1, 15), SBL) == "γαρ"
assert first_word((1, 17)) == "ει" and second_word((1, 17)) == "ουν" and first_word((1, 18)) == "ει" and second_word((1, 18)) == "δε"
assert first_word((1, 19)) == "εγω" and first_word((1, 20)) == "ναι" and first_word((1, 21)) == "πεποιθωσ"
assert first_word((1, 22)) == "αμα" and second_word((1, 22)) == "δε" and first_word((1, 23)) == "ασπαζονται" and first_word((1, 25)) == "η"
assert first_word((1, 7), SBL) == "χαραν" and second_word((1, 7), SBL) == "γαρ"

# ---- word censuses (search keys accent-stripped; labels generated by lab()) ----
GAR = C(("γαρ",), mode="eq"); assert GAR.hits == [(1, 7), (1, 15), (1, 22)]
GAR_S = C(("γαρ",), mode="eq", wit=SBL); assert GAR_S.hits == [(1, 7), (1, 15), (1, 22)]
DIO = C(("διο",), mode="eq"); assert DIO.hits == [(1, 8)]
OUN = C(("ουν",), mode="eq"); assert OUN.hits == [(1, 17)]
OUN_S = C(("ουν",), mode="eq", wit=SBL); assert OUN_S.hits == [(1, 17)]
EI = C(("ει",), mode="eq"); assert EI.hits == [(1, 17), (1, 18)]
AGAP = C(("αγαπ",)); assert AGAP.hits == [(1, 1), (1, 2), (1, 5), (1, 7), (1, 9), (1, 16)]
AGAP_S = C(("αγαπ",), wit=SBL); assert AGAP_S.hits == [(1, 1), (1, 5), (1, 7), (1, 9), (1, 16)]
PARAK = C(("παρακαλ", "παρακλ")); assert PARAK.hits == [(1, 7), (1, 9), (1, 10)]
PARAKALO = C(("παρακαλω",), mode="eq"); assert PARAKALO.hits == [(1, 9), (1, 10)]
ADELPHE = C(("αδελφε",), mode="eq"); assert ADELPHE.hits == [(1, 7), (1, 20)]
ADELPHE_S = C(("αδελφε",), mode="eq", wit=SBL); assert ADELPHE_S.hits == [(1, 7), (1, 20)]
ADELPH = C(("αδελφ",)); assert ADELPH.hits == [(1, 1), (1, 7), (1, 16), (1, 20)]
SPLANCH = C(("σπλαγχν",)); assert SPLANCH.hits == [(1, 7), (1, 12), (1, 20)]
SPLANCH_S = C(("σπλαγχν",), wit=SBL); assert SPLANCH_S.hits == [(1, 7), (1, 12), (1, 20)]
ANAPAU = C(("αναπαυ", "αναπεπαυ")); assert ANAPAU.hits == [(1, 7), (1, 20)]
ANAPAU_S = C(("αναπαυ", "αναπεπαυ"), wit=SBL); assert ANAPAU_S.hits == [(1, 7), (1, 20)]
KOINON = C(("κοινων",)); assert KOINON.hits == [(1, 6), (1, 17)]
PROSLAB = C(("προσλαβ",)); assert PROSLAB.hits == [(1, 12), (1, 17)]
PROSLAB_S = C(("προσλαβ",), wit=SBL); assert PROSLAB_S.hits == [(1, 17)]
DESM = C(("δεσμ",)); assert DESM.hits == [(1, 1), (1, 9), (1, 10), (1, 13)]
DESMIOS = C(("δεσμιοσ",), mode="eq"); assert DESMIOS.hits == [(1, 1), (1, 9)]
PAULOS = C(("παυλοσ",), mode="eq"); assert PAULOS.hits == [(1, 1), (1, 9), (1, 19)]
EGRAPS = C(("εγραψ",)); assert EGRAPS.hits == [(1, 19), (1, 21)]
EGRAPS_S = C(("εγραψ",), wit=SBL); assert EGRAPS_S.hits == [(1, 19), (1, 21)]
ASPAZ = C(("ασπαζ",)); assert ASPAZ.hits == [(1, 23)]
CHARI = C(("χαρι",)); assert CHARI.hits == [(1, 3), (1, 7), (1, 22), (1, 25)]
PROSEUCH = C(("προσευχ",)); assert PROSEUCH.hits == [(1, 4), (1, 22)]
SYNERG = C(("συνεργ",)); assert SYNERG.hits == [(1, 1), (1, 24)]
PLURAL = C(("υμιν", "υμων", "υμασ"), mode="eq"); assert PLURAL.hits == [(1, 3), (1, 22), (1, 22), (1, 25)]
PLURAL_S = C(("υμιν", "υμων", "υμασ"), mode="eq", wit=SBL); assert PLURAL_S.hits == [(1, 3), (1, 22), (1, 22), (1, 25)]
LEGO = C(("λεγω",), mode="eq"); assert LEGO.hits == [(1, 19), (1, 21)]
EGO = C(("εγω",), mode="eq"); assert EGO.hits == [(1, 13), (1, 19), (1, 19), (1, 20)]
AMEN = C(("αμην",), mode="eq"); assert AMEN.hits == [(1, 25)]
AMEN_S = C(("αμην",), mode="eq", wit=SBL); assert AMEN_S.hits == []
DOUL = C(("δουλ",)); assert DOUL.hits == [(1, 16), (1, 16)]
ONESIM = C(("ονησιμ",)); assert ONESIM.hits == [(1, 10)]
CHRAST = C(("αχρηστ", "ευχρηστ")); assert CHRAST.hits == [(1, 11), (1, 11)]

WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.3"), ("1.4", "1.7"), ("1.8", "1.16"), ("1.17", "1.20"), ("1.21", "1.25"),
                                            ("1.1", "1.7"), ("1.8", "1.20"), ("1.4", "1.9"), ("1.8", "1.14"), ("1.15", "1.20"),
                                            ("1.8", "1.9"), ("1.10", "1.16"), ("1.17", "1.21"), ("1.22", "1.25"), ("1.17", "1.22"),
                                            ("1.23", "1.25"), ("1.21", "1.22"), ("1.1", "1.25")]}
assert WEB_WORDS == {("1.1", "1.3"): 46, ("1.4", "1.7"): 77, ("1.8", "1.16"): 177, ("1.17", "1.20"): 76, ("1.21", "1.25"): 70,
                     ("1.1", "1.7"): 123, ("1.8", "1.20"): 253, ("1.4", "1.9"): 116, ("1.8", "1.14"): 130, ("1.15", "1.20"): 123,
                     ("1.8", "1.9"): 39, ("1.10", "1.16"): 138, ("1.17", "1.21"): 95, ("1.22", "1.25"): 51, ("1.17", "1.22"): 115,
                     ("1.23", "1.25"): 31, ("1.21", "1.22"): 39, ("1.1", "1.25"): 446}, WEB_WORDS
WEB_END_ALL = web_ends(B0, B1)
assert WEB_END_ALL == [(1, v) for v in (3, 6, 7, 9, 11, 13, 14, 16, 17, 18, 19, 20, 21, 22, 24, 25)], WEB_END_ALL
WEB_END_8_16 = web_ends("1.8", "1.16"); assert WEB_END_8_16 == [(1, 9), (1, 11), (1, 13), (1, 14), (1, 16)]
assert "I am sending him back." in WEB[(1, 12)] and WEB[(1, 12)].endswith(",")

# ---- WEB paragraph starts (PARA) and marks standing inside a verse (MID) ----
PARA, MID = set(), set(); ch = None; flag = False; cur = None
for line in (SRC / "Phlm_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ PHILEMON (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m:
        cur = (ch, int(m.group(1)))
        if flag: PARA.add(cur); flag = False
    elif line.strip() and flag:
        MID.add(cur); flag = False
assert sorted(PARA) == [(1, v) for v in (1, 4, 8, 17, 21, 22, 23, 25)], sorted(PARA)
assert sorted(MID) == [], sorted(MID)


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
    return f"rp:Phlm.{r} {sl(RP, r, a, b)} against sbl:Phlm.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key"
              " itself; 'stem X-' (or 'keys X- or Y-') counts words beginning with that letter-string (so a compound with a prefix"
              " in front is not counted unless its own key is named), 'form X' counts words equal to it, and 'phrase X Y' counts"
              " consecutive words equal to them; a count stated over a range (e.g. 'in RP verses 8-16') searched only those verses, and"
              " 'in RP Philemon' means all 25 verses; Philemon has one chapter, so places are given by verse number alone (refs Phlm.1.N);"
              " a list with a verse twice shows its count, e.g. 22 (2); WEB word counts are"
              " whitespace tokens of Phlm_web.txt; no morphology layer stands behind any count, and person, case or mood read from an"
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
              + (", ".join(f"Phlm.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    nxt = KEYS[KEYS.index(ks[-1]) + 1] if ks[-1] != KEYS[-1] else None
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Phlm_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start, and "
              + (f"the verse after the end {'is' if nxt in PARA else 'is not'} one" if nxt else "the span ends the book")
              + f"; WEB paragraph marks standing inside a verse of the span (MEASURED): {vl([k for k in ks if k in MID])} (rows end only at verse ends, so no such mark can be a seam); no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Phlm.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Phlm", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Phlm.{a}-Phlm.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Opening, 1-3)"
P2 = "P02 (Thanksgiving and prayer, 4-7)"
P3 = "P03 (The appeal for Onesimus, 8-20)"
P4 = "P04 (Confidence, the guest room, greetings and grace, 21-25)"
W = lambda a, b: f"web:Phlm.{a}-Phlm.{b}"
WW = WEB_WORDS

# ================= W1-1  1-3 =================
emit(("1.1", "1.3"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,3)}, {q('1.1',4,7)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees follow in the dative, {q('1.1',8,13)}, {q('1.2',0,3)}, {q('1.2',4,8)}, {q('1.2',9,14)} (EXTRACTED); RP ends 1 with a comma and 2 with a raised point, the staged SBLGNT sets no mark at the end of 1 and a raised point at the end of 2 (MEASURED), and neither 1 nor 2 has a finite verb (INFERRED), so 1-2 are one verbless address. Close near: the greeting {q('1.3',0,11)}, {stop('1.3')} (EXTRACTED; the first full stop of the letter in both editions, MEASURED: RP full stops in 1-3 stand at {vl(RP_ST_1_3)} only, the staged SBLGNT's at {vl(SBL_ST_1_3)} only). Close far: {q('1.4',0,3)} (EXTRACTED): a thanks formula with its own finite verb and no connective heads a new period (INFERRED from the EXTRACTED words). Close seam grade A: near face A (the greeting closed by a full stop in both editions, MEASURED); far face A (the proem thanksgiving opens the body, asyndetically, INFERRED). Grace in 3 and the thanks verb of 4 share a root, which the writer does not read as a tie (INFERRED): {CHARI} (MEASURED), and the thanks verb of 4 begins eu- and is not counted by that key (MEASURED by the key's definition).""",
[f"{W('1.1','1.3')} sender Paul, prisoner of Christ Jesus, with Timothy; addressees Philemon, Apphia, Archippus and the assembly in Philemon's house; grace and peace",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',8,13)} first addressee, inside the row",
 f"{q('1.3',0,11)} [WARRANT-close:near] greeting, full stop in both editions",
 f"{q('1.4',0,3)} [WARRANT-close:far] asyndetic thanks formula opens the body"],
f"""Join the prescript to the thanksgiving that follows (1-7, {WW[('1.1','1.7')]} WEB words, MEASURED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 3 with a full stop (MEASURED), the prescript is a closed formula of sender, addressees and greeting (INFERRED), and 4 opens a new period on a thanks formula with its own finite verb and no connective (EXTRACTED). Second rival: end the row at 2 and let the greeting stand with the thanksgiving; not taken, because 1-2 have no finite verb (INFERRED), RP sets only a raised point at the end of 2 (MEASURED), and the greeting is the third member of the prescript formula (INFERRED). No other rival is live.""",
"Pauline letter prescript (sender, addressees, greeting)", "prescript", P1, "high",
f"""Sender named as prisoner of Christ Jesus, not apostle; co-sender Timothy the brother; addressees Philemon, beloved and fellow worker, Apphia, Archippus the fellow soldier, and the assembly at Philemon's house; a two-member greeting of grace and peace (EXTRACTED for the words). {'T' + DESMIOS.only()[1:]} (MEASURED): the prisoner title of 1 returns at 9, where it grounds the appeal (INFERRED). {'T' + SYNERG.only()[1:]} (MEASURED): fellow worker in the address (1) and fellow workers in the greetings (24) frame the letter (INFERRED). {'T' + PLURAL.only()[1:]} (MEASURED; the same in the staged SBLGNT: {PLURAL_S.only()}): the second-person plural pronoun of the greeting returns only in 22 and 25, the closing (INFERRED as a frame; weighed in W1-5). Witness pair: in 2 the staged SBLGNT reads 'sister' where RP reads 'beloved' for Apphia, under a critical sign (EXTRACTED; see the disclosures below); no seam rests on it. The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  4-7 =================
emit(("1.4", "1.7"),
f"""Onset near: {q('1.4',0,3)}, {q('1.4',4,11)} (EXTRACTED): the thanks formula and the remembrance in prayer. Onset far: {q('1.3',0,11)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade A (see W1-1). Inside: the period runs on through a participle, {q('1.5',0,3)}, {q('1.5',4,17)} (EXTRACTED), to the content of the prayer, {q('1.6',0,7)} {q('1.6',8,17)} (EXTRACTED); RP ends 4 and 5 with commas, and so does the staged SBLGNT (MEASURED), so 4-6 is one period under the one main verb that heads it (INFERRED). RP full stops in 4-7 stand at {vl(RP_ST_4_7)} only, the staged SBLGNT's at {vl(SBL_ST_4_7)} only, which ends 6 with a raised point (MEASURED). No seam is taken at 6/7, because 7 opens {q('1.7',0,9)} (EXTRACTED) with 'for' as its second word ({GAR}, MEASURED), grounding the thanksgiving, and so cannot head a row. Close near: {q('1.7',10,18)}, {stop('1.7')} (EXTRACTED): the thanksgiving closes on the refreshed hearts of the saints and the vocative 'brother' (INFERRED as a closing address; {ADELPHE.only()}, MEASURED). Close far: {q('1.8',0,5)} {q('1.8',6,9)}, {q('1.9',0,4)} (EXTRACTED): the first main verb of the appeal, 'I appeal', turns from thanksgiving to request (INFERRED as a genre shift). Close seam grade B: near face A (the period is complete, both editions set a full stop, and WEB ends 7 with a full stop, MEASURED); far face B, because 8 opens on the inferential {lab(('διο',), 'eq')} ({DIO.only()}, MEASURED), which draws the appeal out of what precedes (INFERRED), and the love of 7 is taken up in 9 ({AGAP}, MEASURED; the echo is INFERRED), as is the comfort word ({PARAK}, MEASURED). That back-pointing onset is the cost of this seam and the reason the row is not rated high.""",
[f"{W('1.4','1.7')} Paul thanks God, mentioning Philemon in his prayers, hearing of his love and faith toward the Lord Jesus and all the saints; prays that the fellowship of his faith may become effective; much joy and comfort in his love, because the hearts of the saints have been refreshed through him, brother",
 f"{q('1.4',0,3)} [WARRANT-onset:near] asyndetic thanks formula opens the period",
 f"{q('1.3',0,11)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.7',0,9)} 'for' grounds the thanksgiving, inside the row (cannot head a row)",
 f"{q('1.7',10,18)} [WARRANT-close:near] hearts of the saints refreshed, vocative, full stop in both editions",
 f"{q('1.8',0,5)} [WARRANT-close:far] inferential onset of the appeal (points back: the cost of this seam)"],
f"""Join the thanksgiving to the opening of the appeal and cut at 9/10, giving 4-9 ({WW[('1.4','1.9')]} WEB words, MEASURED), on the strength of the inferential onset of 8 ({DIO.only()}, MEASURED) and the love of 7 taken up in 9 ({AGAP}, MEASURED). Not taken (MEASURED, EXTRACTED and INFERRED): 9 cannot close a row, because the appeal verb of 9 is repeated at the head of 10 ({PARAKALO.only()}, MEASURED), and the staged SBLGNT ends 9 with a dash and begins 10 in lower case (MEASURED), so the request of 8-9 runs into 10 (INFERRED); a seam at 7/8 instead keeps a complete period (4-7, full stop in both editions, MEASURED) away from the request it grounds. Second rival: end the row at 6 and let 7 open the appeal (RP full stop at 6, MEASURED); not taken, because the staged SBLGNT ends 6 with a raised point (MEASURED) and 7 opens with 'for' as its second word ({GAR}, MEASURED), so it cannot head a row. Third rival: join the prescript (1-7, {WW[('1.1','1.7')]} WEB words, MEASURED); argued and not taken in W1-1.""",
"Proem thanksgiving and intercession, with its ground", "thanksgiving", P2, "medium",
f"""Thanks to God; mention in prayers; hearing of Philemon's love and faith toward the Lord Jesus and all the saints; the prayer that the fellowship of faith become effective in the knowledge of every good thing; much joy and comfort; the hearts of the saints refreshed through him (EXTRACTED for the words). The thanksgiving plants the words the appeal will use: {KOINON.only()} (MEASURED: fellowship in 6, partner in 17); {SPLANCH} (MEASURED; the same in the staged SBLGNT: {SPLANCH_S}); {ANAPAU.only()} (MEASURED); {ADELPHE.only()} (MEASURED; the same in the staged SBLGNT: {ADELPHE_S.only()}). Hearts, refreshing and the vocative 'brother' meet in 7 and again in 20, framing the appeal 8-20 (INFERRED as an inclusio; weighed at the 16/17 seam in W1-3). {PROSEUCH.only()} (MEASURED): the prayers of 4 return in 22 (INFERRED). Witness pair: in 7 the staged SBLGNT reads 'joy' and a first-person singular aorist where RP reads 'grace' and a first-person plural present, under critical signs; in 5 and 6 it carries critical signs inside the quoted words and reads Christ without Jesus in 6 (EXTRACTED for the words; person and tense are the writer's reading, INFERRED; see the disclosures below); no seam rests on these words. The row is under the band (see the WEB word count); length never licenses a seam or a merge.""")

# ================= W1-3  8-16 =================
emit(("1.8", "1.16"),
f"""Onset near: {q('1.8',0,5)} {q('1.8',6,9)}, {q('1.9',0,4)} (EXTRACTED): the inferential connective and the first main verb of the appeal, 'I appeal' rather than 'I command' (INFERRED). Onset far: {q('1.7',10,18)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-2): {DIO.only()} (MEASURED) points back (INFERRED). Inside: Paul's standing, {q('1.9',5,9)}, {q('1.9',10,15)} (EXTRACTED; {DESMIOS.only()}, MEASURED); then {q('1.10',0,5)}, {q('1.10',6,11)}, {q('1.10',12,12)} (EXTRACTED): the appeal verb repeated ({PARAKALO.only()}, MEASURED) and the child named ({ONESIM.only()}, MEASURED). The relative chain carries on: {q('1.11',0,3)}, {q('1.11',4,9)}, {q('1.11',10,11)} (EXTRACTED; {CHRAST}, MEASURED: useless and useful in one verse), {q('1.12',0,2)}, {q('1.12',3,7)}, {q('1.12',8,8)} (EXTRACTED), {q('1.13',0,5)}, {q('1.13',6,15)} (EXTRACTED), {q('1.14',0,7)}, {q('1.14',8,19)} (EXTRACTED). Then {q('1.15',0,6)}, {q('1.15',7,10)} (EXTRACTED) and its continuation {q('1.16',0,7)} (EXTRACTED). RP full stops in 8-16 stand at {vl(RP_ST_8_16)} only; the staged SBLGNT's at {vl(SBL_ST_8_16)} only, which ends 9 with a dash, 13 and 15 with commas and 14 with a raised point (MEASURED); so 16 is the only verse in 8-16 that both editions close with a full stop (MEASURED: {vl(BOTH_ST_8_16)}). No inner seam is taken: 9/10 has an RP full stop but the staged SBLGNT's dash and the repeated appeal verb join 9 to 10 (MEASURED and INFERRED); 11, 12 and 13 end on raised points in RP (MEASURED); 15 opens with 'for' as its second word in both editions ({GAR}, MEASURED), so 14/15 cannot be a seam. Close near: {q('1.16',8,9)}, {q('1.16',10,19)} (EXTRACTED), {stop('1.16')}: the explanation of 15-16 ends on Onesimus as a beloved brother 'both in the flesh and in the Lord' (INFERRED). Close far: {q('1.17',0,4)}, {q('1.17',5,8)} (EXTRACTED): a conditional with its own imperative states the request proper (INFERRED). Close seam grade B: near face A (both editions set their only full stop in 8-16 at 16, MEASURED, and the 'for' explanation of 15-16 is complete, INFERRED); far face B, because 17 opens on the inferential {lab(('ουν',), 'eq')} ({OUN.only()}, MEASURED), which draws the request out of 8-16 (INFERRED), and the receive imperative of 17 takes up 12 in RP ({PROSLAB}, MEASURED; the staged SBLGNT has it at 17 only, {PROSLAB_S.only()}, so this tie is RP's and is not used against the rival).""",
[f"{W('1.8','1.16')} though bold enough to command, Paul appeals for love's sake, as Paul the aged and a prisoner; he appeals for his child Onesimus, once useless now useful, whom he sends back, his own heart; he wished to keep him but would do nothing without Philemon's consent; perhaps he was parted for a while to be had forever, no longer as a slave but as a beloved brother",
 f"{q('1.8',0,5)} [WARRANT-onset:near] inferential onset of the appeal (points back: the cost of this seam)",
 f"{q('1.9',0,4)} first main verb of the appeal",
 f"{q('1.7',10,18)} [WARRANT-onset:far] thanksgiving closed, full stop in both editions",
 f"{q('1.10',0,5)} the appeal verb repeated, inside the row (9/10 not a seam)",
 f"{q('1.15',0,6)} 'for' explanation, inside the row (14/15 not a seam)",
 f"{q('1.16',10,19)} [WARRANT-close:near] both in the flesh and in the Lord, full stop in both editions",
 f"{q('1.17',0,4)} [WARRANT-close:far] conditional request opens (inferential, points back)"],
f"""One row for the whole appeal 8-20 ({WW[('1.8','1.20')]} WEB words, MEASURED), the strategy's P03: hearts, refreshing and the vocative 'brother' frame it from 7 to 20 ({SPLANCH}; {ANAPAU.only()}; {ADELPHE.only()}; MEASURED; the frame is INFERRED), and 17 opens on an inferential particle ({OUN.only()}, MEASURED). This rival is live and keeps the row at medium_low. Not taken (MEASURED and INFERRED): 16 is the one verse in 8-16 that both editions close with a full stop, and the staged SBLGNT sets no full stop at all between 7 and 16 (MEASURED), so 8-16 is the appeal with its grounds and the account of Onesimus, while 17 opens a new conditional period with its own imperative, followed by a second conditional ({EI.only()}, MEASURED) and the autograph pledge; the frame of 7 and 20 binds the whole body and does not decide a seam inside it (INFERRED); size is not a reason either way. Second rival: cut at 14/15, giving 8-14 ({WW[('1.8','1.14')]} WEB words) and 15-20 ({WW[('1.15','1.20')]} WEB words) (MEASURED; RP full stop at 14, WEB full stop at 14); not taken, because 15 opens with 'for' as its second word in both editions ({GAR_S}, MEASURED) and the staged SBLGNT ends 14 with a raised point (MEASURED). Third rival: cut at 9/10, giving 8-9 ({WW[('1.8','1.9')]} WEB words) and 10-16 ({WW[('1.10','1.16')]} WEB words) (MEASURED; RP full stop at 9); not taken, because the staged SBLGNT ends 9 with a dash and runs on into 10 in lower case (MEASURED), and 10 repeats the appeal verb of 9 ({PARAKALO.only()}, MEASURED), resuming rather than opening (INFERRED).""",
"Epistolary request: the appeal for Onesimus, its grounds and its theological reading", "appeal", P3, "medium_low",
f"""Boldness to command set aside for love; Paul the aged, now also a prisoner of Jesus Christ; my child whom I begot in my chains, Onesimus; once useless, now useful (a play on the name, INFERRED); sent back, my very heart; kept to serve in the chains of the gospel; nothing without your consent, that the good be not by compulsion but willing; parted for an hour to be had forever; no longer as a slave but above a slave, a beloved brother, in the flesh and in the Lord (EXTRACTED for the words). {DESM} (MEASURED): prisoner and chains stand in the opening and this row and nowhere after 13 by that key (MEASURED); the fellow-captive word of 23 is another stem and is not counted by it. {DOUL} (MEASURED). WEB sets full stops inside the row at the ends of 9, 11, 13 and 14 and inside 12 (MEASURED: WEB sentence ends in 8-16 at {vl(WEB_END_8_16)}), where RP sets a full stop only at 9 and 14 (MEASURED); the Greek clause runs on at 11 and 13, so neither can be a seam. Witness pair: the staged SBLGNT ends 9 with a dash, reads the name order Christ Jesus in 9, lacks 'my' in 10 and places 'whom I sent back' with 12, lacks the receive imperative in 12, orders 'serve me' differently in 13, and reads 'but' unelided in 16, several under critical signs (EXTRACTED; see the disclosures below); no seam rests on these words, and the 16/17 seam stands on full stops both editions carry (MEASURED). The row is above the band (see the WEB word count); length never licenses a seam.""")

# ================= W1-4  17-20 =================
emit(("1.17", "1.20"),
f"""Onset near: {q('1.17',0,4)}, {q('1.17',5,8)} (EXTRACTED). Onset far: {q('1.16',10,19)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-3): the inferential particle points back ({OUN.only()}, MEASURED; INFERRED as inferential), and fellowship in 6 is answered by partner in 17 ({KOINON.only()}, MEASURED). Inside: a second conditional, {q('1.18',0,6)}, {q('1.18',7,9)} (EXTRACTED; {EI.only()}, MEASURED); then the autograph pledge, asyndetic, {q('1.19',0,5)}, {q('1.19',6,7)} (EXTRACTED; {PAULOS}, MEASURED), with its aside {q('1.19',8,16)} (EXTRACTED). RP full stops in 17-20 stand at {vl(RP_ST_17_20)}, and the staged SBLGNT's at {vl(SBL_ST_17_20)} (MEASURED); 18 ends on a raised point in both (MEASURED). No seam is taken at 19/20, because 20 opens on the affirmative particle {q('1.20',0,1)} (EXTRACTED), which answers what precedes and cannot head a row (INFERRED). Close near: {q('1.20',2,6)}; {q('1.20',7,12)} (EXTRACTED), {stop('1.20')}: the request closes on the refreshing of Paul's heart, answering the hearts refreshed in 7 ({SPLANCH}; {ANAPAU.only()}; {ADELPHE.only()}; MEASURED; the inclusio is INFERRED). Close far: {q('1.21',0,5)}, {q('1.21',6,12)} (EXTRACTED): an asyndetic participle of confidence with the verb 'I wrote', which the writer reads as an epistolary aorist looking at the whole letter (INFERRED), opens the closing. Close seam grade B: near face A (the inclusio closes and both editions set a full stop, MEASURED and INFERRED); far face B, because 21 points back to the request ('beyond what I say', INFERRED; {LEGO.only()}, MEASURED) and the writing verb crosses the seam ({EGRAPS.only()}, MEASURED), though 21 opens without connective (EXTRACTED) and WEB starts a paragraph there (MEASURED, orientation only).""",
[f"{W('1.17','1.20')} if you count me a partner, receive him as me; any wrong or debt, charge to me; Paul writes with his own hand that he will repay, not to mention that Philemon owes him his very self; yes, brother, let me have joy of you; refresh my heart",
 f"{q('1.17',0,4)} [WARRANT-onset:near] conditional request with imperative (inferential: points back)",
 f"{q('1.16',10,19)} [WARRANT-onset:far] the explanation closed, full stop in both editions",
 f"{q('1.19',0,5)} autograph pledge, inside the row",
 f"{q('1.20',7,12)} [WARRANT-close:near] refresh my heart, full stop in both editions (answers 7)",
 f"{q('1.21',0,5)} [WARRANT-close:far] asyndetic confidence formula opens the closing"],
f"""Carry the row to 21, so that the confidence of 21 closes the request it assumes (17-21, {WW[('1.17','1.21')]} WEB words, MEASURED), leaving 22-25 ({WW[('1.22','1.25')]} WEB words, MEASURED) as the closing. Not taken (MEASURED and INFERRED): 20 closes the inclusio with 7 and both editions set a full stop there (MEASURED); 21 speaks of the letter as written ({EGRAPS.only()}, MEASURED; the epistolary reading is INFERRED), the confidence formula of a letter close; and 22 opens on 'at the same time also' {q('1.22',0,2)} (EXTRACTED), which ties 22 to 21, so a seam at 21/22 would be weaker than one at 20/21 (INFERRED). This rival is live and keeps the row at medium_low. Second rival: run the request to 22 and cut at 22/23 (17-22, {WW[('1.17','1.22')]} WEB words, and 23-25, {WW[('1.23','1.25')]} WEB words, MEASURED); argued in W1-5 and not taken, because the second-person plural pronoun of 22 is shared only with 25 and 3 ({PLURAL.only()}, MEASURED). Third rival: one row for 8-20; argued in W1-3 and not taken.""",
"Epistolary request proper: receive him as me, with an autograph pledge", "appeal", P3, "medium_low",
f"""If you hold me a partner, receive him as me; if he wronged you or owes, charge it to me; I Paul wrote with my own hand, I will repay; not to say that you owe me your very self; yes, brother, may I have benefit of you in the Lord; refresh my heart in Christ (SBLGNT) or in the Lord (RP) (EXTRACTED for the words). {EGO} (MEASURED): the emphatic first person gathers in the pledge (19) and the wish (20) (INFERRED). The row is under the band (see the WEB word count); length never licenses a seam or a merge. Witness pair: in 18 the staged SBLGNT reads a different form of the 'charge it' imperative, and in 20 it reads 'in Christ' for RP's second 'in the Lord', under critical signs (EXTRACTED; see the disclosures below); no seam rests on these words.""")

# ================= W1-5  21-25 =================
emit(("1.21", "1.25"),
f"""Onset near: {q('1.21',0,5)}, {q('1.21',6,12)} (EXTRACTED): the confidence formula, asyndetic. Onset far: {q('1.20',7,12)}, full stop in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-4). Inside: {q('1.22',0,5)}; {q('1.22',6,14)} (EXTRACTED): a request for lodging joined to 21 by 'at the same time also' (INFERRED), with the hope grounded by 'for' ({GAR}, MEASURED); the second-person plural pronoun returns here for the first time since 3 ({PLURAL.only()}, MEASURED). Then the greetings, {q('1.23',0,5)} {q('1.23',6,8)}, {q('1.24',0,6)} (EXTRACTED; {ASPAZ.only()}, MEASURED), one sentence over 23-24 (RP and the staged SBLGNT end 23 with a comma, MEASURED); then the grace wish, {q('1.25',0,11)} (EXTRACTED). RP full stops in 21-25 stand at {vl(RP_ST_21_25)}, the staged SBLGNT's at {vl(SBL_ST_21_25)} (MEASURED). Two inner seams are argued and not taken. 22/23: near face A (full stop in both editions, MEASURED), far face A (an asyndetic greeting formula with its own verb and new subjects, EXTRACTED and INFERRED); it is not taken because confidence, the visit request, greetings and grace are the conventional members of one letter closing, as sender, addressees and greeting are of the one prescript in W1-1 (INFERRED), and the second-person plural pronoun binds 22 to 25 across it ({PLURAL.only()}, MEASURED; INFERRED as a frame), as does fellow worker binding 24 back to the address of 1 ({SYNERG.only()}, MEASURED). 24/25: near face A (full stop in both editions), far face A (the grace formula, {CHARI}, MEASURED); not taken for the same reason. Close near: {q('1.25',0,11)} (EXTRACTED), {stop('1.25')}: the grace wish and, in RP only, Amen ({AMEN.only()}; staged SBLGNT: {AMEN_S}; MEASURED). Close far: the end of the book (MEASURED). Close seam grade A on its near face; there is no far face.""",
[f"{W('1.21','1.25')} confident of Philemon's obedience Paul writes, knowing he will do more than asked; prepare a guest room, for Paul hopes to be restored to them through their prayers; Epaphras, Mark, Aristarchus, Demas and Luke greet; grace with your spirit",
 f"{q('1.21',0,5)} [WARRANT-onset:near] asyndetic confidence formula, 'I wrote' looks at the whole letter",
 f"{q('1.20',7,12)} [WARRANT-onset:far] refresh my heart, full stop in both editions",
 f"{q('1.22',0,5)} visit request joined to 21, inside the row",
 f"{q('1.23',0,5)} greeting formula, inside the row (22/23 argued, not a seam)",
 f"{q('1.25',0,11)} [WARRANT-close:near] grace wish, full stop; end of the book"],
f"""Cut at 22/23, giving the confidence and visit 21-22 ({WW[('1.21','1.22')]} WEB words) and the greetings and grace 23-25 ({WW[('1.23','1.25')]} WEB words) (MEASURED), or with W1-4's second rival 17-22 and 23-25: 22 ends with a full stop in both editions and 23 opens asyndetically on a greeting verb with new subjects (MEASURED and EXTRACTED), and WEB starts paragraphs at 22, 23 and 25 (MEASURED, orientation only). This is the strongest live rival in the letter and keeps the row at medium_low. Not taken (MEASURED and INFERRED): the members of the closing are formulae of one epistolary unit, as in the prescript (W1-1); the second-person plural pronoun that 22 brings back is shared only with 25 and 3 ({PLURAL.only()}, MEASURED), binding 22 to the grace wish across the greetings (INFERRED); and fellow workers in 24 answer the fellow worker of the address ({SYNERG.only()}, MEASURED), so the closing answers the opening as one block (INFERRED). Second rival: cut at 24/25 and let the grace wish stand alone (25, {web_words('1.25','1.25')} WEB words, MEASURED); not taken for the same reason, and a one-verse wish is a member of the closing, not a unit (INFERRED). Third rival: carry 21 with the request (17-21); argued in W1-4 and not taken.""",
"Pauline letter closing (confidence formula, visit request, greetings, grace benediction)", "closing", P4, "medium_low",
f"""Confident of your obedience I wrote, knowing you will do even beyond what I say; prepare a lodging; I hope through your prayers to be granted to you; Epaphras my fellow captive in Christ Jesus greets you; Mark, Aristarchus, Demas, Luke, my fellow workers; the grace of the Lord Jesus Christ with your spirit (EXTRACTED for the words). {PROSEUCH.only()} (MEASURED): the prayers of 4 and 22 frame the body (INFERRED). {CHARI} (MEASURED): the grace greeting of 3 and the grace wish of 25 frame the letter (INFERRED); the stem in 22 is the verb 'be granted' (INFERRED). Witness pair: in 21 the staged SBLGNT reads a plural relative, in 23 a singular greeting verb, in 25 it lacks 'our' and Amen, all under critical signs or without RP's word (EXTRACTED; see the disclosures below); no seam rests on these words. The row is under the band (see the WEB word count); length never licenses a seam or a merge.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Phlm\.(\d+)\.(\d+)-Phlm\.(\d+)\.(\d+)", r["span"])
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
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (1, 25)]
    if flat != want:
        sys.exit("spans do not tile 1-25 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):Phlm\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
    n = 0
    for r in ROWS:
        for s_ in [x for x in r.values() if isinstance(x, str)] + [x for x in r["boundary_evidence_refs"]]:
            for m in cite.finditer(s_):
                wit = RP if m.group(1) == "rp" else SBL
                txt = m.group(4).strip().rstrip(PUNCT).strip()
                if txt not in wit[(int(m.group(2)), int(m.group(3)))]:
                    sys.exit(f"{r['decision_id']} citation does not collate: {m.group(0)[:80]}")
                n += 1
    if n == 0:
        sys.exit("re-check found no citations")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1-25 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
