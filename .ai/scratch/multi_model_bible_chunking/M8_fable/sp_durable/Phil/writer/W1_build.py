#!/usr/bin/env python3
"""Writer W1 build: Philippians 1:1-2:30 (T739, lean process v1). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Phil_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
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
    USED.append((r, a, b)); return f"rp:Phil.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:Phil.{r} {sl(SBL, r, a, b)}"


def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]


def hits(keys, a, b, mode="starts", wit=None):
    wit = wit or RP
    out = []
    for k in rng(a, b):
        for w in wit[k].split():
            n = norm(w)
            if any((mode == "starts" and n.startswith(x)) or (mode == "eq" and n == x) or (mode == "in" and x in n) for x in keys):
                out.append(k)
    return out


def phrase(a, b, seq):
    out = []
    for k in rng(a, b):
        n = [norm(w) for w in RP[k].split()]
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


B0, B1 = "1.1", "4.23"     # whole book
P0, P1_ = "1.1", "2.30"    # this part

# ---- search keys (accent-stripped; never written into a row) ----
YOU_PL = ("υμεισ", "υμων", "υμιν", "υμασ")
WE_PL = ("ημεισ", "ημων", "ημιν", "ημασ")
I_SG = ("εγω", "καγω", "μου", "μοι", "με", "εμοι", "εμε", "εμου")
NOT_VERB_TE = ("τε", "ωστε", "ειτε", "παντοτε")


def te_sthe(a, b):
    """Words whose accent-stripped form ends -te or -sthe, other than the forms te, hoste, eite, pantote."""
    out = []
    for k in rng(a, b):
        for w in RP[k].split():
            n = norm(w)
            if n not in NOT_VERB_TE and (n.endswith("τε") or n.endswith("σθε")): out.append(k)
    return out


# ---- censuses, asserted ----
assert stops(RP, P0, P1_) == [(1, 2), (1, 7), (1, 8), (1, 11), (1, 14), (1, 17), (1, 18), (1, 20), (1, 21), (1, 22), (1, 24), (1, 26),
                              (1, 30), (2, 4), (2, 8), (2, 11), (2, 13), (2, 16), (2, 18), (2, 19), (2, 20), (2, 21), (2, 22), (2, 24),
                              (2, 27), (2, 28), (2, 30)]
assert all(RP[k].count(".") == 1 and RP[k].endswith(".") for k in stops(RP, P0, P1_))   # every RP full stop in 1:1-2:30 is verse-final
assert stops(SBL, P0, P1_) == [(1, 2), (1, 8), (1, 11), (1, 14), (1, 17), (1, 20), (1, 21), (1, 24), (1, 26), (1, 30), (2, 4), (2, 11),
                               (2, 13), (2, 16), (2, 18), (2, 19), (2, 21), (2, 22), (2, 24), (2, 26), (2, 27), (2, 28), (2, 30)]
FIRST_STOP = next(k for k in KEYS if "." in RP[k]); assert FIRST_STOP == (1, 2)
PAULOS = hits(("παυλ",), B0, B1); assert PAULOS == [(1, 1)]
TIMOTH = hits(("τιμοθε",), B0, B1); assert TIMOTH == [(1, 1), (2, 19)]
I_1_1_2 = hits(I_SG, "1.1", "1.2", "eq"); assert I_1_1_2 == []
I_FIRST = hits(I_SG, B0, B1, "eq")[0]; assert I_FIRST == (1, 3)
EUCHAR = hits(("ευχαριστ",), B0, B1); assert EUCHAR == [(1, 3), (4, 6)]
PROSEUCH = hits(("προσευχ",), B0, B1); assert PROSEUCH == [(1, 9), (4, 6)]
DEE = hits(("δεη",), B0, B1); assert DEE == [(1, 4), (1, 4), (1, 19), (4, 6)]
HEMER = hits(("ημερ",), B0, B1); assert HEMER == [(1, 5), (1, 6), (1, 10), (2, 16)]
DAY_CHRIST = phrase(B0, B1, ("ημεραν", "χριστου")) + phrase(B0, B1, ("ημερασ", "χριστου"))
assert sorted(DAY_CHRIST) == [(1, 6), (1, 10), (2, 16)]
EIS_DOXAN = phrase(B0, B1, ("εισ", "δοξαν")); assert EIS_DOXAN == [(1, 11), (2, 11)]
DOX = hits(("δοξ",), B0, B1); assert DOX == [(1, 11), (2, 11), (3, 19), (3, 21), (4, 19), (4, 20)]
BOUL = hits(("βουλ",), B0, B1); assert BOUL == [(1, 12)]
ADELPHOI = hits(("αδελφοι",), B0, B1, "eq"); assert ADELPHOI == [(1, 12), (3, 1), (3, 13), (3, 17), (4, 1), (4, 8), (4, 21)]
PROKOP = hits(("προκοπ",), B0, B1); assert PROKOP == [(1, 12), (1, 25)]
DESM = hits(("δεσμ",), B0, B1); assert DESM == [(1, 7), (1, 13), (1, 14), (1, 16)]
JOYK = ("χαρα", "χαρη", "χαιρ", "συγχαιρ")   # joy words; excludes charis/charitos (grace) and echaris- forms
JOY_PART = hits(JOYK, P0, P1_)
assert JOY_PART == [(1, 4), (1, 18), (1, 18), (1, 25), (2, 2), (2, 17), (2, 17), (2, 18), (2, 18), (2, 28), (2, 29)]
JOY_3_11 = hits(JOYK, "1.3", "1.11"); assert JOY_3_11 == [(1, 4)]
JOY_12_26 = hits(JOYK, "1.12", "1.26"); assert JOY_12_26 == [(1, 18), (1, 18), (1, 25)]
assert ends(RP, "2.2", "·") and ends(RP, "2.3", "·") and ends(RP, "2.7", "·") and ends(SBL, "2.8", "·")
PAROUS = hits(("παρουσ",), B0, B1); assert PAROUS == [(1, 26), (2, 12)]
APOUS = hits(("απουσ",), B0, B1); assert APOUS == [(2, 12)]
APON = hits(("απων",), B0, B1, "eq"); assert APON == [(1, 27)]
MONON = hits(("μονον",), B0, B1, "eq"); assert MONON == [(1, 27), (1, 29), (2, 12), (2, 27)]
MONON_INIT = [k for k in KEYS if norm(RP[k].split()[0]) == "μονον"]; assert MONON_INIT == [(1, 27)]
TE_3_11 = te_sthe("1.3", "1.11"); assert TE_3_11 == [(1, 10)]
TE_12_26 = te_sthe("1.12", "1.26"); assert TE_12_26 == []
TE_27_30 = te_sthe("1.27", "1.30"); assert TE_27_30 == [(1, 27), (1, 27), (1, 30), (1, 30)]
TE_2_1_4 = te_sthe("2.1", "2.4"); assert TE_2_1_4 == [(2, 2), (2, 2), (2, 4)]
TE_2_5_11 = te_sthe("2.5", "2.11"); assert TE_2_5_11 == []
TE_2_12_18 = te_sthe("2.12", "2.18"); assert TE_2_12_18 == [(2, 12), (2, 12), (2, 14), (2, 15), (2, 15), (2, 18), (2, 18)]
POLIT = hits(("πολιτευ",), B0, B1); assert POLIT == [(1, 27), (3, 20)]
AGON = hits(("αγων",), B0, B1); assert AGON == [(1, 30)]
PSYCH = hits(("ψυχ",), B0, B1, "in"); assert PSYCH == [(1, 27), (2, 2), (2, 19), (2, 20), (2, 30)]
EI_2_1 = hits(("ει",), "2.1", "2.1", "eq"); assert EI_2_1 == [(2, 1)] * 4
OUN = hits(("ουν",), B0, B1, "eq"); assert OUN == [(2, 1), (2, 23), (2, 28), (2, 29), (3, 8), (3, 15)]
assert stops(RP, "1.27", "1.30") == [(1, 30)] and stops(SBL, "1.27", "1.30") == [(1, 30)]
assert ends(RP, "1.27", ",") and ends(RP, "1.28", "·") and ends(RP, "1.29", "·")
PHRON = hits(("φρον",), B0, B1); assert PHRON == [(1, 7), (2, 2), (2, 2), (2, 5), (3, 15), (3, 15), (3, 16), (3, 19), (4, 2), (4, 10)]
TAPEIN = hits(("ταπειν",), B0, B1, "in"); assert TAPEIN == [(2, 3), (2, 8), (3, 21), (4, 12)]
HEG = hits(("ηγουμενοι", "ηγησατο"), B0, B1, "eq"); assert HEG == [(2, 3), (2, 6)]
GAR_2_5 = [norm(w) for w in RP[(2, 5)].split()][1]; assert GAR_2_5 == "γαρ"
assert "γαρ" not in [norm(w) for w in SBL[(2, 5)].split()]
I_2_5_11 = hits(I_SG, "2.5", "2.11", "eq"); assert I_2_5_11 == []
YOU_2_5_11 = hits(YOU_PL, "2.5", "2.11", "eq"); assert YOU_2_5_11 == [(2, 5)]
WE_2_5_11 = hits(WE_PL, "2.5", "2.11", "eq"); assert WE_2_5_11 == []
WE_BOOK_PART = hits(WE_PL, P0, P1_, "eq"); assert WE_BOOK_PART == [(1, 2)]
MORPH = hits(("μορφ",), B0, B1); assert MORPH == [(2, 6), (2, 7)]
DIO = hits(("διο",), B0, B1, "eq"); assert DIO == [(2, 9)]
ONOM = hits(("ονομ",), B0, B1); assert ONOM == [(2, 9), (2, 9), (2, 10), (4, 3)]
SAY = hits(("λεγ", "γεγραπ", "ειπ"), B0, B1); assert SAY == [(3, 18), (4, 11)]
assert stops(RP, "2.5", "2.11") == [(2, 8), (2, 11)] and stops(SBL, "2.5", "2.11") == [(2, 11)]
assert ends(RP, "2.5", "·") and ends(SBL, "2.5", ",") and norm(RP[(2, 6)].split()[0]) == "οσ"
HOSTE = hits(("ωστε",), B0, B1, "eq"); assert HOSTE == [(1, 13), (2, 12), (4, 1)]
AGAPETOI = hits(("αγαπητοι",), B0, B1, "eq"); assert AGAPETOI == [(2, 12), (4, 1), (4, 1)]
HYPEK = hits(("υπηκ",), B0, B1); assert HYPEK == [(2, 8), (2, 12)]
MECHRI_TH = phrase(B0, B1, ("μεχρι", "θανατου")); assert MECHRI_TH == [(2, 8), (2, 30)]
SOTER = hits(("σωτηρ",), B0, B1); assert SOTER == [(1, 19), (1, 28), (2, 12), (3, 20)]
SYNCHAIR = hits(("συγχαιρ",), B0, B1); assert SYNCHAIR == [(2, 17), (2, 17 + 1)]
assert stops(RP, "2.12", "2.18") == [(2, 13), (2, 16), (2, 18)] and stops(SBL, "2.12", "2.18") == [(2, 13), (2, 16), (2, 18)]
KAUCH = hits(("καυχ",), B0, B1); assert KAUCH == [(1, 26), (2, 16), (3, 3)]
ELPIZ = hits(("ελπιζ",), B0, B1); assert ELPIZ == [(2, 19), (2, 23)]
TACHEOS = hits(("ταχεωσ",), B0, B1, "eq"); assert TACHEOS == [(2, 19), (2, 24)]
EN_KYRIO = phrase(B0, B1, ("εν", "κυριω")); assert EN_KYRIO[:4] == [(1, 14), (2, 19), (2, 24), (2, 29)]
EN_KYRIO_PART = phrase(P0, P1_, ("εν", "κυριω")); assert EN_KYRIO_PART == [(1, 14), (2, 19), (2, 24), (2, 29)]
PEMPS = hits(("πεμψ", "επεμψ"), B0, B1); assert PEMPS == [(2, 19), (2, 23), (2, 25), (2, 28), (4, 16)]
EPAPHR = hits(("επαφροδιτ",), B0, B1); assert EPAPHR == [(2, 25), (4, 18)]
THANAT = hits(("θανατ",), B0, B1); assert THANAT == [(1, 20), (2, 8), (2, 8), (2, 27), (2, 30), (3, 10)]
LEITOURG = hits(("λειτουργ",), B0, B1); assert LEITOURG == [(2, 17), (2, 25), (2, 30)]
assert stops(RP, "2.19", "2.24") == [(2, 19), (2, 20), (2, 21), (2, 22), (2, 24)] and ends(RP, "2.23", "·")
assert stops(RP, "2.25", "2.30") == [(2, 27), (2, 28), (2, 30)] and stops(SBL, "2.25", "2.30") == [(2, 26), (2, 27), (2, 28), (2, 30)]
TO_LOIPON = phrase(B0, B1, ("το", "λοιπον")); assert TO_LOIPON == [(3, 1), (4, 8)]
assert RP[(3, 1)].count(".") == 2
JOY_28_3_1 = hits(JOYK, "2.28", "3.1"); assert JOY_28_3_1 == [(2, 28), (2, 29), (3, 1)]
assert stops(RP, "1.3", "1.11") == [(1, 7), (1, 8), (1, 11)] and stops(SBL, "1.3", "1.11") == [(1, 8), (1, 11)]
assert stops(RP, "1.12", "1.26") == [(1, 14), (1, 17), (1, 18), (1, 20), (1, 21), (1, 22), (1, 24), (1, 26)]
assert ends(RP, "1.18", ".") and ends(SBL, "1.18", ",") and norm(RP[(1, 19)].split()[1]) == "γαρ" and norm(SBL[(1, 19)].split()[1]) == "γαρ"
assert norm(RP[(1, 18)].split()[1]) == "γαρ"
assert stops(RP, "2.1", "2.4") == [(2, 4)] and stops(SBL, "2.1", "2.4") == [(2, 4)]
assert ends(RP, "1.1", "·")
assert ends(RP, "2.26", "·") and ends(SBL, "2.26", ".")
assert "(" not in RP[(1, 28)] + RP[(1, 29)] and ")" not in RP[(1, 28)] + RP[(1, 29)]
assert "(" in SBL[(1, 28)] and ")" in SBL[(1, 29)]

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "Phil_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ PHILIPPIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_PART = sorted(k for k in PARA if k <= (2, 30))
assert PARA_PART == [(1, 1), (1, 3), (1, 9), (1, 12), (1, 18), (1, 27), (2, 1), (2, 5), (2, 12), (2, 14), (2, 19), (2, 25)], PARA_PART
assert (3, 1) in PARA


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
    if hit is None:
        i = KEYS.index(k)
        for nk in ([KEYS[i - 1]] if i else []) + ([KEYS[i + 1]] if i + 1 < len(KEYS) else []):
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
    return f"rp:Phil.{r} {sl(RP, r, a, b)} against sbl:Phil.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters; 'stem X-' counts words"
              " beginning with that letter-string, 'form X' counts words equal to it, and 'letter-string X' counts words containing it;"
              " 'words ending -te or -sthe' counts words whose form ends in those letters other than the forms te, hoste, eite, pantote;"
              " no morphology layer stands behind any count, and person or mood read from an ending is the writer's reading (INFERRED).")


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
    notes = devices.strip() + COUNT_NOTE
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, are not contiguous, or carry a critical sign): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign (MEASURED by the same collation)."
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"Phil.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Phil_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends Phil.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Phil", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Phil.{a}-Phil.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Thanksgiving and prayer, 1:3-11)"
P3 = "P03 (Paul's circumstances, 1:12-26)"
P4 = "P04 (Exhortation to unity and humility, 1:27-2:18)"
P5 = "P05 (Timothy and Epaphroditus, 2:19-30)"
W = lambda a, b: f"web:Phil.{a}-Phil.{b}"

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula naming two senders, {q('1.1',0,5)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.1',6,15)} with {q('1.1',16,19)}, then the greeting {q('1.2',0,3)} (EXTRACTED). RP ends 1:1 with a raised point, and the first full stop of RP Philippians stands at the end of 1:2 (MEASURED). Close near: the source of the greeting, {q('1.2',4,11)}, {stop('1.2')} (EXTRACTED). Close far: {q('1.3',0,3)}, a thanksgiving verb with no connective particle (EXTRACTED); the stem eucharist- stands in RP Philippians at {vl(EUCHAR)} only (MEASURED), and the first first-person singular pronoun form of the letter stands at {vl([I_FIRST])} (forms ego, kago, mou, moi, me, emoi, eme, emou; none in 1:1-2, MEASURED). Close seam grade A: a completed greeting closed by a full stop in both editions on the near face; on the far face a thanksgiving opens a new period in the singular voice of one sender (the voice is INFERRED from the MEASURED pronoun census).""",
[f"{W('1.1','1.2')} senders, addressees with overseers and servants, grace-and-peace greeting",
 f"{q('1.1',0,5)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',16,19)} addressees extended to office-holders, inside the row",
 f"{q('1.2',0,3)} greeting formula, inside the row",
 f"{q('1.2',4,11)} [WARRANT-close:near] source of the greeting, full stop",
 f"{q('1.3',0,3)} [WARRANT-close:far] thanksgiving verb opens the thanksgiving period"],
