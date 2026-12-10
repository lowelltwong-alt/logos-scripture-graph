#!/usr/bin/env python3
"""Writer W1 build: Jude 1-25 (T753, lean process v1, one writer part). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index (q = RP,
s = SBLGNT); every count and every only/none/absent claim is computed and asserted here; every stem label is generated from the
exact search key it names (lab for word-start keys or equal forms, plab for a phrase of consecutive words); every SBLGNT difference
inside a quoted span is disclosed by collation. Refuses to write on a failed assert. Template: sp_durable/2Pet/writer/W1_build.py."""
BOOK = "Jude"
NV = 25          # one chapter, refs Jude.1.N
ZONE = {}        # no numbering zone (MEASURED, verse_check.json)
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


BK0, BK1 = "1.1", "1.25"   # whole book: every "only" / "none" claim is made over this range
assert MID_ALL == [] and PARA_ALL == [(1, 1), (1, 3), (1, 5), (1, 17), (1, 20), (1, 24)], (PARA_ALL, MID_ALL)

# ---- full stops, asserted ----
RP_STOPS = stops(RP, BK0, BK1)
assert RP_STOPS == [(1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (1, 7), (1, 8), (1, 9), (1, 10), (1, 11), (1, 13), (1, 15), (1, 16), (1, 18), (1, 19), (1, 21), (1, 23), (1, 25)], RP_STOPS
assert [k for k in KEYS if QM in RP[k]] == [] and [k for k in SKEYS if QM in SBL[k]] == []
for c in ("1.2", "1.4", "1.10", "1.13", "1.16", "1.19", "1.23"):
    assert ends(RP, c, ".") and ends(SBL, c, ".") and WEB[key(c)].rstrip().rstrip("”").rstrip().endswith((".", "!")), c
assert ends(RP, "1.25", ".") and ends(SBL, "1.25", ".") and WEB[(1, 25)].rstrip().endswith(".")
assert ends(RP, "1.1", "·") and ends(SBL, "1.1", "·") and WEB[(1, 1)].rstrip().endswith(":") and RP[(1, 2)][0].islower()
assert ends(RP, "1.7", ".") and ends(SBL, "1.7", ".") and WEB[(1, 7)].rstrip().endswith(".")
assert ends(RP, "1.5", ".") and ends(SBL, "1.5", ",") and ends(RP, "1.6", ".") and ends(SBL, "1.6", "·")
SBL_STOPS_5_7 = [k for k in rng("1.5", "1.7") if "." in SBL[k]]; assert SBL_STOPS_5_7 == [(1, 7)]
assert ends(RP, "1.12", "·") and ends(SBL, "1.12", ",") and WEB[(1, 12)].rstrip().endswith(";") and RP[(1, 13)][0].islower()
assert ends(RP, "1.14", ",") and WEB[(1, 14)].rstrip().endswith(",") and ends(RP, "1.17", "·") and ends(SBL, "1.17", "·")
assert ends(RP, "1.20", ",") and ends(RP, "1.22", "·") and WEB[(1, 22)].rstrip().endswith(",") and ends(RP, "1.24", ",") and WEB[(1, 24)].rstrip().endswith(",")
# speech and citation: WEB quotation marks, and each stands in one row with its introduction (checked again after the rows)
WEB_QUOTE = [k for k in KEYS if "“" in WEB[k] or "”" in WEB[k]]; assert WEB_QUOTE == [(1, 9), (1, 14), (1, 15), (1, 18)], WEB_QUOTE
assert "“" in WEB[(1, 9)] and "”" in WEB[(1, 9)] and "“" in WEB[(1, 14)] and "”" in WEB[(1, 15)] and "“" in WEB[(1, 18)] and "”" in WEB[(1, 18)]
SPEECH = [("1.9", "1.9"), ("1.14", "1.15"), ("1.18", "1.18")]
# head words
CONN = ("γαρ", "δε", "ουν", "και", "οτι", "διο", "αλλα", "αλλ")
assert first_word((1, 3)) == "αγαπητοι" and norm(RP[(1, 4)].split()[1]) == "γαρ"
assert first_word((1, 5)) == "υπομνησαι" and norm(RP[(1, 5)].split()[1]) == "δε" and norm(RP[(1, 6)].split()[1]) == "τε" and first_word((1, 7)) == "ωσ"
assert first_word((1, 8)) == "ομοιωσ" and norm(RP[(1, 8)].split()[3]) == "ουτοι" and norm(RP[(1, 9)].split()[1]) == "δε" and first_word((1, 10)) == "ουτοι"
assert first_word((1, 11)) == "ουαι" and norm(RP[(1, 11)].split()[1]) == "αυτοισ" and first_word((1, 12)) == "ουτοι"
assert first_word((1, 14)) == "προεφητευσεν" and [norm(w) for w in RP[(1, 14)].split()[1:4]] == ["δε", "και", "τουτοισ"]
assert first_word((1, 16)) == "ουτοι" and first_word((1, 19)) == "ουτοι"
assert [norm(w) for w in RP[(1, 17)].split()[:3]] == [norm(w) for w in RP[(1, 20)].split()[:3]] == ["υμεισ", "δε", "αγαπητοι"]
assert [norm(w) for w in RP[(1, 22)].split()[:3]] == ["και", "ουσ", "μεν"] and [norm(w) for w in RP[(1, 23)].split()[:2]] == ["ουσ", "δε"]
assert [norm(w) for w in RP[(1, 24)].split()[:3]] == ["τω", "δε", "δυναμενω"]
for k in ((1, 3), (1, 11)):
    assert not any(norm(w) in CONN for w in RP[k].split()[:2]), k   # no connective among the first two words

# ---- word censuses (whole book unless the range says otherwise), asserted ----
K_AGAPETOI = ("αγαπητοι",); AGAPETOI = hits(K_AGAPETOI, BK0, BK1, "eq"); assert AGAPETOI == [(1, 3), (1, 17), (1, 20)]
AGAPETOI_S = hits(K_AGAPETOI, BK0, BK1, "eq", SBL); assert AGAPETOI_S == AGAPETOI
K_HYMEIS = ("υμεισ",); HYMEIS = hits(K_HYMEIS, BK0, BK1, "eq"); assert HYMEIS == [(1, 17), (1, 20)]
HYMEIS_S = hits(K_HYMEIS, BK0, BK1, "eq", SBL); assert HYMEIS_S == HYMEIS
K_HOUTOI = ("ουτοι",); HOUTOI = hits(K_HOUTOI, BK0, BK1, "eq"); assert HOUTOI == [(1, 8), (1, 10), (1, 12), (1, 16), (1, 19)]
HOUTOI_S = hits(K_HOUTOI, BK0, BK1, "eq", SBL); assert HOUTOI_S == HOUTOI
K_TOUTOIS = ("τουτοισ",); TOUTOIS = hits(K_TOUTOIS, BK0, BK1, "eq"); assert TOUTOIS == [(1, 7), (1, 10), (1, 14)]
TOUTOIS_S = hits(K_TOUTOIS, BK0, BK1, "eq", SBL); assert TOUTOIS_S == TOUTOIS
K_GAR = ("γαρ",); GAR = hits(K_GAR, BK0, BK1, "eq"); assert GAR == [(1, 4)]
GAR_S = hits(K_GAR, BK0, BK1, "eq", SBL); assert GAR_S == GAR
K_REMIND = ("υπομνησ", "μνησθ"); REMIND = hits(K_REMIND, BK0, BK1); assert REMIND == [(1, 5), (1, 17)]
REMIND_S = hits(K_REMIND, BK0, BK1, wit=SBL); assert REMIND_S == REMIND
K_KRI = ("κρι",); KRI = hits(K_KRI, BK0, BK1); assert KRI == [(1, 4), (1, 6), (1, 9), (1, 15)]
KRI_S = hits(K_KRI, BK0, BK1, wit=SBL); assert KRI_S == KRI
K_HOMOI = ("ομοι",); HOMOI = hits(K_HOMOI, BK0, BK1); assert HOMOI == [(1, 7), (1, 8)]
HOMOI_S = hits(K_HOMOI, BK0, BK1, wit=SBL); assert HOMOI_S == HOMOI
K_SARK = ("σαρκ",); SARK = hits(K_SARK, BK0, BK1); assert SARK == [(1, 7), (1, 8), (1, 23)]
K_BLASPH = ("βλασφημ",); BLASPH = hits(K_BLASPH, BK0, BK1); assert BLASPH == [(1, 8), (1, 9), (1, 10)]
BLASPH_S = hits(K_BLASPH, BK0, BK1, wit=SBL); assert BLASPH_S == BLASPH
K_KYRIOS = ("κυριοσ",); KYRIOS = hits(K_KYRIOS, BK0, BK1, "eq"); assert KYRIOS == [(1, 5), (1, 9), (1, 14)]
KYRIOS_S = hits(K_KYRIOS, BK0, BK1, "eq", SBL); assert KYRIOS_S == [(1, 9), (1, 14)]
K_OUAI = ("ουαι",); OUAI = hits(K_OUAI, BK0, BK1, "eq"); assert OUAI == [(1, 11)]
K_TER = ("τηρ", "τετηρ"); TER = hits(K_TER, BK0, BK1); assert TER == [(1, 1), (1, 6), (1, 6), (1, 13), (1, 21)]
TER_S = hits(K_TER, BK0, BK1, wit=SBL); assert TER_S == TER
K_ZOPH = ("ζοφ",); ZOPH = hits(K_ZOPH, BK0, BK1); assert ZOPH == [(1, 6), (1, 13)]
ZOPH_S = hits(K_ZOPH, BK0, BK1, wit=SBL); assert ZOPH_S == ZOPH
K_PLAN = ("πλαν",); PLAN = hits(K_PLAN, BK0, BK1); assert PLAN == [(1, 11), (1, 13)]
K_ASEB = ("ασεβ",); ASEB = hits(K_ASEB, BK0, BK1); assert ASEB == [(1, 4), (1, 15), (1, 15), (1, 15), (1, 18)]
ASEB_S = hits(K_ASEB, BK0, BK1, wit=SBL); assert ASEB_S == ASEB
K_EPITH = ("επιθυμ",); EPITH = hits(K_EPITH, BK0, BK1); assert EPITH == [(1, 16), (1, 18)]
K_POREU = ("πορευ",); POREU = hits(K_POREU, BK0, BK1); assert POREU == [(1, 16), (1, 18)]
POREU_S = hits(K_POREU, BK0, BK1, wit=SBL); assert POREU_S == POREU
K_PNEUM = ("πνευμ",); PNEUM = hits(K_PNEUM, BK0, BK1); assert PNEUM == [(1, 19), (1, 20)]
K_MERCY = ("ελεοσ", "ελεειτε"); MERCY = hits(K_MERCY, BK0, BK1, "eq"); assert MERCY == [(1, 2), (1, 21), (1, 22)]
MERCY_S = hits(K_MERCY, BK0, BK1, "eq", SBL); assert MERCY_S == [(1, 2), (1, 21)]
K_DOX = ("δοξ",); DOX = hits(K_DOX, BK0, BK1); assert DOX == [(1, 8), (1, 24), (1, 25)]
K_AMEN = ("αμην",); AMEN = hits(K_AMEN, BK0, BK1, "eq"); assert AMEN == [(1, 25)]
AMEN_S = hits(K_AMEN, BK0, BK1, "eq", SBL); assert AMEN_S == AMEN
K_HOUS = ("ουσ",); HOUS = hits(K_HOUS, BK0, BK1, "eq"); assert HOUS == [(1, 22), (1, 23)]
HOUS_S = hits(K_HOUS, BK0, BK1, "eq", SBL); assert HOUS_S == [(1, 22), (1, 23), (1, 23)]
assert ends(SBL, "1.21", ".") and WEB[(1, 21)].rstrip().endswith(".")
K_IDOU = ("ιδου",); IDOU = hits(K_IDOU, BK0, BK1, "eq"); assert IDOU == [(1, 14)]
K_LEGON = ("λεγων", "ειπεν", "ελεγον"); LEGON = hits(K_LEGON, BK0, BK1, "eq"); assert LEGON == [(1, 9), (1, 14), (1, 18)]
LEGON_S = hits(K_LEGON, BK0, BK1, "eq", SBL); assert LEGON_S == LEGON

U1 = "U1 (Opening, 1-2)"
U2 = "U2 (Occasion, 3-4)"
U35 = "U3 (Three examples of judgment, 5-7) with the first part of U4 (the intruders and Michael, 8-10)"
U4 = "U4 (The intruders: Cain, Balaam, Korah, 11-13)"
U5 = "U5 (Enoch's prophecy, 14-16)"
U6 = "U6 (The apostles' warning, 17-19)"
U7 = "U7 (Exhortation, 20-23)"
U8 = "U8 (Doxology, 24-25)"
TLW = lambda k, i: tl(norm(RP[k].split()[i]))

# ================= W1-1  1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: {q('1.1',0,6)} (EXTRACTED): the sender formula that opens the book; there is no far face (book start). Onset seam grade A. Inside: {q('1.1',7,16)} (EXTRACTED; see the disclosure below): RP ends 1:1 with a raised point and WEB with a colon, and 1:2 opens lower-case (MEASURED), so no row can end at 1:1 (INFERRED). Close near: {q('1.2',0,6)}, {stop('1.2')} (EXTRACTED and MEASURED): the wish closes the prescript. Close far: {q('1.3',0,4)} (EXTRACTED): a vocative with no connective among its first two words (MEASURED), and the writer's own account of why he writes; the {lab(K_AGAPETOI, 'eq')} {st(K_AGAPETOI)} at {vl(AGAPETOI)} only (MEASURED, the same in the staged SBLGNT). Close seam grade A (hard seam 2/3): near face A (the wish closed with a full stop in all three, MEASURED); far face A (a connective-free vocative onset that turns from the greeting to the occasion of writing, INFERRED).""",
[f"{W('1.1','1.2')} Jude, a servant of Jesus Christ, and brother of James, to those who are called, sanctified by God the Father, and kept for Jesus Christ; may mercy, peace, and love be multiplied to you",
 f"{q('1.1',0,3)} [WARRANT-onset:near] sender formula at book start",
 f"{q('1.2',0,6)} [WARRANT-close:near] the wish closed, full stop",
 f"{q('1.3',0,2)} [WARRANT-close:far] vocative, the occasion of writing"],
f"""One row 1-4 ({WW('1.1','1.4')} WEB words, MEASURED): prescript and occasion as one letter opening. Not taken: 1:2 closes the wish with a full stop in all three, and 1:3 opens with a vocative and no connective and turns to the occasion (MEASURED for the marks, INFERRED for the reading); the occasion is the body's first move, not part of the greeting (INFERRED). Size is no ground: the row is {WW('1.1','1.2')} WEB words (MEASURED), and the shortness of the letter does not license joining the prescript to the occasion.""",
"Letter prescript and wish", "letter_opening", U1, "high",
f"""Sender (Jude, servant of Jesus Christ, brother of James); addressees (called, in God the Father, kept for Jesus Christ); the triple wish of mercy, peace and love (EXTRACTED for the words). The {lab(K_TER)} {st(K_TER)} at {vl(TER)} (MEASURED, the same in the staged SBLGNT): the readers kept (1:1), the angels who did not keep and are kept (1:6), the darkness kept (1:13), and keep yourselves (1:21) (INFERRED). The {lab(K_MERCY, 'eq')} {st(K_MERCY)} at {vl(MERCY)} (MEASURED; in the staged SBLGNT at {vl(MERCY_S)}, where 1:22 reads another form, see that row). Confidence @CONF@ because the onset is the book start and the close is a full stop in all three followed by a connective-free vocative; there is no live rival.""")

