#!/usr/bin/env python3
"""Writer W1 build: Ephesians 1:1-3:21 (T738, lean process v1). Writer model claude-opus-5-5 (owner decision
2026-12-09 18:58 UTC); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by
word index (q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"Eph_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:Eph.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:Eph.{r} {sl(SBL, r, a, b)}"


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


def cnt(keys, a, b, mode="starts"):
    return len(hits(keys, a, b, mode))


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


B0, B1 = "1.1", "6.24"     # whole book
P0, P1_ = "1.1", "3.21"    # this part

# ---- search keys (accent-stripped; never written into a row) ----
YOU_PL = ("υμεισ", "υμων", "υμιν", "υμασ")
WE_PL = ("ημεισ", "ημων", "ημιν", "ημασ")
I_SG = ("εγω", "καγω", "μου", "μοι", "με", "εμοι", "εμε", "εμου")
WALK = ("περιπατ", "περιεπατ")

# ---- censuses, asserted ----
EULOG = hits(("ευλογ",), B0, B1); assert EULOG == [(1, 3)] * 3
EPAINON = hits(("επαινον",), B0, B1, "eq"); assert EPAINON == [(1, 6), (1, 12), (1, 14)]
EUCHAR = hits(("ευχαριστ",), B0, B1); assert EUCHAR == [(1, 16), (5, 4), (5, 20)]
PROSEUCH = hits(("προσευχ",), B0, B1); assert PROSEUCH == [(1, 16), (6, 18), (6, 18)]
I_BEFORE = hits(I_SG, "1.1", "1.14", "eq"); assert I_BEFORE == []
I_PART = hits(I_SG, P0, P1_, "eq")
assert I_PART[:2] == [(1, 15), (1, 16)] and hits(I_SG, "1.17", "2.22", "eq") == [] and I_PART[2] == (3, 1)
KAGO = hits(("καγω",), B0, B1, "eq"); assert KAGO == [(1, 15)]
EGO = hits(("εγω",), B0, B1, "eq"); assert EGO == [(3, 1), (4, 1), (5, 32)]
PAULOS = hits(("παυλοσ",), B0, B1, "eq"); assert PAULOS == [(1, 1), (3, 1)]
YOU_1_3_12 = hits(YOU_PL, "1.3", "1.12", "eq"); assert YOU_1_3_12 == []
YOU_1_13 = hits(YOU_PL, "1.13", "1.13", "eq"); assert YOU_1_13 == [(1, 13), (1, 13)]
WE_1_3_12 = cnt(WE_PL, "1.3", "1.12", "eq"); assert WE_1_3_12 == 9
assert hits(WE_PL, "1.14", "1.14", "eq") == [(1, 14)]
EN_HO = phrase("1.3", "1.14", ("εν", "ω")); assert EN_HO == [(1, 7), (1, 11), (1, 13), (1, 13)]
RAISED_1_3_13 = [k for k in rng("1.3", "1.13") if RP[k].endswith("·")]
assert RAISED_1_3_13 == [(1, 3), (1, 6), (1, 10), (1, 12)]
assert stops(RP, "1.3", "1.14") == [(1, 14)] and stops(SBL, "1.3", "1.14") == [(1, 14)]
assert stops(RP, "1.1", "1.2") == [(1, 2)] and stops(RP, "1.15", "1.23") == [(1, 23)] and stops(SBL, "1.15", "1.23") == [(1, 23)]
RAISED_1_15_22 = [k for k in rng("1.15", "1.22") if RP[k].endswith("·")]; assert RAISED_1_15_22 == [(1, 16), (1, 17), (1, 21)]
TIS = hits(("τισ", "τι"), "1.18", "1.19", "eq"); assert TIS == [(1, 18), (1, 18), (1, 19)]
NEKR = hits(("νεκρ",), B0, B1); assert NEKR == [(1, 20), (2, 1), (2, 5), (5, 14)]
EPOUR = hits(("επουρανι",), B0, B1)
assert EPOUR[:3] == [(1, 3), (1, 20), (2, 6)]
WALK_PART = hits(WALK, P0, P1_); assert WALK_PART == [(2, 2), (2, 10)]
WALK_BOOK = hits(WALK, B0, B1); assert WALK_BOOK[2] == (4, 1)
POTE = hits(("ποτε",), B0, B1, "eq"); assert POTE == [(2, 2), (2, 3), (2, 11), (2, 13), (5, 8), (5, 29)]
NYNI = hits(("νυνι",), B0, B1, "eq"); assert NYNI == [(2, 13)]
SESOSM = hits(("σεσωσμενοι",), B0, B1, "eq"); assert SESOSM == [(2, 5), (2, 8)]
assert stops(RP, "2.1", "2.10") == [(2, 9), (2, 10)] and stops(SBL, "2.1", "2.10") == [(2, 7), (2, 9), (2, 10)]
assert ends(RP, "2.7", "·") and ends(SBL, "2.7", ".")
ETHN = hits(("εθν",), B0, B1); assert ETHN[0] == (2, 11) and hits(("εθν",), "1.1", "2.10") == []
MAKRAN = hits(("μακραν",), B0, B1, "eq"); assert MAKRAN == [(2, 13), (2, 17)]
ENGYS = hits(("εγγυσ",), B0, B1, "eq"); assert ENGYS == [(2, 13), (2, 17)]
EIRHN = hits(("ειρην",), B0, B1); assert EIRHN == [(1, 2), (2, 14), (2, 15), (2, 17), (4, 3), (6, 15), (6, 23)]
AMPHOT = hits(("αμφοτερ",), B0, B1); assert AMPHOT == [(2, 14), (2, 16), (2, 18)]
OIK_11_22 = hits(("οικ",), "2.11", "2.22", "in"); assert OIK_11_22 == [(2, 19), (2, 19), (2, 20), (2, 21), (2, 22), (2, 22)]
assert hits(("οικ",), "2.11", "2.18", "in") == []
assert hits(("ειρην", "αμφοτερ", "μακραν", "εγγυσ"), "2.19", "2.22") == []
XENOI = hits(("ξενοι",), B0, B1, "eq"); assert XENOI == [(2, 12), (2, 19)]
ARA = hits(("αρα",), B0, B1, "eq"); assert ARA == [(2, 19)]
assert stops(RP, "2.11", "2.22") == [(2, 12), (2, 13), (2, 18), (2, 22)] and stops(SBL, "2.11", "2.22") == [(2, 12), (2, 13), (2, 18), (2, 22)]
assert not any(norm(w).startswith(("λεγ", "γεγραπ", "ειπ")) for w in RP[(2, 17)].split())
assert not any(norm(w).startswith(("λεγ", "γεγραπ", "ειπ")) for w in RP[(1, 22)].split())
assert RP[(3, 21)].count(".") == 2 and "." not in RP[(3, 20)]
TOUTOU_CHARIN = phrase(B0, B1, ("τουτου", "χαριν")); assert TOUTOU_CHARIN == [(3, 1), (3, 14)]
DESMIOS = hits(("δεσμιοσ",), B0, B1, "eq"); assert DESMIOS == [(3, 1), (4, 1)]
HYPER_HYMON = phrase(B0, B1, ("υπερ", "υμων")); assert HYPER_HYMON == [(1, 16), (3, 1), (3, 13)]
MYST = hits(("μυστηρι",), B0, B1); assert MYST == [(1, 9), (3, 3), (3, 4), (3, 9), (5, 32), (6, 19)]
DOTH = hits(("δοθ", "εδοθ"), B0, B1); assert DOTH == [(3, 2), (3, 7), (3, 8), (4, 7), (6, 19)]
assert stops(RP, "3.1", "3.13") == [(3, 7), (3, 12), (3, 13)] and stops(SBL, "3.1", "3.13") == [(3, 12), (3, 13)]
assert ends(RP, "3.1", ",") and ends(SBL, "3.1", "—") and ends(SBL, "3.7", "—") and "—" in SBL[(3, 8)]
DASH_SBL = [k for k in rng("3.1", "3.13") if "—" in SBL[k]]; assert DASH_SBL == [(3, 1), (3, 7), (3, 8)]
KAMPT = hits(("καμπτ",), B0, B1); assert KAMPT == [(3, 14)]
AIT = hits(("αιτ",), B0, B1); assert AIT == [(3, 13), (3, 20)]
HINA_14_19 = hits(("ινα",), "3.14", "3.19", "eq"); assert HINA_14_19 == [(3, 16), (3, 18), (3, 19)]
assert stops(RP, "3.14", "3.19") == [(3, 19)] and stops(SBL, "3.14", "3.19") == [(3, 19)]
PLEROM = hits(("πληρωμ",), B0, B1); assert PLEROM == [(1, 10), (1, 23), (3, 19), (4, 13)]
PATER_PATRIA = hits(("πατερα", "πατρια"), "3.14", "3.15", "eq"); assert PATER_PATRIA == [(3, 14), (3, 15)]
YOU_14_19 = hits(YOU_PL, "3.14", "3.19", "eq"); assert YOU_14_19 == [(3, 16), (3, 17)]
YOU_20_21 = hits(YOU_PL, "3.20", "3.21", "eq"); assert YOU_20_21 == []
WE_20_21 = hits(WE_PL, "3.20", "3.21", "eq"); assert WE_20_21 == [(3, 20)]
AMEN = hits(("αμην",), B0, B1, "eq"); assert AMEN == [(3, 21), (6, 24)]
DOX_PART = hits(("δοξ",), P0, P1_); assert DOX_PART == [(1, 6), (1, 12), (1, 14), (1, 17), (1, 18), (3, 13), (3, 16), (3, 21)]
assert stops(RP, "3.20", "3.21") == [(3, 21)]
assert norm(RP[(1, 11)].split()[0]) == "εν" and norm(RP[(1, 11)].split()[1]) == "αυτω"
assert norm(SBL[(1, 10)].split()[21]) == "εν" and norm(SBL[(1, 10)].split()[22]) == "αυτω"
assert norm(RP[(3, 18)].split()[0]) == "εν" and norm(RP[(3, 18)].split()[1]) == "αγαπη"
assert WEB[(3, 17)].rstrip().endswith("love,")
FIRST_STOP = next(k for k in KEYS if "." in RP[k]); assert FIRST_STOP == (1, 2)
for r, ch in (("1.1", "·"), ("1.16", "·"), ("2.12", "."), ("2.13", "."), ("2.18", "."), ("2.9", "."), ("2.10", ".")):
    ends(RP, r, ch)

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "Eph_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ EPHESIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
PARA_PART = sorted(k for k in PARA if k <= (3, 21))
assert PARA_PART == [(1, 1), (1, 3), (1, 15), (2, 1), (2, 11), (3, 1), (3, 14), (3, 20)], PARA_PART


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
    return f"rp:Eph.{r} {sl(RP, r, a, b)} against sbl:Eph.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters; 'stem X-' counts words"
              " beginning with that letter-string, 'form X' counts words equal to it, and 'letter-string X' counts words containing it;"
              " no morphology layer stands behind any count.")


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
              + (", ".join(f"Eph.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, Eph_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "Eph", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"Eph.{a}-Eph.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5"})


P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Blessing and thanksgiving-prayer, 1:3-23)"
P3 = "P03 (From death to life; Gentiles brought near, 2:1-22)"
P4 = "P04 (Paul's ministry and prayer, 3:1-21)"
W = lambda a, b: f"web:Eph.{a}-Eph.{b}"

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula {q('1.1',0,1)} and the source of the office, {q('1.1',4,6)} (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.1',7,12)} and {q('1.1',13,17)}, then the greeting {q('1.2',0,3)} (EXTRACTED). RP ends 1:1 with a raised point, and the first full stop of RP Ephesians stands at the end of 1:2 (MEASURED). Close near: the source of the greeting, {q('1.2',4,11)}, {stop('1.2')} (EXTRACTED). Close far: {q('1.3',0,4)}, a blessing formula with no connective particle, whose stem (eulog-) stands in RP Ephesians at {vl(EULOG)} only, three forms in that one verse (EXTRACTED and MEASURED); that the formula has no finite verb is the writer's parse (INFERRED). Close seam grade A: a completed greeting closed by a full stop in both editions on the near face, a fresh formula opening a new period on the far face (INFERRED from the EXTRACTED forms). The far face repeats the divine and Christ titles of 1:2 ({q('1.3',5,9)}); that is a catchword carried across a full stop, not a shared clause (INFERRED).""",
[f"{W('1.1','1.2')} sender, addressees, grace-and-peace greeting",
 f"{q('1.1',0,1)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',7,12)} addressees (variant site at the place name; see device notes)",
 f"{q('1.2',0,3)} greeting formula, inside the row",
 f"{q('1.2',4,11)} [WARRANT-close:near] source of the greeting, full stop",
 f"{q('1.3',0,4)} [WARRANT-close:far] blessing formula opens the eulogy"],
