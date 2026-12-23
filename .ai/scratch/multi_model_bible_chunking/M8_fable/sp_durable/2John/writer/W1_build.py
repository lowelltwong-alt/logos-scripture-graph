#!/usr/bin/env python3
"""Writer W1 build: 2 John 1-13 (T751, lean process v1, one writer part). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index (q = RP,
s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from the
exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/2Pet/writer/W1_build.py."""
BOOK = "2John"
NV = 13          # one chapter, refs 2John.1.N
ZONE = {}        # no numbering zone (MEASURED, verse_check.json): every RP verse has the same SBLGNT verse
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"{BOOK}_{name}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = t
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
SKEYS = sorted(SBL)
assert KEYS == sorted(WEB)
assert all(c == 1 for c, v in KEYS) and KEYS == [(1, v) for v in range(1, NV + 1)], KEYS
# SBLGNT verses standing where each RP verse stands (a numbering zone maps one RP verse to more than one SBLGNT verse)
SMAP = {k: ZONE.get(k, [k]) for k in KEYS}
assert sorted(x for k in KEYS for x in SMAP[k]) == SKEYS, SKEYS
SIGNS = "⸀⸁⸂⸃⸄⸅"
PUNCT = ",.;·:-·—"
QM = ";"   # the staged texts carry the Greek question mark as U+003B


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
    USED.append((r, a, b)); return f"rp:{BOOK}.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:{BOOK}.{r} {sl(SBL, r, a, b)}"


def rng(a, b):
    return [k for k in KEYS if key(a) <= k <= key(b)]


def hits(keys, a, b, mode="starts", wit=None):
    """hits in RP verses a..b; with wit=SBL the SBLGNT verses standing where RP a..b stand are searched (numbering zone mapped)"""
    wit = wit or RP
    out = []
    for k in rng(a, b):
        for kk in (SMAP[k] if wit is SBL else [k]):
            for w in wit[kk].split():
                n = norm(w)
                if any((mode == "starts" and n.startswith(x)) or (mode == "eq" and n == x) for x in keys):
                    out.append(kk)
    return out


def phrase(a, b, seq, wit=None):
    wit = wit or RP
    out = []
    for k in rng(a, b):
        for kk in (SMAP[k] if wit is SBL else [k]):
            n = [norm(w) for w in wit[kk].split()]
            for i in range(len(n) - len(seq) + 1):
                if all(n[i + j] == seq[j] for j in range(len(seq))): out.append(kk)
    return out


def vl(ks):
    """places in verse order; a verse with more than one hit carries its count, e.g. 1:9 (2)"""
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in seen.items()) if seen else "none"


def stop(r):
    last = SMAP[key(r)][-1]
    assert RP[key(r)].endswith(".") and SBL[last].endswith("."), r
    if last != key(r):
        return f"with the full stop in RP (and in the staged SBLGNT at the end of its {last[0]}:{last[1]}, its numbering of the second half of RP {r.replace('.', ':')})"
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


TL = dict(zip("αβγδεζηθικλμνξοπρστυφχψω", ["a", "b", "g", "d", "e", "z", "ē", "th", "i", "k", "l", "m", "n", "x", "o", "p", "r", "s", "t", "u", "ph", "ch", "ps", "ō"]))


def tl(k):
    return "".join(TL[c] for c in k)


def lab(keys, mode="starts"):
    """label generated from the exact key(s) searched"""
    if mode == "eq":
        return ("form " if len(keys) == 1 else "forms ") + ", ".join(tl(k) for k in keys)
    return ("stem " if len(keys) == 1 else "keys ") + ", ".join(tl(k) + "-" for k in keys)


def st(keys):
    """verb agreeing with the label: one key or form stands, several stand"""
    return "stands" if len(keys) == 1 else "stand"


def plab(seq):
    return "phrase " + " ".join(tl(k) for k in seq)


# ---- WEB paragraph starts (a mark recorded at a paragraph's FIRST verse; MID = a mark inside a verse) ----
PARA = set(); MID = set(); flag = False; last_v = None
for line in (SRC / f"{BOOK}_web_paras.txt").read_text(encoding="utf-8").splitlines():
    if re.match(r"=+ .* (\d+) =+", line): continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m: last_v = int(m.group(1))
    if m and flag: PARA.add((1, last_v)); flag = False
    elif flag and line.strip(): MID.add((1, last_v)); flag = False
