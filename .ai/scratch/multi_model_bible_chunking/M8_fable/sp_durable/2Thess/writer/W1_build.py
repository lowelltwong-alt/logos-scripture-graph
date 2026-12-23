#!/usr/bin/env python3
"""Writer W1 build: 2 Thessalonians 1:1-3:18, the whole book (T742, lean process v1). Writer model claude-opus-5-5 (owner decision
2026-12-09); rows keep model_id M8_fable. Every Greek word in a row is sliced from the staged witness by word index
(q = RP, s = SBLGNT); every count is computed and asserted here. Refuses to write on a failed assert.
Template: sp_durable/1Thess/writer/W1_build.py."""
import json, re, sys, unicodedata, difflib
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
OUT = HERE / "W1.jsonl"


def load(name):
    d = {}
    for line in (SRC / f"2Thess_{name}.txt").read_text(encoding="utf-8").splitlines():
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
    USED.append((r, a, b)); return f"rp:2Thess.{r} {sl(RP, r, a, b)}"


def s(r, a, b):
    return f"sbl:2Thess.{r} {sl(SBL, r, a, b)}"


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
    return [k for k in rng(a, b) if WEB[k].rstrip().rstrip("”’\"'").rstrip()[-1] in ".?!"]


def web_words(a, b):
    return sum(len(WEB[k].split()) for k in rng(a, b))


def first_word(k):
    return norm(RP[k].split()[0])


B0, B1 = "1.1", "3.18"     # whole book (one writer part)
assert KEYS[0] == (1, 1) and KEYS[-1] == (3, 18) and len(KEYS) == 47

# ---- search keys (accent-stripped; never written into a row) ----
QM = ";"                          # the staged texts carry the Greek question mark as U+003B


# ---- censuses, asserted ----
RP_STOPS = stops(RP, B0, B1)
assert RP_STOPS == [(1, 2), (1, 10), (1, 12), (2, 4), (2, 6), (2, 10), (2, 12), (2, 14), (2, 15), (2, 17), (3, 2), (3, 3), (3, 4),
                    (3, 5), (3, 6), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13), (3, 15), (3, 16), (3, 17), (3, 18)], RP_STOPS
SBL_STOPS = stops(SBL, B0, B1)
assert SBL_STOPS == [(1, 2), (1, 10), (1, 12), (2, 2), (2, 4), (2, 7), (2, 12), (2, 14), (2, 15), (2, 17), (3, 2), (3, 3), (3, 4), (3, 5),
                     (3, 6), (3, 9), (3, 10), (3, 12), (3, 13), (3, 15), (3, 16), (3, 17), (3, 18)], SBL_STOPS
RP_QM = [k for k in KEYS if QM in RP[k]]; assert RP_QM == [(2, 5)]
SBL_QM = [k for k in KEYS if QM in SBL[k]]; assert SBL_QM == [(2, 5)]
CLOSES = ["1.2", "1.12", "2.12", "2.17", "3.5", "3.15", "3.18"]
for c in CLOSES:
    assert ends(RP, c, ".") and ends(SBL, c, ".")
assert ends(RP, "1.1", "·") and ends(SBL, "1.1", "·")
RP_STOPS_1_3_12 = stops(RP, "1.3", "1.12"); assert RP_STOPS_1_3_12 == [(1, 10), (1, 12)]
SBL_STOPS_1_3_12 = stops(SBL, "1.3", "1.12"); assert SBL_STOPS_1_3_12 == [(1, 10), (1, 12)]
assert ends(RP, "1.3", "·") and ends(RP, "1.4", "·") and ends(RP, "1.5", "·") and ends(RP, "1.6", ",") and ends(RP, "1.9", ",")
assert ends(SBL, "1.4", ",") and ends(SBL, "1.5", ",")
RP_STOPS_2_1_12 = stops(RP, "2.1", "2.12"); assert RP_STOPS_2_1_12 == [(2, 4), (2, 6), (2, 10), (2, 12)]
SBL_STOPS_2_1_12 = stops(SBL, "2.1", "2.12"); assert SBL_STOPS_2_1_12 == [(2, 2), (2, 4), (2, 7), (2, 12)]
assert ends(RP, "2.7", ",") and ends(SBL, "2.7", ".") and ends(RP, "2.2", "·") and ends(SBL, "2.2", ".")
assert ends(SBL, "2.6", "·") and ends(SBL, "2.10", "·") and ends(SBL, "2.12", ".")
RP_STOPS_2_13_17 = stops(RP, "2.13", "2.17"); assert RP_STOPS_2_13_17 == [(2, 14), (2, 15), (2, 17)]
RP_STOPS_3_1_5 = stops(RP, "3.1", "3.5"); assert RP_STOPS_3_1_5 == [(3, 2), (3, 3), (3, 4), (3, 5)]
RP_STOPS_3_6_15 = stops(RP, "3.6", "3.15"); assert RP_STOPS_3_6_15 == [(3, 6), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13), (3, 15)]
assert ends(RP, "3.14", ",") and ends(SBL, "3.14", "·") and ends(SBL, "3.11", "·")
assert RP[(3, 16)].count(".") == 2 and SBL[(3, 16)].count(".") == 2

