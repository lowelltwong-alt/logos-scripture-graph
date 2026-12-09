#!/usr/bin/env python3
"""Writer W1 build: 1 Thessalonians 1:1-3:13 (T741, lean process v1). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert.
Template: sp_durable/Col/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"1Thess_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:1Thess.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:1Thess.{r} {sl(SBL, r, a, b)}"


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
    seen = []
    for k in ks:
        if k not in seen: seen.append(k)
    return ", ".join(f"{c}:{v}" for c, v in seen) if seen else "none"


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


B0, B1 = "1.1", "5.28"     # whole book
P0, P1_ = "1.1", "3.13"    # this part
assert KEYS[-1] == (5, 28)

# ---- search keys (accent-stripped; never written into a row) ----
I_SG = ("εγω", "καγω", "μου", "μοι", "με", "εμοι", "εμε", "εμου")
JOYK = ("χαρα", "χαρη", "χαιρ")   # joy words; excludes charis (grace)
QM = ";"                          # the staged texts carry the Greek question mark as U+003B


def end_char(wit, k):
    return wit[k][-1]


# ---- censuses, asserted ----
RP_STOPS = stops(RP, P0, P1_)
assert RP_STOPS == [(1, 1), (1, 5), (1, 7), (1, 8), (1, 10), (2, 2), (2, 4), (2, 8), (2, 9), (2, 12), (2, 13), (2, 16),
                    (2, 18), (2, 20), (3, 3), (3, 4), (3, 5), (3, 8), (3, 13)], RP_STOPS
SBL_STOPS = stops(SBL, P0, P1_)
assert SBL_STOPS == [(1, 1), (1, 7), (1, 10), (2, 2), (2, 4), (2, 8), (2, 9), (2, 12), (2, 13), (2, 16), (2, 17), (2, 18),
                     (2, 20), (3, 3), (3, 4), (3, 5), (3, 8), (3, 13)], SBL_STOPS
RP_QM = [k for k in rng(P0, P1_) if QM in RP[k]]; assert RP_QM == [(2, 19), (3, 10)]
SBL_QM = [k for k in rng(P0, P1_) if QM in SBL[k]]; assert SBL_QM == [(2, 19), (3, 10)]
CLOSES = ["1.1", "1.10", "2.12", "2.16", "2.20", "3.5", "3.10", "3.13"]
for c in CLOSES:
    ch = "." if c != "3.10" else QM
    assert ends(RP, c, ch) and ends(SBL, c, ch)
RP_STOPS_2_10 = stops(RP, "1.2", "1.10"); assert RP_STOPS_2_10 == [(1, 5), (1, 7), (1, 8), (1, 10)]
SBL_STOPS_2_10 = stops(SBL, "1.2", "1.10"); assert SBL_STOPS_2_10 == [(1, 7), (1, 10)]
assert ends(RP, "1.5", ".") and ends(SBL, "1.5", "·") and ends(SBL, "1.8", "·")
RP_STOPS_2_1_12 = stops(RP, "2.1", "2.12"); assert RP_STOPS_2_1_12 == [(2, 2), (2, 4), (2, 8), (2, 9), (2, 12)]
SBL_STOPS_2_1_12 = stops(SBL, "2.1", "2.12"); assert SBL_STOPS_2_1_12 == RP_STOPS_2_1_12
assert ends(RP, "2.7", "·") and ends(SBL, "2.7", "·") and first_word((2, 8)) == "ουτωσ"
RP_STOPS_13_16 = stops(RP, "2.13", "2.16"); assert RP_STOPS_13_16 == [(2, 13), (2, 16)]
assert RP[(2, 16)].count(".") == 1 and SBL[(2, 16)].count(".") == 2        # SBLGNT also sets a stop inside 2:16
RP_STOPS_17_20 = stops(RP, "2.17", "2.20"); assert RP_STOPS_17_20 == [(2, 18), (2, 20)]
RP_STOPS_3_1_5 = stops(RP, "3.1", "3.5"); assert RP_STOPS_3_1_5 == [(3, 3), (3, 4), (3, 5)]
RP_STOPS_6_10 = stops(RP, "3.6", "3.10"); assert RP_STOPS_6_10 == [(3, 8)]
RP_STOPS_11_13 = stops(RP, "3.11", "3.13"); assert RP_STOPS_11_13 == [(3, 13)]
assert SBL[(3, 13)].count(".") == 1 and RP[(3, 13)].count(".") == 1

EUCHAR = hits(("ευχαριστ",), B0, B1); assert EUCHAR == [(1, 2), (2, 13), (3, 9), (5, 18)]
ADIAL = hits(("αδιαλειπτ",), B0, B1); assert ADIAL == [(1, 3), (2, 13), (5, 17)]
ADIAL_S = hits(("αδιαλειπτ",), B0, B1, wit=SBL); assert ADIAL_S == [(1, 2), (2, 13), (5, 17)]
ADELPHOI = hits(("αδελφοι",), B0, B1, "eq")
assert ADELPHOI == [(1, 4), (2, 1), (2, 9), (2, 14), (2, 17), (3, 7), (4, 1), (4, 10), (4, 13), (5, 1), (5, 4), (5, 12), (5, 14), (5, 25)]
OIDATE = hits(("οιδατε",), B0, B1, "eq"); assert OIDATE == [(1, 5), (2, 1), (2, 2), (2, 5), (2, 11), (3, 3), (3, 4), (4, 2), (5, 2)]
OIDATE_2_1_12 = hits(("οιδατε",), "2.1", "2.12", "eq"); assert OIDATE_2_1_12 == [(2, 1), (2, 2), (2, 5), (2, 11)]
EISOD = hits(("εισοδ",), B0, B1); assert EISOD == [(1, 9), (2, 1)]
AUTOI_GAR = phrase(B0, B1, ("αυτοι", "γαρ")); assert AUTOI_GAR == [(1, 9), (2, 1), (3, 3), (4, 9), (5, 2)]
GAR_PART = hits(("γαρ",), P0, P1_, "eq")
assert GAR_PART == [(1, 8), (1, 9), (2, 1), (2, 3), (2, 5), (2, 9), (2, 9), (2, 14), (2, 19), (2, 20), (3, 3), (3, 4), (3, 9)]
STEG = hits(("στεγ",), B0, B1); assert STEG == [(3, 1), (3, 5)]
TIMOTH = hits(("τιμοθε",), B0, B1); assert TIMOTH == [(1, 1), (3, 2), (3, 6)]
PAROUS = hits(("παρουσ",), B0, B1); assert PAROUS == [(2, 19), (3, 13), (4, 15), (5, 23)]
ORG = hits(("οργ",), B0, B1); assert ORG == [(1, 10), (2, 16), (5, 9)]
EGENETHEMEN = hits(("εγενηθημεν",), B0, B1, "eq"); assert EGENETHEMEN == [(1, 5), (2, 5), (2, 7), (2, 10)]
MARTY = hits(("μαρτυ",), B0, B1); assert MARTY == [(2, 5), (2, 10), (2, 12)]
JOY = hits(JOYK, B0, B1); assert JOY == [(1, 6), (2, 19), (2, 20), (3, 9), (3, 9), (5, 16)]
ARTI = hits(("αρτι",), B0, B1, "eq"); assert ARTI == [(3, 6)]
I_ALL = hits(I_SG, B0, B1, "eq"); assert I_ALL == [(2, 18), (3, 5)]
PAUL = hits(("παυλ",), B0, B1); assert PAUL == [(1, 1), (2, 18)]
PROSOP = hits(("προσωπ",), B0, B1); assert PROSOP == [(2, 17), (2, 17), (3, 10)]
IDEIN = hits(("ιδειν",), B0, B1, "eq"); assert IDEIN == [(2, 17), (3, 6), (3, 10)]
THLIP = hits(("θλιψ", "θλιβ"), B0, B1); assert THLIP == [(1, 6), (3, 3), (3, 4), (3, 7)]
KEN = hits(("κεν",), B0, B1); assert KEN == [(2, 1), (3, 5)]
DIA_TOUTO = phrase(B0, B1, ("δια", "τουτο")); assert DIA_TOUTO == [(2, 13), (3, 5), (3, 7)]
DIO = hits(("διο",), B0, B1, "eq"); assert DIO == [(2, 18), (3, 1), (5, 11)]
DIO_S = hits(("διο",), P0, P1_, "eq", SBL); assert DIO_S == [(3, 1)]
EUANG = hits(("ευαγγελ",), B0, B1); assert EUANG == [(1, 5), (2, 2), (2, 4), (2, 8), (2, 9), (3, 2), (3, 6)]
MIMET = hits(("μιμητ",), B0, B1); assert MIMET == [(1, 6), (2, 14)]
TEKN = hits(("τεκν",), B0, B1); assert TEKN == [(2, 7), (2, 11)]
DOKIM = hits(("δοκιμ",), B0, B1); assert DOKIM == [(2, 4), (5, 21)]
AUTOS_DE = phrase(B0, B1, ("αυτοσ", "δε")); assert AUTOS_DE == [(3, 11), (5, 23)]
LOIPON = hits(("λοιπ",), B0, B1); assert LOIPON == [(4, 1), (4, 13), (5, 6)]
HYMEIS_GAR = phrase(B0, B1, ("υμεισ", "γαρ")); assert HYMEIS_GAR == [(2, 14), (2, 20)]
KATHOS_OIDATE = phrase(B0, B1, ("καθωσ", "οιδατε")); assert KATHOS_OIDATE == [(1, 5), (2, 2), (2, 5)]
EPEMP = hits(("επεμψ",), B0, B1); assert EPEMP == [(3, 2), (3, 5)]
AMEN = hits(("αμην",), B0, B1, "eq"); assert AMEN == [(5, 28)]
AMEN_S = hits(("αμην",), B0, B1, "eq", SBL); assert AMEN_S == []
assert first_word((1, 2)) == "ευχαριστουμεν" and first_word((2, 13)) == "δια" and first_word((2, 17)) == "ημεισ"
assert first_word((3, 1)) == "διο" and first_word((3, 6)) == "αρτι" and first_word((3, 11)) == "αυτοσ" and first_word((4, 1)) == "λοιπον"
assert first_word((1, 6)) == "και" and first_word((2, 9)) == "μνημονευετε" and first_word((2, 5)) == "ουτε"
assert norm(RP[(2, 17)].split()[1]) == "δε" and norm(RP[(3, 6)].split()[1]) == "δε" and norm(RP[(3, 11)].split()[1]) == "δε"
assert norm(RP[(4, 1)].split()[1]) == "ουν" and norm(SBL[(2, 13)].split()[0]) == "και" and first_word((2, 1)) == "αυτοι"
WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.1"), ("1.2", "1.10"), ("1.2", "1.5"), ("1.6", "1.10"), ("2.1", "2.12"),
                                            ("2.1", "2.8"), ("2.9", "2.12"), ("2.1", "2.4"), ("2.5", "2.12"), ("2.13", "2.16"),
                                            ("2.17", "2.20"), ("3.1", "3.5"), ("2.17", "3.5"), ("2.17", "3.10"), ("3.6", "3.10"),
                                            ("3.11", "3.13"), ("3.6", "3.13"), ("3.9", "3.13"), ("1.1", "1.10"), ("2.1", "2.16")]}
assert WEB_WORDS == {("1.1", "1.1"): 33, ("1.2", "1.10"): 217, ("1.2", "1.5"): 91, ("1.6", "1.10"): 126, ("2.1", "2.12"): 264,
                     ("2.1", "2.8"): 179, ("2.9", "2.12"): 85, ("2.1", "2.4"): 85, ("2.5", "2.12"): 179, ("2.13", "2.16"): 133,
                     ("2.17", "2.20"): 74, ("3.1", "3.5"): 126, ("2.17", "3.5"): 200, ("2.17", "3.10"): 316, ("3.6", "3.10"): 116,
                     ("3.11", "3.13"): 69, ("3.6", "3.13"): 185, ("3.9", "3.13"): 115, ("1.1", "1.10"): 250, ("2.1", "2.16"): 397}, WEB_WORDS
WEB_END_2_10 = web_ends("1.2", "1.10"); assert WEB_END_2_10 == [(1, 3), (1, 5), (1, 7), (1, 8), (1, 10)]
WEB_END_2_1_12 = web_ends("2.1", "2.12"); assert WEB_END_2_1_12 == [(2, 2), (2, 3), (2, 4), (2, 6), (2, 7), (2, 8), (2, 9), (2, 10), (2, 12)]
assert WEB[(1, 1)].endswith(".") and WEB[(3, 10)].endswith("?")

assert stops(SBL, "1.2", "1.6") == []
assert EGENETHEMEN.count((2, 5)) + EGENETHEMEN.count((2, 7)) + EGENETHEMEN.count((2, 10)) == 3 and len([k for k in EGENETHEMEN if (2, 1) <= k <= (2, 12)]) == 3
assert len([k for k in EUANG if (2, 1) <= k <= (2, 12)]) == 4 and len([k for k in EUCHAR if k <= (3, 13)]) == 3
assert ends(RP, "2.17", "·") and ends(SBL, "2.17", ".") and SBL[(2, 19)].count("—") == 2
assert ends(RP, "3.3", ".") and ends(SBL, "3.3", "·") and ends(RP, "2.14", ",") and ends(RP, "2.15", ",") and "·" in RP[(2, 16)]
assert norm(RP[(3, 11)].split()[12]) == "χριστοσ" and "χριστ" not in norm(SBL[(3, 11)]) and norm(RP[(3, 13)].split()[22]) == "χριστου" and "χριστ" not in norm(SBL[(3, 13)])
assert norm(SBL[(3, 10)].split()[3]) == "υπερεκπερισσου" and [norm(w) for w in RP[(3, 10)].split()[3:5]] == ["υπερ", "εκπερισσου"]

assert norm(SBL[(2, 7)].split()[0]) == "δυναμενοι" and norm(SBL[(2, 12)].split()[0]) == "παρακαλουντεσ" and "⸀" in SBL[(2, 13)].split()[0]
assert norm(RP[(2, 6)].split()[11]) == "δυναμενοι" and norm(RP[(2, 11)].split()[10]) == "παρακαλουντεσ"

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "1Thess_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 1 THESSALONIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_PART = sorted(k for k in PARA if k <= (4, 1))
assert PARA_PART == [(1, 1), (1, 2), (2, 1), (2, 8), (2, 13), (2, 17), (3, 1), (3, 6), (3, 11), (4, 1)], PARA_PART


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
    return f"rp:1Thess.{r} {sl(RP, r, a, b)} against sbl:1Thess.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters; 'stem X-' counts words"
              " beginning with that letter-string, 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them;"
              " 'words ending -te or -sthe' counts words whose form ends in those letters other than the forms te, hoste, eite, pantote, pote;"
              " WEB word counts are whitespace tokens of 1Thess_web.txt; no morphology layer stands behind any count, and person, case or mood"
              " read from an ending, and every antecedent of a relative, is the writer's reading (INFERRED).")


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
              + (", ".join(f"1Thess.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 1Thess_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 1Thess.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "1Thess", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"1Thess.{a}-1Thess.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


def qstop(r):
    assert RP[key(r)].endswith(QM) and SBL[key(r)].endswith(QM), r
    return "with the question mark in RP (and in the staged SBLGNT)"


P1 = "P01 (Opening, 1:1)"
P2 = "P02 (Thanksgiving, 1:2-10)"
P3 = "P03 (Paul's conduct among them, 2:1-12)"
P4 = "P04 (Second thanksgiving and the persecutors, 2:13-16)"
P5 = "P05 (Absence, Timothy's mission and report, 2:17-3:10)"
P6 = "P06 (Prayer-wish, 3:11-13)"
W = lambda a, b: f"web:1Thess.{a}-1Thess.{b}"

# ================= W1-1  1:1 =================
emit(("1.1", "1.1"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,4)}, three senders and no title (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.1',5,14)}, then the greeting {q('1.1',15,26)} (EXTRACTED; the staged SBLGNT ends the greeting sooner, see the disclosure below; no seam rests on the words it lacks). RP sets a raised point inside 1:1 and its first full stop at the end of 1:1 (MEASURED); the staged SBLGNT likewise ends 1:1 with a full stop (MEASURED). Close near: the greeting, {stop('1.1')} (EXTRACTED). Close far: {q('1.2',0,6)}, a thanksgiving verb with no connective particle at the head of 1:2 (EXTRACTED); the stem eucharist- stands in RP 1 Thessalonians at {vl(EUCHAR)} (MEASURED). Close seam grade A: a completed prescript closed by a full stop in both editions on the near face; on the far face a thanksgiving opens a new period with its own finite verb (INFERRED from the EXTRACTED words).""",
[f"{W('1.1','1.1')} senders, addressees at Thessalonica, grace-and-peace greeting",
 f"{q('1.1',0,4)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',5,14)} addressees, inside the row",
 f"{q('1.1',15,26)} [WARRANT-close:near] greeting, full stop",
 f"{q('1.2',0,6)} [WARRANT-close:far] thanksgiving verb opens the thanksgiving period"],