assert flag is False
PARA_ALL = sorted(PARA); MID_ALL = sorted(MID)


def sbl_tokens(k):
    return [(kk, i, w) for kk in SMAP[k] for i, w in enumerate(SBL[kk].split())]


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical, sign-free and in the same verse number."""
    k = key(r)
    rw = RP[k].split(); rn = [norm(w) for w in rw]; want = rn[a:b + 1]
    toks = sbl_tokens(k); tn = [norm(t[2]) for t in toks]
    hit = None
    for i in range(len(tn) - len(want) + 1):
        if tn[i:i + len(want)] == want: hit = (i, i + len(want) - 1); break
    if hit:
        lo, hi = hit
    else:
        mp = {}
        for blk in difflib.SequenceMatcher(None, rn, tn, autojunk=False).get_matching_blocks():
            for i in range(blk.size): mp[blk.a + i] = blk.b + i
        if not any(i in mp for i in range(a, b + 1)):
            # no quoted word aligns: say whether the words stand anywhere in the staged SBLGNT book
            book = any(all(any(norm(w) == x for w in SBL[kk].split()) for x in want) for kk in SKEYS)
            return (f"rp:{BOOK}.{r} {sl(RP, r, a, b)} against sbl:{BOOK}.{k[0]}.{k[1]}, where the staged SBLGNT has no such words at this place"
                    + ("" if book else " nor anywhere in the book"))
        if a in mp: lo = mp[a]
        else:
            before = [i for i in mp if i < a]; lo = mp[max(before)] + 1 if before else 0
        if b in mp: hi = mp[b]
        else:
            after = [i for i in mp if i > b]; hi = mp[min(after)] - 1 if after else len(toks) - 1
        lo = min(lo, len(toks) - 1); hi = max(hi, lo)
    J = lambda: " ".join(t[2] for t in toks[lo:hi + 1])
    while "⸃" in J().split("⸂")[0] and lo > 0: lo -= 1
    while J().count("⸂") > J().count("⸃") and hi < len(toks) - 1: hi += 1
    # a sign span opened in the verse before closes in this verse: carry the quotation's place to that close
    seen_open, carried = False, ""
    for i, t in enumerate(toks):
        if "⸂" in t[2]: seen_open = True
        if "⸃" in t[2] and not seen_open:
            if lo <= i and hi < i:
                hi = i
            if lo <= i:
                carried = " (the sign's span opens in the verse before)"
            break
    span = toks[lo:hi + 1]
    if " ".join(t[2] for t in span).count("⸂") > " ".join(t[2] for t in span).count("⸃"):
        carried += " (the sign's span runs on into the next verse)"
    crosses = any(t[0] != k for t in span)
    if hit and not crosses and not carried and not any(c in J() for c in SIGNS):
        return None
    parts = []
    for kk in [x for x in SMAP[k] if any(t[0] == x for t in span)]:
        text = " ".join(t[2] for t in span if t[0] == kk).rstrip(PUNCT)
        assert text in SBL[kk], (r, kk, text)
        note = "" if kk == k else f" (SBLGNT's verse {kk[0]}:{kk[1]}, its numbering of the second half of WEB/RP {k[0]}:{k[1]})"
        parts.append(f"sbl:{BOOK}.{kk[0]}.{kk[1]} {text}{note}")
    return f"rp:{BOOK}.{r} {sl(RP, r, a, b)} against " + " + ".join(parts) + carried


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters generated from the search key itself (eta ē, omega ō, theta th, phi ph, chi ch, psi ps); 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a verse with more than one hit"
              f" carries its count in brackets, e.g. 1:9 (2); WEB word counts are whitespace tokens of {BOOK}_web.txt; no morphology layer stands"
              " behind any count, and person, case or mood read from an ending, and every antecedent of a pronoun or relative, is the writer's reading (INFERRED).")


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
    assert "@CONF@" in devices and conf in ("high", "medium", "medium_low", "low")
    devices = devices.replace("@CONF@", conf)
    notes = devices.strip() + f" WEB words in the span: {web_words(a, b)} (MEASURED)." + COUNT_NOTE
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row "
                  "(given wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, are not contiguous, carry a critical sign, or stand under another verse number): "
                  + "; ".join(disc) + ".")
    else:
        notes += " No RP quotation in this row falls where the staged SBLGNT differs, carries a critical sign or numbers the verse otherwise (MEASURED by the same collation)."
    sv = [kk for k in ks for kk in SMAP[k] if any(c in SBL[kk] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"sbl:{BOOK}.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    mid = [k for k in ks if k in MID]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, {BOOK}_web_paras.txt): {vl(inner)}; "
              + (f"WEB paragraph marks inside a verse: {vl(mid)}; " if mid else "")
              + f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends {BOOK}.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": BOOK, "model_id": "M8_fable", "writer_part": "W1",
        "span": f"{BOOK}.{a}-{BOOK}.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


W = lambda a, b: f"web:{BOOK}.{a}-{BOOK}.{b}"
WW = lambda a, b: web_words(a, b)


BK0, BK1 = "1.1", "1.13"   # whole book: every "only" / "none" claim is made over this range
assert MID_ALL == [] and PARA_ALL == [(1, 1), (1, 4), (1, 7), (1, 12)], (PARA_ALL, MID_ALL)

# ---- full stops, asserted ----
RP_STOPS = stops(RP, BK0, BK1)
assert RP_STOPS == [(1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9), (1, 11), (1, 12), (1, 13)], RP_STOPS
assert [k for k in KEYS if QM in RP[k]] == [] and [k for k in SKEYS if QM in SBL[k]] == []
for c in ("1.3", "1.6", "1.11", "1.13"):
    assert ends(RP, c, ".") and ends(SBL, c, "."), c
assert ends(RP, "1.1", ",") and ends(RP, "1.2", "·") and ends(SBL, "1.2", "·") and WEB[(1, 2)].rstrip().endswith(":")
RP_STOPS_1_2 = stops(RP, "1.1", "1.2"); assert RP_STOPS_1_2 == []
assert ends(RP, "1.10", "·") and ends(SBL, "1.10", "·") and WEB[(1, 10)].rstrip().endswith(",")
assert ends(RP, "1.9", ".") and ends(SBL, "1.9", ".") and WEB[(1, 9)].rstrip().endswith(".")
assert RP[(1, 7)].count(".") == 2 and SBL[(1, 7)].count(".") == 1 and "σαρκί·" in SBL[(1, 7)]
assert WEB[(1, 3)].rstrip().endswith(".") and WEB[(1, 6)].rstrip().endswith(".") and WEB[(1, 11)].rstrip().endswith(".")
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]; assert WEB_QUOTE == []
# head words
assert first_word((1, 3)) == "εσται" and RP[(1, 3)][0].islower() and SBL[(1, 3)][0].islower()
assert first_word((1, 4)) == "εχαρην" and first_word((1, 5)) == "και" and norm(RP[(1, 5)].split()[1]) == "νυν"
assert first_word((1, 7)) == "οτι" and first_word((1, 8)) == "βλεπετε" and first_word((1, 10)) == "ει"
assert norm(RP[(1, 11)].split()[1]) == "γαρ" and first_word((1, 12)) == "πολλα" and first_word((1, 13)) == "ασπαζεται"
CONN = ("γαρ", "δε", "ουν", "και", "οτι", "διο", "αλλα", "αλλ")
for k in ((1, 4), (1, 8), (1, 12), (1, 13)):
    assert not any(norm(w) in CONN for w in RP[k].split()[:2]), k   # connective-free opening (no connective among the first two words)

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_ALETH = ("αληθ",); ALETH = hits(K_ALETH, BK0, BK1); assert ALETH == [(1, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
ALETH_S = hits(K_ALETH, BK0, BK1, wit=SBL); assert ALETH_S == ALETH
K_ENTOL = ("εντολ",); ENTOL = hits(K_ENTOL, BK0, BK1); assert ENTOL == [(1, 4), (1, 5), (1, 6), (1, 6)]
ENTOL_S = hits(K_ENTOL, BK0, BK1, wit=SBL); assert ENTOL_S == ENTOL
K_AGAP = ("αγαπ",); AGAP = hits(K_AGAP, BK0, BK1); assert AGAP == [(1, 1), (1, 3), (1, 5), (1, 6)]
K_PERIPAT = ("περιπατ",); PERIPAT = hits(K_PERIPAT, BK0, BK1); assert PERIPAT == [(1, 4), (1, 6), (1, 6)]
PERIPAT_S = hits(K_PERIPAT, BK0, BK1, wit=SBL); assert PERIPAT_S == PERIPAT
K_APARCH = ("απ", "αρχησ"); APARCH = phrase(BK0, BK1, K_APARCH); assert APARCH == [(1, 5), (1, 6)]
APARCH_S = phrase(BK0, BK1, K_APARCH, SBL); assert APARCH_S == APARCH
K_PLAN = ("πλαν",); PLAN = hits(K_PLAN, BK0, BK1); assert PLAN == [(1, 7), (1, 7)]
PLAN_S = hits(K_PLAN, BK0, BK1, wit=SBL); assert PLAN_S == PLAN
K_ANTICHR = ("αντιχριστ",); ANTICHR = hits(K_ANTICHR, BK0, BK1); assert ANTICHR == [(1, 7)]
K_DIDACH = ("διδαχ",); DIDACH = hits(K_DIDACH, BK0, BK1); assert DIDACH == [(1, 9), (1, 9), (1, 10)]
DIDACH_S = hits(K_DIDACH, BK0, BK1, wit=SBL); assert DIDACH_S == DIDACH
K_ERCH = ("ερχ",); ERCH = hits(K_ERCH, BK0, BK1); assert ERCH == [(1, 7), (1, 10)]
ERCH_S = hits(K_ERCH, BK0, BK1, wit=SBL); assert ERCH_S == ERCH
K_JOY = ("εχαρ", "χαιρ", "χαρα"); JOY = hits(K_JOY, BK0, BK1); assert JOY == [(1, 4), (1, 10), (1, 11), (1, 12)]
JOY_S = hits(K_JOY, BK0, BK1, wit=SBL); assert JOY_S == JOY
K_CHARAN = ("χαρ",); CHAR_ALL = hits(K_CHARAN, BK0, BK1); assert CHAR_ALL == [(1, 3), (1, 12), (1, 12)]   # charis 1:3, chartou and chara 1:12: why the key 'char-' is not used for joy
K_TEKN = ("τεκν",); TEKN = hits(K_TEKN, BK0, BK1); assert TEKN == [(1, 1), (1, 4), (1, 13)]
TEKN_S = hits(K_TEKN, BK0, BK1, wit=SBL); assert TEKN_S == TEKN
K_EKLEKT = ("εκλεκτ",); EKLEKT = hits(K_EKLEKT, BK0, BK1); assert EKLEKT == [(1, 1), (1, 13)]
EKLEKT_S = hits(K_EKLEKT, BK0, BK1, wit=SBL); assert EKLEKT_S == EKLEKT
K_KYRIA = ("κυρια",); KYRIA = hits(K_KYRIA, BK0, BK1, "eq"); assert KYRIA == [(1, 1), (1, 5)]
KYRIA_S = hits(K_KYRIA, BK0, BK1, "eq", SBL); assert KYRIA_S == KYRIA
K_GRAPH = ("γραφ",); GRAPH = hits(K_GRAPH, BK0, BK1); assert GRAPH == [(1, 5), (1, 12)]
GRAPH_S = hits(K_GRAPH, BK0, BK1, wit=SBL); assert GRAPH_S == GRAPH
K_HOUTOS = ("ουτοσ",); HOUTOS = hits(K_HOUTOS, BK0, BK1, "eq"); assert HOUTOS == [(1, 7), (1, 9)]
K_MEN = ("μενουσαν", "μενων"); MEN = hits(K_MEN, BK0, BK1, "eq"); assert MEN == [(1, 2), (1, 9), (1, 9)]
MEN_S = hits(K_MEN, BK0, BK1, "eq", SBL); assert MEN_S == MEN
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(1, 13)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == []
K_HINA = ("ινα",); HINA = hits(K_HINA, BK0, BK1, "eq"); assert HINA == [(1, 5), (1, 6), (1, 6), (1, 8), (1, 12)]

WEB_END_1_3 = web_ends("1.1", "1.3"); assert WEB_END_1_3 == [(1, 3)]
WEB_END_7_11 = web_ends("1.7", "1.11"); assert WEB_END_7_11 == [(1, 7), (1, 8), (1, 9), (1, 11)]

U1 = "U1 (Opening, 1-3)"
U2 = "U2 (Walking in truth and love, 4-6)"
U3 = "U3 (Deceivers and the teaching of Christ, 7-11)"
U4 = "U4 (Closing, 12-13)"

# ================= W1-1  1-3 =================
emit(("1.1", "1.3"),
f"""Onset near: {q('1.1',0,3)} (EXTRACTED): the sender formula with its addressee, which opens the book; there is no far face (book start). Onset seam grade A. Inside: RP ends 1:1 with a comma and 1:2 with a raised point, and 1:3 runs on with the lower-case {q('1.3',0,5)} (EXTRACTED); RP has no full stop in 1:1-2 ({vl(RP_STOPS_1_2)}, MEASURED) and WEB ends 1:2 with a colon and has its first verse-end sentence end in 1:1-3 at {vl(WEB_END_1_3)} (MEASURED), so no row can end at 1:1 or 1:2 (INFERRED). The {lab(K_ALETH)} {st(K_ALETH)} at {vl(ALETH)} (MEASURED, the same in the staged SBLGNT): truth is named in every verse of this row (INFERRED). Close near: {q('1.3',6,17)} ... {q('1.3',18,21)}, {stop('1.3')} (EXTRACTED and MEASURED): the greeting ends on the pair truth and love that the body takes up (INFERRED; the {lab(K_AGAP)} at {vl(AGAP)}, MEASURED). Close far: {q('1.4',0,3)} (EXTRACTED): no connective among its first two words (MEASURED); the elder's report of joy at what he found is read as the opening of the letter body (INFERRED). Close seam grade A (hard seam 3/4): near face A (the greeting closed with a full stop in all three, MEASURED); far face A (a connective-free onset that turns from the greeting to the report about the lady's children, INFERRED).""",
[f"{W('1.1','1.3')} The elder, to the chosen lady and her children, whom I love in truth; for the truth's sake; grace, mercy, and peace will be with us, in truth and love",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula at book start",
 f"{q('1.3',0,5)} RP lower-case continuation after the raised point of 1:2; kept inside",
 f"{q('1.3',18,21)} [WARRANT-close:near] the greeting closed, full stop",
 f"{q('1.4',0,3)} [WARRANT-close:far] connective-free report of joy opens the body"],
f"""One row 1-6 ({WW('1.1','1.6')} WEB words, MEASURED), on the ground that truth runs on from the greeting into 1:4 (the {lab(K_ALETH)} at 1:4 as well, MEASURED). Not taken: 1:3 closes the greeting with a full stop in all three (MEASURED), and 1:4 opens with no connective and turns to what the elder has found among the lady's children (INFERRED); a word carried across a seam does not join two units. A cut inside 1-3 is not available: RP has no full stop in 1:1-2 and WEB has no sentence end at 1:1 or 1:2 (MEASURED). Size is no ground either way: the row is {WW('1.1','1.3')} WEB words (MEASURED), and method §4 forbids a size-only seam.""",
"Letter prescript and greeting", "letter_opening", U1, "high",
f"""Prescript: sender (the elder), addressees (the chosen lady and her children), the love in truth shared by all who know the truth; greeting of grace, mercy and peace from the Father and from the Son (EXTRACTED for the words). The {lab(K_EKLEKT)} {st(K_EKLEKT)} at {vl(EKLEKT)} only (MEASURED, the same in the staged SBLGNT): the chosen lady of the opening and the chosen sister of the last verse frame the letter (INFERRED). The {lab(K_TEKN)} {st(K_TEKN)} at {vl(TEKN)} only (MEASURED). Confidence @CONF@ because the onset is the book start and the close is a full stop in all three followed by a connective-free onset; there is no live rival.""")