f"""Join the eulogy to the opening (1:1-14), as the Galatians prescript was kept with its doxology, on the titles carried from 1:2 into 1:3 (EXTRACTED above). Not taken (MEASURED and INFERRED): RP and the staged SBLGNT both set a full stop at the end of 1:2 (MEASURED), and 1:3 opens a new period that runs without a full stop to 1:14 (MEASURED, see W1-2); in Galatians the doxology was a relative clause hanging on the greeting, whereas here the blessing formula stands on its own with its own subject (INFERRED, the writer's parse). The repeated titles are a link between two forms, not one form.""",
"Pauline letter prescript (sender, addressees, greeting)", "prescript", P1, "high",
f"""Sender formula with the apostolic title and its divine source; addressees named twice (saints, faithful); grace-and-peace greeting with the paired divine source (EXTRACTED). The form Paulos stands in RP Ephesians at {vl(PAULOS)} only (MEASURED); no first-person singular pronoun form (ego, kago, mou, moi, me, emoi, eme, emou) stands in 1:1-1:14 (MEASURED: {len(I_BEFORE)}). Variant site named, not decided: at 1:1 the staged SBLGNT prints the place-phrase in square brackets inside a critical sign and also orders the Christ-name the other way under a sign (EXTRACTED: {s('1.1',2,3)}; {s('1.1',11,12)}); the strategy directs disclosure only, and no seam of this row rests on the place-phrase, which lies inside the row.""")

