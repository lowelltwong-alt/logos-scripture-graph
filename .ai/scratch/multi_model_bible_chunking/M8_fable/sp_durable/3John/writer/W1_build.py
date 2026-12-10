#!/usr/bin/env python3
"""Writer W1 build: 3 John 1-14 (T752, lean process v1, one writer part). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index (q = RP,
s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from the
exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/2Pet/writer/W1_build.py.
Numbering zone (MEASURED, verse_check.json): SBLGNT 1:14 holds the first sentence of WEB/RP 1:14 and SBLGNT 1:15 the greetings
that end WEB/RP 1:14. Rows are keyed to WEB/RP; RP 1:14 is collated against SBLGNT 1:14 + 1:15 (ZONE), and any SBLGNT word of the
greetings is cited as sbl:3John.1.15 with that numbering named. rp:3John.1.15 and web:3John.1.15 do not exist and are refused."""
BOOK = "3John"
NV = 14          # one chapter, refs 3John.1.N (WEB/RP numbering)
ZONE = {(1, 14): [(1, 14), (1, 15)]}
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


BK0, BK1 = "1.1", "1.14"   # whole book (WEB/RP numbering): every "only" / "none" claim is made over this range
assert PARA_ALL == [(1, 1), (1, 2), (1, 5), (1, 9), (1, 11), (1, 13)] and MID_ALL == [(1, 14)], (PARA_ALL, MID_ALL)
# the zone, measured: SBLGNT 1:14 = RP 1:14 words 0-9 (reordered), SBLGNT 1:15 = RP 1:14 words 10-20
assert SKEYS == KEYS + [(1, 15)]
assert sorted(norm(w) for w in SBL[(1, 14)].replace("⸂", "").replace("⸃", "").split()) == sorted(norm(w) for w in RP[(1, 14)].split()[:10])
assert [norm(w) for w in SBL[(1, 15)].split()] == [norm(w) for w in RP[(1, 14)].split()[10:]]
assert RP[(1, 14)].split()[9].endswith(".") and SBL[(1, 14)].endswith(".")

# ---- full stops, asserted ----
RP_STOPS = stops(RP, BK0, BK1)
assert RP_STOPS == [(1, 1), (1, 2), (1, 3), (1, 4), (1, 6), (1, 7), (1, 8), (1, 9), (1, 10), (1, 11), (1, 12), (1, 14)], RP_STOPS
assert [k for k in KEYS if QM in RP[k]] == [] and [k for k in SKEYS if QM in SBL[k]] == []
for c in ("1.4", "1.8", "1.10", "1.12"):
    assert ends(RP, c, ".") and ends(SBL, c, ".") and WEB[key(c)].rstrip().endswith("."), c