# ================= W1-2  3-4 =================
emit(("1.3", "1.4"),
f"""Onset near: {q('1.3',0,9)} (EXTRACTED). Onset far: {q('1.2',0,6)}, {stop('1.2')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: {q('1.3',10,21)}, {stop('1.3')} (EXTRACTED and MEASURED): the appeal to contend for the faith. Inner seam 3/4, argued and kept inside: sentence-safe in all three, but {q('1.4',0,3)} (EXTRACTED) carries the form {TLW((1, 4), 1)} as its second word, and the {lab(K_GAR, 'eq')} {st(K_GAR)} at {vl(GAR)} only (MEASURED, the same in the staged SBLGNT): 1:4 gives the reason for the appeal of 1:3 (INFERRED); near face C, far face A. Close near: {q('1.4',4,10)} ... {q('1.4',20,30)}, {stop('1.4')} (EXTRACTED and MEASURED): the intruders described as ungodly and as denying the Master closes the occasion. Close far: {q('1.5',0,3)} (EXTRACTED): the reminder formula with the form {TLW((1, 5), 1)}; the {lab(K_REMIND)} {st(K_REMIND)} at {vl(REMIND)} only (MEASURED, the same in the staged SBLGNT), so the two reminders open 1:5 and 1:17 (INFERRED). Close seam grade B (hard seam 4/5): near face A (the description closed with a full stop in all three, MEASURED); far face B (a formula that opens the examples, but its particle and the judgment it illustrates tie it to 1:4: the {lab(K_KRI)} {st(K_KRI)} at {vl(KRI)}, MEASURED, the same in the staged SBLGNT; INFERRED for the reading).""",
[f"{W('1.3','1.4')} Beloved, while I was very eager to write to you about our common salvation, I was constrained to write to you exhorting you to contend earnestly for the faith; for there are certain men who crept in secretly, long ago written about for this condemnation; denying our only Master, God, and Lord, Jesus Christ",
 f"{q('1.3',0,2)} [WARRANT-onset:near] vocative, the occasion of writing",
 f"{q('1.2',0,6)} [WARRANT-onset:far] the wish closed, full stop",
 f"{q('1.4',0,1)} inner ground clause, kept inside",
 f"{q('1.4',20,30)} [WARRANT-close:near] the intruders described, full stop",
 f"{q('1.5',0,3)} [WARRANT-close:far] reminder formula opens the examples"],
f"""One row 3-7 ({WW('1.3','1.7')} WEB words, MEASURED): the occasion with the first examples, on the ground that 'this judgment' of 1:4 is what 1:5-7 illustrate. Not taken: 1:5 opens with a formula of reminding that the letter uses again only at 1:17 (MEASURED for the places), and turns from the present intruders to past examples (INFERRED); the judgment words run through 1:4-15 and join no one pair of rows. Second rival: 1-4 as the letter opening, argued in the previous row and not taken there. Third rival: 3 and 4 as two rows. Not taken: 1:4 is a {TLW((1, 4), 1)} clause grounding 1:3 (INFERRED).""",
"Occasion of the letter: appeal to contend for the faith, and its reason", "occasion_statement", U2, "medium",
f"""Eager to write about the common salvation; constrained to write; contend for the faith once delivered to the saints; certain men crept in; written of old for this judgment; ungodly; turning grace into licentiousness; denying the only Master (EXTRACTED for the words). The {lab(K_ASEB)} {st(K_ASEB)} at {vl(ASEB)} (MEASURED, the same in the staged SBLGNT): the ungodly of 1:4 return in Enoch's prophecy (1:15) and the apostles' saying (1:18) (INFERRED). Confidence @CONF@ because the close seam is B (far face B) and the rival 3-7 is live.""")