# ================= W1-2  1:3-14 =================
emit(("1.3", "1.14"),
f"""Onset near: the blessing formula {q('1.3',0,4)} and its participle with cognate noun, {q('1.3',10,15)} (EXTRACTED); the stem eulog- has {len(EULOG)} forms in RP Ephesians, all in 1:3 (MEASURED). Onset far: the greeting closed at {q('1.2',4,11)} with the first full stop of the book (EXTRACTED and MEASURED). Onset seam grade A. Inside: 1:3-14 is one period in the staged RP and in the staged SBLGNT: neither sets a full stop between the end of 1:2 and the end of 1:14 (MEASURED); RP divides it with raised points at the ends of {vl(RAISED_1_3_13)} (MEASURED), and WEB sets sentence ends inside it at {vl(web_ends('1.3','1.13'))} (MEASURED), which the row does not follow. The period is carried by participles and relatives: {q('1.4',0,1)}, {q('1.5',0,1)}, {q('1.7',0,2)}, {q('1.9',0,3)}, {q('1.11',2,5)}, {q('1.13',0,3)} (EXTRACTED; the two-word phrase en ho stands in 1:3-14 at {vl(EN_HO)}, {len(EN_HO)} times, MEASURED). A praise refrain recurs: {q('1.6',0,5)}, {q('1.12',4,7)}, {q('1.14',10,14)} (EXTRACTED); the form epainon stands in RP Ephesians at {vl(EPAINON)} only (MEASURED). Persons: first-person plural pronoun forms (hemeis, hemon, hemin, hemas) stand {WE_1_3_12} times in 1:3-12 and second-person plural pronoun forms (hymeis, hymon, hymin, hymas) not at all there ({len(YOU_1_3_12)}, MEASURED); the you enters at 1:13 (two forms, MEASURED) and the we returns in 1:14 (one form, MEASURED). Close near: the third refrain {q('1.14',10,14)}, {stop('1.14')} (EXTRACTED). Close far: {q('1.15',0,2)}, an inferential phrase with the first first-person singular pronoun form of the letter (the form kago stands in RP Ephesians at {vl(KAGO)} only; no first-person singular pronoun form stands in 1:1-14, MEASURED), followed by a report of thanksgiving, {q('1.16',0,2)} (EXTRACTED; the stem eucharist- stands in RP Ephesians at {vl(EUCHAR)}, MEASURED). Close seam grade A: the refrain and a full stop in both editions on the near face; a new speaker-centred speech act on the far face, tied back only by the phrase pointing to what precedes (INFERRED).""",
[f"{W('1.3','1.14')} blessed be God who chose, predestined, redeemed, made known the mystery, sealed with the Spirit",
 f"{q('1.3',0,4)} [WARRANT-onset:near] blessing formula",
 f"{q('1.2',4,11)} [WARRANT-onset:far] greeting closed with the first full stop of the book",
 f"{q('1.6',0,5)} first praise refrain, inside the row",
 f"{q('1.12',4,7)} second praise refrain, inside the row",
 f"{q('1.13',0,3)} relative turn to the readers, inside the period",
 f"{q('1.14',10,14)} [WARRANT-close:near] third praise refrain, full stop",
 f"{q('1.15',0,2)} [WARRANT-close:far] inferential phrase; first-person singular enters"],
f"""Cut at 1:12/1:13, giving a we-section (1:3-12) and a you-section (1:13-14): the pronoun forms change there (MEASURED above), WEB ends a sentence at the end of 1:12, and the second refrain stands at 1:12. Not taken (MEASURED and INFERRED): RP ends 1:12 with a raised point and sets no full stop before 1:14 (MEASURED), and 1:13 opens on a relative whose antecedent stands in 1:12 (INFERRED, the writer's parse of {q('1.13',0,1)}); the cut would divide one Greek sentence, and the refrain's third station at 1:14 shows the you-clause belongs to the same chain. Cuts at the other refrain or WEB stations (1:6/1:7, 1:10/1:11) fail on the same ground. Length is not a reason: the twelve verses are one period. Joining 1:15-23 (the strategy's parent P02 whole) is declined because the full stop at 1:14 stands in both editions and 1:15 begins a new speech act (EXTRACTED above).""",
"Epistolary eulogy (blessing of God) in one extended period with a praise refrain", "eulogy", P2, "high",
f"""Blessing formula with cognate participle and noun; chain of participles (chose, predestined, made known, foreordained) and relative clauses; threefold praise refrain; mystery of the will (the stem mysteri- at {vl(MYST)} in RP Ephesians, MEASURED); summing up of all things in heaven and on earth; seal and pledge of the Spirit (EXTRACTED). Verse division inside the row: the two words that open RP 1:11, {q('1.11',0,1)}, close SBLGNT 1:10 ({s('1.10',21,22)}) (EXTRACTED); no seam is near them. The staged SBLGNT ends 1:3 with a comma where RP has a raised point (EXTRACTED), inside the period.""")

