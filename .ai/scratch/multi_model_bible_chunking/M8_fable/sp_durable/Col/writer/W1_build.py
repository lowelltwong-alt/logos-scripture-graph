#!/usr/bin/env python3
"""Writer W1 build: Colossians 1:1-2:5 (T740, lean process v1). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert.
Template: sp_durable/Phil/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Col_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:Col.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:Col.{r} {sl(SBL, r, a, b)}"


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


B0, B1 = "1.1", "4.18"     # whole book
P0, P1_ = "1.1", "2.5"     # this part
assert KEYS[-1] == (4, 18)

# ---- search keys (accent-stripped; never written into a row) ----
YOU_PL = ("υμεισ", "υμων", "υμιν", "υμασ")
WE_PL = ("ημεισ", "ημων", "ημιν", "ημασ")
I_SG = ("εγω", "καγω", "μου", "μοι", "με", "εμοι", "εμε", "εμου")
NOT_VERB_TE = ("τε", "ωστε", "ειτε", "παντοτε", "ποτε")
JOYK = ("χαρα", "χαρη", "χαιρ", "συγχαιρ")   # joy words; excludes charis/charin (grace)


def te_sthe(a, b):
    """Words whose accent-stripped form ends -te or -sthe, other than the forms te, hoste, eite, pantote, pote."""
    out = []
    for k in rng(a, b):
        for w in RP[k].split():
            n = norm(w)
            if n not in NOT_VERB_TE and (n.endswith("τε") or n.endswith("σθε")): out.append(k)
    return out


# ---- censuses, asserted ----
RP_STOPS = stops(RP, P0, "2.7")
assert RP_STOPS == [(1, 2), (1, 8), (1, 17), (1, 20), (1, 23), (1, 29), (2, 3), (2, 4), (2, 5), (2, 7)]
SBL_STOPS = stops(SBL, P0, "2.7")
assert SBL_STOPS == [(1, 2), (1, 8), (1, 23), (1, 29), (2, 3), (2, 4), (2, 5), (2, 7)]
assert all(RP[k].count(".") == 1 and RP[k].endswith(".") for k in RP_STOPS)     # every RP full stop in 1:1-2:7 is verse-final
assert all(SBL[k].count(".") == 1 and SBL[k].endswith(".") for k in SBL_STOPS)
FIRST_STOP = next(k for k in KEYS if "." in RP[k]); assert FIRST_STOP == (1, 2)
assert ends(RP, "1.1", ",") and ends(RP, "1.14", "·") and ends(SBL, "1.14", "·")
assert ends(SBL, "1.17", ",") and ends(SBL, "1.20", "·") and ends(SBL, "1.21", "—")
SBL_STOPS_9_20 = stops(SBL, "1.9", "1.20"); assert SBL_STOPS_9_20 == []
SBL_STOPS_9_22 = stops(SBL, "1.9", "1.22"); assert SBL_STOPS_9_22 == []
RP_STOPS_9_20 = stops(RP, "1.9", "1.20"); assert RP_STOPS_9_20 == [(1, 17), (1, 20)]
RP_STOPS_9_14 = stops(RP, "1.9", "1.14"); assert RP_STOPS_9_14 == []
SBL_STOPS_9_14 = stops(SBL, "1.9", "1.14"); assert SBL_STOPS_9_14 == []
RP_STOPS_15_20 = stops(RP, "1.15", "1.20"); assert RP_STOPS_15_20 == [(1, 17), (1, 20)]
SBL_STOPS_15_20 = stops(SBL, "1.15", "1.20"); assert SBL_STOPS_15_20 == []
RAISED = "·"
RP_RAISED_END_9_20 = [k for k in rng("1.9", "1.20") if RP[k].endswith(RAISED)]
assert RP_RAISED_END_9_20 == [(1, 10), (1, 11), (1, 14), (1, 15), (1, 16), (1, 18)]
SBL_RAISED_END_9_20 = [k for k in rng("1.9", "1.20") if SBL[k].endswith(RAISED)]
assert SBL_RAISED_END_9_20 == [(1, 14), (1, 16), (1, 20)]
SBL_RAISED_9_14 = [k for k in rng("1.9", "1.14") if RAISED in SBL[k]]; assert SBL_RAISED_9_14 == [(1, 14)]
WEB_END_9_14 = web_ends("1.9", "1.14"); assert WEB_END_9_14 == [(1, 14)]
WEB_END_15_20 = web_ends("1.15", "1.20"); assert WEB_END_15_20 == [(1, 15), (1, 16), (1, 17), (1, 18), (1, 20)]
assert WEB[(1, 15)].split()[:2] == ["He", "is"] and WEB[(1, 14)].endswith(".")
assert norm(RP[(1, 15)].split()[1]) == "εστιν" == norm(SBL[(1, 15)].split()[1]) and first_word((1, 14)) == "εν"
YOU_9_14 = hits(YOU_PL, "1.9", "1.14", "eq"); assert YOU_9_14 == [(1, 9), (1, 10)]
YOU_9_14_S = hits(YOU_PL, "1.9", "1.14", "eq", SBL); assert YOU_9_14_S == [(1, 9), (1, 12)]
TE_9_14 = te_sthe("1.9", "1.14"); assert TE_9_14 == [(1, 9)]
RP_STOPS_3_8 = stops(RP, "1.3", "1.8"); assert RP_STOPS_3_8 == [(1, 8)]
RP_STOPS_21_23 = stops(RP, "1.21", "1.23"); assert RP_STOPS_21_23 == [(1, 23)]
RP_STOPS_24_25 = stops(RP, "1.24", "2.5"); assert RP_STOPS_24_25 == [(1, 29), (2, 3), (2, 4), (2, 5)]
assert stops(SBL, "1.24", "2.5") == RP_STOPS_24_25 and stops(SBL, "1.3", "1.8") == [(1, 8)]
PAULOS = hits(("παυλ",), B0, B1); assert PAULOS == [(1, 1), (1, 23), (4, 18)]
TIMOTH = hits(("τιμοθε",), B0, B1); assert TIMOTH == [(1, 1)]
EUCHAR = hits(("ευχαριστ",), B0, B1); assert EUCHAR == [(1, 3), (1, 12), (2, 7), (3, 15), (3, 17), (4, 2)]
PROSEUCH = hits(("προσευχ",), B0, B1); assert PROSEUCH == [(1, 3), (1, 9), (4, 2), (4, 3), (4, 12)]
AF_HES = phrase(B0, B1, ("αφ", "ησ", "ημερασ")); assert AF_HES == [(1, 6), (1, 9)]
DIA_TOUTO = phrase(B0, B1, ("δια", "τουτο")); assert DIA_TOUTO == [(1, 9)]
AKOU = hits(("ακου", "ηκου", "προηκου"), B0, B1); assert AKOU == [(1, 4), (1, 5), (1, 6), (1, 9), (1, 23)]
AGAP_3_8 = hits(("αγαπ",), "1.3", "1.8"); assert AGAP_3_8 == [(1, 4), (1, 7), (1, 8)]
EPAPHR = hits(("επαφρ",), B0, B1); assert EPAPHR == [(1, 7), (4, 12)]
ELPI = hits(("ελπι",), B0, B1); assert ELPI == [(1, 5), (1, 23), (1, 27)]
EUANG = hits(("ευαγγελ",), B0, B1); assert EUANG == [(1, 5), (1, 23)]
PROTOTOK = hits(("πρωτοτοκ",), B0, B1); assert PROTOTOK == [(1, 15), (1, 18)]
HOTI_EN_AUTO = phrase(B0, B1, ("οτι", "εν", "αυτω")); assert HOTI_EN_AUTO == [(1, 16), (1, 19), (2, 9)]
KAI_AUTOS = phrase(B0, B1, ("και", "αυτοσ", "εστιν")); assert KAI_AUTOS == [(1, 17), (1, 18)]
TA_PANTA = phrase(B0, B1, ("τα", "παντα")); assert TA_PANTA == [(1, 16), (1, 16), (1, 17), (1, 20), (3, 8), (3, 11)]
REL_INIT = [k for k in KEYS if first_word(k) in ("οσ", "ον", "ησ", "οισ")]
assert REL_INIT == [(1, 13), (1, 15), (1, 25), (1, 27), (1, 28), (4, 8)]
YOU_21_23 = hits(YOU_PL, "1.21", "1.23", "eq"); assert YOU_21_23 == [(1, 21), (1, 22)]
WE_24_25 = hits(WE_PL, "1.24", "2.5", "eq"); assert WE_24_25 == [(1, 28)]
EN_HO = phrase(B0, B1, ("εν", "ω")); assert EN_HO == [(1, 14), (2, 3), (2, 11), (2, 12)]
YOU_13_20 = hits(YOU_PL, "1.13", "1.20", "eq"); assert YOU_13_20 == []
YOU_13_20_S = hits(YOU_PL, "1.13", "1.20", "eq", SBL); assert YOU_13_20_S == []
YOU_21 = hits(YOU_PL, "1.21", "1.21", "eq"); assert YOU_21 == [(1, 21)]
WE_12_14 = hits(WE_PL, "1.12", "1.14", "eq"); assert WE_12_14 == [(1, 12), (1, 13)]
WE_12_14_S = hits(WE_PL, "1.12", "1.14", "eq", SBL); assert WE_12_14_S == [(1, 13)]
WE_15_20 = hits(WE_PL, "1.15", "1.20", "eq"); assert WE_15_20 == []
TE_15_20 = te_sthe("1.15", "1.20"); assert TE_15_20 == []
APOKAT = hits(("αποκατ",), B0, B1); assert APOKAT == [(1, 20), (1, 21)]
APOKAT_S = hits(("αποκατ",), B0, B1, wit=SBL); assert APOKAT_S == [(1, 20), (1, 22)]
POTE = hits(("ποτε",), B0, B1, "eq"); assert POTE == [(1, 21), (3, 7)]
NYN = hits(("νυνι", "νυν"), B0, B1, "eq"); assert NYN == [(1, 21), (1, 24), (1, 26), (3, 8)]
I_ALL = hits(I_SG, B0, B1, "eq"); assert I_ALL[0] == (1, 23)
I_1_22 = hits(I_SG, "1.1", "1.22", "eq"); assert I_1_22 == []
I_24_25 = hits(I_SG, "1.24", "2.5", "eq"); assert I_24_25 == [(1, 24), (1, 25), (1, 25), (1, 29), (2, 1)]
EGENOMEN_EGO = phrase(B0, B1, ("εγενομην", "εγω")); assert EGENOMEN_EGO == [(1, 23), (1, 25)]
DIAKON = hits(("διακον",), B0, B1); assert DIAKON == [(1, 7), (1, 23), (1, 25), (4, 7), (4, 17)]
TE_21_23 = te_sthe("1.21", "1.23"); assert TE_21_23 == [(1, 23), (1, 23)]
TE_24_25 = te_sthe("1.24", "2.5"); assert TE_24_25 == []
TE_2_6_7 = te_sthe("2.6", "2.7"); assert TE_2_6_7 == [(2, 6), (2, 6), (2, 7)]
assert norm(RP[(1, 24)].split()[1]) not in ("γαρ", "δε", "ουν") and first_word((1, 24)) == "νυν"
JOY_ALL = hits(JOYK, B0, B1); assert JOY_ALL == [(1, 11), (1, 24), (2, 5)]
SARK = hits(("σαρκ", "σαρξ"), B0, B1)
assert SARK == [(1, 22), (1, 24), (2, 1), (2, 5), (2, 11), (2, 13), (2, 18), (2, 23), (3, 22)]
SARK_24_25 = hits(("σαρκ", "σαρξ"), "1.24", "2.5"); assert SARK_24_25 == [(1, 24), (2, 1), (2, 5)]
MYST = hits(("μυστηρι",), B0, B1); assert MYST == [(1, 26), (1, 27), (2, 2), (4, 3)]
AGON = hits(("αγων",), B0, B1); assert AGON == [(1, 29), (2, 1), (4, 12)]
PLOUT = hits(("πλουτ",), B0, B1); assert PLOUT == [(1, 27), (2, 2)]
GAR = hits(("γαρ",), B0, B1, "eq"); assert GAR == [(2, 1), (2, 5), (3, 3), (3, 20), (3, 24), (4, 13)]
GAR_S = hits(("γαρ",), P0, P1_, "eq", SBL); assert GAR_S == [(2, 1), (2, 5)]
OUN = hits(("ουν",), B0, B1, "eq"); assert OUN == [(2, 6), (2, 16), (3, 1), (3, 5), (3, 12)]
SOPH = hits(("σοφι",), B0, B1); assert SOPH == [(1, 9), (1, 28), (2, 3), (2, 23), (3, 16), (4, 5)]
assert first_word((2, 4)) == "τουτο" and norm(RP[(2, 4)].split()[1]) == "δε" and norm(SBL[(2, 4)].split()[1]) == "λεγω"
assert first_word((2, 1)) == "θελω" and norm(RP[(2, 1)].split()[1]) == "γαρ"
assert first_word((1, 3)) == "ευχαριστουμεν" and first_word((1, 9)) == "δια" and first_word((1, 21)) == "και"
WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.2"), ("1.3", "1.8"), ("1.9", "1.20"), ("1.9", "1.14"), ("1.15", "1.20"),
                                            ("1.21", "1.23"), ("1.24", "2.5"), ("1.24", "1.29"), ("2.1", "2.5"), ("1.3", "1.20"), ("1.9", "1.23"),
                                            ("1.3", "1.14"), ("1.15", "1.23")]}
assert WEB_WORDS == {("1.1", "1.2"): 39, ("1.3", "1.8"): 131, ("1.9", "1.20"): 264, ("1.9", "1.14"): 134, ("1.15", "1.20"): 130,
                     ("1.21", "1.23"): 82, ("1.24", "2.5"): 269, ("1.24", "1.29"): 147, ("2.1", "2.5"): 122, ("1.3", "1.20"): 395,
                     ("1.9", "1.23"): 346, ("1.3", "1.14"): 265, ("1.15", "1.23"): 212}, WEB_WORDS

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "Col_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ COLOSSIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_PART = sorted(k for k in PARA if k <= (2, 6))
assert PARA_PART == [(1, 1), (1, 3), (1, 9), (1, 15), (1, 21), (1, 24), (2, 1), (2, 6)], PARA_PART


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
    return f"rp:Col.{r} {sl(RP, r, a, b)} against sbl:Col.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters; 'stem X-' counts words"
              " beginning with that letter-string, 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them;"
              " 'words ending -te or -sthe' counts words whose form ends in those letters other than the forms te, hoste, eite, pantote, pote;"
              " WEB word counts are whitespace tokens of Col_web.txt; no morphology layer stands behind any count, and person, case or mood"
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
              + (", ".join(f"Col.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Col_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Col.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Col", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Col.{a}-Col.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Thanksgiving and prayer, 1:3-14)"
P3 = "P03 (The Christ hymn, 1:15-20)"
P4 = "P04 (Reconciliation applied, 1:21-23)"
P5 = "P05 (Paul's ministry, 1:24-2:5)"
W = lambda a, b: f"web:Col.{a}-Col.{b}"

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,6)}, with a co-sender, {q('1.1',7,10)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.2',0,8)}, then the greeting {q('1.2',9,12)} (EXTRACTED). RP ends 1:1 with a comma, and the first full stop of RP Colossians stands at the end of 1:2 (MEASURED). Close near: the source of the greeting, {q('1.2',13,20)}, {stop('1.2')} (EXTRACTED; the staged SBLGNT ends the verse sooner, see the disclosure below; no seam rests on the words it lacks). Close far: {q('1.3',0,9)}, a thanksgiving verb with no connective particle at the head of 1:3 (EXTRACTED); the stem eucharist- stands in RP Colossians at {vl(EUCHAR)} (MEASURED). Close seam grade A: a completed greeting closed by a full stop in both editions on the near face; on the far face a thanksgiving opens a new period with its own finite verb (INFERRED from the EXTRACTED words).""",
[f"{W('1.1','1.2')} senders, addressees at Colossae, grace-and-peace greeting",
 f"{q('1.1',0,6)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.2',0,8)} addressees, inside the row",
 f"{q('1.2',9,12)} greeting formula, inside the row",
 f"{q('1.2',13,20)} [WARRANT-close:near] source of the greeting, full stop",
 f"{q('1.3',0,9)} [WARRANT-close:far] thanksgiving verb opens the thanksgiving period"],