f"""Join the thanksgiving to the opening (1:1-10, {WEB_WORDS[('1.1','1.10')]} WEB words, MEASURED) as one epistolary frame. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both set a full stop at the end of 1:1 (MEASURED); 1:2 opens with a finite verb of thanks and no connective (EXTRACTED), so it does not hang on the greeting; the prescript is a closed formula of its own (INFERRED). No other rival is live: the row is one verse.""",
"Pauline letter prescript (senders, addressees, greeting)", "prescript", P1, "high",
f"""Three senders named without apostolic title; addressee named as the assembly of the Thessalonians in God the Father and the Lord Jesus Christ; grace-and-peace greeting (EXTRACTED for the words). The stem Paul- stands in RP 1 Thessalonians at {vl(PAUL)} only and the stem Timothe- at {vl(TIMOTH)} only (MEASURED). The row is short (see the WEB word count) because the prescript is a closed formula in a single verse; length never licenses a seam.""")

# ================= W1-2  1:2-10 =================
emit(("1.2", "1.10"),
f"""Onset near: {q('1.2',0,6)} (EXTRACTED). Onset far: the greeting closed with the full stop of 1:1 (MEASURED). Onset seam grade A (see W1-1). Inside: the thanksgiving is carried by participles, {q('1.3',0,1)} with the triad {q('1.3',3,16)}, and {q('1.4',0,7)} (EXTRACTED; the work-labour-endurance triad of faith, love and hope is the writer's reading, INFERRED); the ground {q('1.5',0,7)} and the appeal to the readers' knowledge {q('1.5',23,30)} (EXTRACTED). RP full stops in 1:2-10 stand at {vl(RP_STOPS_2_10)} (MEASURED); the staged SBLGNT sets its full stops in 1:2-10 at {vl(SBL_STOPS_2_10)} only and ends 1:5 and 1:8 with raised points (MEASURED). The readers' reception follows, {q('1.6',0,4)}, and its reach, {q('1.8',0,5)} (EXTRACTED); then the report of others, {q('1.9',0,9)}, and the readers' turning, {q('1.9',10,18)} (EXTRACTED). Close near: {q('1.10',0,7)}, then the Son named and his deliverance, {q('1.10',13,21)}, {stop('1.10')} (EXTRACTED): the thanksgiving closes on the coming wrath (the stem org- stands in RP 1 Thessalonians at {vl(ORG)} only, MEASURED; the eschatological close is INFERRED). Close far: {q('2.1',0,3)} (EXTRACTED): a new period on the readers' own knowledge, with the form adelphoi (read as a vocative, INFERRED; the form stands in RP 1 Thessalonians at {vl(ADELPHOI)}, MEASURED). Close seam grade B: near face A (full stop in both editions, the thanksgiving brought to its eschatological end); far face B, because 2:1 opens on the particle gar and takes up the visit of 1:9: the phrase autoi gar stands at {vl(AUTOI_GAR)} and the stem eisod- at {vl(EISOD)} only (MEASURED); the resumption is INFERRED.""",
[f"{W('1.2','1.10')} thanksgiving for the readers' work of faith, labour of love and endurance of hope, their election, reception of the word in affliction, and turning from idols to wait for the Son",
 f"{q('1.2',0,6)} [WARRANT-onset:near] thanksgiving verb, no connective",
 f"{q('1.5',0,7)} ground of the thanksgiving, inside the row",
 f"{q('1.6',0,4)} the readers' imitation, inside the row (RP full stop at 1:5 not cut)",
 f"{q('1.9',0,9)} report of others on the visit, inside the row",
 f"{q('1.10',13,21)} [WARRANT-close:near] deliverance from the coming wrath, full stop",
 f"{q('2.1',0,3)} [WARRANT-close:far] appeal to the readers' knowledge opens the defence of the visit"],
f"""Divide the thanksgiving at 1:5/1:6, giving 1:2-5 ({WEB_WORDS[('1.2','1.5')]} WEB words) and 1:6-10 ({WEB_WORDS[('1.6','1.10')]} WEB words) (MEASURED): RP sets a full stop at the end of 1:5 and WEB a sentence end there (MEASURED), and both halves would sit near the size band. Not taken (MEASURED and INFERRED): the staged SBLGNT ends 1:5 with a raised point and sets no full stop in 1:2-6 (MEASURED); 1:6 opens on {q('1.6',0,1)} (EXTRACTED), a coordinating word that adds the readers' response to the missionaries' conduct of 1:5 (INFERRED), and the reception (1:6-10) is the content of the thanksgiving begun at 1:2, not a new unit (INFERRED); the thanksgiving has no second finite verb of thanks before 2:13 (stem eucharist- at {vl(EUCHAR)}, MEASURED). Second rival: run the thanksgiving on into 2:1-12, on the visit taken up at 2:1 (MEASURED above); not taken, because 1:10 closes on the coming wrath with a full stop in both editions (MEASURED) and 2:1 turns from what others report (1:9) to what the readers themselves know (INFERRED). The row is long ({WEB_WORDS[('1.2','1.10')]} WEB words, MEASURED); the writer judges the thanksgiving one literary unit and does not split it for size, which is why the confidence is medium.""",
"Epistolary thanksgiving with eschatological close", "thanksgiving_report", P2, "medium",
f"""Thanksgiving formula in the plural voice; constant remembrance in prayer; work of faith, labour of love, endurance of hope; election of the brothers loved by God; the gospel in word, power, Holy Spirit and full assurance; imitation in much affliction with joy; example to believers in Macedonia and Achaia; turning to God from idols, serving the living God, waiting for the Son from heaven who delivers from the coming wrath (EXTRACTED for the words). The stem adialeipt- stands in RP 1 Thessalonians at {vl(ADIAL)} and in the staged SBLGNT at {vl(ADIAL_S)} (MEASURED): the two editions divide 1:2/1:3 differently, inside the row. The form oidate stands at {vl(OIDATE)} (MEASURED) and the phrase kathos oidate at {vl(KATHOS_OIDATE)} only (MEASURED); the stem mimet- at {vl(MIMET)} only (MEASURED). WEB sets sentence ends inside the row at {vl(web_ends('1.2','1.9'))} (MEASURED); the row follows none of them as a seam.""")