# ================= W1-3  1:15-23 =================
emit(("1.15", "1.23"),
f"""Onset near: {q('1.15',0,3)}, the speaker entering in the first-person singular (MEASURED under W1-2), and the report {q('1.16',0,4)} with {q('1.16',8,11)} (EXTRACTED); the stem eucharist- stands in RP Ephesians at {vl(EUCHAR)} and the stem proseuch- at {vl(PROSEUCH)} (MEASURED), so the thanksgiving and the prayer vocabulary of the opening are both here. Onset far: the eulogy's third refrain {q('1.14',10,14)} with the full stop (EXTRACTED). Onset seam grade A. Inside: the content of the prayer, {q('1.17',0,2)} ... {q('1.17',12,14)}, then three indirect questions, {q('1.18',10,13)}, {q('1.18',17,20)}, {q('1.19',0,4)} (EXTRACTED; the forms tis and ti stand in 1:18-19 at {vl(TIS)}, three times, MEASURED). The third question's power is carried by a relative into what God worked in Christ, {q('1.20',0,4)}, raising and seating him, {q('1.20',5,9)} and {q('1.20',10,17)}, subjecting all things, {q('1.22',0,5)}, and giving him as head to the assembly (EXTRACTED). 1:15-23 is one period: RP sets no full stop from the end of 1:14 to the end of 1:23, and RP ends {vl(RAISED_1_15_22)} with raised points (MEASURED); the staged SBLGNT sets no full stop there either (MEASURED). WEB sets sentence ends inside the row at {vl(web_ends('1.15','1.22'))} (MEASURED), which the row does not follow. Close near: {q('1.23',0,12)}, {stop('1.23')} (EXTRACTED). Close far: {q('2.1',0,3)}, a fronted object with a participle, whose governing verb stands only in 2:5, {q('2.5',6,8)} (EXTRACTED for the words; the parse is INFERRED). Close seam grade B: a full stop in both editions and a new period on the far face, but the far face opens with a coordinating conjunction and carries words of the near face across the seam: the stem nekr- at {vl(NEKR)} in RP Ephesians (MEASURED), and the raising and seating of 1:20 answered by compound verbs in 2:6, {q('2.6',0,3)} (EXTRACTED; that 2:5-6 deliberately parallels 1:20 is INFERRED).""",
[f"{W('1.15','1.23')} thanksgiving and prayer for wisdom, hope, inheritance and power shown in Christ's resurrection and headship",
 f"{q('1.15',0,3)} [WARRANT-onset:near] inferential phrase; the speaker enters",
 f"{q('1.16',0,4)} [WARRANT-onset:near] thanksgiving report",
 f"{q('1.14',10,14)} [WARRANT-onset:far] third praise refrain, full stop",
 f"{q('1.20',0,4)} relative carries the prayer into the Christ-confession, inside the period",
 f"{q('1.23',0,12)} [WARRANT-close:near] the assembly as body and fullness, full stop",
 f"{q('2.1',0,3)} [WARRANT-close:far] fronted object opens a new period; verb deferred to 2:5"],
f"""Run the row on into 2:1-10 (1:15-2:10), on the catchwords across 1:23/2:1 (the stem nekr- at 1:20, 2:1, 2:5; the raising and seating of 1:20 taken up in 2:6: MEASURED and EXTRACTED above) and the coordinating conjunction that opens 2:1. A serious rival. Not taken (INFERRED from MEASURED punctuation): both editions close 1:23 with a full stop, and 2:1 begins a period of its own that does not close before 2:9 in RP (MEASURED, see W1-4); the near face is the end of a prayer report and the far face is a then-and-now account addressed to the readers' past, so the echoes are read as a parallel between two units rather than a clause running across the seam. The inner rival, a cut at 1:19/1:20 between prayer and Christ-confession, is refused because 1:20 opens on a relative, {q('1.20',0,1)} (EXTRACTED), whose antecedent the writer reads in 1:19 (INFERRED), inside one RP sentence (MEASURED above).""",
"Epistolary thanksgiving and intercession report expanding into a confession of Christ's exaltation", "thanksgiving_prayer_report", P2, "medium",
f"""Inferential opening; hearing of the readers' faith and love; unceasing thanksgiving; prayer for a spirit of wisdom and revelation; three indirect questions (hope, riches, power); four power words in 1:19 (the writer's count of the nouns of power, INFERRED); exaltation language: raised, seated at the right hand, far above every rule; all things subjected under his feet, which reads as an allusion to Ps 8 (INFERRED; RP 1:22 has no word beginning leg-, gegrap-, eip-, so no verb of saying or writing introduces it, MEASURED); head and body; fullness (the stem plerom- at {vl(PLEROM)} in RP Ephesians, MEASURED).""")