f"""Join the thanksgiving to the opening (1:1-8) as one epistolary frame. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both set a full stop at the end of 1:2 (MEASURED); 1:3 opens with a finite verb of thanks and no connective (EXTRACTED), so it does not hang on the greeting; the prescript is a closed formula of its own (INFERRED). No other rival is live: the row is two verses and RP sets no full stop before the end of 1:2 (MEASURED).""",
"Pauline letter prescript (senders, addressees, greeting)", "prescript", P1, "high",
f"""Sender formula with apostolic title by the will of God; co-sender named as brother; addressees named as saints and faithful brothers in Christ; grace-and-peace greeting (EXTRACTED). The stem Paul- stands in RP Colossians at {vl(PAULOS)} (MEASURED), and the stem Timothe- at {vl(TIMOTH)} only (MEASURED). Variant sites named, not decided: the staged SBLGNT orders the Christ-name the other way under a critical sign at 1:1 ({s('1.1',2,3)}, EXTRACTED) and spells the place-name under a sign at 1:2 ({s('1.2',2,2)}, EXTRACTED); no seam rests on either. The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  1:3-8 =================
emit(("1.3", "1.8"),
f"""Onset near: {q('1.3',0,9)} with {q('1.3',10,13)} (EXTRACTED). Onset far: the greeting closed at {q('1.2',13,20)} with the first full stop of the book (EXTRACTED and MEASURED). Onset seam grade A (see W1-1). Inside: one RP period, the RP full stops in 1:3-8 standing at {vl(RP_STOPS_3_8)} only (MEASURED; the staged SBLGNT likewise); the ground of thanks is the report heard, {q('1.4',0,3)}, the love, {q('1.4',7,14)}, and the hope, {q('1.5',0,5)} (EXTRACTED; the faith-love-hope triad is the writer's reading, INFERRED); the hope heard of before, {q('1.5',10,17)}, the gospel bearing fruit {q('1.6',4,9)} as among the readers {q('1.6',15,24)} (EXTRACTED); its messenger, {q('1.7',0,4)} (EXTRACTED; the stem Epaphr- stands in RP Colossians at {vl(EPAPHR)}, MEASURED). Close near: the relative chain from Epaphras ends on {q('1.8',0,8)}, {stop('1.8')} (EXTRACTED); the love of 1:8 takes up the love of 1:4 (the stem agap- stands in 1:3-8 at {vl(AGAP_3_8)}, MEASURED; the return is INFERRED). Close far: {q('1.9',0,3)} with {q('1.9',4,9)} (EXTRACTED): a new finite verb and a new period, but its head looks back; the phrase dia touto stands in RP Colossians at {vl(DIA_TOUTO)} only, the phrase aph hes hemeras at {vl(AF_HES)} only, and the stem proseuch- at {vl(PROSEUCH)} (MEASURED): the prayer of 1:9 resumes the participle of 1:3 and the hearing of 1:4 and 1:6 (INFERRED). Close seam grade B: near face A (full stop in both editions, the relative chain closed on the love it began from); far face B (a fresh period whose opening phrase refers back, INFERRED).""",
[f"{W('1.3','1.8')} thanksgiving for the readers' faith, love and hope, the gospel bearing fruit, learned from Epaphras",
 f"{q('1.3',0,9)} [WARRANT-onset:near] thanksgiving verb",
 f"{q('1.2',13,20)} [WARRANT-onset:far] greeting closed with the first full stop of the book",
 f"{q('1.5',0,5)} the hope, inside the row",
 f"{q('1.7',0,4)} Epaphras named, inside the row",
 f"{q('1.8',0,8)} [WARRANT-close:near] Epaphras made known your love, full stop",
 f"{q('1.9',0,3)} [WARRANT-close:far] resumptive phrase opens the intercession period"],
f"""Carry the thanksgiving on through the intercession as one epistolary thanksgiving period, as was done for Philippians 1:3-11: the phrase aph hes hemeras (1:6, 1:9) and the stem proseuch- (1:3, 1:9) carry across the seam (MEASURED). A serious rival. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both set a full stop at the end of 1:8 (MEASURED), and 1:9 opens a new period with its own finite verb (EXTRACTED); the rival row would run at least to the next row's close at 1:14, giving 1:3-14 ({WEB_WORDS[('1.3','1.14')]} WEB words, MEASURED), and RP sets no full stop in 1:9-14 (MEASURED: {vl(RP_STOPS_9_14)}), so the joined row would hold the RP full stop of 1:8 inside it and still end on the raised point of 1:14 (MEASURED, see W1-3). The thanksgiving report (heard, learned, made known) is read as closing on Epaphras's report at 1:8, and 1:9 as a fresh intercession that answers that report (INFERRED). A reviewer who weights the backward-looking head of 1:9 could fairly join the rows; that is why the confidence is medium. The close seam is shared with W1-3, also rated medium, so the shared-seam rule is met at the same rating (INFERRED).""",
"Epistolary thanksgiving report", "thanksgiving_report", P2, "medium",
f"""Thanksgiving formula in the plural voice; constant prayer; report heard of faith in Christ and love for all the saints; hope laid up in the heavens; the gospel bearing fruit and growing in the whole world as among the readers; Epaphras as beloved fellow servant and faithful minister (EXTRACTED for the words). Words ending -te or -sthe stand in 1:3-8 at {vl(te_sthe('1.3','1.8'))} (MEASURED), all inside relative or comparative clauses (INFERRED). The stem akou-, ekou- or proekou- stands in RP Colossians at {vl(AKOU)} (MEASURED); the stem euangel- at {vl(EUANG)} only and the stem elpi- at {vl(ELPI)} only (MEASURED). WEB sets sentence ends inside the row at {vl(web_ends('1.3','1.7'))} (MEASURED); RP ends 1:6 with a raised point (MEASURED); the row follows neither as a seam.""")