# ================= W1-3  5-10 =================
emit(("1.5", "1.10"),
f"""Onset near: {q('1.5',0,7)} (EXTRACTED). Onset far: {q('1.4',20,30)}, {stop('1.4')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('1.5',8,21)} (EXTRACTED; see the disclosure below); {q('1.6',0,4)} (EXTRACTED), joined to 1:5 by the form {TLW((1, 6), 1)}; {q('1.7',0,8)} ... {q('1.7',19,24)} (EXTRACTED). RP ends 1:5, 1:6 and 1:7 with full stops, and the staged SBLGNT has its first full stop in 1:5-7 at {vl(SBL_STOPS_5_7)} (MEASURED): the three examples. Inner seam 7/8 (hard seam), argued and kept inside: sentence-safe in all three, with no WEB paragraph start at 1:8 (MEASURED); but {q('1.8',0,4)} (EXTRACTED) opens with 'in the same way', and the {lab(K_HOMOI)} {st(K_HOMOI)} at {vl(HOMOI)} only (MEASURED, the same in the staged SBLGNT): 1:8 applies the example of 1:7 to 'these' (INFERRED); the {lab(K_SARK)} {st(K_SARK)} at {vl(SARK)} (MEASURED): the flesh gone after (1:7) and the flesh defiled (1:8). Near face C, far face A: the examples and their first application are one unit (INFERRED). Inner seam 8/9, kept inside: {q('1.9',0,4)} (EXTRACTED) opens with the form {TLW((1, 9), 1)} and contrasts the archangel's restraint with the slander of 1:8: the {lab(K_BLASPH)} {st(K_BLASPH)} at {vl(BLASPH)} only (MEASURED, the same in the staged SBLGNT). Michael's words stand with their introduction inside the row: {q('1.9',14,18)}, {q('1.9',19,23)} (EXTRACTED). Inner seam 9/10, kept inside: {q('1.10',0,6)} (EXTRACTED) answers Michael with 'but these', and its slander word closes the census above. Close near: {q('1.10',7,17)}, {stop('1.10')} (EXTRACTED and MEASURED). Close far: {q('1.11',0,1)} (EXTRACTED): a woe formula with no connective among its first two words (MEASURED); the {lab(K_OUAI, 'eq')} {st(K_OUAI)} at {vl(OUAI)} only (MEASURED). Close seam grade B (hard seam 10/11): near face A (the application closed with a full stop in all three, MEASURED); far face B (a new form, the woe with three new examples, but its pronoun refers to the 'these' of 1:10, INFERRED).""",
[f"{W('1.5','1.10')} Now I desire to remind you; the Lord, having saved a people out of the land of Egypt, afterward destroyed those who didn't believe; angels who didn't keep their first domain; Sodom and Gomorrah; yet in the same way these also in their dreaming defile the flesh, despise authority, and slander celestial beings; Michael, the archangel, said, May the Lord rebuke you; but these speak evil of whatever things they don't know",
 f"{q('1.5',0,3)} [WARRANT-onset:near] reminder formula opens the examples",
 f"{q('1.4',20,30)} [WARRANT-onset:far] the intruders described, full stop",
 f"{q('1.8',0,4)} inner application 'in the same way', kept inside (hard seam 7/8)",
 f"{q('1.9',19,23)} Michael's words, kept with their introduction",
 f"{q('1.10',7,17)} [WARRANT-close:near] the application closed, full stop",
 f"{q('1.11',0,1)} [WARRANT-close:far] woe formula"],
f"""Two rows, 5-7 ({WW('1.5','1.7')} WEB words) and 8-13 ({WW('1.8','1.13')} WEB words) (MEASURED): the three examples, then the intruders described; this follows the strategy's orientation units and is sentence-safe at 1:7 in all three (MEASURED). This rival is live. Not taken: 1:8 opens with 'in the same way' and applies 1:7 to 'these' (the {lab(K_HOMOI)} at {vl(HOMOI)} only, MEASURED), so the cut would part an example from its application (INFERRED); and the slander words at 1:8, 1:9 and 1:10 only (MEASURED) bind 8-10 to each other, not to 11-13. Second rival: three rows 5-7, 8-10, 11-13. Not taken for the same reason at 7/8 (INFERRED). Third rival: 5-13 as one row ({WW('1.5','1.13')} WEB words, MEASURED). Not taken: 1:11 opens a woe with three new examples, and 'these' at 1:12 applies them as 'these' at 1:8 and 1:10 apply 1:5-7 and 1:9 (the {lab(K_HOUTOI, 'eq')} at {vl(HOUTOI)}, MEASURED; INFERRED for the pattern).""",
"Examples of judgment and their application to the intruders; Michael's restraint", "warning_with_examples", U35, "medium_low",
f"""The Lord saved a people and destroyed the unbelieving; angels kept in bonds for judgment; Sodom and Gomorrah an example of eternal fire; dreamers who defile the flesh, reject lordship and slander glories; Michael did not dare bring a slanderous judgment; these slander what they do not know (EXTRACTED for the words). The {lab(K_TOUTOIS, 'eq')} {st(K_TOUTOIS)} at {vl(TOUTOIS)} (MEASURED, the same in the staged SBLGNT). The {lab(K_KYRIOS, 'eq')} {st(K_KYRIOS)} at {vl(KYRIOS)} in RP and at {vl(KYRIOS_S)} in the staged SBLGNT (MEASURED; at 1:5 the staged SBLGNT reads another name, see the disclosure). The {lab(K_LEGON, 'eq')} {st(K_LEGON)} at {vl(LEGON)} only (MEASURED, the same in the staged SBLGNT): each of the three speeches of the book has its verb of saying in the same verse as the words (INFERRED from the reading of 1:9, 1:14 and 1:18). Confidence @CONF@ because the onset seam is B, the inner seam 7/8 is sentence-safe with a live rival 5-7 | 8-13, and the close far face is B.""")