# ================= W1-4  2:1-10 =================
emit(("2.1", "2.10"),
f"""Onset near: {q('2.1',0,3)} and the former life, {q('2.2',0,3)} (EXTRACTED). Onset far: the prayer report closed at {q('1.23',0,12)} with a full stop (EXTRACTED). Onset seam grade B (see W1-3). Inside: the then, with the adverb pote in 2:2 and 2:3 (the form pote stands in RP Ephesians at {vl(POTE)}, MEASURED); the turn {q('2.4',0,2)}; the resumed participle {q('2.5',0,3)}, which takes up 2:1, and the main verb {q('2.5',6,8)} (EXTRACTED for the words; that 2:5 resumes the object of 2:1 is the writer's parse, INFERRED); a parenthesis between hyphen marks in the staged RP, {q('2.5',9,11)}, taken up again as a ground in {q('2.8',0,4)} (EXTRACTED; the form sesosmenoi stands in RP Ephesians at {vl(SESOSM)} only, MEASURED). RP sets no full stop from the end of 1:23 to the end of 2:9; full stops in 2:1-10 stand at {vl(stops(RP,'2.1','2.10'))} (MEASURED). 2:10 is a new sentence in RP but is joined by a grounding particle, {q('2.10',0,3)} (EXTRACTED). Close near: {q('2.10',15,18)}, {stop('2.10')} (EXTRACTED). The walk stem frames the row: forms beginning peripat- or periepat- stand in 1:1-3:21 at {vl(WALK_PART)} only (MEASURED), {q('2.2',2,3)} at the head and {q('2.10',15,18)} at the close (EXTRACTED; the frame of once-walked against walk-in-good-works is INFERRED). Close far: {q('2.11',0,1)}, an inferential conjunction with a verb of remembering, and the readers named as nations, {q('2.11',3,6)} (EXTRACTED); forms beginning ethn- first stand in RP Ephesians at 2:11 (none in 1:1-2:10, MEASURED). The form of the verb is the same in indicative and imperative, so no mood is claimed (INFERRED). Close seam grade B: a full stop and a closed frame on the near face; on the far face a new topic and a new identification of the readers, but opened by an inferential conjunction that ties it back (INFERRED).""",
[f"{W('2.1','2.10')} dead in trespasses, made alive with Christ, saved by grace through faith, created for good works",
 f"{q('2.1',0,3)} [WARRANT-onset:near] fronted object opens the period",
 f"{q('1.23',0,12)} [WARRANT-onset:far] close of the prayer report",
 f"{q('2.4',0,2)} the turn, inside the row",
 f"{q('2.5',6,8)} main verb of the period, inside the row",
 f"{q('2.8',0,4)} parenthesis of 2:5 taken up as a ground, inside the row",
 f"{q('2.10',15,18)} [WARRANT-close:near] walk stem closes the frame, full stop",
 f"{q('2.11',0,1)} [WARRANT-close:far] inferential conjunction with verb of remembering",
 f"{q('2.11',3,6)} [WARRANT-close:far] readers named as nations; ethn- forms begin here"],
f"""Cut at 2:7/2:8, giving the act of God (2:1-7) and its ground in grace (2:8-10). The staged SBLGNT sets a full stop at the end of 2:7 (EXTRACTED; disclosed, not used as a reason). Not taken (MEASURED and INFERRED): RP ends 2:7 with a raised point and sets no full stop before 2:9 (MEASURED), and 2:8 opens with an article and a grounding particle and then repeats the three words of the parenthesis of 2:5 (EXTRACTED above), so 2:8-10 explains the period it follows (INFERRED). Smaller rivals: a cut at 2:3/2:4 divides the fronted object of 2:1 from its verb in 2:5 (INFERRED), inside one RP sentence; a cut at 2:9/2:10 on the RP full stop would leave 2:10 to open the next row on a grounding particle that looks back, and would split the walk-stem pair of 2:2 and 2:10 (places MEASURED above; the frame it makes is INFERRED).""",
"Then-and-now soteriological account (from death to life by grace)", "argument_step", P3, "medium",
f"""Then-and-now schema; three former masters (age of this world, ruler of the power of the air, spirit now at work) (EXTRACTED for the phrases; grouping them as three is INFERRED); compound with-verbs made alive with, raised with, seated with (EXTRACTED); parenthesis repeated as a thesis; not-from-you, not-from-works antithesis; purpose clause against boasting; new-creation language (EXTRACTED). The stem nekr- stands at 2:1 and 2:5 in the row (MEASURED, see W1-3). Witness pair: the staged SBLGNT sets the parentheses of 2:5 with long dashes where RP has hyphens (EXTRACTED), and has a full stop at 2:7 where RP has a raised point (EXTRACTED and MEASURED above).""")