# ================= W1-3  2:1-12 =================
emit(("2.1", "2.12"),
f"""Onset near: {q('2.1',0,3)} with {q('2.1',4,13)} (EXTRACTED): the visit (stem eisod- at {vl(EISOD)} only, MEASURED) is now argued from the readers' knowledge. Onset far: {q('1.10',13,21)}, full stop (EXTRACTED). Onset seam grade B (see W1-2). Inside: the boldness in Philippi, {q('2.2',8,22)}; the denial {q('2.3',0,3)} and its positive, {q('2.4',0,10)}, {q('2.4',15,22)} (EXTRACTED); the second denial {q('2.5',0,6)} with the oath {q('2.5',13,14)}, and its positive {q('2.7',1,5)}, {q('2.7',6,12)} (EXTRACTED); the correlative {q('2.8',0,0)} heading 2:8, whose sentence ends {q('2.8',17,20)} (EXTRACTED); then {q('2.9',0,8)}, the witness formula {q('2.10',0,4)}, and the father image {q('2.11',6,9)} (EXTRACTED). The row is framed: the form oidate stands in 2:1-12 at {vl(OIDATE_2_1_12)} (MEASURED); the form egenethemen at {vl(EGENETHEMEN)} (MEASURED), three times in this row; the stem martu- at {vl(MARTY)} only (MEASURED); the stem tekn- at {vl(TEKN)} only (MEASURED), the nurse with her children and the father with his; the antithesis not-this-but-that (2:3-4, 2:5-7) and the two family images carry one defence of the missionaries' conduct (INFERRED). RP full stops in 2:1-12 stand at {vl(RP_STOPS_2_1_12)} (MEASURED, the same in the staged SBLGNT). Close near: {q('2.12',2,17)}, {stop('2.12')} (EXTRACTED): the defence ends on the purpose of the exhortation and on God's call into his kingdom and glory (INFERRED). Close far: {q('2.13',0,7)} (EXTRACTED): a second thanksgiving (stem eucharist- at {vl(EUCHAR)}, stem adialeipt- at {vl(ADIAL)}, MEASURED), echoing 1:2-3 (INFERRED). Close seam grade B: near face A (full stop in both editions at a completed purpose clause); far face B (a fresh thanksgiving period whose head dia touto points back, INFERRED).""",
[f"{W('2.1','2.12')} the visit not in vain; boldness after Philippi; not from error or flattery or greed but gentle as a nurse; labour night and day; blameless conduct; exhorting each as a father",
 f"{q('2.1',0,3)} [WARRANT-onset:near] appeal to the readers' knowledge, vocative",
 f"{q('1.10',13,21)} [WARRANT-onset:far] thanksgiving closed on the coming wrath, full stop",
 f"{q('2.7',6,12)} nurse image, inside the row",
 f"{q('2.8',0,0)} correlative taking up the nurse image, inside the row (WEB paragraph at 2:8 not followed)",
 f"{q('2.9',0,8)} second appeal to memory with vocative, inside the row (RP full stop at 2:8 not cut)",
 f"{q('2.11',6,9)} father image, inside the row",
 f"{q('2.12',2,17)} [WARRANT-close:near] walk worthily of God who calls you, full stop",
 f"{q('2.13',0,7)} [WARRANT-close:far] second thanksgiving"],
f"""Divide the defence at 2:8/2:9, giving 2:1-8 ({WEB_WORDS[('2.1','2.8')]} WEB words) and 2:9-12 ({WEB_WORDS[('2.9','2.12')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 2:8 (MEASURED), and 2:9 opens {q('2.9',0,2)} (EXTRACTED), an appeal to memory with the vocative form that parallels the head of 2:1 (MEASURED: the form adelphoi at {vl(ADELPHOI)}), so a subunit boundary is real. A live rival, and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): 2:9 opens on the particle gar (MEASURED; the form gar stands in 1:1-3:13 at {vl(GAR_PART)}), grounding the self-giving of 2:8 in the labour of 2:9 (INFERRED); the nurse image of 2:7 and the father image of 2:11 (stem tekn- at {vl(TEKN)} only, MEASURED) and the witness words of 2:5 and 2:10 (stem martu- at {vl(MARTY)}, MEASURED) cross the seam, so the split would part one argument from its pair images (INFERRED). Second rival: divide at 2:4/2:5 ({WEB_WORDS[('2.1','2.4')]} and {WEB_WORDS[('2.5','2.12')]} WEB words, MEASURED), on the full stop at 2:4 in both editions (MEASURED); not taken, because 2:5 opens on {q('2.5',0,1)} (EXTRACTED) and continues the not-this-but-that defence of 2:3-4 (INFERRED). Third rival: follow the WEB paragraph at 2:8 (MEASURED) and cut 2:7/2:8; not taken, because RP and the staged SBLGNT end 2:7 with a raised point, not a full stop (MEASURED), and 2:8 opens on the correlative {q('2.8',0,0)} (EXTRACTED) answering the comparison of 2:7 (INFERRED): a cut there would break the comparison. The row is long ({WEB_WORDS[('2.1','2.12')]} WEB words, MEASURED); the writer judges the defence one literary unit and does not split it for size.""",
"Apostolic self-defence (autobiographical apologia) with family images", "apostolic_self_presentation", P3, "medium_low",
f"""Disclosure-like appeal to knowledge (you yourselves know, brothers); suffering and outrage at Philippi; boldness in God; denial of error, impurity and deceit; approval and entrustment by God who tests hearts; denial of flattery and pretext for greed, God as witness; not seeking glory from people though able to be a burden as apostles of Christ; gentle as a nurse; sharing the gospel and their own lives; labour and toil night and day; holy, righteous and blameless conduct; exhorting, encouraging and charging each as a father (EXTRACTED for the words). The stem euangel- stands in RP 1 Thessalonians at {vl(EUANG)} (MEASURED), four times in this row. Witness pair: the staged SBLGNT divides 2:6/2:7 and 2:11/2:12 differently from RP (EXTRACTED; see the disclosures below where a quotation touches them); both differences lie inside the row. WEB sets sentence ends inside the row at {vl(web_ends('2.1','2.11'))} (MEASURED); the row follows none of them as a seam.""")