# ================= W1-4  11-13 =================
emit(("1.11", "1.13"),
f"""Onset near: {q('1.11',0,7)} (EXTRACTED). Onset far: {q('1.10',7,17)}, {stop('1.10')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: {q('1.11',8,14)}, {q('1.11',15,20)}, {stop('1.11')} (EXTRACTED and MEASURED): Cain, Balaam and Korah. Inner seam 11/12, kept inside: sentence-safe in all three, but {q('1.12',0,6)} (EXTRACTED) applies the three examples to 'these', as 1:8 and 1:10 apply theirs (the {lab(K_HOUTOI, 'eq')} {st(K_HOUTOI)} at {vl(HOUTOI)}, MEASURED, the same in the staged SBLGNT; INFERRED for the pattern); near face C, far face A. RP ends 1:12 with a raised point and 1:13 opens lower-case; WEB ends 1:12 with a semicolon (MEASURED): the metaphors of 1:12-13 are one sentence, so no row can end at 1:12. Close near: {q('1.13',0,6)}; {q('1.13',7,16)}, {stop('1.13')} (EXTRACTED and MEASURED): the {lab(K_ZOPH)} {st(K_ZOPH)} at {vl(ZOPH)} only (MEASURED, the same in the staged SBLGNT): the gloom kept for the angels (1:6) is kept for these (1:13) (INFERRED); the {lab(K_PLAN)} {st(K_PLAN)} at {vl(PLAN)} only (MEASURED): Balaam's error and the wandering stars (INFERRED). Close far: {q('1.14',0,8)} (EXTRACTED): the forms {TLW((1, 14), 1)} {TLW((1, 14), 2)} {TLW((1, 14), 3)} as its second to fourth words, 'also about these' (INFERRED), so the prophecy is introduced as bearing on the same people. Close seam grade B (hard seam 13/14): near face A (the metaphors closed with a full stop in all three, MEASURED); far face C (the onset points back by its dative pronoun and particles, INFERRED).""",
[f"{W('1.11','1.13')} Woe to them! For they went in the way of Cain, and ran riotously in the error of Balaam for hire, and perished in Korah's rebellion; these are hidden rocky reefs in your love feasts; clouds without water; autumn trees without fruit; wild waves of the sea; wandering stars, for whom the blackness of darkness has been reserved forever",
 f"{q('1.11',0,1)} [WARRANT-onset:near] woe formula",
 f"{q('1.10',7,17)} [WARRANT-onset:far] the application closed, full stop",
 f"{q('1.12',0,1)} inner application to 'these', kept inside",
 f"{q('1.13',7,16)} [WARRANT-close:near] darkness kept forever, full stop",
 f"{q('1.14',0,8)} [WARRANT-close:far] the prophecy introduced 'also about these'"],
f"""One row 11-16 ({WW('1.11','1.16')} WEB words, MEASURED): the woe and the prophecy as one indictment, since 1:14 introduces the prophecy as spoken 'also about these'. This rival is live. Not taken: 1:14 opens a new citation with its own verb of prophesying and its own application at 1:16 ('these are', MEASURED for the form at 1:16), as 1:11-13 has its own (INFERRED for the pattern); the woe ends with a full stop in all three at 1:13 (MEASURED). Second rival: 8-13, the strategy's orientation unit, argued in the previous row and not taken there. Size is no ground: the row is {WW('1.11','1.13')} WEB words (MEASURED).""",
"Woe oracle with three examples, and its application in metaphors", "woe_oracle", U4, "medium_low",
f"""Woe; the way of Cain, the error of Balaam for reward, the rebellion of Korah; hidden reefs at the love feasts; clouds without water; fruitless trees twice dead; wild waves foaming out their shame; wandering stars for whom the gloom of darkness is kept forever (EXTRACTED for the words). Confidence @CONF@ because the onset seam is B, the close far face is C (1:14 points back), and the rival 11-16 is live.""")