f"""Join the thanksgiving to the opening (1:1-11) as one epistolary frame. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both set a full stop at the end of 1:2 (MEASURED); 1:3 opens with a finite verb of thanks and no connective (EXTRACTED), so it does not hang on the greeting; the prescript is a closed formula of its own (INFERRED). No other rival is live: the row is two verses and RP sets no full stop before the end of 1:2 (MEASURED).""",
"Pauline letter prescript (senders, addressees, greeting)", "prescript", P1, "high",
f"""Sender formula with two named senders and a shared title of servants; addressees named as saints with office-holders (overseers and deacons); grace-and-peace greeting with the paired divine source (EXTRACTED). The stem Paul- stands in RP Philippians at {vl(PAULOS)} only, and the stem Timothe- at {vl(TIMOTH)} only (MEASURED); first-person plural pronoun forms (hemeis, hemon, hemin, hemas) stand in 1:1-2:30 at {vl(WE_BOOK_PART)} only (MEASURED). Variant site named, not decided: the staged SBLGNT orders the Christ-name the other way under a critical sign at 1:1 (EXTRACTED: {s('1.1',3,5)}); no seam rests on it.""")

# ================= W1-2  1:3-11 =================
emit(("1.3", "1.11"),
f"""Onset near: {q('1.3',0,3)} with {q('1.3',4,8)} (EXTRACTED); the stem eucharist- stands in RP Philippians at {vl(EUCHAR)} only (MEASURED). Onset far: the greeting closed at {q('1.2',4,11)} with the first full stop of the book (EXTRACTED and MEASURED). Onset seam grade A (see W1-1). Inside: the thanksgiving is joined to a report of prayer, {q('1.4',0,4)} and {q('1.4',8,12)} (EXTRACTED); its ground and confidence, {q('1.6',0,2)}, reaching to {q('1.6',11,14)}; the speaker's warrant for so thinking in 1:7 and an oath, {q('1.8',0,5)} (EXTRACTED). The prayer announced in 1:4 is then given its content, {q('1.9',0,2)} with the purpose clause {q('1.9',3,11)}, reaching again to {q('1.10',11,13)} (EXTRACTED; that 1:9 supplies the content of the prayer named in 1:4 is the writer's reading, INFERRED). Forms beginning dee- stand at {vl(DEE)} in RP Philippians, and the stem proseuch- at {vl(PROSEUCH)} (MEASURED). The day of Christ frames both halves: the phrase day of Christ (hemeras or hemeran followed by christou) stands in RP Philippians at {vl(sorted(DAY_CHRIST))} (MEASURED), two of them in this row. RP full stops in 1:3-11 stand at {vl(stops(RP,'1.3','1.11'))}; staged SBLGNT full stops at {vl(stops(SBL,'1.3','1.11'))} (MEASURED). Close near: the doxological phrase {q('1.11',7,11)}, {stop('1.11')} (EXTRACTED); the two-word phrase eis doxan stands in RP Philippians at {vl(EIS_DOXAN)} only (MEASURED). Close far: the disclosure formula with a vocative, {q('1.12',0,4)} (EXTRACTED); the stem boul- stands in RP Philippians at {vl(BOUL)} only, and the vocative form adelphoi first at 1:12 (places {vl(ADELPHOI)}, MEASURED). Close seam grade A: a doxological close with a full stop in both editions on the near face; a fresh disclosure formula with the first form adelphoi of the letter, read as a vocative, on the far face (INFERRED from the EXTRACTED and MEASURED forms).""",
[f"{W('1.3','1.11')} thanksgiving for partnership in the gospel, confidence for the day of Christ, prayer for discerning love",
 f"{q('1.3',0,3)} [WARRANT-onset:near] thanksgiving verb",
 f"{q('1.2',4,11)} [WARRANT-onset:far] greeting closed with the first full stop of the book",
 f"{q('1.4',8,12)} prayer announced, inside the row",
 f"{q('1.9',0,2)} content of the prayer, inside the row",
 f"{q('1.11',7,11)} [WARRANT-close:near] doxological phrase, full stop",
 f"{q('1.12',0,4)} [WARRANT-close:far] disclosure formula with vocative"],
f"""Cut at 1:8/1:9, giving thanksgiving (1:3-8) and prayer (1:9-11): RP sets a full stop at the end of 1:8 (MEASURED), WEB starts a paragraph at 1:9 (MEASURED, orientation only), and this division is conventional. A serious rival. Not taken (INFERRED from EXTRACTED and MEASURED evidence): 1:9 opens on a connective and a demonstrative that points on to the purpose clause ({q('1.9',0,2)}, EXTRACTED), giving the content of the prayer already reported inside the thanksgiving at 1:4 ({q('1.4',8,12)}, EXTRACTED); the day-of-Christ horizon stands in both halves (1:6 and 1:10, MEASURED). Thanksgiving and intercession are read as one epistolary thanksgiving period that closes on its doxology (INFERRED). A reviewer who weights the RP full stop and the change from report to petition could fairly divide the row; that is why the confidence is medium.""",
"Epistolary thanksgiving with intercession report", "thanksgiving_prayer_report", P2, "medium",
f"""Thanksgiving formula; constant remembrance and joy in prayer; partnership in the gospel (the stems koinon- and synkoinon- stand at {vl(hits(('κοινων','συγκοινων'),B0,B1))} in RP Philippians, MEASURED); confidence that the work begun will be completed; oath formula calling God as witness (1:8); prayer content with purpose clauses; eschatological horizon (day of Christ); doxological close (EXTRACTED for the words). Words ending -te or -sthe stand in 1:3-11 at {vl(TE_3_11)} only (MEASURED), inside a purpose clause. Joy words (forms beginning chara-, chare-, chair-, synchair-, which leaves out the grace words charis and charitos) stand in 1:3-11 at {vl(JOY_3_11)} only (MEASURED). WEB sets sentence ends inside the row at {vl(web_ends('1.3','1.10'))} (MEASURED) where RP sets a raised point at 1:6 and full stops at 1:7 and 1:8 (MEASURED); the row follows neither as a seam.""")