# ================= W1-3  1:9-14 =================
emit(("1.9", "1.14"),
f"""Onset near: {q('1.9',0,3)}, {q('1.9',8,14)}, with the content of the request {q('1.9',15,21)} (EXTRACTED). Onset far: {q('1.8',0,8)}, full stop (EXTRACTED). Onset seam grade B (see W1-2). Inside: the purpose {q('1.10',0,4)} unfolds in participles, {q('1.10',12,14)}, {q('1.11',3,3)}, {q('1.12',0,2)} (EXTRACTED); the Father is then described by a relative clause, {q('1.13',0,2)}, whose last words are {q('1.13',12,17)}, and a second relative clause hangs on that, {q('1.14',0,2)} (EXTRACTED; antecedents INFERRED). RP sets no full stop in 1:9-14 (MEASURED: {vl(RP_STOPS_9_14)}; the staged SBLGNT likewise, {vl(SBL_STOPS_9_14)}); RP ends 1:10 and 1:11 with raised points (MEASURED), and the staged SBLGNT sets its only raised point of 1:9-14 at the end of 1:14 (MEASURED: {vl(SBL_RAISED_9_14)}). Second-person plural pronoun forms stand in 1:9-14 in RP at {vl(YOU_9_14)} and in the staged SBLGNT at {vl(YOU_9_14_S)} (MEASURED); words ending -te or -sthe at {vl(TE_9_14)} (MEASURED), in the request of 1:9. Close near: {q('1.14',0,8)}, ending with a raised point in RP and in the staged SBLGNT (EXTRACTED and MEASURED); WEB ends 1:14 with a full stop, its only sentence end in 1:9-14 (MEASURED: {vl(WEB_END_9_14)}). The relative clause of 1:14 has its own finite verb and its object with an apposition, so the chain of 1:12-14 is complete there and no clause is left open (INFERRED). Close far: {q('1.15',0,6)} (EXTRACTED): a verse-initial relative pronoun (verse-initial forms hos, hon, hes or hois in RP Colossians at {vl(REL_INIT)}, MEASURED) with its own finite verb, the same in both editions (MEASURED), heading a new predication about the Son of 1:13; WEB renders it as a new sentence, 'He is the image' (EXTRACTED). The relative refers back to the Son but completes nothing in 1:13-14: a link of reference, not an open clause (INFERRED), so the row needs no continuation flag. Close seam grade B: near face A in WEB (full stop) and B in Greek (raised point, the clause-level stop, at a completed chain; RP uses the same mark at 1:10, 1:11 and inside the hymn, so the mark alone does not single out 1:14, MEASURED: RP verse-final raised points in 1:9-20 at {vl(RP_RAISED_END_9_20)}); far face B (a fresh predication whose relative head looks back, INFERRED).""",
[f"{W('1.9','1.14')} prayer for knowledge and a worthy walk; thanks to the Father who rescued us into the Son's kingdom, in whom we have redemption",
 f"{q('1.9',0,3)} [WARRANT-onset:near] resumptive head of the intercession",
 f"{q('1.8',0,8)} [WARRANT-onset:far] close of the thanksgiving report, full stop",
 f"{q('1.12',0,2)} thanks to the Father, inside the row",
 f"{q('1.13',12,17)} the Son named, antecedent of the relative of 1:14, inside the row",
 f"{q('1.14',0,8)} [WARRANT-close:near] redemption and forgiveness, raised point closing the relative chain; WEB full stop",
 f"{q('1.15',0,6)} [WARRANT-close:far] relative head with its own finite verb opens the hymn"],
f"""Keep 1:9-20 as one row, the prayer with the hymn ({WEB_WORDS[('1.9','1.20')]} WEB words, MEASURED), as the first draft of this part did: RP and the staged SBLGNT end 1:14 with a raised point, not a full stop (MEASURED); the first RP full stop after 1:8 stands at 1:17 (RP full stops in 1:9-20 at {vl(RP_STOPS_9_20)}, MEASURED), and the staged SBLGNT sets none between 1:9 and 1:22 (MEASURED: {vl(SBL_STOPS_9_22)}); 1:15 opens on a relative pronoun ({q('1.15',0,1)}, EXTRACTED) that takes up the Son of 1:13 (INFERRED), the hard seam the strategy names. The strongest rival. Not taken (MEASURED and INFERRED): the raised point at 1:14 ends a completed relative chain, and the relative of 1:15 heads a predication with its own verb, a link of reference, not a clause left open (INFERRED); WEB closes a sentence at 1:14 and opens one at 1:15 (MEASURED); the method treats a row as long only when no sentence-safe break lies inside it, and 1:14/1:15 is such a break and the conventional onset of the hymn, which is kept whole in W1-4 (REPORTED: independent review of this part, M8-Col-003). The merge would sit above the 100-170 band; length alone is not the reason. Second rival: join this row to the thanksgiving of 1:3-8 (see W1-2); not taken for the full stop at 1:8 (MEASURED).""",
"Intercessory prayer report flowing by relative clauses into thanks to the Father", "prayer_report", P2, "medium",
f"""Prayer report with request formula (not ceasing to pray and ask); purpose infinitive of a worthy walk; four participles (bearing fruit, growing, strengthened, giving thanks) (EXTRACTED for the words; the participle reading is INFERRED); transfer from the power of darkness to the kingdom of the Son; redemption and forgiveness (EXTRACTED). First-person plural pronoun forms stand in 1:12-14 in RP at {vl(WE_12_14)} and in the staged SBLGNT at {vl(WE_12_14_S)} (MEASURED: at 1:12 SBLGNT reads the second person, {s('1.12',5,5)}, EXTRACTED). The stem sophi- stands at {vl(SOPH)} in RP Colossians (MEASURED). The confidence is medium: the onset seam is shared with W1-2 and graded B, and the close rests on a raised point, not a full stop, with the 1:9-20 merge a serious rival (INFERRED).""")