# ================= W1-4  2:13-16 =================
emit(("2.13", "2.16"),
f"""Onset near: {q('2.13',0,7)} (EXTRACTED; the staged SBLGNT has one further word, the form kai under a critical sign, before these words, MEASURED), then the reception of the word as God's word, {q('2.13',24,32)} (EXTRACTED). Onset far: {q('2.12',2,17)}, full stop (EXTRACTED). Onset seam grade B (see W1-3). Inside: the ground, {q('2.14',0,4)}, with the comparison {q('2.14',27,32)} (EXTRACTED); a chain of participles describing the persecutors runs from 2:15 into 2:16, {q('2.16',0,13)} (EXTRACTED; that the participles agree with the noun at the end of 2:14 is the writer's reading, INFERRED). The phrase hymeis gar stands at {vl(HYMEIS_GAR)} (MEASURED); the stem mimet- at {vl(MIMET)} only (MEASURED), so 2:14 takes up the imitation of 1:6 (INFERRED). RP full stops in 2:13-16 stand at {vl(RP_STOPS_13_16)} (MEASURED): RP ends 2:14 and 2:15 with commas (MEASURED), so 2:14-16 is one RP period. Close near: {q('2.16',14,21)}, {stop('2.16')} (EXTRACTED): a short clause on the wrath (stem org- at {vl(ORG)} only, MEASURED) closes the period (the closural force is INFERRED). Close far: {q('2.17',0,2)} (EXTRACTED): a first-person plural pronoun set against the second-person plural of the row, with the particle de and the vocative form adelphoi (MEASURED: its first two words are the forms hemeis and de); the topic turns to the missionaries' separation from the readers (INFERRED). Close seam grade A: near face A (full stop in both editions at a short closing clause); far face A (contrastive pronoun and particle with vocative, a new topic, INFERRED from the EXTRACTED words).""",
[f"{W('2.13','2.16')} thanks that the readers received the word as God's word; they suffered from their countrymen as the Judean churches did from those who killed the Lord and the prophets; wrath has come upon them",
 f"{q('2.13',0,7)} [WARRANT-onset:near] second thanksgiving with resumptive head",
 f"{q('2.12',2,17)} [WARRANT-onset:far] the defence closed on God's call, full stop",
 f"{q('2.14',0,4)} the readers as imitators, inside the row",
 f"{q('2.16',0,13)} participial description of the persecutors, inside the row",
 f"{q('2.16',14,21)} [WARRANT-close:near] wrath upon them, full stop",
 f"{q('2.17',0,2)} [WARRANT-close:far] contrastive first-person pronoun and vocative open the absence narrative"],
f"""Join 2:13-16 to the defence of 2:1-12 ({WEB_WORDS[('2.1','2.16')]} WEB words, MEASURED): the head of 2:13 points back with dia touto (phrase at {vl(DIA_TOUTO)}, MEASURED), and the word preached in 2:9 is the word received in 2:13 (INFERRED). Not taken (MEASURED and INFERRED): 2:13 opens a new finite verb of thanks (the second of the three eucharist- words in 1:1-3:13, MEASURED at {vl(EUCHAR)}) and turns from the missionaries' conduct to the readers' reception and suffering (INFERRED); RP and the staged SBLGNT end 2:12 with a full stop (MEASURED). Second rival: carry 2:13-16 into the absence narrative from 2:17; not taken, because 2:17 opens on a contrastive first-person pronoun with de (MEASURED) after the full stop of 2:16 in both editions (MEASURED). The critical question whether 2:13-16 belongs to the letter as first written is not a seam question and is not argued here; the row follows the staged texts, which both carry it (MEASURED: 2:13-16 present in RP and SBLGNT).""",
"Second epistolary thanksgiving with polemic against persecutors", "thanksgiving_report", P4, "medium",
f"""Renewed thanksgiving without ceasing; the word of hearing received not as human word but as God's word at work in believers; imitation of the churches of God in Judea; suffering from one's own countrymen; participial indictment (killed the Lord Jesus and the prophets, drove us out, displease God, hostile to all, hinder speaking to the Gentiles); filling up the measure of sins; wrath come upon them to the end (EXTRACTED for the words). The staged SBLGNT sets a full stop inside 2:16 as well as at its end, and RP a raised point there (MEASURED); both lie inside the row. The phrase dia touto stands in RP 1 Thessalonians at {vl(DIA_TOUTO)} only (MEASURED).""")