assert ends(RP, "1.14", ".") and SBL[(1, 15)].endswith(".") and WEB[(1, 14)].rstrip().endswith(".")
assert ends(RP, "1.1", ".") and ends(SBL, "1.1", ".") and WEB[(1, 1)].rstrip().endswith(".")
assert ends(RP, "1.5", ",") and ends(RP, "1.6", ".") and ends(SBL, "1.6", "·") and WEB[(1, 6)].rstrip().endswith(",")
assert ends(RP, "1.13", "·") and ends(SBL, "1.13", "·") and WEB[(1, 13)].rstrip().endswith(";")
RP_STOPS_10 = RP[(1, 10)].count("."); assert RP_STOPS_10 == 1
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]; assert WEB_QUOTE == []
# head words
CONN = ("γαρ", "δε", "ουν", "και", "οτι", "διο", "αλλα", "αλλ")
assert first_word((1, 2)) == first_word((1, 5)) == first_word((1, 11)) == "αγαπητε"
assert first_word((1, 3)) == "εχαρην" and norm(RP[(1, 3)].split()[1]) == "γαρ" and first_word((1, 4)) == "μειζοτεραν" and norm(RP[(1, 4)].split()[1]) == "τουτων"
assert norm(RP[(1, 7)].split()[1]) == "γαρ" and norm(RP[(1, 8)].split()[1]) == "ουν"
assert first_word((1, 9)) == "εγραψα" and first_word((1, 10)) == "δια" and norm(RP[(1, 10)].split()[1]) == "τουτο"
assert first_word((1, 12)) == "δημητριω" and first_word((1, 13)) == "πολλα" and norm(RP[(1, 14)].split()[1]) == "δε"
for k in ((1, 2), (1, 5), (1, 9), (1, 11), (1, 12), (1, 13)):
    assert not any(norm(w) in CONN for w in RP[k].split()[:2]), k   # no connective among the first two words

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_AGAPETE = ("αγαπητε",); AGAPETE = hits(K_AGAPETE, BK0, BK1, "eq"); assert AGAPETE == [(1, 2), (1, 5), (1, 11)]
AGAPETE_S = hits(K_AGAPETE, BK0, BK1, "eq", SBL); assert AGAPETE_S == AGAPETE
K_ALETH = ("αληθ",); ALETH = hits(K_ALETH, BK0, BK1); assert ALETH == [(1, 1), (1, 3), (1, 3), (1, 4), (1, 8), (1, 12), (1, 12)]
ALETH_S = hits(K_ALETH, BK0, BK1, wit=SBL); assert ALETH_S == ALETH
K_PERIPAT = ("περιπατ",); PERIPAT = hits(K_PERIPAT, BK0, BK1); assert PERIPAT == [(1, 3), (1, 4)]
PERIPAT_S = hits(K_PERIPAT, BK0, BK1, wit=SBL); assert PERIPAT_S == PERIPAT
K_JOY = ("εχαρ", "χαρ"); JOY = hits(K_JOY, BK0, BK1); assert JOY == [(1, 3), (1, 4)]
JOY_S = hits(K_JOY, BK0, BK1, wit=SBL); assert JOY_S == JOY
K_MARTYR = ("μαρτυρ", "εμαρτυρ", "μεμαρτυρ"); MARTYR = hits(K_MARTYR, BK0, BK1); assert MARTYR == [(1, 3), (1, 6), (1, 12), (1, 12), (1, 12)]
MARTYR_S = hits(K_MARTYR, BK0, BK1, wit=SBL); assert MARTYR_S == MARTYR
K_ADELPH = ("αδελφ",); ADELPH = hits(K_ADELPH, BK0, BK1); assert ADELPH == [(1, 3), (1, 5), (1, 10)]
ADELPH_S = hits(K_ADELPH, BK0, BK1, wit=SBL); assert ADELPH_S == ADELPH
K_EKKLES = ("εκκλησ",); EKKLES = hits(K_EKKLES, BK0, BK1); assert EKKLES == [(1, 6), (1, 9), (1, 10)]
EKKLES_S = hits(K_EKKLES, BK0, BK1, wit=SBL); assert EKKLES_S == EKKLES
K_EPIDECH = ("επιδεχ",); EPIDECH = hits(K_EPIDECH, BK0, BK1); assert EPIDECH == [(1, 9), (1, 10)]
EPIDECH_S = hits(K_EPIDECH, BK0, BK1, wit=SBL); assert EPIDECH_S == EPIDECH
K_RECV = ("απολαμβ", "υπολαμβ"); RECV = hits(K_RECV, BK0, BK1); assert RECV == [(1, 8)]
RECV_S = hits(K_RECV, BK0, BK1, wit=SBL); assert RECV_S == [(1, 8)]
K_POI = ("ποιε", "ποιησ"); POI = hits(K_POI, BK0, BK1); assert POI == [(1, 5), (1, 6), (1, 10)]
POI_S = hits(K_POI, BK0, BK1, wit=SBL); assert POI_S == POI
K_GOODBAD = ("αγαθ", "κακ"); GOODBAD = hits(K_GOODBAD, BK0, BK1); assert GOODBAD == [(1, 11), (1, 11), (1, 11), (1, 11)]
GOODBAD_S = hits(K_GOODBAD, BK0, BK1, wit=SBL); assert GOODBAD_S == GOODBAD
K_PON = ("πονηρ",); PON = hits(K_PON, BK0, BK1); assert PON == [(1, 10)]
K_ERG = ("εργ",); ERG = hits(K_ERG, BK0, BK1); assert ERG == [(1, 5), (1, 10)]
ERG_S = hits(K_ERG, BK0, BK1, wit=SBL); assert ERG_S == ERG
K_GRAPH = ("γραφ", "γραψ", "εγραψ"); GRAPH = hits(K_GRAPH, BK0, BK1); assert GRAPH == [(1, 9), (1, 13), (1, 13)]
GRAPH_S = hits(K_GRAPH, BK0, BK1, wit=SBL); assert GRAPH_S == GRAPH
K_FRIENDS = ("φιλοι", "φιλουσ"); FRIENDS = hits(K_FRIENDS, BK0, BK1, "eq"); assert FRIENDS == [(1, 14), (1, 14)]
FRIENDS_S = hits(K_FRIENDS, BK0, BK1, "eq", SBL); assert FRIENDS_S == [(1, 15), (1, 15)]
K_DIOTR = ("διοτρεφησ",); DIOTR = hits(K_DIOTR, BK0, BK1, "eq"); assert DIOTR == [(1, 9)]
DIOTR_S = hits(K_DIOTR, BK0, BK1, "eq", SBL); assert DIOTR_S == DIOTR
K_THEO = ("θεο",); THEO = hits(K_THEO, BK0, BK1); assert THEO == [(1, 6), (1, 11), (1, 11)]
K_ELTH = ("ελθ",); ELTH = hits(K_ELTH, BK0, BK1); assert ELTH == [(1, 10)]
K_STOMA = ("στομα", "προσ", "στομα"); STOMA = phrase(BK0, BK1, K_STOMA); assert STOMA == [(1, 14)]
STOMA_S = phrase(BK0, BK1, K_STOMA, SBL); assert STOMA_S == [(1, 14)]