# ================= W1-4  1:15-20 =================
emit(("1.15", "1.20"),
f"""Onset near: {q('1.15',0,6)} with {q('1.15',7,9)} (EXTRACTED): a relative head with its own finite verb, the same in both editions (MEASURED), rendered by WEB as a new sentence, 'He is the image' (EXTRACTED). Onset far: {q('1.14',0,8)}, raised point in RP and in the staged SBLGNT, full stop in WEB (EXTRACTED and MEASURED), closing the relative chain begun at 1:12 (INFERRED). Onset seam grade B (see W1-3): the relative refers back to the Son of 1:13 (INFERRED), a link of reference, not a clause left open. Inside: RP full stops in 1:15-20 stand at {vl(RP_STOPS_15_20)} (MEASURED); the staged SBLGNT sets none (MEASURED: {vl(SBL_STOPS_15_20)}). The hymn's two halves open alike: the stem prototok- at {vl(PROTOTOK)} only and the phrase hoti en auto at {vl(HOTI_EN_AUTO)} (MEASURED), {q('1.16',0,2)} and {q('1.19',0,2)} (EXTRACTED); the phrase kai autos estin at {vl(KAI_AUTOS)} only (MEASURED), {q('1.17',0,2)} and {q('1.18',0,2)} (EXTRACTED), joins the halves across the RP full stop at 1:17 (strophe reading INFERRED). The second-person plural pronoun forms (hymeis, hymon, hymin, hymas) stand nowhere in 1:13-20 in either edition (MEASURED: RP {vl(YOU_13_20)}, SBLGNT {vl(YOU_13_20_S)}); first-person plural pronoun forms nowhere in 1:15-20 (RP {vl(WE_15_20)}, MEASURED); words ending -te or -sthe at {vl(TE_15_20)} (MEASURED). Close near: the hymn ends on reconciliation and peace, {q('1.20',0,7)} and {q('1.20',8,14)}, with the pair {q('1.20',17,26)}, RP full stop (EXTRACTED and MEASURED; the staged SBLGNT ends 1:20 with a raised point, EXTRACTED). Close far: {q('1.21',0,8)} ... {q('1.21',14,16)} (EXTRACTED): the readers return as object (second-person plural form at {vl(YOU_21)}, MEASURED), a then-now frame opens (the form pote in RP Colossians at {vl(POTE)}, MEASURED), and the hymn's verb is applied to them (the stem apokat- at {vl(APOKAT)} only in RP, MEASURED; the application is INFERRED). Close seam grade B: near face A in RP (full stop, the hymn's cosmic pair complete) and B in the pair (SBLGNT raised point, disclosed and not used); far face B (a new frame of address, but tied back by the verb of reconciliation, INFERRED).""",
[f"{W('1.15','1.20')} the Son as image of God, firstborn of creation, agent and goal of all things; head of the body, firstborn from the dead, in whom the fullness dwells, reconciler through the cross",
 f"{q('1.15',0,6)} [WARRANT-onset:near] relative head with its own finite verb opens the hymn",
 f"{q('1.14',0,8)} [WARRANT-onset:far] relative chain closed, raised point; WEB full stop",
 f"{q('1.17',0,2)} first strophe's resumption, RP full stop at the verse end, inside the row",
 f"{q('1.18',0,8)} second half of the hymn opens, inside the row (RP full stop 1:17/1:18 not cut)",
 f"{q('1.20',8,14)} [WARRANT-close:near] peace through the blood of the cross",
 f"{q('1.20',17,26)} [WARRANT-close:near] earth and heavens, RP full stop",
 f"{q('1.21',0,8)} [WARRANT-close:far] the readers addressed, then-now frame"],
f"""End at the RP full stop of 1:17 and divide the hymn into 1:15-17 and 1:18-20 (or carry 1:18-20 with 1:21-23). Not taken (MEASURED and INFERRED): 1:18 opens {q('1.18',0,2)}, repeating the head of 1:17 (phrase kai autos estin at {vl(KAI_AUTOS)} only, MEASURED), and its firstborn answers 1:15 (stem prototok- at {vl(PROTOTOK)} only, MEASURED); the staged SBLGNT sets no full stop at 1:17 (MEASURED); the two halves are read as two strophes of one hymn (INFERRED). Second rival: keep the hymn with the prayer as one row 1:9-20 ({WEB_WORDS[('1.9','1.20')]} WEB words, MEASURED), on the raised point at 1:14 and the relative head of 1:15; argued and not taken in W1-3 (INFERRED). Third rival: carry the hymn on to its application, 1:15-23 ({WEB_WORDS[('1.15','1.23')]} WEB words, MEASURED), since the staged SBLGNT sets no full stop between 1:9 and 1:22 (MEASURED) and 1:21 takes up the hymn's verb; not taken, argument runs on RP, which closes 1:20 with a full stop (MEASURED), and 1:21 turns from the hymn's third person to the readers (see W1-5).""",
"Christ hymn (encomiastic, two strophes)", "christ_hymn", P3, "medium",
f"""The hymn's two strophes, creation (1:15-17) and new creation (1:18-20), with image, firstborn, thrones-dominions-rulers-authorities, head of the body the church, beginning, firstborn from the dead, fullness, reconciliation, peace through the blood of the cross (EXTRACTED for the words; the strophe division is INFERRED). The phrase ta panta stands in RP Colossians at {vl(TA_PANTA)} (MEASURED), four times in the hymn. The hymn names no speaker and no addressee (MEASURED by the pronoun and ending counts above). WEB sets sentence ends inside the row at {vl(web_ends('1.15','1.19'))} (MEASURED), none used as a seam. The confidence is medium: the close is a full stop in RP with a change of address, but the onset rests on a raised point and a relative head (INFERRED).""")