# ================= W1-5  2:17-20 =================
emit(("2.17", "2.20"),
f"""Onset near: {q('2.17',0,2)}, the separation {q('2.17',3,8)} and the effort {q('2.17',12,20)} (EXTRACTED). Onset far: {q('2.16',14,21)}, full stop (EXTRACTED). Onset seam grade A (see W1-4). Inside: the will to come, hindered, {q('2.18',0,4)}, with the first first-person singular pronoun form of the letter, {q('2.18',5,7)} (forms ego, kago, mou, moi, me, emoi, eme, emou stand in RP 1 Thessalonians at {vl(I_ALL)} only, MEASURED; the stem Paul- at {vl(PAUL)} only, MEASURED), and the hindrance {q('2.18',12,16)} (EXTRACTED). RP full stops in 2:17-20 stand at {vl(RP_STOPS_17_20)} (MEASURED). Then a rhetorical question, {q('2.19',0,8)}, answered by a second question {q('2.19',9,12)} with the scene {q('2.19',13,21)} (EXTRACTED; the stem parous- stands in RP 1 Thessalonians at {vl(PAROUS)}, MEASURED). Close near: {q('2.20',0,8)}, {stop('2.20')} (EXTRACTED): the answer to 2:19 in a statement that repeats the joy word (joy words, forms beginning chara-, chare-, chair-, stand in RP 1 Thessalonians at {vl(JOY)}, MEASURED); the paragraph closes on the coming of the Lord (INFERRED). Close far: {q('3.1',0,7)} (EXTRACTED): the inferential word dio (form at {vl(DIO)} in RP and at {vl(DIO_S)} only within 1:1-3:13 in the staged SBLGNT, MEASURED), with a new finite verb of decision and a place named (EXTRACTED). Close seam grade B: near face A (full stop in both editions, a question answered); far face B, because dio draws the decision to send Timothy from the longing of 2:17-20 (INFERRED).""",
[f"{W('2.17','2.20')} bereaved of the readers, Paul longs to see them; Satan hindered; they are his hope, joy and crown at the Lord's coming",
 f"{q('2.17',0,2)} [WARRANT-onset:near] contrastive first-person pronoun with vocative",
 f"{q('2.16',14,21)} [WARRANT-onset:far] wrath clause closes the prior period, full stop",
 f"{q('2.18',5,7)} first first-person singular pronoun form of the letter, inside the row",
 f"{q('2.19',0,8)} rhetorical question, inside the row",
 f"{q('2.20',0,8)} [WARRANT-close:near] answer to the question, joy word, full stop",
 f"{q('3.1',0,7)} [WARRANT-close:far] inferential head and decision to stay at Athens"],
f"""Join 2:17-20 to 3:1-5 as one absence-and-mission row (2:17-3:5, {WEB_WORDS[('2.17','3.5')]} WEB words, MEASURED): 3:1 opens on the inferential dio (MEASURED) and draws its decision from the longing of 2:17-20 (INFERRED). A live rival. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT end 2:20 with a full stop at the answer to the question of 2:19 (MEASURED); 2:17-20 is closed by that question-and-answer on the coming of the Lord (INFERRED), and 3:1-5 is framed by its own words (stem steg- at {vl(STEG)} only, MEASURED; see W1-6). Second rival: one row for the whole absence narrative 2:17-3:10 ({WEB_WORDS[('2.17','3.10')]} WEB words, MEASURED), on the longing to see the readers' face at both ends (stem prosop- at {vl(PROSOP)}, form idein at {vl(IDEIN)}, MEASURED); not taken, because the frame holds three paragraphs each closed by a full stop or question mark in both editions (MEASURED at 2:20, 3:5, 3:10) and a row that long would hide them. The row is short ({WEB_WORDS[('2.17','2.20')]} WEB words, MEASURED); length is not a reason to join; the medium rating reflects the inferential link at 3:1.""",
"Apostolic travelogue (longing and hindrance) with eschatological close", "travelogue", P5, "medium",
f"""Orphaned from the readers for a short time, in face not in heart; eager desire to see their face; I Paul once and again; Satan hindered; hope, joy, crown of boasting before the Lord Jesus at his coming; you are our glory and joy (EXTRACTED for the words). Witness pair: at the head of 2:18 the staged SBLGNT reads another causal word under a critical sign (see the disclosure below); the staged SBLGNT also ends 2:17 with a full stop where RP sets a raised point, and sets dashes around the second question of 2:19 (MEASURED and EXTRACTED); none of these carries a seam of the row.""")