# ================= W1-2  4-6 =================
emit(("1.4", "1.6"),
f"""Onset near: {q('1.4',0,7)} (EXTRACTED). Onset far: {q('1.3',18,21)}, {stop('1.3')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: {q('1.4',8,10)}, {q('1.4',11,16)}, with the full stop in RP (EXTRACTED and MEASURED). Inner seam 4/5, argued and kept inside: sentence-safe in all three, but {q('1.5',0,4)} (EXTRACTED) opens with the forms {tl(first_word((1, 5)))} and {tl(norm(RP[(1, 5)].split()[1]))} and a vocative, and asks for what the report of 1:4 has named: the {lab(K_ENTOL)} {st(K_ENTOL)} at {vl(ENTOL)} only (MEASURED, the same in the staged SBLGNT), so the command words begin at 1:4 and end at 1:6; near face B, far face B (INFERRED). Then {q('1.5',16,18)} (EXTRACTED) and {q('1.6',0,4)}, {q('1.6',5,10)} (EXTRACTED): love defined as walking by the commands. The {plab(K_APARCH)} stands at {vl(APARCH)} only (MEASURED, the same in the staged SBLGNT). Close near: {q('1.6',11,22)}, {stop('1.6')} (EXTRACTED and MEASURED): the {lab(K_PERIPAT)} {st(K_PERIPAT)} at {vl(PERIPAT)} only (MEASURED, the same in the staged SBLGNT): the walking in truth reported at 1:4 returns as the command to walk in it at 1:6, which the writer reads as closing 4-6 (INFERRED). Close far: {q('1.7',0,6)} (EXTRACTED): the head word {tl(first_word((1, 7)))}, read as causal 'for' (INFERRED; WEB 'For'), so 1:7 gives the reason for the command (INFERRED); the deceivers enter here: the {lab(K_PLAN)} {st(K_PLAN)} at {vl(PLAN)} only (MEASURED, the same in the staged SBLGNT). Close seam grade B (hard seam 6/7): near face A (the command restated and closed with a full stop in all three, MEASURED); far face C ({tl(first_word((1, 7)))} points back to the command as its ground, INFERRED).""",
[f"{W('1.4','1.6')} I rejoice greatly that I have found some of your children walking in truth; now I beg you, dear lady, that we love one another; this is love, that we should walk according to his commandments; that you should walk in it",
 f"{q('1.4',0,3)} [WARRANT-onset:near] connective-free report of joy",
 f"{q('1.3',18,21)} [WARRANT-onset:far] the greeting closed, full stop",
 f"{q('1.5',0,4)} inner request with vocative, kept inside by the command words",
 f"{q('1.6',11,22)} [WARRANT-close:near] the command to walk in it, full stop",
 f"{q('1.7',0,6)} [WARRANT-close:far] {tl(first_word((1, 7)))} clause, the deceivers enter"],
f"""One row 4-11 ({WW('1.4','1.11')} WEB words, MEASURED), the letter body as one unit. This rival is live: 1:7 opens with {tl(first_word((1, 7)))} and gives the reason for the command of 1:5-6 (INFERRED), so the deceivers are introduced as the ground of the love command. Not taken: the command words stand at 1:4-6 only and the teaching words (the {lab(K_DIDACH)} at {vl(DIDACH)}, MEASURED) stand at 1:9-10 only, with the deceivers named at 1:7 between them (MEASURED for the places, INFERRED for the reading): the subject changes from walking in the command to the deceivers and the one who does not remain in the teaching. Second rival: 4 alone and 5-6, sentence-safe at 1:4 in all three (MEASURED). Not taken: the request of 1:5 asks for what 1:4 reports, and the command words tie them (INFERRED).""",
"Commendation and request: the old command to love and walk in it", "exhortation", U2, "medium_low",
f"""Joy at the children walking in truth; the command received from the Father; not a new command but the one from the beginning; love one another; love is walking by his commands (EXTRACTED for the words). The {lab(K_KYRIA, 'eq')} {st(K_KYRIA)} at {vl(KYRIA)} only (MEASURED, the same in the staged SBLGNT): the address of 1:1 is repeated as a vocative at 1:5 (INFERRED). The {lab(K_HINA, 'eq')} {st(K_HINA)} at {vl(HINA)} (MEASURED). Confidence @CONF@ because the close seam has a C face (1:7 opens with {tl(first_word((1, 7)))}, pointing back) and a live rival 4-11.""")