# ================= W1-5  14-16 =================
emit(("1.14", "1.16"),
f"""Onset near: {q('1.14',0,8)} (EXTRACTED). Onset far: {q('1.13',7,16)}, {stop('1.13')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face C, far face A). Enoch's words stand with their introduction inside the row: {q('1.14',9,15)} (EXTRACTED); RP and WEB end 1:14 with a comma (MEASURED), and the words run on in {q('1.15',0,3)} ... {q('1.15',18,28)}, {stop('1.15')} (EXTRACTED and MEASURED); WEB closes the quotation at 1:15 (MEASURED). The {lab(K_IDOU, 'eq')} {st(K_IDOU)} at {vl(IDOU)} only (MEASURED). The {lab(K_ASEB)} {st(K_ASEB)} at {vl(ASEB)} (MEASURED, the same in the staged SBLGNT): three times in the prophecy. Inner seam 15/16, argued and kept inside: sentence-safe in all three, but {q('1.16',0,3)} (EXTRACTED) applies the prophecy to 'these', as the {lab(K_HOUTOI, 'eq')} does at {vl(HOUTOI)} (MEASURED; INFERRED for the pattern), so the application is not parted from its text; near face C, far face A. Close near: {q('1.16',9,14)}, {q('1.16',15,18)}, {stop('1.16')} (EXTRACTED and MEASURED). Close far: {q('1.17',0,3)} (EXTRACTED): the {lab(K_HYMEIS, 'eq')} {st(K_HYMEIS)} at {vl(HYMEIS)} only (MEASURED, the same in the staged SBLGNT), with a vocative and an imperative of remembering; the {lab(K_REMIND)} {st(K_REMIND)} at {vl(REMIND)} only (MEASURED). Close seam grade A (hard seam 16/17): near face A (the application closed with a full stop in all three, MEASURED); far face A (the address turns from 'these' to 'you, beloved' with the second reminder formula of the letter, INFERRED; its particle marks the contrast, not a dependence).""",
[f"{W('1.14','1.16')} About these also Enoch, the seventh from Adam, prophesied, saying, Behold, the Lord came with ten thousands of his holy ones, to execute judgment on all, and to convict all the ungodly; these are murmurers and complainers, walking after their lusts",
 f"{q('1.14',0,8)} [WARRANT-onset:near] the prophecy introduced",
 f"{q('1.13',7,16)} [WARRANT-onset:far] darkness kept forever, full stop",
 f"{q('1.14',9,11)} Enoch's words, kept with their introduction",
 f"{q('1.16',0,3)} inner application to 'these', kept inside",
 f"{q('1.16',15,18)} [WARRANT-close:near] the application closed, full stop",
 f"{q('1.17',0,3)} [WARRANT-close:far] 'but you, beloved', remember"],
f"""One row 14-19 ({WW('1.14','1.19')} WEB words, MEASURED): the two prophecies, Enoch's and the apostles', with their applications. Not taken: 1:17 turns the address from 'these' to 'you, beloved' and opens with a reminder formula, the second of the two (MEASURED for the forms), and WEB starts a paragraph there (MEASURED, orientation only, no warrant). Second rival: 11-16, argued in the previous row and not taken there (INFERRED). Third rival: end at 1:15 and give 1:16 to what follows. Not taken: 1:16 applies the prophecy and would part an application from its text (INFERRED).""",
"Prophecy of Enoch and its application to the intruders", "prophetic_citation", U5, "medium_low",
f"""Enoch the seventh from Adam prophesied; the Lord came with his holy myriads to do judgment and to convict the ungodly of their ungodly deeds and hard words; grumblers, complainers, walking by their desires, mouths speaking arrogance, flattering for advantage (EXTRACTED for the words). The {lab(K_POREU)} {st(K_POREU)} at {vl(POREU)} only (MEASURED, the same in the staged SBLGNT) and the {lab(K_EPITH)} at {vl(EPITH)} only (MEASURED): 'walking by their desires' (1:16) is repeated in the apostles' saying (1:18) (INFERRED). Confidence @CONF@ because the onset points back ('also about these', near face C).""")