# ================= W1-6  3:1-5 =================
emit(("3.1", "3.5"),
f"""Onset near: {q('3.1',0,7)} (EXTRACTED). Onset far: {q('2.20',0,8)}, full stop (EXTRACTED). Onset seam grade B (see W1-5). Inside: the sending, {q('3.2',0,4)} (stem Timothe- at {vl(TIMOTH)} only, MEASURED), its purpose, and the afflictions {q('3.3',7,13)} (EXTRACTED; stem thlips- or thlib- at {vl(THLIP)}, MEASURED). RP full stops in 3:1-5 stand at {vl(RP_STOPS_3_1_5)} (MEASURED). Close near: {q('3.5',0,11)}, ending {q('3.5',17,23)}, {stop('3.5')} (EXTRACTED). The row is framed: the stem steg- stands in RP 1 Thessalonians at {vl(STEG)} only (MEASURED), the not-bearing-it-longer of 3:1 resumed at 3:5; the stem epemps- at {vl(EPEMP)} only (MEASURED), the sending of 3:2 resumed at 3:5 in the first person singular (forms of the first-person singular pronoun at {vl(I_ALL)} only, MEASURED); 3:5 restates 3:1-2 and closes it (INFERRED). Close far: {q('3.6',0,7)} (EXTRACTED): the time word arti (form at {vl(ARTI)} only, MEASURED) with de and a new subject arriving, Timothy's return (INFERRED). Close seam grade A: near face A (full stop in both editions, the steg- and epemps- frame closed); far face A (a new time and a reversed movement, the envoy coming back, INFERRED from the EXTRACTED words).""",
[f"{W('3.1','3.5')} unable to bear it, left alone at Athens, they sent Timothy to strengthen the readers in afflictions; Paul sent to learn of their faith lest the tempter had tempted them",
 f"{q('3.1',0,7)} [WARRANT-onset:near] inferential head, decision to stay at Athens",
 f"{q('2.20',0,8)} [WARRANT-onset:far] answer closing the longing paragraph, full stop",
 f"{q('3.2',0,4)} Timothy sent, inside the row",
 f"{q('3.3',7,13)} appointed to afflictions, inside the row",
 f"{q('3.5',0,11)} [WARRANT-close:near] resumption of 3:1-2 in the first person singular",
 f"{q('3.5',17,23)} [WARRANT-close:near] fear that the labour be in vain, full stop",
 f"{q('3.6',0,7)} [WARRANT-close:far] time word and Timothy's arrival"],
f"""Join 3:1-5 to 3:6-10 as one row on Timothy's mission and report (3:1-10, MEASURED as {web_words('3.1','3.10')} WEB words): the envoy sent in 3:2 returns in 3:6 (stem Timothe- at {vl(TIMOTH)}, MEASURED) and the faith the sender sought to know in 3:5 is the faith reported in 3:6 (INFERRED). Not taken (MEASURED and INFERRED): 3:5 closes the steg- frame begun at 3:1 (MEASURED) with a full stop in both editions (MEASURED), and 3:6 opens a new time with arti and de (MEASURED), turning from fear to relief (INFERRED). Second rival: join 3:1-5 to 2:17-20 (see W1-5); not taken for the full stop and closed question at 2:20 (MEASURED). The medium rating reflects the inferential head at 3:1.""",
"Apostolic travelogue (sending of an envoy)", "travelogue", P5, "medium",
f"""Not bearing it longer; left alone at Athens; Timothy our brother and God's servant in the gospel of Christ; to establish and encourage concerning faith; no one shaken by these afflictions; appointed for this; told beforehand that we would suffer affliction; the tempter; labour in vain (EXTRACTED for the words). The stem ken- stands in RP 1 Thessalonians at {vl(KEN)} only (MEASURED): the visit not in vain of 2:1 and the labour in vain of 3:5 (the echo is INFERRED). Witness pair: at 3:2 the staged SBLGNT describes Timothy in other words under critical signs (EXTRACTED; no quotation of this row touches them; the verse is listed below as a location); RP ends 3:3 with a full stop and the staged SBLGNT with a raised point (MEASURED); none of these carries a seam.""")