WEB_END_1_4 = web_ends("1.1", "1.4"); assert WEB_END_1_4 == [(1, 1), (1, 2), (1, 3), (1, 4)]

U1 = "U1 (Opening and wish, 1-4)"
U2 = "U2 (Commendation of Gaius's hospitality, 5-8)"
U3 = "U3 (Diotrephes, 9-10)"
U4 = "U4 (Demetrius, 11-12)"
U5 = "U5 (Closing, 13-14; SBLGNT 13-15)"
TLW = lambda k, i: tl(norm(RP[k].split()[i]))

# ================= W1-1  1-4 =================
emit(("1.1", "1.4"),
f"""Onset near: {q('1.1',0,4)} (EXTRACTED): the sender formula with its addressee, which opens the book; there is no far face (book start). Onset seam grade A. Inner seam 1/2, argued and kept inside: sentence-safe in all three, with a WEB paragraph start at 1:2 (MEASURED), and {q('1.2',0,4)} (EXTRACTED) opens with a vocative; the {lab(K_AGAPETE, 'eq')} {st(K_AGAPETE)} at {vl(AGAPETE)} only (MEASURED, the same in the staged SBLGNT). Kept inside because 1:1 holds sender, addressee and a relative clause and no greeting, and the wish of 1:2 stands where a letter's greeting stands (INFERRED); near face B, far face B. Inner seams 2/3 and 3/4, kept inside: {q('1.3',0,2)} (EXTRACTED) grounds the wish with the form {TLW((1, 3), 1)}, and {q('1.4',0,4)} (EXTRACTED) takes up 'these things' with the form {TLW((1, 4), 1)} (INFERRED for the reading), so neither opens a unit. The {lab(K_ALETH)} {st(K_ALETH)} at {vl(ALETH)} (MEASURED, the same in the staged SBLGNT) and the {lab(K_PERIPAT)} at {vl(PERIPAT)} only (MEASURED, the same in the staged SBLGNT): walking in truth binds 1:3-4 (INFERRED). Close near: {q('1.4',5,12)}, {stop('1.4')} (EXTRACTED and MEASURED): the joy words ({lab(K_JOY)}) stand at {vl(JOY)} only (MEASURED, the same in the staged SBLGNT), so the elder's joy begins at 1:3 and ends at 1:4. Close far: {q('1.5',0,8)} (EXTRACTED): a vocative (the second of the three) with no connective among its first two words (MEASURED), turning from Gaius's walk in truth to what he does for the brothers and strangers (INFERRED). Close seam grade A (hard seam 4/5): near face A (the joy statement closed with a full stop in all three, MEASURED); far face A (a vocative, connective-free onset with a new subject, INFERRED; the {lab(K_ADELPH)} at {vl(ADELPH)}, MEASURED, carries the brothers across the seam, which joins no units).""",
[f"{W('1.1','1.4')} The elder to Gaius the beloved, whom I love in truth; Beloved, I pray that you may prosper; I rejoiced greatly when brothers came and testified about your truth; I have no greater joy than this: to hear about my children walking in truth",
 f"{q('1.1',0,4)} [WARRANT-onset:near] sender formula at book start",
 f"{q('1.2',0,4)} inner vocative and wish, kept inside as the greeting's place",
 f"{q('1.4',0,4)} [WARRANT-close:near] the joy statement closed, full stop",
 f"{q('1.5',0,2)} [WARRANT-close:far] vocative, connective-free, new subject"],
f"""Two rows, 1 ({WW('1.1','1.1')} WEB words) and 2-4 ({WW('1.2','1.4')} WEB words) (MEASURED): the prescript alone, then the wish and the joy. This rival is live: 1:1 ends with a full stop in all three, WEB starts a paragraph at 1:2, and 1:2 opens with a vocative (MEASURED). Not taken: 1:1 has no greeting, and the health wish of 1:2 is read as standing in its place, so prescript and wish make one letter opening (INFERRED); a one-verse prescript row would hold the sender and addressee without the opening's wish. Second rival: one row 1-8 ({WW('1.1','1.8')} WEB words, MEASURED), Gaius's walk and his hospitality together. Not taken: 1:4 closes the joy statement with a full stop in all three, and 1:5 opens with a fresh vocative and a new subject (INFERRED). Size is no ground either way (method §4).""",
"Letter prescript, health wish and the elder's joy", "letter_opening", U1, "medium_low",
f"""Prescript without a greeting; a wish for prosperity and health; joy at the brothers' testimony to Gaius's truth; no greater joy than the children walking in truth (EXTRACTED for the words). The {lab(K_MARTYR)} {st(K_MARTYR)} at {vl(MARTYR)} (MEASURED, the same in the staged SBLGNT): testimony is borne to Gaius (1:3), by the brothers to his love (1:6), and to Demetrius (1:12) (INFERRED). Confidence @CONF@ because the inner seam 1/2 is sentence-safe with a WEB paragraph start and a live rival 1 | 2-4.""")