# ================= W1-5  1:21-23 =================
emit(("1.21", "1.23"),
f"""Onset near: {q('1.21',0,8)} with the then-now turn {q('1.21',14,16)} (EXTRACTED; the form pote at {vl(POTE)} and the forms nyn or nyni at {vl(NYN)} in RP Colossians, MEASURED). Onset far: {q('1.20',17,26)}, RP full stop (EXTRACTED and MEASURED). Onset seam grade B (see W1-4). Inside: the purpose of the reconciliation, {q('1.22',9,15)}, and its condition, {q('1.23',0,3)}, {q('1.23',10,16)} (EXTRACTED). RP full stops in 1:21-23 stand at {vl(RP_STOPS_21_23)} only (MEASURED): the row is one RP period. Words ending -te or -sthe stand in 1:21-23 at {vl(TE_21_23)} (MEASURED), in the condition of 1:23; second-person plural pronoun forms stand in 1:21-23 at {vl(YOU_21_23)} (MEASURED). Close near: {q('1.23',17,26)}, then {q('1.23',27,31)}, {stop('1.23')} (EXTRACTED): the first first-person singular pronoun form of the letter stands at 1:23 (forms ego, kago, mou, moi, me, emoi, eme, emou: none in 1:1-22, MEASURED {vl(I_1_22)}), and the stem Paul- at {vl(PAULOS)} (MEASURED). Close far: {q('1.24',0,6)} (EXTRACTED): no connective particle at its head (MEASURED: its first two words are neither gar, de nor oun), a first-person report of the speaker's sufferings; first-person singular pronoun forms stand in 1:24-2:5 at {vl(I_24_25)} (MEASURED). Close seam grade B: near face A (full stop in both editions, the conditional period closed with the speaker's self-designation); far face B, because 1:25 repeats the self-designation of 1:23, {q('1.25',0,3)} (the phrase egenomen ego at {vl(EGENOMEN_EGO)} only, MEASURED), so the close of 1:23 also announces the next row's theme (hinge reading INFERRED).""",
[f"{W('1.21','1.23')} you once alienated now reconciled through his death, to be presented holy, if you continue in the faith; the gospel of which I Paul became a servant",
 f"{q('1.21',0,8)} [WARRANT-onset:near] the readers addressed, then-now frame",
 f"{q('1.20',17,26)} [WARRANT-onset:far] hymn's close, RP full stop",
 f"{q('1.22',9,15)} purpose of the reconciliation, inside the row",
 f"{q('1.23',0,3)} condition, inside the row",
 f"{q('1.23',27,31)} [WARRANT-close:near] the speaker's self-designation, full stop",
 f"{q('1.24',0,6)} [WARRANT-close:far] asyndetic first-person report of sufferings"],
f"""Join 1:21-23 to the preceding row as the hymn's application (1:15-23, {WEB_WORDS[('1.15','1.23')]} WEB words, MEASURED): 1:21 takes up the hymn's verb of reconciliation (stem apokat- at {vl(APOKAT)} only in RP, MEASURED) and the staged SBLGNT sets no full stop between 1:9 and 1:22 (MEASURED). Not taken (MEASURED and INFERRED): RP closes 1:20 with a full stop (MEASURED) and argument runs on RP; 1:21 turns from the hymn, which has no second-person plural pronoun form (MEASURED, see W1-4), to the readers, with a then-now frame of its own (EXTRACTED). Second rival: join 1:21-23 to 1:24-29, on the self-designation carried from 1:23 to 1:25 (MEASURED above); not taken, because 1:24 opens a first-person report with no connective (MEASURED) and 1:21-23 is one second-person period closed by a full stop in both editions (MEASURED and INFERRED). The row is short ({WEB_WORDS[('1.21','1.23')]} WEB words, MEASURED); length is not a reason to join. The onset seam is shared with W1-4, also rated medium, so the shared-seam rule is met at the same rating (INFERRED).""",
"Paraenetic application of the hymn (then-now reconciliation with condition)", "application", P4, "medium",
f"""Then-now (pote ... nyni de) schema; alienation and enmity in mind and evil works; reconciliation in the body of his flesh through death; presentation as holy, blameless and irreproachable; condition of continuing in the faith, grounded and steadfast, not shifted from the hope of the gospel (EXTRACTED for the words); proclamation in all creation under heaven; apostolic self-designation as servant (EXTRACTED). The stem diakon- stands in RP Colossians at {vl(DIAKON)} (MEASURED). Witness pair: the staged SBLGNT divides 1:21/1:22 differently, placing the then-now turn and the verb at the head of 1:22 and reading another form of the verb under a critical sign, and sets dashes at the end of 1:21 and inside 1:22 (EXTRACTED, see the disclosures below; stem apokat- in SBLGNT at {vl(APOKAT_S)}, MEASURED); the whole difference lies inside the row.""")