# ================= W1-5  2:11-18 =================
emit(("2.11", "2.18"),
f"""Onset near: {q('2.11',0,6)}, with the labels {q('2.11',9,11)} and {q('2.11',13,15)} (EXTRACTED). Onset far: the walk frame closed at {q('2.10',15,18)} with a full stop (EXTRACTED). Onset seam grade B (see W1-4). Inside: the then, {q('2.12',0,7)}, closed by a full stop at the end of 2:12 (EXTRACTED and MEASURED); the now, {q('2.13',0,1)}, with {q('2.13',6,9)} (EXTRACTED; the form nyni stands in RP Ephesians at {vl(NYNI)} only, MEASURED). 2:14 grounds the now: {q('2.14',0,5)} (EXTRACTED), and 2:14-18 unfold how: the dividing wall broken, the two made one new man, both reconciled in one body, peace announced (EXTRACTED for the words of 2:14-17). Vocabulary bound to this row: the stem eirhn- stands in 2:11-18 at {vl(hits(('ειρην',),'2.11','2.18'))} (MEASURED); the stem amphoter- at {vl(AMPHOT)}, its only places in RP Ephesians (MEASURED); the forms makran and engys each at 2:13 and 2:17 only in RP Ephesians (MEASURED), so the far-and-near pair frames 2:13-17 (INFERRED). None of these four stand in 2:19-22 (MEASURED: 0). Close near: {q('2.18',0,7)} with {q('2.18',8,13)}, {stop('2.18')} (EXTRACTED). Close far: {q('2.19',0,1)}, an inferential pair (the form ara stands in RP Ephesians at {vl(ARA)} only, MEASURED), with {q('2.19',2,6)} (EXTRACTED). Close seam grade B: a full stop in both editions, and on the far face a drawn conclusion that brings a new image group (see W1-6); but the conclusion is drawn from this row and reverses its word for strangers (the form xenoi at {vl(XENOI)} only, MEASURED), so the faces are tied in sense (INFERRED).""",
[f"{W('2.11','2.18')} once Gentiles far off, now brought near; Christ our peace makes both one and gives access to the Father",
 f"{q('2.11',0,6)} [WARRANT-onset:near] inferential conjunction, remembering, readers named as nations, once",
 f"{q('2.10',15,18)} [WARRANT-onset:far] walk frame closed, full stop",
 f"{q('2.13',0,1)} the now of the then-and-now, inside the row",
 f"{q('2.14',0,5)} grounding sentence opens the peace section, inside the row",
 f"{q('2.17',2,9)} far-and-near pair returns, inside the row",
 f"{q('2.18',0,7)} [WARRANT-close:near] access of both to the Father, full stop",
 f"{q('2.19',0,1)} [WARRANT-close:far] inferential pair draws the conclusion"],
f"""Keep 2:11-22 as one row, as the strategy's orientation sets P03's second unit: 2:19 opens on an inferential pair that concludes from 2:11-18, and reverses the strangers of 2:12 (the form xenoi at 2:12 and 2:19 only, MEASURED), so the conclusion answers the then of 2:11-12 across the whole. A serious rival. Not taken (MEASURED and INFERRED): the conclusion carries an image group of its own that this row lacks (words containing the letter-string oik stand in 2:11-22 at {vl(OIK_11_22)}, six words, and none in 2:11-18, MEASURED), while the peace, both, far and near words are bound to 2:11-18 and absent from 2:19-22 (MEASURED above); the drawn conclusion is a distinct argument step with its own image (household and temple). A reviewer who weighs the strangers inclusio above the image groups could fairly merge the two rows. Second rival: a cut at 2:13/2:14 on the full stop, giving then-and-now (2:11-13) and Christ our peace (2:14-18); not taken because 2:14 opens with a grounding particle (EXTRACTED: {q('2.14',0,1)}), read as giving the ground of 2:13 (INFERRED), and the far-and-near pair of 2:13 returns only at 2:17 (MEASURED).""",
"Then-and-now argument with a Christological exposition of reconciliation (peace between the two)", "argument_step", P3, "medium",
f"""Remember-formula with then-and-now contrast (the form pote at 2:11 and 2:13 in the row, MEASURED); circumcision and uncircumcision as labels made in the flesh; five privations in 2:12 (the writer's count, INFERRED); far and near pair (EXTRACTED); peace announced to far and near at 2:17, which reads as an allusion to Isa 57:19 (INFERRED; RP 2:17 has no word beginning leg-, gegrap-, eip-, so no verb of saying or writing introduces it, MEASURED); dividing wall, enmity, law of commandments in decrees, one new man, one body, one Spirit, access to the Father (EXTRACTED). RP sets a raised point inside 2:15, after the participle of abolishing (EXTRACTED), inside the row.""")

# ================= W1-6  2:19-22 =================
emit(("2.19", "2.22"),
f"""Onset near: {q('2.19',0,6)}, with the counter-statement {q('2.19',7,14)} (EXTRACTED). Onset far: the access of both to the Father, {q('2.18',8,13)}, with a full stop (EXTRACTED). Onset seam grade B (see W1-5). Inside: the household and building image in six words containing the letter-string oik, all in 2:19-22 within 2:11-22 (MEASURED): {q('2.20',0,0)} on a foundation, with {q('2.20',8,9)}, then two relatives, {q('2.21',0,3)} and {q('2.22',0,4)} (EXTRACTED). Close near: {q('2.22',5,10)}, {stop('2.22')} (EXTRACTED). Close far: {q('3.1',0,5)} (EXTRACTED): the phrase touto charin stands in RP Ephesians at {vl(TOUTOU_CHARIN)} only, the form ego at {vl(EGO)}, the form Paulos at {vl(PAULOS)}, and no first-person singular pronoun form stands between 1:17 and 2:22 (MEASURED), so the far face names the speaker for the first time since the prescript (INFERRED from the MEASURED census). Close seam grade A: a full stop in both editions and a completed image on the near face; on the far face the speaker named, opening a new period. The phrase of 3:1 points back to what precedes (INFERRED), a link in sense across the full stop, not a shared clause.""",
[f"{W('2.19','2.22')} no longer strangers but fellow citizens and household of God, built into a holy temple",
 f"{q('2.19',0,6)} [WARRANT-onset:near] inferential pair; strangers no longer",
 f"{q('2.18',8,13)} [WARRANT-onset:far] close of the peace section, full stop",
 f"{q('2.21',0,3)} building image, inside the row",
 f"{q('2.22',5,10)} [WARRANT-close:near] dwelling place of God in the Spirit, full stop",
 f"{q('3.1',0,5)} [WARRANT-close:far] the speaker names himself; resumptive phrase"],
f"""Merge with 2:11-18 into one row (2:11-22) on the inferential pair and the strangers inclusio; argued and declined under W1-5 (MEASURED image groups; INFERRED weighing). The other rival, attaching 3:1 to this row as its conclusion on the backward-pointing phrase, is refused: 3:1 opens a period that runs on to 3:7 in RP (MEASURED: RP ends 3:1 with a comma), so 3:1 cannot close a row (INFERRED).""",
"Concluding argument step with household and temple imagery", "argument_conclusion", P3, "medium",
f"""Inferential conclusion; political and household metaphor (fellow citizens, household of God); building metaphor (foundation of apostles and prophets, cornerstone, building fitted together, holy temple, dwelling place) (EXTRACTED).""")