# ================= W1-2  5-8 =================
emit(("1.5", "1.8"),
f"""Onset near: {q('1.5',0,8)} (EXTRACTED). Onset far: {q('1.4',5,12)}, {stop('1.4')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: {q('1.5',9,12)} (EXTRACTED; see the disclosure below); {q('1.6',0,6)}; {q('1.6',7,13)} (EXTRACTED): RP ends 1:6 with a full stop, but the staged SBLGNT has a raised point and WEB a comma there (MEASURED), and {q('1.7',0,6)} (EXTRACTED) grounds the sending with the form {TLW((1, 7), 1)}, so no row can end at 1:6 (INFERRED). Close near: {q('1.8',0,5)}, {q('1.8',6,10)}, {stop('1.8')} (EXTRACTED and MEASURED): the form {TLW((1, 8), 1)} draws the inference for the writer and his readers together, and the {lab(K_RECV)} {st(K_RECV)} at {vl(RECV)} only (MEASURED; in the staged SBLGNT also at {vl(RECV_S)}, with another prefix, see the disclosure below). Close far: {q('1.9',0,2)}; {q('1.9',3,10)} (EXTRACTED): no connective among its first two words (MEASURED); a new participant enters: the {lab(K_DIOTR, 'eq')} {st(K_DIOTR)} at {vl(DIOTR)} only (MEASURED, the same in the staged SBLGNT), and the {lab(K_EPIDECH)} {st(K_EPIDECH)} at {vl(EPIDECH)} only (MEASURED, the same in the staged SBLGNT). Close seam grade B (hard seam 8/9): near face A (the inference closed with a full stop in all three, MEASURED); far face B (connective-free, with a new participant, but the refusal to receive at 1:9 is read as the foil to 'we ought to receive such' at 1:8, INFERRED).""",
[f"{W('1.5','1.8')} Beloved, you do a faithful work for those who are brothers and strangers; they have testified about your love before the assembly; send them forward in a way worthy of God; for the sake of the Name they went out; we therefore ought to receive such, that we may be fellow workers for the truth",
 f"{q('1.5',0,2)} [WARRANT-onset:near] vocative, connective-free",
 f"{q('1.4',5,12)} [WARRANT-onset:far] the joy statement closed, full stop",
 f"{q('1.7',0,4)} inner ground clause, no row can end at 1:6",
 f"{q('1.8',0,5)} [WARRANT-close:near] inference, full stop",
 f"{q('1.9',0,2)} [WARRANT-close:far] connective-free, new participant"],
f"""One row 5-10 ({WW('1.5','1.10')} WEB words, MEASURED): hospitality given and hospitality refused as one unit, on the ground that 'we ought to receive such' (1:8) is answered by 'does not receive us' (1:9). Not taken: the receiving words differ: the {lab(K_RECV)} {st(K_RECV)} at {vl(RECV)} only and the {lab(K_EPIDECH)} at {vl(EPIDECH)} only (MEASURED), the address changes from the vocative to Gaius to a report about the assembly and a new participant (INFERRED), and 1:8 closes the commendation with an inference and a full stop in all three (MEASURED). Second rival: 5-6 and 7-8. Not available: WEB ends 1:6 with a comma and the staged SBLGNT with a raised point (MEASURED), and 1:7 grounds 1:6 (INFERRED).""",
"Commendation of hospitality to travelling brothers", "commendation", U2, "medium",
f"""A faithful work for brothers and strangers; testimony before the assembly; sending them on worthily of God; they went out for the Name taking nothing from the Gentiles; fellow workers for the truth (EXTRACTED for the words). The {lab(K_POI)} {st(K_POI)} at {vl(POI)} only (MEASURED, the same in the staged SBLGNT) and the {lab(K_ERG)} at {vl(ERG)} only (MEASURED, the same in the staged SBLGNT): what Gaius does and works (1:5-6) stands against the works Diotrephes does (1:10) (INFERRED). Confidence @CONF@ because the onset and the near close are full stops in all three, but the close seam 8/9 is B (far face B: the refusal at 1:9 reads as the foil to the welcome of 1:8) and the rival 5-10 is answered only by a change of participant and of receiving word.""")