# ================= W1-3  1:12-26 =================
emit(("1.12", "1.26"),
f"""Onset near: the disclosure formula {q('1.12',0,4)} and its content {q('1.12',9,14)} (EXTRACTED); the stem boul- stands in RP Philippians at {vl(BOUL)} only (MEASURED). Onset far: the doxological close {q('1.11',7,11)} with a full stop (EXTRACTED). Onset seam grade A (see W1-2). Inside: the bonds and their effect, {q('1.13',0,3)} (the stem desm- at {vl(DESM)} in RP Philippians, MEASURED); two kinds of preacher, {q('1.15',0,6)}; the question that draws the result, {q('1.18',0,1)}, and the rejoicing now and to come, {q('1.18',11,17)} (EXTRACTED). 1:19 grounds the future rejoicing, {q('1.19',0,2)} (EXTRACTED; that the particle grounds the last clause of 1:18 is the writer's parse, INFERRED). The deliberation on life and death follows, {q('1.21',0,8)}, and its resolution, {q('1.25',0,5)} (EXTRACTED). The stem prokop- stands in RP Philippians at {vl(PROKOP)} only (MEASURED): the progress of the gospel at the head ({q('1.12',9,14)}) and the progress of the readers' faith near the close ({q('1.25',10,17)}) frame the row (EXTRACTED for the words; the frame is INFERRED). RP full stops in 1:12-26 stand at {vl(stops(RP,'1.12','1.26'))} (MEASURED). Words ending -te or -sthe stand in 1:12-26 at {vl(TE_12_26)} (MEASURED: {len(TE_12_26)}): the row is a first-person report with no word of that ending (person reading INFERRED). Close near: {q('1.26',0,4)} ... {q('1.26',10,16)}, {stop('1.26')} (EXTRACTED). Close far: {q('1.27',0,6)} (EXTRACTED): the form monon stands verse-initially in RP Philippians at {vl(MONON_INIT)} only (MEASURED; its other places are {vl([k for k in MONON if k != (1, 27)])}), and words ending -te or -sthe stand in 1:27-30 at {vl(TE_27_30)} ({len(TE_27_30)} words, MEASURED). The form of the verb in 1:27 is the same in indicative and imperative, so no mood is claimed from the bytes; the writer reads an imperative (INFERRED). Close seam grade B: a full stop in both editions and a complete purpose clause on the near face; on the far face a new period of address to the readers, but tied back by the restrictive adverb and by the speaker's coming or absence, {q('1.27',8,14)}, which takes up the presence of 1:26 (the stem parous- at {vl(PAROUS)}, the form apon at {vl(APON)}, MEASURED; the link is INFERRED).""",
[f"{W('1.12','1.26')} Paul's imprisonment advances the gospel; Christ proclaimed by rivals and friends; to live is Christ, to die is gain; confidence to remain",
 f"{q('1.12',0,4)} [WARRANT-onset:near] disclosure formula with vocative",
 f"{q('1.11',7,11)} [WARRANT-onset:far] doxological close, full stop",
 f"{q('1.18',0,1)} the rhetorical turn, inside the row",
 f"{q('1.19',0,2)} grounding of the future rejoicing, inside the row",
 f"{q('1.21',0,8)} life-and-death antithesis, inside the row",
 f"{q('1.25',10,17)} progress of the readers' faith answers 1:12, inside the row",
 f"{q('1.26',10,16)} [WARRANT-close:near] the speaker's presence with the readers again, full stop",
 f"{q('1.27',0,6)} [WARRANT-close:far] verse-initial restrictive adverb; address to the readers"],
f"""Divide the row at the turn inside 1:18, the conventional division (1:12-18a the gospel's progress, 1:18b-26 the speaker's hope). A serious rival. The row cannot end inside 1:18 without a continuation flag, and neither verse boundary near the turn carries the cut (INFERRED from EXTRACTED and MEASURED evidence): at 1:17/1:18, 1:18 opens on the question {q('1.18',0,1)}, which draws its answer from 1:15-17 (INFERRED), so a row would open on a word that looks back; at 1:18/1:19, RP has a full stop at the end of 1:18 (MEASURED), but 1:19 opens {q('1.19',0,2)} (both editions carry the particle, MEASURED), read as grounding the future rejoicing that closes 1:18 (INFERRED), so a cut there would sever the future rejoicing from its ground. Disclosed, not used as a reason: the staged SBLGNT ends 1:18 with a comma (EXTRACTED). The prokop- frame of 1:12 and 1:25 (MEASURED) is read as binding the two halves (INFERRED). A reviewer could fairly cut at 1:18/1:19 on the RP full stop; that is why the confidence is medium.""",
"Epistolary narratio of the apostle's circumstances with a deliberative reflection on life and death", "report_and_reflection", P3, "medium",
f"""Disclosure formula; report of the bonds becoming known in the praetorium; antithetic pair of preachers (envy and strife against good will; rivalry against love); rhetorical question with exception clause; rejoicing in present and future (joy words, forms beginning chara-, chare-, chair-, synchair-, in 1:12-26 at {vl(JOY_12_26)}, MEASURED); life-death antithesis and dilemma (to live, to die; to depart, to remain); confidence formula (1:25). 'This will turn out for my salvation' in 1:19 reads as an echo of Job 13:16 (INFERRED; RP 1:19 has no word beginning leg-, gegrap-, eip-, which stand in RP Philippians at {vl(SAY)} only, so no verb of saying or writing introduces it, MEASURED). Witness pair: the staged SBLGNT gives 1:16 and 1:17 in the other order under critical signs (EXTRACTED: {s('1.16',0,3)} against {q('1.16',0,3)}); the SBLGNT verse that answers the RP opening of 1:16 is {s('1.17',0,3)} (EXTRACTED); both orders stay inside the row.""")