# ================= W1-6  17-19 =================
emit(("1.17", "1.19"),
f"""Onset near: {q('1.17',0,10)} (EXTRACTED). Onset far: {q('1.16',15,18)}, {stop('1.16')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). The apostles' saying stands with its introduction inside the row: RP ends 1:17 with a raised point (MEASURED), and {q('1.18',0,3)} (EXTRACTED; see the disclosure below) introduces {q('1.18',4,8)}, {q('1.18',9,15)}, {stop('1.18')} (EXTRACTED and MEASURED); WEB opens and closes the quotation at 1:18 (MEASURED). Inner seam 18/19, kept inside: sentence-safe in all three, but {q('1.19',0,3)} (EXTRACTED) applies the saying to 'these', the last of the five places of the {lab(K_HOUTOI, 'eq')} ({vl(HOUTOI)}, MEASURED, the same in the staged SBLGNT); near face C, far face A. Close near: {q('1.19',0,7)}, {stop('1.19')} (EXTRACTED and MEASURED): those without the Spirit; the {lab(K_PNEUM)} {st(K_PNEUM)} at {vl(PNEUM)} only (MEASURED). Close far: {q('1.20',0,8)} (EXTRACTED): the same first three words as 1:17 (MEASURED), and the readers' own building up in the Spirit (INFERRED). Close seam grade B (hard seam 19/20): near face A (the application closed with a full stop in all three, MEASURED); far face B (the address turns again from 'these' to 'you, beloved', and the WEB paragraph start at 1:20 is orientation only; but the repeated opening words also tie 1:20 to 1:17, INFERRED).""",
[f"{W('1.17','1.19')} But you, beloved, remember the words which have been spoken before by the apostles of our Lord Jesus Christ; they said to you, In the last time there will be mockers, walking after their own ungodly lusts; these are those who cause divisions and are sensual, not having the Spirit",
 f"{q('1.17',0,3)} [WARRANT-onset:near] 'but you, beloved', remember",
 f"{q('1.16',15,18)} [WARRANT-onset:far] the application closed, full stop",
 f"{q('1.18',0,3)} the apostles' saying, kept with its introduction",
 f"{q('1.19',0,7)} [WARRANT-close:near] application to 'these', full stop",
 f"{q('1.20',0,2)} [WARRANT-close:far] 'but you, beloved' again, building up"],
f"""One row 17-23 ({WW('1.17','1.23')} WEB words, MEASURED): one closing exhortation to the readers, since 1:17 and 1:20 open with the same three words. This rival is live. Not taken: 1:17-19 is a citation with its application to 'these', the last of the five text and application pairs that run from 1:5 (the {lab(K_HOUTOI, 'eq')} at {vl(HOUTOI)}, MEASURED; INFERRED for the pattern), while 1:20-23 has no citation and only commands to the readers (INFERRED). Second rival: 14-19, argued in the previous row and not taken there. Size is no ground: the row is {WW('1.17','1.19')} WEB words (MEASURED).""",
"The apostles' prediction remembered, and its application", "prophetic_citation", U6, "medium",
f"""Remember the words spoken before by the apostles; in the last time there will be scoffers walking by their own ungodly desires; these are the dividers, natural, not having the Spirit (EXTRACTED for the words). The {lab(K_AGAPETOI, 'eq')} {st(K_AGAPETOI)} at {vl(AGAPETOI)} only (MEASURED). Confidence @CONF@ because the onset seam is A but the close far face is B and the rival 17-23 is live.""")