# ================= W1-3  9-10 =================
emit(("1.9", "1.10"),
f"""Onset near: {q('1.9',0,10)} (EXTRACTED). Onset far: {q('1.8',0,5)}, {stop('1.8')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('1.10',0,4)} ... {q('1.10',5,13)} (EXTRACTED): the forms {TLW((1, 10), 0)} {TLW((1, 10), 1)} draw the consequence of 1:9; then {q('1.10',14,23)} ... {q('1.10',24,32)}, {stop('1.10')} (EXTRACTED and MEASURED; RP 1:10 holds {RP_STOPS_10} full stop). The {lab(K_EPIDECH)} {st(K_EPIDECH)} at {vl(EPIDECH)} only (MEASURED, the same in the staged SBLGNT), and the {lab(K_EKKLES)} at {vl(EKKLES)} (MEASURED, the same in the staged SBLGNT): not receiving and the assembly bind 1:9-10 (INFERRED). Close near: the series ends with {q('1.10',28,32)}, {stop('1.10')} (EXTRACTED and MEASURED). Close far: {q('1.11',0,7)} (EXTRACTED): the third vocative, with no connective among its first two words (MEASURED), and a general command; the {lab(K_GOODBAD)} {st(K_GOODBAD)} at {vl(GOODBAD)} only (MEASURED, the same in the staged SBLGNT). Close seam grade B (hard seam 10/11): near face A (the account closed with a full stop in all three, MEASURED); far face B (a fresh vocative and command, but 'the evil' that is not to be imitated is read as glancing at Diotrephes's conduct, INFERRED).""",
[f"{W('1.9','1.10')} I wrote to the assembly, but Diotrephes, who loves to be first among them, doesn't accept what we say; therefore, if I come, I will call attention to his deeds; he doesn't receive the brothers himself, and those who would, he forbids and throws out of the assembly",
 f"{q('1.9',0,2)} [WARRANT-onset:near] connective-free, new participant",
 f"{q('1.8',6,10)} [WARRANT-onset:far] inference closed, full stop",
 f"{q('1.10',28,32)} [WARRANT-close:near] the account closed, full stop",
 f"{q('1.11',0,4)} [WARRANT-close:far] third vocative and command"],
f"""One row 9-12 ({WW('1.9','1.12')} WEB words, MEASURED): Diotrephes the bad example and Demetrius the good, with 1:11 as the hinge between them. This rival is live (INFERRED). Not taken: 1:11 opens with the third vocative of the letter (the form at {vl(AGAPETE)} only, MEASURED) and turns from report to command; each of the three vocatives turns to a new subject (INFERRED), and the two after the opening, at 1:5 and 1:11, both follow a full stop in all three (MEASURED), and the account of Diotrephes is closed with a full stop in all three at 1:10 (MEASURED). Second rival: 9-11, with the command not to imitate evil closing the Diotrephes account. Not taken: 1:11 pairs evil with good and turns to the one who does good, which 1:12 names (INFERRED). Size is no ground: the row is {WW('1.9','1.10')} WEB words (MEASURED).""",
"Report on Diotrephes's refusal and the elder's intended response", "narrative_report", U3, "medium",
f"""Wrote to the assembly; loving to be first; does not receive us; if I come I will remind of his works; talking nonsense with evil words; does not receive the brothers, hinders those who want to, casts them out of the assembly (EXTRACTED for the words). The {lab(K_PON)} {st(K_PON)} at {vl(PON)} only (MEASURED). The {lab(K_ELTH)} {st(K_ELTH)} at {vl(ELTH)} only (MEASURED): the elder's threatened coming (1:10) is not taken up again until the hoped-for visit of 1:14, which uses another verb (INFERRED). Confidence @CONF@ because both seams are B and the rival 9-12 is live; the onset is connective-free.""")