# ================= W1-6  1:24-2:5 =================
emit(("1.24", "2.5"),
f"""Onset near: {q('1.24',0,6)} with {q('1.24',7,14)} (EXTRACTED). Onset far: {q('1.23',27,31)}, full stop in both editions (EXTRACTED). Onset seam grade B (see W1-5). Inside: the speaker's commission, {q('1.25',0,3)} and {q('1.25',4,13)}; the mystery hidden and now revealed, {q('1.26',0,3)} and {q('1.26',11,16)}; its content, {q('1.27',16,24)}; the proclamation, {q('1.28',0,2)}, and the toil, {q('1.29',0,4)} (EXTRACTED). RP full stops in 1:24-2:5 stand at {vl(RP_STOPS_24_25)} (MEASURED, the same in the staged SBLGNT). Interior seam 1:29/2:1, argued and not cut: 1:29 ends with a full stop in both editions (MEASURED), but 2:1 opens {q('2.1',0,6)} (EXTRACTED) on the particle gar (the form gar first stands in RP Colossians at 2:1, places {vl(GAR)}, MEASURED), explaining the struggle just named: the stem agon- stands in RP Colossians at {vl(AGON)} (MEASURED; the explanatory link is INFERRED). Then the purpose {q('2.2',0,4)}, {q('2.2',16,19)}, and {q('2.3',0,5)} (EXTRACTED); the warning {q('2.4',0,9)} (EXTRACTED), whose demonstrative points back (INFERRED); its ground {q('2.5',0,5)} (EXTRACTED). The row is framed: the joy words (forms beginning chara-, chare-, chair-, synchair-) stand in RP Colossians at {vl(JOY_ALL)} only (MEASURED), so {q('1.24',1,1)} at the head and {q('2.5',12,17)} at the close are the letter's two joy words after 1:11; the stem sark- stands in the row at {vl(SARK_24_25)} (MEASURED), the speaker's flesh at 1:24 and his absence in the flesh at 2:5 (EXTRACTED; the frame is INFERRED); the stem mysteri- at {vl(MYST)} (MEASURED) and the stem plout- at {vl(PLOUT)} only (MEASURED) bind 1:26-27 to 2:2. Close near: {q('2.5',18,25)}, {stop('2.5')} (EXTRACTED). Close far: {q('2.6',0,10)} (EXTRACTED): an inferential particle (the form oun first stands in RP Colossians at 2:6, places {vl(OUN)}, MEASURED) and a second-person plural command (the form of the verb is the same in indicative and imperative, so no mood is claimed from the bytes; the writer reads an imperative, INFERRED); words ending -te or -sthe stand in 1:24-2:5 at {vl(TE_24_25)} and in 2:6-7 at {vl(TE_2_6_7)} (MEASURED). Close seam grade B: near face A (full stop in both editions, the joy and flesh frame closed); far face B (exhortation begins, but its particle draws an inference from what precedes, and the warning of 2:4 is read as anticipating 2:8, INFERRED).""",
[f"{W('1.24','2.5')} Paul rejoices in sufferings, servant of the mystery now revealed, Christ in you; his struggle for Colossae and Laodicea; warning against persuasive speech; present in spirit",
 f"{q('1.24',0,6)} [WARRANT-onset:near] asyndetic first-person report, joy word",
 f"{q('1.23',27,31)} [WARRANT-onset:far] self-designation closes the prior period, full stop",
 f"{q('1.26',0,3)} the mystery, inside the row",
 f"{q('1.29',0,4)} toil and struggle, inside the row",
 f"{q('2.1',0,6)} explanatory particle and the struggle taken up, inside the row (seam 1:29/2:1 not cut)",
 f"{q('2.4',0,9)} warning, inside the row",
 f"{q('2.5',12,17)} [WARRANT-close:near] joy word answering 1:24",
 f"{q('2.5',18,25)} [WARRANT-close:near] steadfastness of your faith, full stop",
 f"{q('2.6',0,10)} [WARRANT-close:far] inferential particle with second-person plural command"],
f"""Divide the row at 1:29/2:1, giving 1:24-29 ({WEB_WORDS[('1.24','1.29')]} WEB words) and 2:1-5 ({WEB_WORDS[('2.1','2.5')]} WEB words) (MEASURED): 1:29 ends with a full stop in both editions (MEASURED), WEB starts a paragraph at 2:1 and the chapter number changes there (MEASURED; neither licenses a seam), the division is common, and both rows would sit in the size band. A live conventional rival, and the reason for the medium_low rating. Not taken (EXTRACTED, MEASURED and INFERRED): 2:1 opens on the particle gar ({q('2.1',0,1)}, EXTRACTED; present in both editions, MEASURED), which the writer reads as explaining the struggle of 1:29 (stem agon- at 1:29 and 2:1, MEASURED), so a row would open on a word that looks back; the joy-word frame of 1:24 and 2:5 (MEASURED) and the mystery and riches words of 1:26-27 and 2:2 (MEASURED) bind the halves; the general ministry (all people, 1:28) narrows to these readers (2:1) inside one argument (INFERRED). Second rival: close at 2:3 and carry 2:4-5 with the warning of 2:6-8; not taken, because 2:4 opens {q('2.4',0,2)} with a demonstrative read as pointing back (INFERRED) and 2:5 grounds 2:4 with gar (MEASURED) and closes the joy frame. The row is long ({WEB_WORDS[('1.24','2.5')]} WEB words, MEASURED); the writer judges the frame a literary unit and does not split it for size.""",
"Apostolic self-presentation (ministry of the mystery) with personal appeal", "apostolic_self_presentation", P5, "medium_low",
f"""Joy in suffering; completing what is lacking of Christ's afflictions; stewardship; mystery hidden for ages and generations now revealed to the saints, among the nations, Christ in you the hope of glory; triple every person (admonishing, teaching, presenting) (EXTRACTED for the words); toil and struggle by his working; disclosure formula (I want you to know, 2:1); Laodicea named; treasures of wisdom and knowledge hidden in him; warning against persuasive speech; absent in flesh, present in spirit (EXTRACTED). First-person singular pronoun forms stand in the row at {vl(I_24_25)} (MEASURED); the first-person plural at 1:28 ({q('1.28',0,2)}, EXTRACTED) is the only first-person plural pronoun form in 1:24-2:5 (MEASURED: {vl(WE_24_25)}). The stem sophi- at {vl(SOPH)} (MEASURED) links 1:28 and 2:3. Witness pair: at 1:27 the staged SBLGNT reads another relative form under a critical sign, and at 2:4 no particle after the demonstrative and another negative under signs (EXTRACTED, see the disclosures below); the other critical-sign verses of the span are named below as locations only; none of them carries a seam of the row.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Col\.(\d+)\.(\d+)-Col\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(";")) and not r["continuation"]:
            # one reviewed exception (M8-Col-003): 1:14 ends on a raised point at a completed relative chain, WEB full stop
            if not (b == (1, 14) and RP[b].endswith(RAISED) and SBL[b].endswith(RAISED) and WEB[b].endswith(".")):
                sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
            print(f"note: {r['decision_id']} ends on the RP raised point at {b} (reviewed, sentence-safe; no continuation flag)")
        if not SBL[b].endswith("."):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 5)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:5 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:5 in order; all closes end a WEB sentence and an RP full stop, except the reviewed raised point at 1:14")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