# ================= W1-7  3:6-10 =================
emit(("3.6", "3.10"),
f"""Onset near: {q('3.6',0,7)} with the good news {q('3.6',8,16)} (EXTRACTED). Onset far: {q('3.5',17,23)}, full stop (EXTRACTED). Onset seam grade A (see W1-6). Inside: the consequence {q('3.7',0,3)} (phrase dia touto at {vl(DIA_TOUTO)} only, MEASURED) and its ground {q('3.8',0,7)} (EXTRACTED). RP full stops in 3:6-10 stand at {vl(RP_STOPS_6_10)} only (MEASURED). Then a rhetorical question of thanks, {q('3.9',0,8)} (EXTRACTED; stem eucharist- at {vl(EUCHAR)}, MEASURED, the third of the part), with the prayer {q('3.10',0,11)} (EXTRACTED; the stem prosop- stands at {vl(PROSOP)} and the form idein at {vl(IDEIN)}, MEASURED). Close near: {q('3.10',12,18)}, {qstop('3.10')} (EXTRACTED); WEB ends 3:10 with a question mark (MEASURED). Close far: {q('3.11',0,6)} and {q('3.11',13,18)} (EXTRACTED): a new subject, God himself, with a verb read as optative (the mood is INFERRED from the ending; no morphology layer is staged); the phrase autos de stands in RP 1 Thessalonians at {vl(AUTOS_DE)} only (MEASURED), here and at the head of the closing prayer of 5:23. Close seam grade B: near face A (the question closed with a question mark in both editions); far face B, because the prayer that God direct our way to you answers the night-and-day petition to see your face (INFERRED).""",
[f"{W('3.6','3.10')} Timothy returns with good news of the readers' faith and love; comforted in distress; now we live; what thanks can we render; praying night and day to see your face",
 f"{q('3.6',0,7)} [WARRANT-onset:near] time word and Timothy's arrival",
 f"{q('3.5',17,23)} [WARRANT-onset:far] fear that the labour be in vain, full stop",
 f"{q('3.8',0,7)} now we live, inside the row",
 f"{q('3.9',0,8)} rhetorical question of thanks, inside the row",
 f"{q('3.10',12,18)} [WARRANT-close:near] to supply what is lacking in your faith, question mark",
 f"{q('3.11',0,6)} [WARRANT-close:far] God himself, prayer-wish"],
f"""Carry the thanks of 3:9-10 on into the prayer-wish of 3:11-13 (3:9-13, {WEB_WORDS[('3.9','3.13')]} WEB words, or 3:6-13, {WEB_WORDS[('3.6','3.13')]} WEB words, MEASURED): the petition to see the readers' face in 3:10 is turned into the prayer that God direct the way in 3:11 (INFERRED), and the thanks of 3:9 with the prayer of 3:11-13 mirrors the thanksgiving of 1:2-10 (INFERRED). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT close 3:10 with a question mark (MEASURED), and 3:11 opens a formally distinct prayer-wish with a new subject, God himself, which recurs as an opening at 5:23 (phrase autos de at {vl(AUTOS_DE)}, MEASURED), so the prayer-wish is a form of its own; to cut 3:9-10 from 3:6-8 would split the report from the response it prompts (INFERRED). The medium rating reflects the content link across 3:10/3:11.""",
"Apostolic travelogue (envoy's report) with thanksgiving question", "travelogue", P5, "medium",
f"""Timothy's arrival and good news of faith and love; good remembrance and longing to see; comforted in all distress and affliction through your faith; now we live if you stand fast in the Lord; what thanksgiving can we return to God for all the joy; praying night and day exceedingly to see your face and to supply what is lacking in your faith (EXTRACTED for the words). Joy words stand at {vl(JOY)} (MEASURED), twice in 3:9. Witness pair: at 3:10 the staged SBLGNT writes the intensive adverb as one word where RP has two (see the disclosure below; orthography only); at 3:7 it orders the two distress nouns the other way under critical signs (EXTRACTED); none carries a seam.""")