# ================= W1-4  11-12 =================
emit(("1.11", "1.12"),
f"""Onset near: {q('1.11',0,7)} (EXTRACTED). Onset far: {q('1.10',28,32)}, {stop('1.10')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('1.11',8,13)}; {q('1.11',14,19)}, {stop('1.11')} (EXTRACTED and MEASURED). Inner seam 11/12, argued and kept inside: sentence-safe in all three, with no WEB paragraph start at 1:12 (MEASURED), and {q('1.12',0,3)} (EXTRACTED) has no connective among its first two words (MEASURED); but the one who does good (1:11) is read as introducing the commended Demetrius (INFERRED), and 1:11 alone is a command with its two maxims and nothing to apply them to; near face B, far face B. Close near: {q('1.12',9,12)}, {q('1.12',13,20)}, {stop('1.12')} (EXTRACTED and MEASURED): the writer's own testimony closes the commendation; the {lab(K_MARTYR)} {st(K_MARTYR)} at {vl(MARTYR)} (MEASURED, the same in the staged SBLGNT), three times in 1:12. Close far: {q('1.13',0,5)} (EXTRACTED): no connective among its first two words (MEASURED), the closing formula of unwritten things (INFERRED); the {lab(K_GRAPH)} {st(K_GRAPH)} at {vl(GRAPH)} (MEASURED, the same in the staged SBLGNT). Close seam grade A (hard seam 12/13): near face A (the testimony closed with a full stop in all three, MEASURED); far face A (a connective-free onset that turns to the writer's own plans, INFERRED).""",
[f"{W('1.11','1.12')} Beloved, don't imitate that which is evil, but that which is good; he who does good is of God; Demetrius has the testimony of all, and of the truth itself; we also testify, and you know that our testimony is true",
 f"{q('1.11',0,4)} [WARRANT-onset:near] third vocative and command",
 f"{q('1.10',28,32)} [WARRANT-onset:far] the account closed, full stop",
 f"{q('1.12',0,3)} inner commendation of Demetrius, kept inside",
 f"{q('1.12',13,20)} [WARRANT-close:near] the writer's testimony, full stop",
 f"{q('1.13',0,2)} [WARRANT-close:far] connective-free closing formula"],
f"""Two rows, 11 ({WW('1.11','1.11')} WEB words) and 12 ({WW('1.12','1.12')} WEB words) (MEASURED), sentence-safe at 1:11 in all three (MEASURED). Not taken: 1:11 holds a command and two maxims and no participant, and its 'good' is read as pointing on to the commended Demetrius (INFERRED). Second rival: 9-11 and 12, argued in the previous row and not taken there. Third rival: join 12 to 13-14 as a closing commendation; not taken: 1:12 ends with a full stop in all three and 1:13 opens connective-free with the formula of unwritten things (MEASURED for the marks, INFERRED for the reading).""",
"Exhortation to imitate the good, and commendation of Demetrius", "commendation", U4, "medium_low",
f"""Do not imitate evil but good; doing good is from God, doing evil has not seen God; Demetrius has testimony from all and from the truth itself; our testimony is true (EXTRACTED for the words). The {lab(K_THEO)} {st(K_THEO)} at {vl(THEO)} (MEASURED). The {lab(K_ALETH)} {st(K_ALETH)} at {vl(ALETH)} (MEASURED, the same in the staged SBLGNT): truth closes the body at 1:12 as it opened the letter (INFERRED). Confidence @CONF@ because the onset is read as glancing back at Diotrephes (near face B), the inner seam 11/12 is sentence-safe, and two rivals are live.""")