# ================= W1-4  1:27-30 =================
emit(("1.27", "1.30"),
f"""Onset near: {q('1.27',0,6)} (EXTRACTED; see W1-3 for the MEASURED census of the adverb and of words ending -te or -sthe). Onset far: {q('1.26',10,16)} with a full stop (EXTRACTED). Onset seam grade B (see W1-3). Inside: 1:27-30 is one period in RP: no full stop stands between the end of 1:26 and the end of 1:30 in RP or in the staged SBLGNT (MEASURED); RP ends 1:27 with a comma and 1:28 and 1:29 with raised points (MEASURED). The purpose clause {q('1.27',8,14)} carries the call to stand together, {q('1.27',19,23)} and {q('1.27',24,26)}; then {q('1.28',0,7)}; the gift of believing and suffering, {q('1.29',0,2)} (EXTRACTED). The stem politeu- stands in RP Philippians at {vl(POLIT)} (MEASURED). Close near: the shared struggle, {q('1.30',0,3)}, {q('1.30',4,12)}, {stop('1.30')} (EXTRACTED); the stem agon- stands in RP Philippians at {vl(AGON)} only (MEASURED). Close far: a fourfold conditional series, {q('2.1',0,5)} (EXTRACTED; the form ei stands in 2:1 {len(EI_2_1)} times, MEASURED) with an inferential particle (the form oun first stands in RP Philippians at 2:1, places {vl(OUN)}, MEASURED). Close seam grade B: a full stop in both editions and the end of one period on the near face; a new period with a new rhetorical form on the far face, but its particle draws an inference from what precedes (INFERRED), and the letter-string psych carries across (1:27 and 2:2, places in RP Philippians {vl(PSYCH)}, MEASURED; the link is INFERRED).""",
[f"{W('1.27','1.30')} live worthily of the gospel, standing firm in one spirit, unafraid of opponents, sharing the same struggle",
 f"{q('1.27',0,6)} [WARRANT-onset:near] verse-initial restrictive adverb with second-person plural verb",
 f"{q('1.26',10,16)} [WARRANT-onset:far] close of the report, full stop",
 f"{q('1.27',19,23)} the call to stand in one spirit, inside the row",
 f"{q('1.29',0,2)} the gift of suffering, inside the row",
 f"{q('1.30',4,12)} [WARRANT-close:near] the struggle seen and heard, full stop",
 f"{q('2.1',0,5)} [WARRANT-close:far] fourfold conditional series with inferential particle"],
f"""Join 1:27-30 to the appeal of 2:1-4 (1:27-2:4), on the inferential particle of 2:1 and the unity words carried across (one spirit and one soul in 1:27; fellowship of spirit and one-souled in 2:1-2: EXTRACTED; the letter-string psych at 1:27 and 2:2, MEASURED). A serious rival. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both close 1:30 with a full stop (MEASURED), 1:27-30 is one period in both, and 2:1 opens a new rhetorical form, a fourfold condition with its apodosis in 2:2 (EXTRACTED; the parse is INFERRED); 1:27-30 sets the readers against opponents outside, 2:1-4 turns to their relations with one another (INFERRED). Second rival: one row 1:27-2:18 (the strategy's parent P04 whole); not taken because the row would hold the hymn, a distinct form (see W1-6).""",
"Paraenetic exhortation (propositio) to steadfast unity under opposition", "exhortation", P4, "medium",
f"""Restrictive adverb heading an exhortation; civic metaphor (conduct as citizens); whether-coming-or-absent alternative; athletic and military metaphor (stand firm, striving together, struggle) (EXTRACTED for the words; the metaphor labels are INFERRED); sign of destruction and of salvation (the stem soter- at {vl(SOTER)} in RP Philippians, MEASURED); gift of suffering for Christ; the speaker's own struggle as example. Witness pair: the staged SBLGNT sets 1:28b-29 within round brackets, opening at {s('1.28',8,8)} and closing at {s('1.29',17,17)} (EXTRACTED), inside the row; the staged RP has no brackets there.""")