# ================= W1-8  3:11-13 =================
emit(("3.11", "3.13"),
f"""Onset near: {q('3.11',0,6)}, {q('3.11',7,12)}, with {q('3.11',13,18)} (EXTRACTED). Onset far: {q('3.10',12,18)}, question mark in both editions (EXTRACTED and MEASURED). Onset seam grade B (see W1-7). Inside: the second wish, {q('3.12',0,8)} (EXTRACTED; the moods of the wish verbs are INFERRED from their endings), and its purpose {q('3.13',0,8)} (EXTRACTED). RP full stops in 3:11-13 stand at {vl(RP_STOPS_11_13)} only (MEASURED). Close near: {q('3.13',15,27)}, {stop('3.13')} (EXTRACTED): the prayer-wish ends on the coming of the Lord (stem parous- at {vl(PAROUS)}, MEASURED; the eschatological close is INFERRED). Close far: {q('4.1',0,6)} (EXTRACTED): the forms loipon and oun at the head of 4:1 (MEASURED), the vocative form adelphoi, and first-person plural verbs of request (EXTRACTED), opening the exhortation (INFERRED). Close seam grade A: near face A (full stop in both editions, a formal prayer-wish completed); far face A (transition word with request formula and vocative, a new section, INFERRED from the EXTRACTED words). This is the seam between the writer parts (strategy).""",
[f"{W('3.11','3.13')} may God and the Lord Jesus direct our way to you; may the Lord make you abound in love; to establish your hearts blameless at the coming of our Lord with all his saints",
 f"{q('3.11',0,6)} [WARRANT-onset:near] God himself, prayer-wish",
 f"{q('3.10',12,18)} [WARRANT-onset:far] thanks question closed, question mark",
 f"{q('3.12',0,8)} second wish, inside the row",
 f"{q('3.13',15,27)} [WARRANT-close:near] at the coming of our Lord with all his saints, full stop",
 f"{q('4.1',0,6)} [WARRANT-close:far] transition word and request formula open the exhortation"],
f"""Join the prayer-wish to the report and thanks before it (3:9-13, {WEB_WORDS[('3.9','3.13')]} WEB words, MEASURED; see W1-7) as the close of the letter's first half. Not taken (MEASURED and INFERRED): the prayer-wish opens with a new subject and a form of its own, the opening autos de recurring only at 5:23 (MEASURED), after a question mark in both editions at 3:10 (MEASURED); the row is the letter's first formal prayer-wish and closes at a full stop on the coming of the Lord (MEASURED and INFERRED). Second rival: carry the prayer into 4:1 on the walk-and-please theme; not taken, because 4:1 opens on loipon oun with a vocative and verbs of request (MEASURED and EXTRACTED), a fresh section (INFERRED). The row is short ({WEB_WORDS[('3.11','3.13')]} WEB words, MEASURED); length is not a reason to join.""",
"Epistolary prayer-wish (benediction form)", "prayer_wish", P6, "high",
f"""Wish verbs addressed to God and the Lord Jesus (direct our way; increase and abound in love toward one another and toward all; establish your hearts blameless in holiness); before our God and Father; at the coming of our Lord Jesus with all his saints (EXTRACTED for the words). The form amen stands in RP 1 Thessalonians at {vl(AMEN)} only, and not at all in the staged SBLGNT (MEASURED); no amen closes 3:13 in either edition. Witness pair: at 3:11 and 3:13 the staged SBLGNT lacks the title christos after the name and carries critical signs (see the disclosures below); none carries a seam.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"1Thess\.(\d+)\.(\d+)-1Thess\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 13)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:13 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:13 in order; every close ends a WEB sentence and an RP full stop or question mark")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