# ================= W1-3  7-11 =================
emit(("1.7", "1.11"),
f"""Onset near: {q('1.7',0,6)} (EXTRACTED). Onset far: {q('1.6',11,22)}, {stop('1.6')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face C, far face A). Inside: {q('1.7',7,14)}; {q('1.7',15,21)}, with the full stop in RP (EXTRACTED and MEASURED; the staged SBLGNT has a raised point after the first clause and one full stop in the verse). The {lab(K_ANTICHR)} {st(K_ANTICHR)} at {vl(ANTICHR)} only (MEASURED). Inner seam 7/8, argued and kept inside: sentence-safe in all three, and {q('1.8',0,1)} (EXTRACTED) has no connective among its first two words (MEASURED), but the warning to watch themselves is read as arising from the deceivers of 1:7 (INFERRED); near face B, far face B. Inner seam 9/10, argued and kept inside: sentence-safe in all three, but {q('1.10',0,4)} ... {q('1.10',5,10)} (EXTRACTED) names 'this teaching', which points back to the teaching of Christ at 1:9: the {lab(K_DIDACH)} {st(K_DIDACH)} at {vl(DIDACH)} only (MEASURED, the same in the staged SBLGNT); near face C, far face B. The {lab(K_ERCH)} {st(K_ERCH)} at {vl(ERCH)} only (MEASURED, the same in the staged SBLGNT): the one who 'comes' to the house at 1:10 is read against the confession of Christ 'coming' in flesh at 1:7 (INFERRED). RP ends 1:10 with a raised point and WEB with a comma (MEASURED), so no row can end at 1:10. Close near: {q('1.11',0,4)} {q('1.11',5,10)}, {stop('1.11')} (EXTRACTED and MEASURED): a {tl(norm(RP[(1, 11)].split()[1]))} clause grounds the ban of 1:10 and closes it. Close far: {q('1.12',0,5)} (EXTRACTED): no connective among its first two words (MEASURED); the writer's unwritten things and hoped-for visit are read as the letter's closing (INFERRED); the {lab(K_GRAPH)} {st(K_GRAPH)} at {vl(GRAPH)} only (MEASURED). Close seam grade A (hard seam 11/12): near face A (the ground clause closed with a full stop in all three, MEASURED); far face A (a connective-free onset that turns from the readers' conduct to the writer's own plans, INFERRED).""",
[f"{W('1.7','1.11')} for many deceivers have gone out into the world; this is the deceiver and the Antichrist; watch yourselves; whoever transgresses and doesn't remain in the teaching of Christ doesn't have God; don't receive him into your house; he who welcomes him participates in his evil deeds",
 f"{q('1.7',0,6)} [WARRANT-onset:near] {tl(first_word((1, 7)))} clause, the deceivers enter",
 f"{q('1.6',11,22)} [WARRANT-onset:far] the command restated, full stop",
 f"{q('1.10',5,8)} inner back-pointing demonstrative, kept inside",
 f"{q('1.11',0,4)} [WARRANT-close:near] {tl(norm(RP[(1, 11)].split()[1]))} clause grounding the ban, full stop",
 f"{q('1.12',0,5)} [WARRANT-close:far] connective-free closing formula"],
f"""Two rows, 7-9 ({WW('1.7','1.9')} WEB words) and 10-11 ({WW('1.10','1.11')} WEB words) (MEASURED): doctrine of Christ, then the ban on hospitality; sentence-safe at 1:9 in all three (MEASURED). Not taken: 1:10 names 'this teaching', pointing back to 1:9 (the {lab(K_DIDACH)} at {vl(DIDACH)} only, MEASURED), so the ban applies the test just stated and cannot open a unit (INFERRED). Second rival: 4-11 as one row, argued in the previous row and not taken there (INFERRED). Size is no ground: the row is {WW('1.7','1.11')} WEB words (MEASURED).""",
"Warning against deceivers: the confession of Christ and the ban on receiving them", "warning", U3, "medium_low",
f"""Many deceivers gone out into the world; not confessing Jesus Christ coming in flesh; the deceiver and the antichrist; watch yourselves; a full reward; going beyond and not remaining in the teaching of Christ; do not receive him or greet him (EXTRACTED for the words). The {lab(K_MEN, 'eq')} {st(K_MEN)} at {vl(MEN)} (MEASURED, the same in the staged SBLGNT): the truth that remains in us (1:2) and remaining in the teaching (1:9) (INFERRED). The {lab(K_HOUTOS, 'eq')} {st(K_HOUTOS)} at {vl(HOUTOS)} (MEASURED). The joy and greeting words ({lab(K_JOY)}) stand at {vl(JOY)} (MEASURED, the same in the staged SBLGNT): the greeting refused at 1:10-11 sits between the joy of 1:4 and of 1:12 (INFERRED); the key 'char-' is not used for joy, because it also takes {vl(CHAR_ALL)} (grace at 1:3 and paper at 1:12, MEASURED). Confidence @CONF@ because the onset points back by {tl(first_word((1, 7)))} (near face C) and the inner seam 9/10 is sentence-safe with a live two-row rival.""")