# ================= W1-7  3:1-13 =================
emit(("3.1", "3.13"),
f"""Onset near: {q('3.1',0,8)} with {q('3.1',9,12)} (EXTRACTED); see W1-6 for the MEASURED census of the phrase, the name and the pronoun. RP ends 3:1 with a comma and the next verse turns aside with {q('3.2',0,1)} (EXTRACTED); that 3:1 has no finite verb of its own and is broken off is the writer's parse (INFERRED). Onset far: {q('2.22',5,10)} with a full stop (EXTRACTED). Onset seam grade A. Inside: the stewardship of grace given to the speaker, {q('3.2',2,10)}; the mystery made known by revelation, {q('3.3',0,6)}; its content, {q('3.6',0,7)} (EXTRACTED; the stem mysteri- stands in the row at {vl(hits(('μυστηρι',),'3.1','3.13'))}, MEASURED). RP sets full stops in 3:1-13 at {vl(stops(RP,'3.1','3.13'))} (MEASURED). The grace-given words bind 3:2-8: forms beginning doth- or edoth- stand in RP Ephesians at {vl(DOTH)} (MEASURED), and 3:8 takes up 3:7, {q('3.7',10,12)}, with {q('3.8',0,8)} (EXTRACTED; that the demonstrative points back to the grace of 3:7 is INFERRED). The purpose of the ministry follows, {q('3.10',0,2)} (EXTRACTED), and the access of 3:12. Close near: {q('3.13',0,1)} and {q('3.13',6,13)}, {stop('3.13')} (EXTRACTED). The two-word phrase hyper hymon stands in RP Ephesians at {vl(HYPER_HYMON)} (MEASURED): the speaker as prisoner for the readers at 3:1 and his afflictions for the readers at 3:13 frame the row (INFERRED). Close far: {q('3.14',0,4)} (EXTRACTED): the phrase of 3:1 returns (its only two places, MEASURED) with a finite verb of prayer posture (the stem kampt- at {vl(KAMPT)} only, MEASURED). Close seam grade A: the frame closes with a full stop in both editions on the near face; on the far face the resumptive phrase reopens what 3:1 began, now in a new sentence (INFERRED).""",
[f"{W('3.1','3.13')} Paul the prisoner; the stewardship of grace and the mystery revealed: the Gentiles fellow heirs; do not lose heart",
 f"{q('3.1',0,8)} [WARRANT-onset:near] resumptive phrase; the speaker named",
 f"{q('2.22',5,10)} [WARRANT-onset:far] close of the temple image, full stop",
 f"{q('3.2',0,1)} the turn aside, inside the row",
 f"{q('3.6',0,7)} content of the mystery, inside the row",
 f"{q('3.8',0,8)} the grace given taken up again, inside the row",
 f"{q('3.13',6,13)} [WARRANT-close:near] afflictions for you, frame with 3:1, full stop",
 f"{q('3.14',0,4)} [WARRANT-close:far] resumptive phrase with verb of prayer"],
f"""Cut at 3:7/3:8 on the RP full stop, giving the mystery and the speaker's commission (3:1-7) and the purpose of his ministry (3:8-13). A serious rival on the primary text. Not taken (INFERRED from EXTRACTED and MEASURED evidence): 3:8 opens by taking up the grace given in 3:7 with a pointing demonstrative, the grace-given forms run 3:2, 3:7, 3:8 (MEASURED), and the prisoner-for-you of 3:1 is answered by the afflictions-for-you of 3:13 (the phrase hyper hymon at 1:16, 3:1, 3:13 only, MEASURED; the answering is INFERRED), so the cut would open a row on a pronoun whose referent is in the row before. Disclosed, not used as a reason: the staged SBLGNT sets no full stop at 3:7, closing 3:1, 3:7 and part of 3:8 with long dashes (EXTRACTED: {s('3.8',0,8)}). Second rival: one row 3:1-19, since the period begun at 3:1 is taken up at 3:14 by the same phrase (INFERRED). Not taken: the resumption is a new sentence in both editions (full stops at 3:12 and 3:13 in each, MEASURED), and the digression is complete in itself, with its frame; a merged row would hide the resumption device rather than show it. Third rival: 3:13 with the prayer (the stem ait- at {vl(AIT)}, MEASURED); not taken because of the hyper-hymon frame with 3:1 (places MEASURED above; the frame is INFERRED).""",
"Autobiographical digression on the apostle's stewardship of the revealed mystery (anacoluthon at 3:1)", "digression", P4, "medium",
f"""Anacoluthon (3:1 broken off and taken up at 3:14, INFERRED); self-designation as prisoner; stewardship (the stem oikonom- at {vl(hits(('οικονομ',),B0,B1))} in RP Ephesians, MEASURED); revelation of the mystery hidden from ages, now revealed to apostles and prophets; triad of syn-compounds for the nations in 3:6 (fellow heirs, fellow body, fellow sharers) (EXTRACTED); self-abasing superlative in 3:8; manifold wisdom made known to rulers and authorities through the assembly; boldness and access (EXTRACTED). Witness pair: at 3:1 the staged SBLGNT ends the verse with a long dash ({s('3.1',9,12)}, EXTRACTED), marking the break; at 3:3 it reads another verb form under a sign, which the writer reads as passive (INFERRED; see the disclosure below). Long dashes in the staged SBLGNT within 3:1-13 stand at {vl(DASH_SBL)} (MEASURED).""")