EUCHAR = hits(("ευχαριστ",), B0, B1); assert EUCHAR == [(1, 3), (2, 13)]
OPHEIL = hits(("οφειλομεν",), B0, B1, "eq"); assert OPHEIL == [(1, 3), (2, 13)]
PANTOTE = hits(("παντοτε",), B0, B1, "eq"); assert PANTOTE == [(1, 3), (1, 11), (2, 13)]
ADELPHOI = hits(("αδελφοι",), B0, B1, "eq"); assert ADELPHOI == [(1, 3), (2, 1), (2, 13), (2, 15), (3, 1), (3, 6), (3, 13)]
ADELPH_3 = hits(("αδελφ",), "3.6", "3.15"); assert ADELPH_3 == [(3, 6), (3, 6), (3, 13), (3, 15)]
ENDOX = hits(("ενδοξασθ",), B0, B1); assert ENDOX == [(1, 10), (1, 12)]
AXI = hits(("αξι", "καταξι"), B0, B1); assert AXI == [(1, 3), (1, 5), (1, 11)]
PROSEUCH = hits(("προσευχ",), B0, B1); assert PROSEUCH == [(1, 11), (3, 1)]
HEMER = hits(("ημερ",), B0, B1); assert HEMER == [(1, 10), (2, 2), (3, 8)]
APOKAL = hits(("αποκαλυ",), B0, B1); assert APOKAL == [(1, 7), (2, 3), (2, 6), (2, 8)]
PAROUS = hits(("παρουσ",), B0, B1); assert PAROUS == [(2, 1), (2, 8), (2, 9)]
ANOM = hits(("ανομ",), B0, B1); assert ANOM == [(2, 7), (2, 8)]
ANOM_S = hits(("ανομ",), B0, B1, wit=SBL); assert ANOM_S == [(2, 3), (2, 7), (2, 8)]
KATECH = hits(("κατεχ",), B0, B1); assert KATECH == [(2, 6), (2, 7)]
ENERG = hits(("ενεργ",), B0, B1); assert ENERG == [(2, 7), (2, 9), (2, 11)]
ALETH = hits(("αληθει",), B0, B1); assert ALETH == [(2, 10), (2, 12), (2, 13)]
ERWT = hits(("ερωτ",), B0, B1); assert ERWT == [(2, 1)]
LOIP = hits(("λοιπ",), B0, B1); assert LOIP == [(3, 1)]
AUTOS_DE = phrase(B0, B1, ("αυτοσ", "δε")); assert AUTOS_DE == [(2, 16), (3, 16)]
HO_DE_KYRIOS = phrase(B0, B1, ("ο", "δε", "κυριοσ")); assert HO_DE_KYRIOS == [(3, 5)]
STERIX = hits(("στηριξ",), B0, B1); assert STERIX == [(2, 17), (3, 3)]
KARDI = hits(("καρδι",), B0, B1); assert KARDI == [(2, 17), (3, 5)]
DIA_LOGOU = phrase(B0, B1, ("δια", "λογου")); assert DIA_LOGOU == [(2, 2), (2, 15)]
EPISTOL = hits(("επιστολ",), B0, B1); assert EPISTOL == [(2, 2), (2, 15), (3, 14), (3, 17)]
PARADOS = hits(("παραδοσ",), B0, B1); assert PARADOS == [(2, 15), (3, 6)]
PARANG = hits(("παραγγελ", "παρηγγελ"), B0, B1); assert PARANG == [(3, 4), (3, 6), (3, 10), (3, 12)]
ATAKT = hits(("ατακτ", "ητακτ"), B0, B1); assert ATAKT == [(3, 6), (3, 7), (3, 11)]
ERGAZ = hits(("εργαζ",), B0, B1); assert ERGAZ == [(3, 8), (3, 10), (3, 11), (3, 12)]
MIME = hits(("μιμε",), B0, B1); assert MIME == [(3, 7), (3, 9)]
PIST = hits(("πιστ",), "3.1", "3.5"); assert PIST == [(3, 2), (3, 3)]
EIREN = hits(("ειρην",), B0, B1); assert EIREN == [(1, 2), (3, 16), (3, 16)]
CHARI = hits(("χαρι",), B0, B1); assert CHARI == [(1, 2), (1, 12), (2, 16), (3, 18)]
META_PANTON = phrase(B0, B1, ("μετα", "παντων", "υμων")); assert META_PANTON == [(3, 16), (3, 18)]
PAUL = hits(("παυλ",), B0, B1); assert PAUL == [(1, 1), (3, 17)]
AMEN = hits(("αμην",), B0, B1, "eq"); assert AMEN == [(3, 18)]
AMEN_S = hits(("αμην",), B0, B1, "eq", SBL); assert AMEN_S == []
DIA_TOUTO = phrase(B0, B1, ("δια", "τουτο")); assert DIA_TOUTO == [(2, 11)]
assert first_word((1, 3)) == "ευχαριστειν" and first_word((1, 11)) == "εισ" and norm(RP[(1, 11)].split()[1]) == "ο"
assert first_word((2, 1)) == "ερωτωμεν" and first_word((2, 13)) == "ημεισ" and first_word((2, 15)) == "αρα" and first_word((2, 16)) == "αυτοσ"
assert first_word((3, 1)) == "το" and first_word((3, 6)) == "παραγγελλομεν" and first_word((3, 13)) == "υμεισ" and first_word((3, 16)) == "αυτοσ"
assert first_word((2, 5)) == "ου" and first_word((2, 11)) == "και" and first_word((3, 11)) == "ακουομεν" and first_word((3, 17)) == "ο"
assert all(norm(RP[(c, v)].split()[1]) == "δε" for c, v in [(2, 1), (2, 13), (2, 16), (3, 6), (3, 13), (3, 16)])
assert norm(RP[(3, 11)].split()[1]) == "γαρ" and norm(RP[(3, 7)].split()[1]) == "γαρ" and norm(RP[(2, 7)].split()[1]) == "γαρ"
assert norm(RP[(2, 3)].split()[19]) == "αμαρτιασ" and norm(SBL[(2, 3)].split()[19]) == "ανομιασ"
assert norm(RP[(2, 2)].split()[29]) == "χριστου" and norm(SBL[(2, 2)].split()[-1]) == "κυριου"
assert norm(RP[(2, 17)].split()[6]) == "υμασ" and "υμασ" not in [norm(w) for w in SBL[(2, 17)].split()]

WEB_WORDS = {sp: web_words(*sp) for sp in [("1.1", "1.2"), ("1.3", "1.10"), ("1.11", "1.12"), ("1.3", "1.12"), ("2.1", "2.12"),
                                            ("2.1", "2.4"), ("2.5", "2.12"), ("2.13", "2.17"), ("2.13", "2.15"), ("2.16", "2.17"),
                                            ("3.1", "3.5"), ("2.13", "3.5"), ("3.6", "3.15"), ("3.6", "3.12"), ("3.13", "3.15"),
                                            ("3.6", "3.16"), ("3.16", "3.18"), ("3.17", "3.18"), ("2.1", "2.15")]}
assert WEB_WORDS == {("1.1", "1.2"): 33, ("1.3", "1.10"): 204, ("1.11", "1.12"): 59, ("1.3", "1.12"): 263, ("2.1", "2.12"): 271,
                     ("2.1", "2.4"): 111, ("2.5", "2.12"): 160, ("2.13", "2.17"): 112, ("2.13", "2.15"): 77, ("2.16", "2.17"): 35,
                     ("3.1", "3.5"): 89, ("2.13", "3.5"): 201, ("3.6", "3.15"): 221, ("3.6", "3.12"): 170, ("3.13", "3.15"): 51,
                     ("3.6", "3.16"): 243, ("3.16", "3.18"): 55, ("3.17", "3.18"): 33, ("2.1", "2.15"): 348}, WEB_WORDS