# ================= W1-4  12-13 =================
emit(("1.12", "1.13"),
f"""Onset near: {q('1.12',0,9)} (EXTRACTED). Onset far: {q('1.11',5,10)}, {stop('1.11')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: {q('1.12',10,19)}; {q('1.12',20,25)}, {stop('1.12')} (EXTRACTED and MEASURED): the hope of a visit and of full joy. Inner seam 12/13, argued and kept inside: sentence-safe in all three, and {q('1.13',0,8)} (EXTRACTED) has no connective among its first two words (MEASURED); but the hope of a visit and the greeting are the two parts of the one letter closing (INFERRED), and 1:13 alone holds the greeting and nothing else. Close near: {q('1.13',0,8)} and {q('1.13',9,9)}, {stop('1.13')} (EXTRACTED and MEASURED): the {lab(K_AMEN, 'eq')} {st(K_AMEN)} at {vl(AMEN)} only in RP and at {vl(AMEN_S)} in the staged SBLGNT (MEASURED; see the disclosure below). The {lab(K_EKLEKT)} {st(K_EKLEKT)} at {vl(EKLEKT)} only and the {lab(K_TEKN)} at {vl(TEKN)} only (MEASURED, the same in the staged SBLGNT): the chosen lady's children of 1:1 are greeted by the chosen sister's children at 1:13 (INFERRED inclusio). Close seam: book end, no far face; grade A.""",
[f"{W('1.12','1.13')} having many things to write to you, I don't want to do so with paper and ink; I hope to come to you and to speak face to face, that our joy may be made full; the children of your chosen sister greet you; Amen",
 f"{q('1.12',0,5)} [WARRANT-onset:near] connective-free closing formula",
 f"{q('1.11',5,10)} [WARRANT-onset:far] the ground clause closed, full stop",
 f"{q('1.13',0,8)} [WARRANT-close:near] greeting at book end"],
f"""Two rows, 12 ({WW('1.12','1.12')} WEB words) and 13 ({WW('1.13','1.13')} WEB words) (MEASURED), sentence-safe at 1:12 in all three (MEASURED). Not taken: the visit plan and the closing greeting are the two parts of one letter closing, and 1:13 alone holds only the greeting (INFERRED); it is not parted from the plan by any change of subject the text marks (INFERRED). Second rival: join 12-13 to 7-11. Not taken: 1:11 closes the ban with a full stop and 1:12 opens with no connective and turns to the writer's own plans (MEASURED for the marks, INFERRED for the reading). Size is no ground: the row is {WW('1.12','1.13')} WEB words (MEASURED), and the letter's shortness does not license joining it to the row before.""",
"Letter closing: visit plan and greeting", "letter_closing", U4, "high",
f"""Many things to write; not with paper and ink; hope to come and speak mouth to mouth; joy made full; greeting from the chosen sister's children (EXTRACTED for the words). The {lab(K_GRAPH)} {st(K_GRAPH)} at {vl(GRAPH)} only (MEASURED): writing names the old command at 1:5 and the unwritten things at 1:12 (INFERRED). Confidence @CONF@ because the onset is connective-free after a full stop in all three and the close is the book end; the inner seam 12/13 carries no WEB paragraph start.""")