# ================= W1-5  2:1-4 =================
emit(("2.1", "2.4"),
f"""Onset near: {q('2.1',0,5)} (EXTRACTED; four conditional forms ei in 2:1, MEASURED). Onset far: {q('1.30',4,12)} with a full stop (EXTRACTED). Onset seam grade B (see W1-4). Inside: the apodosis {q('2.2',0,3)} with the purpose {q('2.2',4,7)} and {q('2.2',12,15)}; the negative and the humility, {q('2.3',0,4)} and {q('2.3',5,11)} (EXTRACTED). RP sets no full stop between the end of 1:30 and the end of 2:4, nor does the staged SBLGNT (MEASURED); RP ends 2:2 and 2:3 with raised points (MEASURED). Words ending -te or -sthe stand in 2:1-4 at {vl(TE_2_1_4)} (MEASURED). Close near: {q('2.4',0,9)}, {stop('2.4')} (EXTRACTED). Close far: {q('2.5',0,4)} with {q('2.5',5,9)}, which runs on through a relative at the head of 2:6, {q('2.6',0,4)} (EXTRACTED; RP ends 2:5 with a raised point, MEASURED). Close seam grade C: on the near face a completed period with a full stop in both editions; on the far face a new sentence that introduces the hymn, but the near and far faces are bound in words: RP 2:5 has a grounding particle that the staged SBLGNT lacks (EXTRACTED and MEASURED; disclosed below, and neither the particle nor its absence is used as the reason for the seam), the stem phron- stands at 2:2 twice and at 2:5 (places in RP Philippians {vl(PHRON)}, MEASURED), the forms hegoumenoi (2:3) and hegesato (2:6) stand at {vl(HEG)} only (MEASURED), and the letter-string tapein at 2:3 and 2:8 ({vl(TAPEIN)} in RP Philippians, MEASURED): the hymn is offered as the pattern of the appeal (INFERRED).""",
[f"{W('2.1','2.4')} if there is any encouragement in Christ, complete my joy: same mind, same love, humility, looking to others' interests",
 f"{q('2.1',0,5)} [WARRANT-onset:near] fourfold conditional series",
 f"{q('1.30',4,12)} [WARRANT-onset:far] close of the steadfastness exhortation, full stop",
 f"{q('2.2',0,3)} apodosis, inside the row",
 f"{q('2.3',5,11)} humility and regard for others, inside the row",
 f"{q('2.4',0,9)} [WARRANT-close:near] not one's own things but others', full stop",
 f"{q('2.5',0,4)} [WARRANT-close:far] introduction of the Christ hymn"],
f"""One row 2:1-11, keeping the appeal with the hymn that grounds it, on the word links across 2:4/2:5 (phron-, the forms hegoumenoi and hegesato, the letter-string tapein: MEASURED above) and on the grounding particle that RP has at 2:5 (EXTRACTED; the staged SBLGNT lacks it, so it is not used to decide either way). A live rival, and the reason this row is medium_low. Not taken (INFERRED from EXTRACTED and MEASURED evidence): 2:5-11 is a different literary form: a relative clause at 2:6 opens a third-person narrative of Christ in which no first-person singular pronoun form and no first-person plural pronoun form stands, the only second-person plural pronoun form is in 2:5 itself, and no word ending -te or -sthe stands in 2:5-11 (MEASURED: {len(I_2_5_11)}, {len(WE_2_5_11)}, {vl(YOU_2_5_11)}, {len(TE_2_5_11)}); the strategy keeps the hymn whole as a form (convention fixed before the writer ran); and a row 2:1-11 would bury the onset of the form inside an exhortation. The phron- link is read as the hymn's introduction taking up the appeal, not as a clause shared across the seam (INFERRED). Length is not a reason.""",
"Paraenetic appeal (conditional protasis series with imperatival apodosis)", "exhortation", P4, "medium_low",
f"""Fourfold conditional series (encouragement, consolation, fellowship, compassion); appeal to complete the speaker's joy; like-mindedness formula (the same mind, one mind); vice pair (rivalry, conceit: the stem erith- at {vl(hits(('εριθ',),B0,B1))} in RP Philippians, MEASURED) against humility; regard for others. Witness pair at 2:3-4: the staged SBLGNT reads other forms under critical signs (EXTRACTED, see the disclosure below); no seam rests on them.""")