# ================= W1-8  3:14-19 =================
emit(("3.14", "3.19"),
f"""Onset near: {q('3.14',0,8)} (EXTRACTED), the resumptive phrase with a verb of prayer posture (see W1-7 for the MEASURED census). Onset far: {q('3.13',6,13)} with a full stop (EXTRACTED). Onset seam grade A. Inside: the Father named and the family named from him, {q('3.15',0,3)} (EXTRACTED; the forms patera and patria stand at 3:14 and 3:15, MEASURED; the wordplay is INFERRED); the petitions, {q('3.16',0,2)}, {q('3.17',0,2)}, {q('3.18',5,7)}, {q('3.19',0,1)} (EXTRACTED); the form hina stands in 3:14-19 at {vl(HINA_14_19)} (MEASURED). RP sets no full stop in 3:14-18 and one at the end of 3:19 (MEASURED); the staged SBLGNT likewise (MEASURED). Second-person plural pronoun forms stand in the row at {vl(YOU_14_19)} (MEASURED), and the prayer is for the readers. Close near: {q('3.19',9,16)}, {stop('3.19')} (EXTRACTED; the stem plerom- at {vl(PLEROM)} in RP Ephesians, MEASURED). Close far: {q('3.20',0,2)}, a dative participial phrase whose predicate comes only in 3:21, {q('3.21',0,2)} (EXTRACTED for the words; the parse is INFERRED), the form of a doxology. Close seam grade B: a full stop in both editions and a change of form on the far face; but the far face opens with a particle that connects, and a doxology commonly closes the prayer it follows (INFERRED), so the faces are tied in sense.""",
[f"{W('3.14','3.19')} prayer to the Father for strength, indwelling, comprehension of the love of Christ, fullness",
 f"{q('3.14',0,4)} [WARRANT-onset:near] resumptive phrase with verb of prayer posture",
 f"{q('3.13',6,13)} [WARRANT-onset:far] close of the digression, full stop",
 f"{q('3.16',0,2)} first petition, inside the row",
 f"{q('3.19',9,16)} [WARRANT-close:near] filled to all the fullness of God, full stop",
 f"{q('3.20',0,2)} [WARRANT-close:far] doxology opens"],
f"""Keep the doxology with the prayer as one row (3:14-21): it opens with a connecting particle and speaks of asking (EXTRACTED: {q('3.20',8,9)}), which a reader can take as pointing to the prayer just made (INFERRED; the stem ait- stands in RP Ephesians at {vl(AIT)} only, so the prayer of 3:14-19 does not itself use it, MEASURED). A serious rival. Not taken (MEASURED and INFERRED): the row's persons change at the seam: second-person plural pronoun forms stand at 3:16 and 3:17 in the prayer and nowhere in 3:20-21 ({len(YOU_20_21)}, MEASURED), while a first-person plural pronoun form stands at 3:20 (MEASURED); the doxology has a form of its own, ascription with its amen (the form amen at {vl(AMEN)} only in RP Ephesians, MEASURED), and its scope reaches past this prayer to all generations (INFERRED). A reviewer who reads the doxology as the prayer's own close could fairly merge the two rows.""",
"Intercessory prayer report", "prayer_report", P4, "high",
f"""Prayer posture (bowing the knees); Father and family wordplay; purpose clauses (strengthened, Christ dwelling, rooted and grounded, able to grasp); four dimensions, breadth, length, depth, height; love surpassing knowledge; fullness of God (EXTRACTED). Verse division inside the row: RP opens 3:18 with {q('3.18',0,1)} and WEB ends 3:17 with 'rooted and grounded in love,' (EXTRACTED), and the staged SBLGNT closes 3:17 with the love-phrase and both participles ({s('3.17',10,14)}) (EXTRACTED); no seam is near. The staged SBLGNT orders the last two dimensions the other way under a sign at 3:18 (bare location).""")

# ================= W1-9  3:20-21 =================
emit(("3.20", "3.21"),
f"""Onset near: {q('3.20',0,2)} with the measure of the power, {q('3.20',3,7)} and {q('3.20',12,18)} (EXTRACTED). Onset far: the prayer closed at {q('3.19',9,16)} with a full stop (EXTRACTED). Onset seam grade B (see W1-8). Inside: the ascription {q('3.21',0,5)}, its sphere {q('3.21',6,8)}, its duration {q('3.21',9,16)} (EXTRACTED). RP sets {RP[(3,21)].count('.')} full stops in the row, both in 3:21, after the ascription and after the amen, and none in 3:20 (MEASURED). Close near: {q('3.21',17,17)}, with the full stop (EXTRACTED; the form amen stands in RP Ephesians at {vl(AMEN)} only, MEASURED). Close far, outside this part: {q('4.1',0,3)} with {q('4.1',4,9)} (EXTRACTED): an exhortation formula with an inferential particle and the readers as object, the form desmios at {vl(DESMIOS)} only in RP Ephesians, and the walk stem returning (forms beginning peripat- or periepat- stand at {vl(WALK_PART)} in 1:1-3:21 and next at 4:1, MEASURED). Close seam grade A: an amen with a full stop on the near face; on the far face a new speech act, appeal, opening a new period.""",
[f"{W('3.20','3.21')} to him who is able, glory in the assembly and in Christ Jesus for ever, amen",
 f"{q('3.20',0,2)} [WARRANT-onset:near] doxology opens",
 f"{q('3.19',9,16)} [WARRANT-onset:far] close of the prayer, full stop",
 f"{q('3.21',0,2)} ascription, inside the row",
 f"{q('3.21',17,17)} [WARRANT-close:near] amen, full stop",
 f"{q('4.1',0,3)} [WARRANT-close:far] exhortation formula with inferential particle (outside this part)"],
f"""Join the doxology to the prayer (3:14-21); argued and declined under W1-8 (MEASURED person change; INFERRED weighing of form). No rival on the far side: the amen and the appeal formula of 4:1 leave no reading that runs the doxology on into 4:1-16 (INFERRED from the EXTRACTED forms).""",
"Doxology with amen", "doxology", P4, "medium",
f"""Ascription of glory to the one able to do beyond all asking; double hyper with an intensive compound in 3:20 (EXTRACTED; the staged SBLGNT writes the compound as one word, see the disclosure below); in the assembly and in Christ Jesus; to all generations of the age of ages; amen (EXTRACTED). The stem dox- in 1:1-3:21 stands at {vl(DOX_PART)} (MEASURED). The staged SBLGNT ends the ascription with a raised point and writes the amen in lower case (EXTRACTED: {s('3.21',17,18)}), and it reads a conjunction under a sign before the Christ-phrase quoted above (EXTRACTED: {s('3.21',5,9)}); no seam rests on it.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"Eph\.(\d+)\.(\d+)-Eph\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not RP[b].endswith(".") and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop")
        if not SBL[b].endswith("."):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 21)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:21 exactly once in order")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:21 in order; all closes end a WEB sentence and an RP full stop")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"])


if __name__ == "__main__":
    main()