# ================= W1-5  13-14 =================
emit(("1.13", "1.14"),
f"""Onset near: {q('1.13',0,11)} (EXTRACTED). Onset far: {q('1.12',13,20)}, {stop('1.12')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: RP ends 1:13 with a raised point, the staged SBLGNT the same, and WEB with a semicolon (MEASURED), and {q('1.14',0,4)} (EXTRACTED) carries the form {TLW((1, 14), 1)}, so no row can end at 1:13 (INFERRED). Then {q('1.14',5,9)} (EXTRACTED); the {plab(K_STOMA)} stands at {vl(STOMA)} only (MEASURED, the same in the staged SBLGNT). Numbering zone: the greetings {q('1.14',10,20)} (EXTRACTED) are WEB/RP 1:14 and stand in the staged SBLGNT as its verse 1:15, {s('1.15',0,1)} ... {s('1.15',5,8)} (EXTRACTED; SBLGNT's numbering of the second half of WEB/RP 1:14, MEASURED, verse_check.json); this row is keyed to WEB and ends at 3John.1.14. WEB marks a paragraph inside 1:14 before 'Peace be to you' (MEASURED, {BOOK}_web_paras.txt): a row can end only at a verse end without a continuation flag, so that mark could carry a seam only by a designed mid-verse end, and the greetings are not parted from the visit plan (INFERRED). The {lab(K_FRIENDS, 'eq')} {st(K_FRIENDS)} at {vl(FRIENDS)} only in RP and at {vl(FRIENDS_S)} in the staged SBLGNT (MEASURED; the same words under SBLGNT's numbering). Close near: {q('1.14',16,20)}, {stop('1.14')} (EXTRACTED and MEASURED). Close seam: book end, no far face; grade A.""",
[f"{W('1.13','1.14')} I had many things to write to you, but I am unwilling to write to you with ink and pen; but I hope to see you soon; then we will speak face to face; peace be to you; the friends greet you; greet the friends by name",
 f"{q('1.13',0,2)} [WARRANT-onset:near] connective-free closing formula",
 f"{q('1.12',13,20)} [WARRANT-onset:far] the writer's testimony closed, full stop",
 f"{q('1.14',10,11)} greetings, SBLGNT 1:15 (sbl:3John.1.15), kept inside",
 f"{q('1.14',16,20)} [WARRANT-close:near] last greeting at book end"],
f"""Two parts, 13-14a (visit plan) and 14b (greetings, SBLGNT 1:15) (MEASURED for the numbering and the WEB paragraph mark inside 1:14): the SBLGNT verse division and the WEB paragraph mark both fall before 'Peace be to you'. Not taken: a row ending inside 1:14 needs a designed continuation, and the visit plan and the greetings are the two parts of one letter closing, as in the parallel close of 2 John (INFERRED); neither a verse number of the secondary edition nor WEB paragraphing licenses a seam (method §4, §7). Second rival: join 13-14 to 11-12. Not taken: 1:12 closes the commendation with a full stop in all three and 1:13 opens connective-free with the formula of unwritten things (MEASURED for the marks, INFERRED for the reading).""",
"Letter closing: visit plan, peace wish and greetings", "letter_closing", U5, "medium",
f"""Many things to write; not with ink and pen; hope to see you soon and speak mouth to mouth; peace to you; the friends greet you; greet the friends by name (EXTRACTED for the words). Confidence @CONF@, not high, because WEB marks a paragraph inside 1:14 and the staged SBLGNT starts a verse at the same place (MEASURED), so the one inner break is sentence-safe and marked in two layers, though only a designed mid-verse end could use it; the onset is connective-free after a full stop in all three and the close is the book end.""")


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