# ================= W1-6  2:5-11 =================
emit(("2.5", "2.11"),
f"""Onset near: {q('2.5',0,4)} with {q('2.5',5,9)}, and the relative that opens the hymn, {q('2.6',0,4)} (EXTRACTED); RP ends 2:5 with a raised point (MEASURED), so 2:5 cannot close a row and goes with the hymn it introduces (INFERRED). Onset far: {q('2.4',0,9)} with a full stop (EXTRACTED). Onset seam grade C (see W1-5: the faces are bound by the phron-, hegoumenoi/hegesato and tapein links, MEASURED there). Inside: the descent, {q('2.6',5,11)}, {q('2.7',0,2)}, {q('2.7',3,5)}, {q('2.8',5,6)}, {q('2.8',7,13)} (EXTRACTED); the stem morph- stands in RP Philippians at {vl(MORPH)} only (MEASURED). RP sets a full stop at the end of 2:8 (MEASURED). The turn, {q('2.9',0,5)} (EXTRACTED; the form dio stands in RP Philippians at {vl(DIO)} only, MEASURED), with the name above every name (the stem onom- at {vl(ONOM)}, MEASURED), and the purpose clause {q('2.10',0,7)} and {q('2.11',0,7)} (EXTRACTED). In 2:5-11 the pronoun census is: first-person singular forms {len(I_2_5_11)}, first-person plural forms {len(WE_2_5_11)}, second-person plural forms at {vl(YOU_2_5_11)} only; words ending -te or -sthe {len(TE_2_5_11)} (MEASURED). Close near: {q('2.11',8,11)}, {stop('2.11')} (EXTRACTED); the phrase eis doxan stands in RP Philippians at {vl(EIS_DOXAN)} only (MEASURED). Close far: {q('2.12',0,2)} (EXTRACTED): an inferential conjunction with a vocative (the form hoste at {vl(HOSTE)}; the vocative form agapetoi at {vl(AGAPETOI)}, first at 2:12, MEASURED), with the readers' obedience, {q('2.12',3,5)} (the stem hypek- at {vl(HYPEK)} only, MEASURED). Close seam grade B: the hymn closes on its doxological phrase with a full stop in both editions; the far face draws a conclusion addressed to the readers, tied back by the conjunction and by the obedience word that answers the obedience of 2:8 (INFERRED).""",
[f"{W('2.5','2.11')} have the mind of Christ Jesus, who emptied himself, humbled himself to death on a cross, and was exalted with the name above every name",
 f"{q('2.5',0,4)} [WARRANT-onset:near] introduction of the hymn; RP ends 2:5 with a raised point",
 f"{q('2.6',0,4)} [WARRANT-onset:near] relative opens the hymn",
 f"{q('2.4',0,9)} [WARRANT-onset:far] close of the appeal, full stop",
 f"{q('2.8',7,13)} the descent to the death of the cross, inside the row",
 f"{q('2.9',0,5)} the turn to exaltation, inside the row",
 f"{q('2.11',8,11)} [WARRANT-close:near] doxological phrase, full stop",
 f"{q('2.12',0,2)} [WARRANT-close:far] inferential conjunction with vocative"],
f"""Join the hymn to the appeal, 2:1-11: argued and declined under W1-5 (MEASURED word links; INFERRED weighing); a live rival, and the reason this row is medium_low. Second rival: cut the hymn at 2:8/2:9 on the RP full stop (MEASURED), giving humiliation (2:5-8) and exaltation (2:9-11). Not taken: the strategy keeps the hymn whole, and 2:9 opens on an inferential conjunction ({q('2.9',0,1)}, EXTRACTED) that makes the exaltation the consequence of the humbling (INFERRED); the staged SBLGNT sets no full stop at 2:8 (MEASURED; disclosed, not used as a reason). Third rival: begin the row at 2:6, leaving 2:5 with the appeal; impossible without a continuation flag, because RP ends 2:5 with a raised point and 2:6 opens on a relative whose antecedent stands in 2:5 (EXTRACTED and MEASURED; the antecedent is the writer's parse, INFERRED).""",
"Christ hymn (encomium in two movements: self-humbling and exaltation) introduced as an exemplum", "hymn", P4, "medium_low",
f"""Introductory exhortation followed by a relative-clause hymn; form of God against form of a servant; self-emptying and self-humbling (reflexive heauton in 2:7 and 2:8, EXTRACTED); obedience to death, intensified by the cross; inferential turn to divine exaltation; universal acknowledgement in three realms (heavenly, earthly, under the earth); confession formula Jesus Christ is Lord; doxological close. Every knee shall bow and every tongue confess reads as an allusion to Isa 45:23 (INFERRED; RP 2:10-11 has no word beginning leg-, gegrap-, eip-, which stand in RP Philippians at {vl(SAY)} only, so no verb of saying or writing introduces it, MEASURED). The phrase mechri thanatou stands in RP Philippians at {vl(MECHRI_TH)} only (MEASURED; see W1-9). Witness pair: verse division differs inside the row: the words that open RP 2:8 stand at the end of SBLGNT 2:7 (EXTRACTED: {s('2.7',10,14)}); RP ends 2:7 with a raised point and 2:8 with a full stop, the staged SBLGNT ends 2:8 with a raised point (MEASURED). Neither seam of the row is touched.""")