def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(rf"{BOOK}\.(\d+)\.(\d+)-{BOOK}\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in KEYS if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        sb = SMAP[b][-1]
        if not (SBL[sb].endswith(".") or SBL[sb].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {sb} does not end with a full stop or question mark")
    if flat != KEYS:
        sys.exit(f"spans do not tile 1:1-1:{NV} exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    for r in ROWS:
        if r["confidence"] == "high" and ("grade C" in r["boundary_rationale"] or "face C" in r["boundary_rationale"]):
            sys.exit(f"{r['decision_id']} is rated high with a C seam")
        txt = json.dumps(r, ensure_ascii=False)
        for c in ("high", "medium", "medium_low", "low"):
            if f"Confidence {c} " in txt and c != r["confidence"]:
                sys.exit(f"{r['decision_id']} states confidence {c} in text against field {r['confidence']}")
        for bad in [f"{w}:{BOOK}.{c}.{v}" for w in ("rp", "web") for (c, v) in SKEYS if (c, v) not in KEYS]:
            if bad in txt:
                sys.exit(f"{r['decision_id']} cites {bad}, which does not exist")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(rf"(rp|sbl):{BOOK}\.(\d+)\.(\d+) ((?:[Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀-⸅,;··.:]+ ?)+)")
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
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-1:{NV} in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses; {highs} of {len(ROWS)} rows high")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