# ================= W1-7  20-23 =================
emit(("1.20", "1.23"),
f"""Onset near: {q('1.20',0,8)} (EXTRACTED; see the disclosure below). Onset far: {q('1.19',0,7)}, {stop('1.19')} (EXTRACTED and MEASURED). Onset seam grade B, argued in the previous row (near face B, far face A). Inside: RP and WEB end 1:20 with a comma (MEASURED), and {q('1.21',0,4)}, {q('1.21',5,15)}, {stop('1.21')} (EXTRACTED and MEASURED) gives the main command. Inner seam 21/22, argued and kept inside: sentence-safe in all three, but {q('1.22',0,4)} (EXTRACTED; see the disclosure below) opens with the forms {TLW((1, 22), 0)} {TLW((1, 22), 1)} {TLW((1, 22), 2)}, and the {lab(K_MERCY, 'eq')} {st(K_MERCY)} at {vl(MERCY)} (MEASURED; in the staged SBLGNT at {vl(MERCY_S)}): waiting for the Lord's mercy (1:21) and showing mercy to others (1:22) (INFERRED); near face B, far face A. RP ends 1:22 with a raised point and WEB with a comma (MEASURED), and {q('1.23',0,4)} (EXTRACTED) answers the men of 1:22 with the form {TLW((1, 23), 1)}, so no row can end at 1:22. The {lab(K_HOUS, 'eq')} {st(K_HOUS)} at {vl(HOUS)} in RP and at {vl(HOUS_S)} in the staged SBLGNT (MEASURED): the staged SBLGNT reads three groups in 1:22-23 against two in RP, with critical signs (disclosed below; variant content beyond the two staged texts UNAVAILABLE). Close near: {q('1.23',5,7)}, {q('1.23',8,15)}, {stop('1.23')} (EXTRACTED and MEASURED). Close far: {q('1.24',0,5)} (EXTRACTED): the doxology formula, a dative of the one who is able (INFERRED); the {lab(K_DOX)} {st(K_DOX)} at {vl(DOX)} (MEASURED). Close seam grade A (hard seam 23/24): near face A (the command closed with a full stop in all three, MEASURED); far face A (the turn from commands to the readers to praise of God, INFERRED).""",
[f"{W('1.20','1.23')} But you, beloved, keep building up yourselves on your most holy faith, praying in the Holy Spirit; keep yourselves in God's love, looking for the mercy of our Lord Jesus Christ to eternal life; on some have compassion, making a distinction, and some save, snatching them out of the fire with fear",
 f"{q('1.20',0,2)} [WARRANT-onset:near] 'but you, beloved' again",
 f"{q('1.19',0,7)} [WARRANT-onset:far] application to 'these', full stop",
 f"{q('1.21',0,4)} main command, keep yourselves",
 f"{q('1.23',8,15)} [WARRANT-close:near] the last command closed, full stop",
 f"{q('1.24',0,2)} [WARRANT-close:far] doxology formula"],
f"""Two rows, 20-21 ({WW('1.20','1.21')} WEB words) and 22-23 ({WW('1.22','1.23')} WEB words) (MEASURED): care for oneself, then care for others; sentence-safe at 1:21 in all three (MEASURED). Not taken: 1:22 opens with the form {TLW((1, 22), 0)} and the mercy word links it to 1:21 (MEASURED for the forms, INFERRED for the reading), and 1:22-23 alone would be commands with no address. Second rival: 17-23, argued in the previous row and not taken there. Third rival: 20-25, the commands with the doxology. Not taken: 1:23 closes with a full stop in all three and 1:24 opens the doxology formula (MEASURED for the marks, INFERRED for the form).""",
"Closing exhortation: keep yourselves, and show mercy to others", "exhortation", U7, "medium",
f"""Building yourselves up on the most holy faith; praying in the Holy Spirit; keep yourselves in the love of God; waiting for the mercy of our Lord Jesus Christ to eternal life; mercy on those who doubt; save, snatching from the fire; hating the garment stained by the flesh (EXTRACTED for the words). The {lab(K_TER)} {st(K_TER)} at {vl(TER)} (MEASURED, the same in the staged SBLGNT): the readers kept (1:1) are told to keep themselves (1:21) (INFERRED). Confidence @CONF@ because the onset seam is B and two rivals are live; the close is a full stop in all three followed by the doxology.""")