# ================= W1-7  2:12-18 =================
emit(("2.12", "2.18"),
f"""Onset near: {q('2.12',0,2)} (EXTRACTED; the vocative form agapetoi first stands at 2:12, MEASURED, see W1-6). Onset far: the hymn's doxological close {q('2.11',8,11)} with a full stop (EXTRACTED). Onset seam grade B (see W1-6). Inside: the presence and absence of the speaker, {q('2.12',6,20)}, recall the coming or absence of 1:27 (the stem parous- at {vl(PAROUS)}, the stem apous- at {vl(APOUS)}, the form apon at {vl(APON)}, all in RP Philippians, MEASURED; the recall is INFERRED); the command {q('2.12',21,28)} and its ground {q('2.13',0,7)} (EXTRACTED). RP full stops in 2:12-18 stand at {vl(stops(RP,'2.12','2.18'))}, the same places in the staged SBLGNT (MEASURED). A second command without connective, {q('2.14',0,5)}, with its purpose {q('2.15',0,4)} and the readers as lights among {q('2.15',10,13)} (EXTRACTED). The speaker's boast at the day of Christ, {q('2.16',3,8)} with {q('2.16',9,17)} (EXTRACTED; the stem kauch- at {vl(KAUCH)} in RP Philippians, MEASURED). Words ending -te or -sthe stand in 2:12-18 at {vl(TE_2_12_18)} (MEASURED). Close near: the reciprocal pair {q('2.17',12,16)} and {q('2.18',0,8)}, {stop('2.18')} (EXTRACTED); the stem synchair- stands in RP Philippians at {vl(SYNCHAIR)} only (MEASURED), so the speaker's rejoicing with the readers and theirs with him close the row (INFERRED). Close far: {q('2.19',0,7)} (EXTRACTED): a plan to send a named envoy (the stem Timothe- at {vl(TIMOTH)} only; the stem elpiz- at {vl(ELPIZ)} only, MEASURED). Close seam grade A: a closing reciprocal formula with a full stop in both editions on the near face; on the far face a new topic, the travel plans, with a named third party (INFERRED from the EXTRACTED and MEASURED forms); the connective of 2:19 is read as a light transitional particle that carries no clause across (INFERRED).""",
[f"{W('2.12','2.18')} work out your salvation with fear and trembling, for God works in you; do all things without grumbling, as lights in the world; rejoice with me",
 f"{q('2.12',0,2)} [WARRANT-onset:near] inferential conjunction with vocative",
 f"{q('2.11',8,11)} [WARRANT-onset:far] hymn's doxological close, full stop",
 f"{q('2.12',6,20)} presence and absence, recalling 1:27, inside the row",
 f"{q('2.14',0,5)} second command without connective, inside the row",
 f"{q('2.17',12,16)} reciprocal rejoicing, first member, inside the row",
 f"{q('2.18',0,8)} [WARRANT-close:near] reciprocal rejoicing, second member, full stop",
 f"{q('2.19',0,7)} [WARRANT-close:far] plan to send Timothy"],
f"""Cut at 2:13/2:14, giving the conclusion from the hymn (2:12-13) and the call to blameless conduct (2:14-18): RP and the staged SBLGNT set a full stop at the end of 2:13 (MEASURED), 2:14 opens with no connective ({q('2.14',0,1)}, EXTRACTED), and WEB starts a paragraph at 2:14 (MEASURED, orientation only). A serious rival. Not taken (INFERRED from EXTRACTED and MEASURED evidence): the inferential conjunction of 2:12 is read as governing both commands, the working out of 2:12 and the doing of 2:14 (INFERRED); the speaker's presence and absence in 2:12 are answered by his boast at the day of Christ in 2:16 and the shared rejoicing of 2:17-18 (EXTRACTED for the words; the answering is INFERRED), so the row ties the readers' conduct to the apostle's own course from its head to its close. A reviewer who weights the asyndeton and the full stop could fairly divide the row; that is why the confidence is medium. Second rival: carry the row on through 2:19-30 to the to loipon of 3:1, on the joy words (see W1-9); not taken because 2:19 opens the envoy plans with a named third party (MEASURED above).""",
"Paraenetic application (conclusion drawn from the hymn) with an apostolic self-reference", "exhortation", P4, "medium",
f"""Inferential conclusion with vocative; obedience in presence and absence; fear and trembling; synergy of God's working and the readers' working; asyndetic command; blameless children amid a crooked and perverse generation, which reads as an allusion to Deut 32:5 (INFERRED; RP 2:15 has no word beginning leg-, gegrap-, eip-, which stand in RP Philippians at {vl(SAY)} only, so no verb of saying or writing introduces it, MEASURED); lights in the world; word of life; boast at the day of Christ (the phrase day of Christ at {vl(sorted(DAY_CHRIST))}, MEASURED); athletic and labour metaphor (run, labour in vain); libation and sacrifice metaphor (the stem leitourg- at {vl(LEITOURG)} in RP Philippians, MEASURED); reciprocal rejoicing (EXTRACTED for the words; the device labels are INFERRED).""")