WEB_END_1_3_12 = web_ends("1.3", "1.12"); assert WEB_END_1_3_12 == [(1, 4), (1, 5), (1, 10), (1, 12)], WEB_END_1_3_12
WEB_END_2_1_12 = web_ends("2.1", "2.12"); assert WEB_END_2_1_12 == [(2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (2, 7), (2, 10), (2, 12)], WEB_END_2_1_12
WEB_END_3_6_15 = web_ends("3.6", "3.15"); assert WEB_END_3_6_15 == [(3, 6), (3, 8), (3, 9), (3, 10), (3, 11), (3, 12), (3, 13), (3, 14), (3, 15)], WEB_END_3_6_15

# ---- WEB paragraph starts ----
PARA = set(); ch = None; flag = False
for line in (SRC / "2Thess_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ 2 THESSALONIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1)))); flag = False
assert sorted(PARA) == [(1, 1), (1, 3), (1, 11), (2, 1), (2, 13), (2, 16), (3, 1), (3, 6), (3, 13), (3, 16), (3, 17)], sorted(PARA)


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
    return f"rp:2Thess.{r} {sl(RP, r, a, b)} against sbl:2Thess.{c}.{v} {text}"


ROWS = []
COUNT_NOTE = (" Counts in this row are by script (W1_build.py) over the staged RP text on word forms lower-cased with accents"
              " and breathings removed (final sigma folded); forms and stems are named in Latin letters; 'stem X-' counts words"
              " beginning with that letter-string (so a compound with a prefix in front is not counted unless its own key is named),"
              " 'form X' counts words equal to it, and 'phrase X Y' counts consecutive words equal to them; a list with a verse twice"
              " means two hits in that verse; WEB word counts are whitespace tokens of 2Thess_web.txt; no morphology layer stands"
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
              + (", ".join(f"2Thess.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (f" WEB paragraph starts inside the span after its first verse (MEASURED, 2Thess_web_paras.txt): {vl(inner)}; "
              f"the onset verse {'is' if ks[0] in PARA else 'is not'} a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    last = key(b)
    rp_end = RP[last][-1]
    signals = [f"RP ends 2Thess.{b} with '{rp_end}' (MEASURED)",
               f"{'WEB paragraph mark' if ks[0] in PARA else 'no WEB paragraph mark'} before {a} (MEASURED, orientation only)"]
    ROWS.append({
        "decision_id": f"W1-{n}", "book": "2Thess", "model_id": "M8_fable", "writer_part": "W1",
        "span": f"2Thess.{a}-2Thess.{b}", "boundary_rationale": rationale.strip(), "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected.strip(), "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes,
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": continuation, "writer_model": "claude-opus-5-5",
        "observed_substrate_signals": signals, "strong_or_hebrew_tags_used": [],
        "candidate_hold_state": None, "candidate_hold_basis": None})


def qstop(r):
    assert RP[key(r)].endswith(QM) and SBL[key(r)].endswith(QM), r
    return "with the question mark in RP (and in the staged SBLGNT)"


P1 = "P01 (Opening, 1:1-2)"
P2 = "P02 (Thanksgiving, just judgment and prayer report, 1:3-12)"
P3 = "P03 (The day of the Lord and the man of lawlessness, 2:1-12)"
P4 = "P04 (Second thanksgiving, exhortation and prayer-wish, 2:13-17)"
P5 = "P05 (Request for prayer and confidence, 3:1-5)"
P6 = "P06 (The disorderly, 3:6-15)"
P7 = "P07 (Closing, 3:16-18)"
W = lambda a, b: f"web:2Thess.{a}-2Thess.{b}"

# ================= W1-1  1:1-2 =================
emit(("1.1", "1.2"),
f"""Onset near: the letter begins with the sender formula, {q('1.1',0,4)}, three senders and no title (EXTRACTED); onset seam grade A, the letter opening. Inside: the addressees {q('1.1',5,15)} (EXTRACTED), which RP ends with a raised point, as does the staged SBLGNT (MEASURED); the greeting stands in 1:2 with no verb of its own and completes the prescript (INFERRED), so 1:1 and 1:2 are one sentence. Close near: the greeting {q('1.2',0,11)}, {stop('1.2')} (EXTRACTED; RP's first full stop in the book stands at the end of 1:2, MEASURED). Close far: {q('1.3',0,6)} with the vocative form {q('1.3',7,7)} (EXTRACTED): a verb of obligation and an infinitive of thanks head a new period with no connective particle (INFERRED from the EXTRACTED words); the stem eucharist- stands in RP 2 Thessalonians at {vl(EUCHAR)} only and the form opheilomen at {vl(OPHEIL)} only (MEASURED). Close seam grade A: near face A (the greeting closed by a full stop in both editions); far face A (a thanksgiving formula with a vocative opens the body, INFERRED).""",
[f"{W('1.1','1.2')} senders, addressees at Thessalonica, grace-and-peace greeting",
 f"{q('1.1',0,4)} [WARRANT-onset:near] sender formula heads the letter",
 f"{q('1.1',5,15)} addressees, raised point, inside the row",
 f"{q('1.2',0,11)} [WARRANT-close:near] greeting, full stop",
 f"{q('1.3',0,6)} [WARRANT-close:far] thanksgiving of obligation opens the body"],
f"""Close the row at the end of 1:1 and give the greeting to the next row, as the 1:1 verse division might suggest. Not taken (MEASURED and INFERRED): RP and the staged SBLGNT end 1:1 with a raised point and set their first full stop at the end of 1:2 (MEASURED), and the greeting of 1:2 has no verb and cannot head a unit (INFERRED); verse numbers never license a seam. Second rival: join the prescript to the thanksgiving as one epistolary frame (1:1-12, {WEB_WORDS[('1.1','1.2')] + WEB_WORDS[('1.3','1.12')]} WEB words, MEASURED); not taken, because 1:3 opens a new period with its own finite verb and a vocative after the full stop of 1:2 (MEASURED and EXTRACTED), and the prescript is a closed formula (INFERRED). No other rival is live.""",
"Pauline letter prescript (senders, addressees, greeting)", "prescript", P1, "high",
f"""Three senders named without apostolic title; addressees named as the assembly of the Thessalonians in God our Father and the Lord Jesus Christ; grace-and-peace greeting (EXTRACTED for the words). The stem Paul- stands in RP 2 Thessalonians at {vl(PAUL)} only (MEASURED): the sender's name returns in the autograph of 3:17. The stem eiren- stands at {vl(EIREN)} (MEASURED) and the stem chari- at {vl(CHARI)} (MEASURED): grace and peace of the greeting return in the closing (the echo is INFERRED). Witness pair: the staged SBLGNT has no 'our' after 'Father' in 1:2 and marks the place with a critical sign (see the disclosure below); no seam rests on the word. The row is short (see the WEB word count) because the prescript is a closed formula; length never licenses a seam.""")

# ================= W1-2  1:3-12 =================
emit(("1.3", "1.12"),
f"""Onset near: {q('1.3',0,6)}, {q('1.3',7,7)} (EXTRACTED). Onset far: the greeting closed with the full stop of 1:2 (MEASURED). Onset seam grade A (see W1-1). Inside: the ground {q('1.3',11,14)} (EXTRACTED), the result {q('1.4',0,5)} (EXTRACTED; the staged SBLGNT differs here, see the disclosure below; no seam rests on it), the appositional {q('1.5',0,5)} (EXTRACTED), the condition {q('1.6',0,4)} (EXTRACTED), the time of the requital {q('1.7',7,12)} (EXTRACTED; the stem apokalu- stands in RP 2 Thessalonians at {vl(APOKAL)}, MEASURED), the relative {q('1.9',0,2)} and the temporal {q('1.10',0,2)} (EXTRACTED), and the period ends {q('1.10',20,23)}, with the full stop in RP (EXTRACTED and MEASURED). From 1:3 to 1:10 RP sets no full stop before the end of 1:10: it ends 1:3, 1:4 and 1:5 with raised points and 1:6 and 1:9 with commas (MEASURED); the staged SBLGNT ends 1:4 and 1:5 with commas (MEASURED). RP full stops in 1:3-12 stand at {vl(RP_STOPS_1_3_12)} only (MEASURED; the same in the staged SBLGNT). The prayer report follows: {q('1.11',0,3)} (EXTRACTED), a relative head pointing back to what 1:5-10 has said (the antecedent is INFERRED), with the request {q('1.11',7,13)} (EXTRACTED) and its purpose {q('1.12',0,3)} (EXTRACTED). Two links bind the report to the period: the stem endoxasth- stands in RP 2 Thessalonians at {vl(ENDOX)} only, and the keys axi- and kataxi- at {vl(AXI)} only (MEASURED); the form pantote stands at {vl(PANTOTE)} (MEASURED), heading both the thanks of 1:3 and the prayer of 1:11. Close near: {q('1.12',14,23)}, {stop('1.12')} (EXTRACTED). Close far: {q('2.1',0,3)} with {q('2.1',4,11)} (EXTRACTED): a verb of request with the particle de and the vocative form (the stem erot- stands in RP 2 Thessalonians at {vl(ERWT)} only, MEASURED). Close seam grade B: near face A (full stop in both editions at a completed purpose clause ending on grace); far face B, because the request device is strong but its subject, the coming of the Lord, takes up the revelation and that day of 1:7-10 (stem parous- at {vl(PAROUS)}, stem hemer- at {vl(HEMER)}, MEASURED; the resumption is INFERRED).""",
[f"{W('1.3','1.12')} thanks for growing faith and love; boasting in their endurance under persecution; the just judgment of God with relief for the afflicted and requital at the Lord's revelation; prayer that God count them worthy of the call",
 f"{q('1.3',0,6)} [WARRANT-onset:near] thanksgiving of obligation",
 f"{q('1.2',0,11)} [WARRANT-onset:far] greeting closed, full stop",
 f"{q('1.5',0,5)} sign of God's just judgment, inside the row",
 f"{q('1.10',20,23)} end of the thanksgiving period, full stop, inside the row",
 f"{q('1.11',0,3)} prayer report opens on a relative, inside the row (WEB paragraph at 1:11 not followed)",
 f"{q('1.12',14,23)} [WARRANT-close:near] according to the grace of God and the Lord, full stop",
 f"{q('2.1',0,3)} [WARRANT-close:far] request formula with vocative opens the teaching on the coming"],
f"""Divide at 1:10/1:11, giving 1:3-10 ({WEB_WORDS[('1.3','1.10')]} WEB words) and 1:11-12 ({WEB_WORDS[('1.11','1.12')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 1:10 (MEASURED), 1:11 brings a new finite verb of prayer (EXTRACTED), and WEB starts a paragraph at 1:11 (MEASURED, orientation only). A live rival on the conventional paragraphing, and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): 1:11 opens on the relative phrase {q('1.11',0,1)} (EXTRACTED), which looks back to the worthiness and glorifying of 1:5-10 (INFERRED); the stem endoxasth- ({vl(ENDOX)}) and the keys axi-/kataxi- ({vl(AXI)}) cross the seam (MEASURED); a prayer report that completes a thanksgiving is the writer's reading of the form (INFERRED), and a two-verse row whose head points back would not stand as a unit of its own. Second rival: cut inside the period where WEB ends sentences, at 1:4 or 1:5 (WEB sentence ends in 1:3-12 at {vl(WEB_END_1_3_12)}, MEASURED); not taken, because RP ends 1:4 and 1:5 with raised points (MEASURED) and 1:5 stands in apposition to 1:4 and 1:6 opens on a conditional particle (INFERRED), so a cut would split one Greek period. The row is long ({WEB_WORDS[('1.3','1.12')]} WEB words, MEASURED); the writer judges thanksgiving and prayer report one literary unit and does not split it for size.""",
"Epistolary thanksgiving with eschatological judgment and prayer report", "thanksgiving_report", P2, "medium_low",
f"""Obligation to give thanks; faith growing and love abounding; boasting in the assemblies of God of their endurance and faith in persecutions and afflictions; the sign of God's just judgment; requital of affliction to the afflicters and relief to the afflicted; the revelation of the Lord Jesus from heaven with the angels of his power in flaming fire; eternal destruction from the face of the Lord; glorified in his saints in that day; prayer that God count them worthy of the call and fulfil every good desire and work of faith (EXTRACTED for the words). Witness pair: in 1:4 the staged SBLGNT orders the pronouns the other way and has a compound verb of boasting, both under critical signs; in 1:8 it orders the fire words the other way under critical signs (EXTRACTED; 1:8 is not quoted in this row and is listed below as a location); none of these carries a seam.""")

# ================= W1-3  2:1-12 =================
emit(("2.1", "2.12"),
f"""Onset near: {q('2.1',0,3)}, {q('2.1',4,11)}, {q('2.1',12,16)} (EXTRACTED): the request names its subject, the coming and the gathering. Onset far: {q('1.12',14,23)}, full stop (EXTRACTED). Onset seam grade B (see W1-2). Inside: the purpose {q('2.2',0,5)} and the false claim {q('2.2',23,29)} (EXTRACTED; the staged SBLGNT ends the claim with 'Lord' where RP has 'Christ', see the disclosure below; no seam rests on that word); the warning {q('2.3',0,6)} and the condition {q('2.3',7,13)} (EXTRACTED), whose apodosis is not stated (INFERRED); the figure {q('2.3',16,19)} (EXTRACTED; the staged SBLGNT reads 'lawlessness' for 'sin', see the disclosure below), described in 2:4, which RP closes with a full stop (MEASURED). Then the reminder {q('2.5',0,1)} ... {q('2.5',7,9)} (EXTRACTED), closed with the question mark in both editions (MEASURED); {q('2.6',0,4)} (EXTRACTED); the ground {q('2.7',0,6)} (EXTRACTED); {q('2.8',0,4)} (EXTRACTED); the relative {q('2.9',0,3)} (EXTRACTED); and the consequence {q('2.11',0,8)} (EXTRACTED; the phrase dia touto stands in RP 2 Thessalonians at {vl(DIA_TOUTO)} only, MEASURED). One argument runs through the row: the stem apokalu- at {vl(APOKAL)} (MEASURED), three times in 2:3-8; the stem katech- at {vl(KATECH)} only; the stem anom- at {vl(ANOM)} in RP (and at {vl(ANOM_S)} in the staged SBLGNT); the stem energ- at {vl(ENERG)}; the stem parous- at {vl(PAROUS)} (all MEASURED): the coming of the Lord (2:1, 2:8) set against the coming of the lawless one (2:9) is the writer's reading (INFERRED). RP full stops in 2:1-12 stand at {vl(RP_STOPS_2_1_12)} (MEASURED); the staged SBLGNT sets them at {vl(SBL_STOPS_2_1_12)} (MEASURED). Close near: {q('2.12',0,12)}, {stop('2.12')} (EXTRACTED): the account ends on the judgment of those who did not believe the truth (INFERRED). Close far: {q('2.13',0,8)} (EXTRACTED): the thanksgiving of obligation of 1:3 comes again, inverted (stem eucharist- at {vl(EUCHAR)} only, form opheilomen at {vl(OPHEIL)} only, MEASURED). Close seam grade B: near face A (full stop in both editions at a completed purpose clause); far face B, because the head pronoun with de sets the readers against the perishing of 2:10-12 and the stem alethei- crosses the seam ({vl(ALETH)}, MEASURED; the contrast is INFERRED).""",
[f"{W('2.1','2.12')} not to be shaken by a claim that the day has come; the rebellion and the man of sin first; the restrainer; the lawless one revealed and destroyed at the Lord's coming; deception and judgment of those who refused the truth",
 f"{q('2.1',0,3)} [WARRANT-onset:near] request formula with vocative",
 f"{q('1.12',14,23)} [WARRANT-onset:far] prayer report closed on grace, full stop",
 f"{q('2.3',7,13)} condition without apodosis, inside the row",
 f"{q('2.5',0,1)} reminder question, inside the row (RP full stop at 2:4 not cut)",
 f"{q('2.8',0,4)} the lawless one revealed, inside the row",
 f"{q('2.11',0,8)} consequence, inside the row (RP full stop at 2:10 not cut)",
 f"{q('2.12',0,12)} [WARRANT-close:near] judgment of those who did not believe the truth, full stop",
 f"{q('2.13',0,8)} [WARRANT-close:far] second thanksgiving of obligation"],
f"""Divide at 2:4/2:5, giving 2:1-4 ({WEB_WORDS[('2.1','2.4')]} WEB words) and 2:5-12 ({WEB_WORDS[('2.5','2.12')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 2:4 (MEASURED), and 2:5 turns to the readers' memory with a question (EXTRACTED above). A live rival, and the reason the row is not high. Not taken (MEASURED and INFERRED): the condition of 2:3 has no stated apodosis, and the account of the revealing it opens is finished only in 2:8-12 (INFERRED); the stem apokalu- stands at 2:3 and again at 2:6 and 2:8 (MEASURED), across the seam; the neuter plural of 2:5 that WEB renders 'these things' points back to 2:3-4 (INFERRED). Second rival: cut at 2:7/2:8, where the staged SBLGNT sets a full stop (MEASURED); not taken, because RP ends 2:7 with a comma (MEASURED) and the argument runs on the primary witness, and 2:8 opens {q('2.8',0,1)} (EXTRACTED), continuing the clause. Third rival: cut at 2:10/2:11 on the RP full stop (MEASURED); not taken, because 2:11 opens on {q('2.11',0,2)} (EXTRACTED), pointing back to the refusal of 2:10 (INFERRED). The row is long ({WEB_WORDS[('2.1','2.12')]} WEB words, MEASURED); the writer judges it one literary unit and does not split it for size.""",
"Apocalyptic instruction correcting a false claim about the day of the Lord", "eschatological_instruction", P3, "medium",
f"""The coming of our Lord Jesus Christ and our gathering to him; not shaken by spirit, word or letter as if from us; the day already present; the rebellion and the man of sin, the son of destruction, seated in the temple of God; what restrains and the one who restrains; the mystery of lawlessness; the lawless one destroyed by the breath of the Lord's mouth and the appearing of his coming; signs and lying wonders by the working of Satan; God sends a working of delusion (EXTRACTED for the words). The phrase dia logou stands at {vl(DIA_LOGOU)} only and the stem epistol- at {vl(EPISTOL)} (MEASURED): the 'by word or by letter' of 2:2 returns in 2:15 (see W1-4). WEB sets sentence ends inside the row at {vl([k for k in WEB_END_2_1_12 if k != (2, 12)])} (MEASURED); the row follows none of them as a seam. Witness pair: the staged SBLGNT carries critical signs at many verses of this row (listed below as locations); the quoted places where it differs are disclosed below; none carries a seam.""")

# ================= W1-4  2:13-17 =================
emit(("2.13", "2.17"),
f"""Onset near: {q('2.13',0,8)}, {q('2.13',9,12)} (EXTRACTED). Onset far: {q('2.12',0,12)}, full stop (EXTRACTED). Onset seam grade B (see W1-3). Inside: the ground {q('2.13',13,17)} (EXTRACTED; the staged SBLGNT spells the verb otherwise, and later in the verse has one word under a critical sign where RP has the two words that WEB renders 'from the beginning' (EXTRACTED; the later place is not quoted); no seam rests on either) and the call {q('2.14',0,3)} (EXTRACTED), closed by the RP full stop of 2:14 (MEASURED). Then the inference {q('2.15',0,5)} {q('2.15',6,9)} (EXTRACTED), closed by the RP full stop of 2:15 (MEASURED). Then the prayer-wish {q('2.16',0,6)} (EXTRACTED; the phrase autos de stands in RP 2 Thessalonians at {vl(AUTOS_DE)} only, MEASURED), whose verbs {q('2.17',0,3)} and {q('2.17',4,6)} (EXTRACTED) the writer reads as optatives of wish (INFERRED from the endings; no morphology layer is staged; the staged SBLGNT has no object pronoun after the second verb, see the disclosure below). RP full stops in 2:13-17 stand at {vl(RP_STOPS_2_13_17)} (MEASURED). Close near: {q('2.17',7,12)}, {stop('2.17')} (EXTRACTED). Close far: {q('3.1',0,3)} (EXTRACTED): the forms to loipon at the head of 3:1, a verb the writer reads as imperative (INFERRED), and the vocative form adelphoi (the stem loip- stands in RP 2 Thessalonians at {vl(LOIP)} only, MEASURED). Close seam grade A: near face A (a completed prayer-wish closed by a full stop in both editions); far face A (transition phrase, request and vocative, INFERRED from the EXTRACTED words).""",
[f"{W('2.13','2.17')} thanks that God chose them for salvation and called them through the gospel; stand firm and hold the traditions; may the Lord Jesus Christ and God our Father comfort and establish their hearts",
 f"{q('2.13',0,8)} [WARRANT-onset:near] second thanksgiving of obligation",
 f"{q('2.12',0,12)} [WARRANT-onset:far] judgment of those who did not believe the truth, full stop",
 f"{q('2.15',0,5)} inference and command, inside the row",
 f"{q('2.16',0,6)} prayer-wish opens, inside the row (WEB paragraph at 2:16 not followed)",
 f"{q('2.17',7,12)} [WARRANT-close:near] in every good word and work, full stop",
 f"{q('3.1',0,3)} [WARRANT-close:far] transition phrase with request and vocative"],
f"""Divide at 2:15/2:16, giving 2:13-15 ({WEB_WORDS[('2.13','2.15')]} WEB words) and the prayer-wish 2:16-17 ({WEB_WORDS[('2.16','2.17')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 2:15 (MEASURED), 2:16 opens a formally distinct prayer-wish with a new subject (EXTRACTED above), and WEB starts a paragraph at 2:16 (MEASURED, orientation only). A live conventional rival, and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): the wish that the Lord comfort and establish the readers 'in every good word and work' answers the command to stand and hold what they were taught (INFERRED); the stem sterix- stands at {vl(STERIX)} only and the stem kardi- at {vl(KARDI)} only (MEASURED), so the wish also looks forward to 3:3-5, and a two-verse row would part the wish from the command it seals (INFERRED). Second rival: give 2:15 to the teaching before it (2:1-15, {WEB_WORDS[('2.1','2.15')]} WEB words, MEASURED), since 2:15 opens on {q('2.15',0,1)} (EXTRACTED) and the phrase dia logou stands at {vl(DIA_LOGOU)} only with the stem epistol- at {vl(EPISTOL)} (MEASURED), echoing 2:2; not taken, because the full thanksgiving period of 2:13-14 stands between (MEASURED full stops at 2:12 and 2:14) and the call of 2:14 is the nearer ground of the command (INFERRED). Third rival: run on to 3:5 (2:13-3:5, {WEB_WORDS[('2.13','3.5')]} WEB words, MEASURED), on the shared stems above; not taken for the full stop at 2:17 in both editions and the transition device at 3:1 (MEASURED and EXTRACTED).""",
"Second thanksgiving with exhortation and prayer-wish", "thanksgiving_exhortation", P4, "medium_low",
f"""Brothers loved by the Lord; chosen for salvation in sanctification of the Spirit and faith in the truth; called through our gospel to obtain the glory of our Lord Jesus Christ; stand firm and hold the traditions taught by word or by letter; our Lord Jesus Christ himself and God our Father who loved us and gave eternal comfort and good hope by grace (EXTRACTED for the words). The stem parados- stands at {vl(PARADOS)} only (MEASURED): the traditions of 2:15 and the tradition of 3:6. Witness pair: at 2:16 the staged SBLGNT carries critical signs on the article and noun of 'God our Father', and at 2:17 it orders 'work and word' the other way under critical signs (EXTRACTED; listed below as locations); none carries a seam.""")

# ================= W1-5  3:1-5 =================
emit(("3.1", "3.5"),
f"""Onset near: {q('3.1',0,5)} (EXTRACTED) with its purpose {q('3.1',6,13)} and the second purpose {q('3.2',0,2)} (EXTRACTED); the stem proseuch- stands in RP 2 Thessalonians at {vl(PROSEUCH)} only (MEASURED): the writers who prayed for the readers in 1:11 now ask for their prayer (INFERRED). Onset far: {q('2.17',7,12)}, full stop (EXTRACTED). Onset seam grade A (see W1-4). Inside: {q('3.2',9,13)} and then {q('3.3',0,4)} (EXTRACTED): the stem pist- stands in 3:1-5 at {vl(PIST)} only (MEASURED), the faith that not all have and the Lord who is faithful (the word-play is INFERRED); the confidence {q('3.4',0,5)}, {q('3.4',6,8)} (EXTRACTED; the staged SBLGNT has no pronoun after the verb and a critical sign, see the disclosure below). RP full stops in 3:1-5 stand at {vl(RP_STOPS_3_1_5)} (MEASURED). Close near: the prayer-wish {q('3.5',0,17)}, {stop('3.5')} (EXTRACTED; the verb is read as an optative of wish, INFERRED; the phrase ho de kyrios stands in RP 2 Thessalonians at {vl(HO_DE_KYRIOS)} only, MEASURED). Close far: {q('3.6',0,3)} with {q('3.6',4,10)} (EXTRACTED): a verb of command with de, the vocative form and a name formula. Close seam grade B: near face A (a completed prayer-wish closed by a full stop in both editions); far face B, because the keys parangel- and parengel- stand in RP 2 Thessalonians at {vl(PARANG)} only (MEASURED), and the confidence of 3:4 that the readers do what is commanded is the hook for the command of 3:6 (INFERRED).""",
[f"{W('3.1','3.5')} pray that the word of the Lord run and be glorified and that we be delivered from evil men; the Lord is faithful and will guard you; confidence that you do what we command; may the Lord direct your hearts",
 f"{q('3.1',0,5)} [WARRANT-onset:near] transition phrase, request for prayer, vocative",
 f"{q('2.17',7,12)} [WARRANT-onset:far] prayer-wish closed, full stop",
 f"{q('3.3',0,4)} the Lord is faithful, inside the row",
 f"{q('3.4',6,8)} confidence that you do what we command, inside the row",
 f"{q('3.5',0,17)} [WARRANT-close:near] prayer-wish, full stop",
 f"{q('3.6',0,3)} [WARRANT-close:far] command formula with vocative"],
f"""Join 3:1-5 to the thanksgiving, exhortation and wish before it as one stretch between two prayer-wishes (2:13-3:5, {WEB_WORDS[('2.13','3.5')]} WEB words, MEASURED): the stems sterix- ({vl(STERIX)}) and kardi- ({vl(KARDI)}) cross the seam at 2:17/3:1 (MEASURED). Not taken (MEASURED and INFERRED): 2:17 closes a prayer-wish with a full stop in both editions (MEASURED) and 3:1 opens with the transition phrase to loipon, a verb read as imperative and a vocative (EXTRACTED; the stem loip- at {vl(LOIP)} only, MEASURED), so a new section begins (INFERRED). Second rival: carry 3:4-5 on into the command section on the hook of 3:4 (keys parangel-/parengel- at {vl(PARANG)}, MEASURED); not taken, because 3:5 is a closed prayer-wish with a full stop in both editions (MEASURED) and 3:6 opens with its own command formula, vocative and name formula (EXTRACTED). The medium rating reflects the hook at 3:4 and the shared stems with 2:16-17.""",
"Request for prayer with expression of confidence and prayer-wish", "prayer_request", P5, "medium",
f"""Pray for us; that the word of the Lord may run and be glorified; delivered from unreasonable and evil men; not all have faith; the Lord is faithful, will establish and guard you from the evil one; confidence in the Lord that you do and will do what we command; may the Lord direct your hearts into the love of God and the endurance of Christ (EXTRACTED for the words). The forms of adelphoi stand at {vl(ADELPHOI)} (MEASURED), here at 3:1. The row is short (see the WEB word count) because the unit is short; length is not a reason to join.""")

# ================= W1-6  3:6-15 =================
emit(("3.6", "3.15"),
f"""Onset near: {q('3.6',0,3)}, {q('3.6',4,10)} (EXTRACTED; the staged SBLGNT carries a critical sign at 'our', see the disclosure below), with the command {q('3.6',11,17)} (EXTRACTED). Onset far: {q('3.5',0,17)}, full stop (EXTRACTED). Onset seam grade B (see W1-5). Inside: the ground {q('3.7',0,6)} (EXTRACTED; the stem mime- stands at {vl(MIME)} only, MEASURED), the missionaries' example ending {q('3.9',11,14)} (EXTRACTED), the earlier command {q('3.10',0,8)} with its rule {q('3.10',10,16)} (EXTRACTED), the report {q('3.11',0,6)} (EXTRACTED), the command to such people {q('3.12',0,5)} (EXTRACTED), the turn to the readers {q('3.13',0,5)} (EXTRACTED; the staged SBLGNT spells the verb otherwise under a critical sign, see the disclosure below), and the case of disobedience {q('3.14',0,7)} with {q('3.14',11,16)} (EXTRACTED; the staged SBLGNT differs, see the disclosure below). One instruction runs through the row: the keys atakt- and etakt- stand in RP 2 Thessalonians at {vl(ATAKT)} only, the stem ergaz- at {vl(ERGAZ)} (the compound periergaz- in 3:11 is not counted by that key), and the keys parangel-/parengel- at {vl(PARANG)} (MEASURED); the stem adelph- stands in 3:6-15 at {vl(ADELPH_3)} (MEASURED), so the brother walking disorderly of 3:6 and the brother to be admonished of 3:15 frame the row (INFERRED). RP full stops in 3:6-15 stand at {vl(RP_STOPS_3_6_15)} (MEASURED); RP ends 3:14 with a comma and the staged SBLGNT with a raised point (MEASURED). Close near: {q('3.15',0,8)}, {stop('3.15')} (EXTRACTED). Close far: {q('3.16',0,9)} (EXTRACTED): the phrase autos de stands at {vl(AUTOS_DE)} only (MEASURED), the head of the prayer-wish of 2:16 too; the verb is read as an optative of wish (INFERRED). Close seam grade A: near face A (the instruction completed with a full stop in both editions); far face A (a prayer-wish formula of the letter's own form; that the wish for peace also answers the discord of 3:6-15 is a content link, INFERRED, argued as a rival below).""",
[f"{W('3.6','3.15')} command to keep away from a brother walking disorderly; our example of working night and day; if anyone will not work let him not eat; some among you not working; work quietly; do not tire of doing good; note the disobedient but admonish him as a brother",
 f"{q('3.6',0,3)} [WARRANT-onset:near] command formula with vocative",
 f"{q('3.5',0,17)} [WARRANT-onset:far] prayer-wish closed, full stop",
 f"{q('3.10',10,16)} rule on work and food, inside the row",
 f"{q('3.13',0,5)} turn to the readers, inside the row (WEB paragraph at 3:13 not followed)",
 f"{q('3.15',0,8)} [WARRANT-close:near] admonish him as a brother, full stop",
 f"{q('3.16',0,9)} [WARRANT-close:far] prayer-wish for peace"],
f"""Divide at 3:12/3:13, giving 3:6-12 ({WEB_WORDS[('3.6','3.12')]} WEB words) and 3:13-15 ({WEB_WORDS[('3.13','3.15')]} WEB words) (MEASURED): RP and the staged SBLGNT set a full stop at the end of 3:12 (MEASURED), 3:13 opens with a stressed second-person pronoun, de and the vocative form (EXTRACTED above), turning from the people of 3:11-12, spoken of in the third person, to the readers (the person of the verbs is INFERRED from their endings), and WEB starts a paragraph at 3:13 (MEASURED, orientation only). A live conventional rival, and the reason for the medium_low rating. Not taken (MEASURED and INFERRED): 3:14-15 returns to the one who does not obey and to keeping apart from him, which is the command of 3:6 (INFERRED), and the stem adelph- frames 3:6 and 3:15 (MEASURED above); a three-verse row would part the end of the instruction from its head (INFERRED). Second rival: cut at 3:10/3:11 on the RP full stop (MEASURED); not taken, because 3:11 opens on the particle gar (MEASURED), grounding the command in what is heard (INFERRED). Third rival: carry the wish for peace of 3:16 into the row (3:6-16, {WEB_WORDS[('3.6','3.16')]} WEB words, MEASURED); not taken, because 3:16 opens the letter's closing with the prayer-wish formula of 2:16 (MEASURED) and its second sentence and 3:18 share the phrase meta panton hymon ({vl(META_PANTON)} only, MEASURED; see W1-7).""",
"Apostolic command on discipline of the disorderly, with appeal to example", "paraenesis", P6, "medium_low",
f"""Command in the name of our Lord Jesus Christ; withdraw from every brother who walks disorderly and not according to the tradition; you know how to imitate us; we were not disorderly, did not eat bread for nothing, worked night and day; not that we lack the right but to give ourselves as a pattern; if anyone will not work let him not eat; some walk disorderly, not working but busybodies; work in quietness and eat your own bread; do not grow weary in well-doing; note that one, do not mix with him, that he be ashamed; not as an enemy but admonish as a brother (EXTRACTED for the words). The stem parados- stands at {vl(PARADOS)} only (MEASURED). The stem epistol- stands at {vl(EPISTOL)} (MEASURED), here at 3:14. WEB sets sentence ends inside the row at {vl([k for k in WEB_END_3_6_15 if k != (3, 15)])} (MEASURED); the row follows none of them as a seam. The row is long ({WEB_WORDS[('3.6','3.15')]} WEB words, MEASURED); the writer judges it one literary unit and does not split it for size. Witness pair: at 3:8 the staged SBLGNT has other wording under critical signs, and at 3:12 it has other wording under critical signs after the words this row quotes (EXTRACTED; the signed words are not quoted; both verses are listed below as locations); none carries a seam.""")

# ================= W1-7  3:16-18 =================
emit(("3.16", "3.18"),
f"""Onset near: {q('3.16',0,9)} (EXTRACTED; phrase autos de at {vl(AUTOS_DE)} only, MEASURED). Onset far: {q('3.15',0,8)}, full stop (EXTRACTED). Onset seam grade A (see W1-6). Inside: the second sentence of 3:16, {q('3.16',15,19)} (EXTRACTED; RP sets two full stops in 3:16, as does the staged SBLGNT, MEASURED); the autograph greeting {q('3.17',0,5)} and {q('3.17',12,13)} (EXTRACTED; the stem Paul- stands at {vl(PAUL)} only, MEASURED: the name of the prescript returns in the writer's own hand). Close near: the benediction {q('3.18',0,9)} (EXTRACTED), {stop('3.18')}; the form amen stands in RP 2 Thessalonians at {vl(AMEN)} only and not at all in the staged SBLGNT (MEASURED), so no seam or confidence rests on it. Close far: none; 3:18 is the last verse of the book (MEASURED). Close seam grade A: the end of the letter. The phrase meta panton hymon stands at {vl(META_PANTON)} only (MEASURED), in the wish of 3:16 and the benediction of 3:18, so the wish, the autograph and the benediction close the letter together (INFERRED); the stem eiren- at {vl(EIREN)} and the stem chari- at {vl(CHARI)} (MEASURED) set the closing against the greeting of 1:2 (INFERRED).""",
[f"{W('3.16','3.18')} may the Lord of peace give you peace; the Lord be with you all; greeting in Paul's own hand, the sign in every letter; the grace of our Lord Jesus Christ be with you all",
 f"{q('3.16',0,9)} [WARRANT-onset:near] prayer-wish for peace",
 f"{q('3.15',0,8)} [WARRANT-onset:far] instruction closed, full stop",
 f"{q('3.17',0,5)} autograph greeting, inside the row (WEB paragraph at 3:17 not followed)",
 f"{q('3.18',0,9)} [WARRANT-close:near] benediction, end of the letter"],
f"""Divide at 3:16/3:17, giving the wish 3:16 alone and the autograph and benediction 3:17-18 ({WEB_WORDS[('3.17','3.18')]} WEB words, MEASURED): RP and the staged SBLGNT set a full stop at the end of 3:16 (MEASURED), 3:17 brings forms of the first person singular, the possessive of 'my own hand' and the verb of writing (the person is INFERRED from the forms; 3:16 has none), and WEB starts a paragraph at 3:17 (MEASURED, orientation only). Not taken (MEASURED and INFERRED): the phrase meta panton hymon at {vl(META_PANTON)} only (MEASURED) ties 3:16 to 3:18 across the autograph, and wish, greeting and grace are the parts of one letter closing (INFERRED); a one-verse wish would stand without a unit of its own. Second rival: give the wish of 3:16 to the instruction before it as its seal (see W1-6); not taken, for the autos de formula shared with the prayer-wish of 2:16 (MEASURED) and the full stop at 3:15 in both editions (MEASURED). The medium rating reflects the conventional break at 3:17.""",
"Epistolary closing (prayer-wish, autograph greeting, benediction)", "letter_closing", P7, "medium",
f"""Lord of peace giving peace always in every way; the Lord with you all; greeting in my own hand, Paul's, a sign in every letter; thus I write; grace of our Lord Jesus Christ with you all (EXTRACTED for the words). The stem epistol- stands at {vl(EPISTOL)} (MEASURED): the letter named in 2:2, 2:15 and 3:14 is authenticated in 3:17 (INFERRED). Witness pair: the staged SBLGNT ends 3:18 without the amen and marks the place with a critical sign (EXTRACTED and MEASURED; see the disclosure below where a quotation touches it); no seam rests on it.""")


# ================= verify and write =================
def main():
    flat = []
    for r in ROWS:
        m = re.fullmatch(r"2Thess\.(\d+)\.(\d+)-2Thess\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        flat += [k for k in sorted(WEB) if a <= k <= b]
        last = WEB[b].rstrip().rstrip("”’\"'").rstrip()
        if last[-1] not in ".?!" and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on WEB {b} without sentence end and no continuation flag")
        if not (RP[b].endswith(".") or RP[b].endswith(QM)) and not r["continuation"]:
            sys.exit(f"{r['decision_id']} ends on RP {b} without a full stop or question mark")
        if not (SBL[b].endswith(".") or SBL[b].endswith(QM)):
            print(f"note: {r['decision_id']} SBLGNT {b} does not end with a full stop or question mark")
    want = [k for k in sorted(WEB) if (1, 1) <= k <= (3, 18)]
    if flat != want:
        sys.exit("spans do not tile 1:1-3:18 exactly once in order")
    highs = sum(r["confidence"] == "high" for r in ROWS)
    if highs * 2 > len(ROWS):
        sys.exit("more than half the rows are rated high")
    # re-check the finished rows: every rp:/sbl: citation followed by Greek must collate in that verse (count reported)
    cite = re.compile(r"(rp|sbl):2Thess\.(\d+)\.(\d+) ((?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc\u2e00-\u2e05,;\u00b7\u0387.:]+ ?)+)")
    n = 0
    for r in ROWS:
        for s_ in [x for x in r.values() if isinstance(x, str)] + [x for x in r["boundary_evidence_refs"]]:
            for m in cite.finditer(s_):
                wit = RP if m.group(1) == "rp" else SBL
                txt = m.group(4).strip().rstrip(PUNCT + "\u0387").strip()
                if txt not in wit[(int(m.group(2)), int(m.group(3)))]:
                    sys.exit(f"{r['decision_id']} citation does not collate: {m.group(0)[:80]}")
                n += 1
    if n == 0:
        sys.exit("re-check found no citations")
    OUT.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {len(ROWS)} rows, {len(flat)} verses tiled 1:1-3:18 in order; every close ends a WEB sentence and an RP full stop; {n} Greek citations re-collated against the staged witnesses")
    for r in ROWS: print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], web_words(*[x.split('.', 1)[1] for x in r['span'].split('-')]))


if __name__ == "__main__":
    main()