# ================= W1-8  24-25 =================
emit(("1.24", "1.25"),
f"""Onset near: {q('1.24',0,5)} (EXTRACTED). Onset far: {q('1.23',8,15)}, {stop('1.23')} (EXTRACTED and MEASURED). Onset seam grade A, argued in the previous row (near face A, far face A). Inside: {q('1.24',6,14)} (EXTRACTED); RP and WEB end 1:24 with a comma (MEASURED), and the doxology runs on: {q('1.25',0,17)} (EXTRACTED; see the disclosure below: the staged SBLGNT has other and more words here, with critical signs). Close near: {q('1.25',18,18)}, {stop('1.25')} (EXTRACTED and MEASURED): the {lab(K_AMEN, 'eq')} {st(K_AMEN)} at {vl(AMEN)} only (MEASURED, the same in the staged SBLGNT). Close seam: book end, no far face; grade A.""",
[f"{W('1.24','1.25')} Now to him who is able to keep them from stumbling, and to present you faultless before the presence of his glory in great joy, to God our Savior, who alone is wise, be glory and majesty, dominion and power, both now and forever. Amen",
 f"{q('1.24',0,2)} [WARRANT-onset:near] doxology formula",
 f"{q('1.23',8,15)} [WARRANT-onset:far] the last command closed, full stop",
 f"{q('1.25',18,18)} [WARRANT-close:near] Amen at book end"],
f"""One row 20-25 ({WW('1.20','1.25')} WEB words, MEASURED), with the doxology as the end of the closing exhortation. Not taken: 1:23 ends the commands with a full stop in all three and 1:24 turns from the readers to God in the doxology form (MEASURED for the marks, INFERRED for the form); RP has no full stop in 1:24 and its first full stop in 1:25 stands before the closing Amen ({vl(stops(RP, '1.24', '1.25'))}, MEASURED; asserted below the row list), so the doxology is one RP sentence with its Amen. Size is no ground: the row is {WW('1.24','1.25')} WEB words (MEASURED), and the letter's shortness does not license joining it to the row before.""",
"Doxology", "doxology", U8, "high",
f"""To him who is able to guard from stumbling and present blameless before his glory with rejoicing; to the only God our Saviour; glory, majesty, power and authority, now and to all the ages; Amen (EXTRACTED for the words). Confidence @CONF@ because the onset is the doxology formula after a full stop in all three and the close is the book end; there is no sentence-safe inner break.""")

assert stops(RP, "1.24", "1.25") == [(1, 25)] and RP[(1, 25)].count(".") == 2 and RP[(1, 25)].split()[17].endswith(".")
# speech and citation: each WEB quotation lies wholly inside one row with its verb of saying (asserted)
for a, b in SPEECH:
    holder = [r for r in ROWS if key(r["span"].split("-")[0].split(".", 1)[1]) <= key(a) and key(b) <= key(r["span"].split("-")[1].split(".", 1)[1])]
    assert len(holder) == 1, (a, b)
assert all(any(k in hits(K_LEGON, a, b, "eq") for k in rng(a, b)) for a, b in SPEECH)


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