# ================= W1-8  2:19-24 =================
emit(("2.19", "2.24"),
f"""Onset near: {q('2.19',0,7)} with the purpose {q('2.19',9,11)} (EXTRACTED; the stem Timothe- at {vl(TIMOTH)} only and the stem elpiz- at {vl(ELPIZ)} only in RP Philippians, MEASURED). Onset far: the reciprocal rejoicing {q('2.18',0,8)} with a full stop (EXTRACTED). Onset seam grade A (see W1-7). Inside: the commendation, {q('2.20',0,3)} and {q('2.22',0,4)} (EXTRACTED); the plan resumed with an inferential particle, {q('2.23',0,4)} (EXTRACTED). RP full stops in 2:19-24 stand at {vl(stops(RP,'2.19','2.24'))}, and RP ends 2:23 with a raised point (MEASURED). The form tacheos stands in RP Philippians at {vl(TACHEOS)} only, and the phrase en kyrio in 1:1-2:30 at {vl(EN_KYRIO_PART)} (MEASURED): the hope in the Lord to send Timothy soon at 2:19 and the trust in the Lord to come soon at 2:24 frame the row (EXTRACTED for the words; the frame is INFERRED). Close near: {q('2.24',0,8)}, {stop('2.24')} (EXTRACTED). Close far: {q('2.25',0,3)} (EXTRACTED): a second envoy named (the stem Epaphrodit- at {vl(EPAPHR)} only in RP Philippians, MEASURED). Close seam grade B: the frame closes with a full stop in both editions on the near face, and the far face names a new envoy; but the sending verb carries across (forms beginning pemps- or epemps- at {vl(PEMPS)} in RP Philippians, MEASURED), so the two faces are parallel commendations within one travel section (INFERRED).""",
[f"{W('2.19','2.24')} Paul hopes to send Timothy soon; Timothy's proven worth; Paul trusts he will come himself",
 f"{q('2.19',0,7)} [WARRANT-onset:near] hope to send Timothy soon",
 f"{q('2.18',0,8)} [WARRANT-onset:far] reciprocal rejoicing, full stop",
 f"{q('2.22',0,4)} Timothy's proven character, inside the row",
 f"{q('2.23',0,4)} the plan resumed, inside the row",
 f"{q('2.24',0,8)} [WARRANT-close:near] trust in the Lord to come soon, frame with 2:19, full stop",
 f"{q('2.25',0,3)} [WARRANT-close:far] second envoy named"],
f"""One row 2:19-30, the strategy's parent P05 whole, on the shared sending verb (MEASURED above) and the single travel topic (INFERRED). A serious rival. Not taken (MEASURED and INFERRED): each envoy has his own named onset (the stems Timothe- at 2:19 and Epaphrodit- at 2:25, MEASURED) and his own frame: the form tacheos at 2:19 and 2:24 only (MEASURED) here, and the stem thanat- at 2:27 and 2:30 in the next row (MEASURED, see W1-9); the plan in 2:19-24 is future (hope to send, will come), and the sending in 2:25-30 is the speaker's present decision about a man known to the readers (EXTRACTED for the words; the contrast is INFERRED). A reviewer could fairly keep the travel section as one row; that is why the confidence is medium.""",
"Epistolary travel plan with commendation of an envoy", "commendation", P5, "medium",
f"""Hope-to-send formula; purpose of mutual news; commendation (no one like-minded; all seek their own; proven worth; as a child with a father) (EXTRACTED for the words); the letter-string psych at {vl(hits(('ψυχ',),'2.19','2.24','in'))} in the row (MEASURED); the speaker's own coming (apostolic parousia) (INFERRED label). Witness pair at 2:21: the staged SBLGNT orders the Christ-name the other way under a critical sign (EXTRACTED: {s('2.21',8,9)}), inside the row.""")

# ================= W1-9  2:25-30 =================
emit(("2.25", "2.30"),
f"""Onset near: {q('2.25',0,3)} with {q('2.25',4,10)} and {q('2.25',11,18)} (EXTRACTED; the stem Epaphrodit- at {vl(EPAPHR)} only, MEASURED). Onset far: {q('2.24',0,8)} with a full stop (EXTRACTED). Onset seam grade B (see W1-8). Inside: the reason, {q('2.26',0,4)}; the illness, {q('2.27',0,4)}; the sending, {q('2.28',0,3)} (EXTRACTED); a command to receive him, {q('2.29',0,7)} (EXTRACTED; the form is the same in indicative and imperative, so no mood is claimed from the bytes; the writer reads an imperative, INFERRED). RP full stops in 2:25-30 stand at {vl(stops(RP,'2.25','2.30'))} (MEASURED). The stem thanat- stands at 2:27 and 2:30 in this row (places in RP Philippians {vl(THANAT)}, MEASURED), and the stem leitourg- at 2:25 and 2:30 (places {vl(LEITOURG)}, MEASURED): servant of my need at the head and service toward me at the close frame the row (EXTRACTED for the words; the frame is INFERRED). Close near: the ground {q('2.30',1,8)} and {q('2.30',12,20)}, {stop('2.30')} (EXTRACTED); the phrase mechri thanatou stands in RP Philippians at {vl(MECHRI_TH)} only (MEASURED; the echo of the hymn is INFERRED). Close far: {q('3.1',0,6)} (EXTRACTED): the phrase to loipon at {vl(TO_LOIPON)} in RP Philippians (MEASURED), with the vocative adelphoi (MEASURED, see W1-2). Close seam grade B: the commendation closes with a full stop in both editions; the far face opens with a transition formula and a vocative, but its command to rejoice takes up the joy words of 2:28-29 (forms beginning chara-, chare-, chair-, synchair- at {vl(JOY_28_3_1)} in 2:28-3:1, MEASURED), and whether to loipon here opens or closes is a known hard seam of the book (strategy); RP sets a second full stop inside 3:1 (MEASURED), which belongs to writer W2's part.""",
[f"{W('2.25','2.30')} Paul sends back Epaphroditus, who was sick near to death; receive him with joy and honour such men",
 f"{q('2.25',0,3)} [WARRANT-onset:near] second envoy named",
 f"{q('2.24',0,8)} [WARRANT-onset:far] close of the Timothy plan, full stop",
 f"{q('2.27',0,4)} the illness near to death, inside the row",
 f"{q('2.29',0,7)} command to receive him, inside the row",
 f"{q('2.30',1,8)} [WARRANT-close:near] near to death for the work of Christ",
 f"{q('2.30',12,20)} [WARRANT-close:near] service toward me, frame with 2:25, full stop",
 f"{q('3.1',0,6)} [WARRANT-close:far] transition formula with vocative and command to rejoice"],
f"""Carry the row on through the first sentence of 3:1, ending the travel section on the call to rejoice in the Lord (EXTRACTED, {q('3.1',0,6)}) that takes up the joy of 2:28-29 (MEASURED above). Not taken (MEASURED and INFERRED): a row cannot end inside 3:1 without a continuation flag (RP sets a full stop inside 3:1, MEASURED), and the second sentence of 3:1 ({q('3.1',7,10)}, EXTRACTED) is read as introducing the warning of 3:2 (INFERRED); 3:1 lies in writer W2's part, and the transition formula with vocative is read as an onset (INFERRED). Second rival: join to 2:19-24 (2:19-30 as one row), argued and declined under W1-8.""",
"Commendation of a returning envoy (epistolary travelogue)", "commendation", P5, "medium",
f"""Commendation with a triad of titles (brother, fellow worker, fellow soldier) and a pair (your apostle and minister of my need) (EXTRACTED for the words); longing and distress; illness near to death and God's mercy; sorrow upon sorrow; command to receive and honour; risk of life for the work of Christ (EXTRACTED). Witness pair at 2:26-27 and 2:30: the staged SBLGNT reads other forms or orders under critical signs (EXTRACTED, see the disclosures below), and ends 2:26 with a full stop where RP has a raised point (MEASURED); no seam of the row rests on them.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Phil\.(\d+)\.(\d+)-Phil\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(";")) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not SBL[b].endswith("."):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (2, 30)]
    if flat != want:
        sys.exit("spans do not tile 1:1-2:30 exactly once in order")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-2:30 in order; all closes end a WEB sentence and an RP full stop")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"])


if __name__ == "__main__":
    main()
