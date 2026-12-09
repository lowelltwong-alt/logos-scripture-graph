#!/usr/bin/env python3
"""Build W2.jsonl (2 Corinthians 6:1-9:15) for the M8 lean process (T736).

Every Greek word in a row is sliced from 2Cor_rp.txt / 2Cor_sbl.txt by word index (R / S below); no Greek is typed
here. Every count stated in a row is computed here from the witness and asserted. The script refuses to write unless
every slice collates, the spans tile 6:1-9:15 of 2Cor_web.txt exactly once in order, and every row's last WEB verse
ends a sentence. Read-only on the witnesses. Writes only writer/W2.jsonl.
"""
import json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
SIGNS = "⸀⸁⸂⸃"
nfc = lambda s: unicodedata.normalize("NFC", s)


def load(w):
    d = {}
    for line in (SRC / f"2Cor_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
QUOTES = []  # (witness, key, text) of every slice made


def key(ref):
    c, v = ref.split(".")
    return int(c), int(v)


def _slice(wit, name, ref, a, b):
    k = key(ref)
    words = wit[k].split()
    b = a + 1 if b is None else b
    assert 0 <= a < b <= len(words), (name, ref, a, b, len(words))
    q = " ".join(words[a:b]).strip(",.;·-—()" + SIGNS).lstrip("0123456789")
    q = q.strip(SIGNS)
    assert q and q in wit[k], (name, ref, a, b, q)
    # a critical sign standing between two quoted SBLGNT words is kept as the source has it; RP has none
    assert name == "sbl" or not any(s in q for s in SIGNS), (name, ref, q)
    QUOTES.append((name, k, q))
    return f"{name}:2Cor.{k[0]}.{k[1]} {q}"


def R(ref, a, b=None):
    return _slice(RP, "rp", ref, a, b)


def S(ref, a, b=None):
    return _slice(SBL, "sbl", ref, a, b)


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return "".join(ch for ch in w if unicodedata.category(ch) == "Ll").replace("ς", "σ")


def W(ref, i, wit=RP):
    return norm(wit[key(ref)].split()[i])


def hits(pred, a, b, wit=RP):
    """Tokens (verse key, raw word) in a..b whose accent-stripped lower-case form satisfies pred."""
    a, b = key(a), key(b)
    return [(k, w) for k in sorted(wit) if a <= k <= b for w in wit[k].split() if pred(norm(w))]


def vl(h):
    """Verse list with multiplicities, e.g. '7:8 (2), 7:9 (3)'."""
    out, seen = [], {}
    for k, _ in h:
        seen[k] = seen.get(k, 0) + 1
    for k in sorted(seen):
        out.append(f"{k[0]}:{k[1]}" + (f" ({seen[k]})" if seen[k] > 1 else ""))
    return ", ".join(out)


def last(wit, ref):
    return wit[key(ref)][-1]


BOOK = ("1.1", "13.14")

# ---------------------------------------------------------------- measured values (each asserted)
# catalogue 6:4-10
en = W("6.4", 1); dia = W("6.7", 6); hos = W("6.8", 8)
n_en = len(hits(lambda n: n == en, "6.4", "6.7")); assert n_en == 19
n_dia = len(hits(lambda n: n == dia, "6.4", "6.10")); assert n_dia == 3 and vl(hits(lambda n: n == dia, "6.4", "6.10")) == "6:7, 6:8 (2)"
n_hos = len(hits(lambda n: n == hos, "6.8", "6.10")); assert n_hos == 7
assert len(hits(lambda n: n == hos, "6.4", "6.7")) == 1
assert last(RP, "6.1") == "-" and last(RP, "6.2") == "-" and last(SBL, "6.1") == "·" and last(SBL, "6.2") == "·"
assert last(RP, "6.10") == "." and all(last(RP, f"6.{v}") != "." for v in range(1, 10))
# city-name vocative
kor = norm(RP[(6, 11)].split()[6]); h_kor = hits(lambda n: n == kor, *BOOK); assert vl(h_kor) == "6:11"
# widening stem
plat = W("6.13", 7)[:6]; h_plat = hits(lambda n: plat in n, *BOOK); assert vl(h_plat) == "6:11, 6:13"
# first-person-plural pronoun, four forms
HM = {W("6.11", 2), W("6.12", 3), W("7.2", 1), W("5.21", 10)}; assert len(HM) == 4
hm = lambda a, b, wit=RP: hits(lambda n: n in HM, a, b, wit)
assert (len(hm("6.11", "6.13")), len(hm("6.14", "7.1")), len(hm("7.2", "7.4"))) == (3, 0, 3)
assert vl(hm("6.14", "7.1", SBL)) == "6:16"
# interrogative of 6:14-16: the two written forms (lower-case and capitalised), exact
t1, t2 = RP[(6, 14)].split()[4], RP[(6, 14)].split()[10]
h_tis = [(k, w) for k in sorted(RP) if (6, 14) <= k <= (6, 16) for w in RP[k].split() if w in (t1, t2)]
assert len(h_tis) == 5 and vl(h_tis) == "6:14 (2), 6:15 (2), 6:16"
h_tis_s = [(k, w) for k in sorted(SBL) if (6, 14) <= k <= (6, 16) for w in SBL[k].split() if w.strip(SIGNS) in (t1, t2)]
assert len(h_tis_s) == 5
oud = W("7.2", 2); assert len(hits(lambda n: n == oud, "7.2", "7.2")) == 3
# Macedonia and Titus
mak = W("7.5", 5)[:6]; h_mak = hits(lambda n: n.startswith(mak), *BOOK)
assert vl(h_mak) == "1:16 (2), 2:13, 7:5, 8:1, 9:2, 9:4, 11:9"
tit = W("7.6", 12)[:3]; h_tit = hits(lambda n: n.startswith(tit), *BOOK)
assert vl(h_tit) == "2:13, 7:6, 7:13, 7:14, 8:6, 8:16, 8:23, 12:18 (2)"
# grief stem (substring), chapter 7 by section
lyp = W("7.10", 4)[:3]
g = lambda a, b: hits(lambda n: lyp in n, a, b)
assert (len(g("7.2", "7.7")), len(g("7.8", "7.11")), len(g("7.12", "7.16"))) == (0, 8, 0)
assert vl(g("7.8", "7.11")) == "7:8 (2), 7:9 (3), 7:10 (2), 7:11"
alla = W("7.11", 13); assert len(hits(lambda n: n == alla, "7.11", "7.11")) == 6
hein = W("7.12", 6); assert len(hits(lambda n: n == hein, "7.12", "7.12")) == 3
assert RP[(7, 13)].split()[2].endswith(".") and SBL[(7, 13)].split()[2].endswith(".")
# vocative of 8:1, exact accented form
ad = RP[(8, 1)].split()[3].strip(",")
h_ad = [(k, w) for k in sorted(RP) for w in RP[k].split() if w.strip(",.;·") == ad]
assert vl(h_ad) == "1:8, 8:1, 11:9, 13:11"
gno = W("8.1", 0)[:6]; assert vl(hits(lambda n: n.startswith(gno), *BOOK)) == "8:1"
# grace stem in 8:1-9:15
_cb = [k for k, _ in hits(lambda n: n.startswith(W("8.1", 5)[:4]), *BOOK)]
assert _cb[_cb.index((8, 1)) - 1] == (6, 1)
char = W("8.1", 5)[:4]; h_char = hits(lambda n: n.startswith(char), "8.1", "9.15")
assert len(h_char) == 10 and vl(h_char) == "8:1, 8:4, 8:6, 8:7, 8:9, 8:16, 8:19, 9:8, 9:14, 9:15"
# abounding stem (substring) in chapter 8
per = W("8.2", 6)[:7]; h_per = hits(lambda n: per in n, "8.1", "8.15")
assert vl(h_per) == "8:2 (2), 8:7 (2), 8:13, 8:14"
# earnestness stem
spo = W("8.8", 8)[:5]; h_spo = hits(lambda n: n.startswith(spo), *BOOK)
assert vl(h_spo) == "7:11, 7:12, 8:7, 8:8, 8:16, 8:17, 8:22 (2)"
# verse-final marks, RP
assert [last(RP, f"8.{v}") for v in (2, 3, 4, 6)] == [".", ",", "·", "."] and last(RP, "8.5").isalpha()  # 8:5 ends on a letter
assert last(RP, "8.13") == "," and last(RP, "8.14") == "," and last(RP, "8.15") == "."
assert [last(RP, f"9.{v}") for v in range(1, 6)] == ["·", ".", "·", ".", "."]
assert [last(RP, f"9.{v}") for v in range(8, 16)] == ["·", ".", "·", ".", "·", "·", ".", "."]
# thanksgiving string of 8:16 / 9:15 (four words) in RP and SBL
th = " ".join(RP[(8, 16)].split()[0:4])
h_th = [k for k in sorted(RP) if th in RP[k]]; assert h_th == [(8, 16), (9, 15)]
h_th_s = [k for k in sorted(SBL) if th in SBL[k]]; assert h_th_s == [(8, 16)]
# joint-sending verb
syn = W("8.18", 0); assert vl(hits(lambda n: n == syn, *BOOK)) == "8:18, 8:22"
# topic phrase of 9:1 and 8:4
ph = " ".join(RP[(9, 1)].split()[3:9]); assert ph.strip(",·") in RP[(8, 4)]
assert [k for k in sorted(RP) if ph in RP[k]] == [(8, 4), (9, 1)]
peri = W("9.1", 0); assert vl(hits(lambda n: n == peri, *BOOK)) == "9:1, 10:8"
# boasting stem (substring)
kau = W("7.4", 7)[:4]; h_kau = hits(lambda n: kau in n, "6.1", "9.15")
assert vl(h_kau) == "7:4, 7:14 (2), 8:24, 9:2, 9:3, 9:4"
# blessing stem, sowing stem
eul = W("9.5", 14)[:5]; assert vl(hits(lambda n: n.startswith(eul), "6.1", "9.15")) == "9:5 (2), 9:6 (2)"
spe = W("9.6", 3)[:4]; assert vl(hits(lambda n: n.startswith(spe), *BOOK)) == "9:6 (2), 9:10"
# God-word (stem of four letters' first three) by section of chapter 9
the = W("9.7", 16)[:2]
gd = lambda a, b: hits(lambda n: n.startswith(the) and len(n) in (4, 5) and n[:3] == W("9.7", 16)[:3] or n == W("9.11", 12), a, b)
THE = {W("9.7", 16), W("9.11", 12), W("9.13", 8), W("9.14", 12)}; assert len(THE) == 4
gd = lambda a, b: hits(lambda n: n in THE, a, b)
assert (len(gd("9.1", "9.5")), len(gd("9.6", "9.15"))) == (0, 7)
assert vl(gd("9.6", "9.15")) == "9:7, 9:8, 9:11, 9:12, 9:13, 9:14, 9:15"
euch = W("9.11", 10)[:8]; assert vl(hits(lambda n: n.startswith(euch), "6.1", "9.15")) == "9:11, 9:12"
assert SBL[(9, 9)].startswith("(") and SBL[(9, 10)].endswith(")")
# first-person-singular pronoun forms and number, not counted: no claim made.

# ---------------------------------------------------------------- per-row automatic notes
def sign_verses(a, b):
    a, b = key(a), key(b)
    return [f"{k[0]}:{k[1]}" for k in sorted(SBL) if a <= k <= b and any(s in SBL[k] for s in SIGNS)]


def para_marks():
    start, inside, ch, cur, pend = [], [], None, None, False
    for line in (SRC / "2Cor_web_paras.txt").read_text(encoding="utf-8").splitlines():
        m = re.match(r"=+ 2 CORINTHIANS (\d+) =+", line)
        if m:
            ch, cur = int(m.group(1)), None; continue
        if line.strip() == "¶":
            pend = True; continue
        if not line.strip():
            continue
        m = re.match(r"(\d+) ", line)
        if m:
            cur = (ch, int(m.group(1)))
            if pend: start.append(cur)
        elif pend:
            inside.append(cur)
        pend = False
    return start, inside


PSTART, PINSIDE = para_marks()


def auto_notes(a, b):
    ka, kb = key(a), key(b)
    sv = sign_verses(a, b)
    ps = [f"{k[0]}:{k[1]}" for k in PSTART if ka < k <= kb]
    pi = [f"{k[0]}:{k[1]}" for k in PINSIDE if ka <= k <= kb]
    s = f" SBLGNT critical sign verses in the span (EXTRACTED, 2Cor_sbl.txt): {', '.join(sv) if sv else 'none'}."
    s += f" WEB paragraph marks at a verse start inside the span after its first verse (MEASURED, 2Cor_web_paras.txt): {', '.join(ps) if ps else 'none'}"
    if pi:
        s += f"; marks standing inside a verse: {', '.join(pi)}"
    return s + "; none is used as a warrant."


ROWS = []


def row(n, a, b, rationale, refs, rejected, lit, unit, parent, conf, notes):
    ROWS.append({
        "decision_id": f"W2-{n}", "book": "2Cor", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"2Cor.{a}-2Cor.{b}", "boundary_rationale": rationale, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rejected, "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": notes + auto_notes(a, b),
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": False})


P03 = "P03 (The apostolic ministry, 2:14-7:4)"
P04 = "P04 (Titus's arrival from Macedonia, 7:5-16)"
P05 = "P05 (The collection, 8:1-9:15)"

# ================================================================ W2-1  6:1-10
row(1, "6.1", "6.10",
    f"Onset near: {R('6.1', 0, 4)} (EXTRACTED), an appeal verb in the first person plural, with its content addressed to "
    f"the readers, {R('6.1', 4, 13)} (EXTRACTED). Onset far: {R('5.21', 9, 16)} (EXTRACTED) closes the statement about "
    f"Christ made sin with a purpose clause; 5:21 is the last verse of writer part W1 and was read, not edited. Onset seam "
    f"grade C: the appeal of 6:1 continues the appeal of {R('5.20', 5, 10)} (EXTRACTED) with the same verb stem and the "
    f"linking words {R('6.1', 1, 3)}, so the text marks a further step and not a new start (INFERRED). The seam is where "
    f"the strategy divides the writer parts; whether 5:11-6:2 is better held as one unit could not be decided from inside "
    f"this part and is left to the merge and the reviewer. "
    f"Why the row runs to 6:10: the appeal is supported by a citation set off as an aside, {R('6.2', 0, 2)} with the cited "
    f"words {R('6.2', 2, 12)} and their application {R('6.2', 12, 20)} (EXTRACTED). RP ends both 6:1 and 6:2 with a dash "
    f"and has no full stop at the end of any verse from 6:1 to 6:9; its first verse-final full stop is at 6:10 (MEASURED, "
    f"last character of each RP verse). After the aside the sentence goes on with {R('6.3', 0, 5)} and {R('6.4', 0, 8)} "
    f"(EXTRACTED); these two words of giving and commending are read as participles that have no main verb of their own "
    f"and depend on the appeal verb of 6:1 (INFERRED; no morphology layer is staged). The one finite first-plural form "
    f"met inside the list, {R('6.9', 6, 9)}, stands inside one of its pairs (EXTRACTED). The commendation then unfolds as "
    f"a catalogue in three runs: the first preposition stands {n_en} times in 6:4-7 (once in the heading phrase "
    f"{R('6.4', 1, 3)} and {n_en - 1} times before a list item), the second {n_dia} times (6:7, 6:8, 6:8), and the "
    f"comparison word {n_hos} times in 6:8-10, each time opening a pair (MEASURED, token counts on RP). The catalogue "
    f"6:4-10 is kept whole. "
    f"Close near: the last pair, {R('6.10', 10, 16)} (EXTRACTED), ends the catalogue and the sentence. Close far: "
    f"{R('6.11', 0, 7)} (EXTRACTED) begins a new sentence with no connecting particle and names the readers; this name "
    f"form stands only here in the book (MEASURED: one token, 6:11). Close seam grade A.",
    [f"{R('6.1', 0, 4)} [WARRANT-onset:near] appeal verb, first person plural",
     f"{R('5.21', 9, 16)} [WARRANT-onset:far] purpose clause closing the statement about Christ (W1's last verse)",
     f"{R('6.10', 10, 16)} [WARRANT-close:near] last pair of the catalogue, RP full stop",
     f"{R('6.11', 0, 7)} [WARRANT-close:far] new sentence without connective, readers named",
     f"{R('6.2', 0, 2)} citation formula opening the aside",
     f"{R('6.3', 0, 5)} sentence resumed after the aside",
     f"{R('6.4', 0, 8)} heading of the catalogue",
     "web:2Cor.6.1-2Cor.6.10 appeal not to receive grace in vain; the ministers commend themselves in hardships"],
    f"Cut at 6:2/6:3 into 6:1-2 (appeal with its citation) and 6:3-10 (self-commendation and hardship catalogue), as the "
    f"strategy's orientation list has it and as WEB punctuates, with a full stop at the end of 6:2 and a new sentence at "
    f"6:3. This is a serious rival: the subject moves from the readers' reception of grace to the ministers' conduct, and "
    f"the catalogue is a form of its own. Rejected with medium confidence (INFERRED): {R('6.3', 0, 5)} has no main verb "
    f"in 6:3-10 to lean on and is read as continuing the appeal verb of 6:1 across the aside, so a seam at 6:2/6:3 would "
    f"fall inside one Greek sentence; RP's punctuation (a dash at the end of 6:1 and of 6:2, MEASURED) frames 6:2 as an "
    f"aside and not as a close. The WEB full stop at 6:2 is a translator's decision and licenses nothing.",
    "Pauline appeal with a scriptural aside, carried into a self-commendation and hardship catalogue",
    "appeal_with_catalogue", P03, "medium",
    f"Citation at 6:2 (Isaiah 49:8 by its wording; source identification INFERRED, no cross-reference layer staged), "
    f"followed by a twofold application each opening with {R('6.2', 12, 14)}. Hardship and virtue catalogue 6:4-10 with "
    f"three runs of repeated opening words, the third made of seven pairs each opened by the comparison word (counts in the rationale). WEB ends 6:3-6:9 each "
    f"with a comma; all stay inside the row. Witness pair: RP {R('6.4', 3)} stands against {S('6.4', 3)} with a critical "
    f"sign in SBLGNT (EXTRACTED); no seam depends on it. SBLGNT ends 6:1 and 6:2 with a raised point where RP has a dash "
    f"(MEASURED), so the dash evidence is RP's punctuation only; SBLGNT too has no full stop at a verse end before 6:10 "
    f"(EXTRACTED).")
assert all(last(SBL, f"6.{v}") != "." for v in range(1, 10)) and last(SBL, "6.10") == "."

# ================================================================ W2-2  6:11-13
row(2, "6.11", "6.13",
    f"Onset near: {R('6.11', 0, 7)} (EXTRACTED), a new sentence with no connecting particle and the readers addressed by "
    f"name (the only token of this name form in the book, MEASURED), followed by {R('6.11', 7, 11)} (EXTRACTED). Onset "
    f"far: the catalogue of 6:4-10 ended on {R('6.10', 10, 16)} with RP's first verse-final full stop since 5:21 (see "
    f"W2-1). Onset seam grade A. Close near: the request {R('6.13', 7, 10)} (EXTRACTED) asks of the readers what 6:11 "
    f"said of the writers; the stem of this verb stands in the book only at 6:11 and 6:13 (MEASURED, substring of the "
    f"accent-stripped forms: {vl(h_plat)}), so the three verses open and close on one word. The request carries the aside "
    f"{R('6.13', 4, 7)} (EXTRACTED). Close far: {R('6.14', 0, 4)} (EXTRACTED) is a prohibition with no connecting "
    f"particle on a subject not yet named, partnership with unbelievers. The four first-person-plural pronoun forms "
    f"(nominative, genitive, dative, accusative) stand 3 times in 6:11-13, 0 times in 6:14-7:1 and 3 times in 7:2-4 in RP "
    f"(MEASURED; exactly these four forms were counted, verbs were not). Close seam grade A as a break in the running "
    f"text. Whether 6:14-7:1 stood here from the first is a question of the letter's history that this row does not "
    f"decide and does not need (INFERRED).",
    [f"{R('6.11', 0, 7)} [WARRANT-onset:near] asyndetic sentence with the readers named",
     f"{R('6.10', 10, 16)} [WARRANT-onset:far] last pair of the catalogue",
     f"{R('6.13', 7, 10)} [WARRANT-close:near] request returning to the verb of 6:11",
     f"{R('6.14', 0, 4)} [WARRANT-close:far] prohibition without connective, new subject",
     f"{R('6.12', 0, 4)} denial and counter-statement on the same verb",
     f"{R('6.13', 4, 7)} aside on the manner of address",
     "web:2Cor.6.11-2Cor.6.13 our heart is wide open; open yours also"],
    f"One row 6:11-7:4, holding the appeal for open hearts together with the verses that interrupt it, because "
    f"{R('7.2', 0, 2)} takes the appeal up again after 7:1 and the first-plural pronoun returns there (EXTRACTED, "
    f"MEASURED as above). Rejected (INFERRED): 6:14-7:1 has an onset of its own (a prohibition), a form of its own (five "
    f"questions and a citation chain) and a close of its own (7:1), and a row over all three stretches would bury two "
    f"marked seams. Rows are contiguous spans, so the appeal is recorded as two rows, W2-2 and W2-4, each naming the "
    f"other.",
    "Pauline personal appeal", "appeal", P03, "high",
    f"Wide and narrow word-play: the widening verb at 6:11 and 6:13 against {R('6.12', 1)} twice in 6:12 (EXTRACTED). "
    f"Aside in RP set between dashes at 6:13 (EXTRACTED). The appeal is resumed at {R('7.2', 0, 2)} (see W2-4). Witness "
    f"pair: SBLGNT has the first-plural pronoun once in 6:14-7:1, at {S('6.16', 7, 12)} inside a critical sign pair, where "
    f"RP reads {R('6.16', 7, 12)} (EXTRACTED); the RP count of 0 for 6:14-7:1 is therefore a count on RP and would be 1 "
    f"on SBLGNT (MEASURED). The close does not rest on that count alone.")

# ================================================================ W2-3  6:14-7:1
row(3, "6.14", "7.1",
    f"Onset near: {R('6.14', 0, 4)} (EXTRACTED), a prohibition with no connecting particle, grounded at once by a run of "
    f"questions: the interrogative stands 5 times in 6:14-16 (MEASURED, the lower-case and capitalised written forms: "
    f"{vl(h_tis)}), from {R('6.14', 4, 10)} to {R('6.16', 0, 7)} (EXTRACTED). Onset far: {R('6.13', 7, 10)} closed the "
    f"appeal for open hearts on the verb it began with (see W2-2). Onset seam grade A. "
    f"Middle: the last question is answered by {R('6.16', 7, 13)} and a chain of scriptural words introduced by "
    f"{R('6.16', 13, 18)}, carried on by {R('6.17', 0, 1)} with {R('6.17', 7, 9)}, and closed by {R('6.18', 13, 16)} "
    f"(EXTRACTED). The chain 6:16-18 is kept whole. "
    f"Close near: {R('7.1', 0, 6)} (EXTRACTED) draws the consequence with an inferential particle, a demonstrative "
    f"pointing back to the promises just cited, and a vocative; the exhortation {R('7.1', 6, 8)} ends on "
    f"{R('7.1', 14, 19)} (EXTRACTED). The demonstrative has nothing to point to if 7:1 is separated from the chain, so "
    f"7:1 is the close of this unit and not the opening of the next (INFERRED). Close far: {R('7.2', 0, 2)} (EXTRACTED) "
    f"is a request with no connecting particle; the first-plural pronoun, absent from RP in 6:14-7:1, is its object "
    f"(MEASURED, four pronoun forms counted, see W2-2), and three denials follow, {R('7.2', 2, 8)} (EXTRACTED). Close "
    f"seam grade A.",
    [f"{R('6.14', 0, 4)} [WARRANT-onset:near] prohibition without connective",
     f"{R('6.13', 7, 10)} [WARRANT-onset:far] request closing the appeal",
     f"{R('7.1', 0, 6)} [WARRANT-close:near] demonstrative and inferential particle resting on the citations, vocative",
     f"{R('7.2', 0, 2)} [WARRANT-close:far] request without connective, first-plural object",
     f"{R('6.16', 13, 18)} introduction of the citation chain",
     f"{R('6.18', 13, 16)} closing formula of the chain",
     f"{R('6.15', 0, 6)} third of the five questions",
     "web:2Cor.6.14-2Cor.7.1 not yoked with unbelievers; temple of the living God; let us cleanse ourselves"],
    f"End the row at 6:18 on the chain's closing formula {R('6.18', 13, 16)} and let 7:1 open the next row; the chapter "
    f"number and a WEB paragraph mark before 7:1 point that way. Rejected (INFERRED from EXTRACTED words): {R('7.1', 0, 5)} "
    f"names the promises just quoted and draws their consequence, and the next verse, {R('7.2', 0, 2)}, starts without "
    f"any link to 7:1. A chapter number and a translation paragraph license no seam. A second rival, dividing the "
    f"questions from the citations inside 6:16, would cut a verse and separate the answer {R('6.16', 7, 13)} from the "
    f"question it answers; rejected (INFERRED).",
    "Exhortation to separation: prohibition, five rhetorical questions, citation chain and concluding exhortation",
    "exhortation_with_citation_chain", P03, "high",
    f"Five rhetorical questions in pairs of opposites, 6:14-16. Citation chain 6:16-18 with three formulae (introduction "
    f"at 6:16, {R('6.17', 7, 9)} at 6:17, closing formula at 6:18); the sources are several Old Testament places "
    f"(INFERRED, no cross-reference layer staged). Vocative {R('7.1', 5)} at 7:1. Witness pair (EXTRACTED): the second "
    f"question opens {R('6.14', 10, 12)} in RP and {S('6.14', 10, 12)} in SBLGNT, inside a critical sign pair; the "
    f"interrogative count is 5 in SBLGNT as well (MEASURED). RP {R('6.15', 3)} stands against {S('6.15', 3)} with a "
    f"sign. RP {R('6.16', 7, 12)} stands against {S('6.16', 7, 12)} inside a sign pair, so in SBLGNT the thesis is in the "
    f"first person plural; the quotation of 6:16 in the rationale is RP's wording and the row's seams do not rest on its "
    f"person. RP {R('6.16', 29, 32)} stands against {S('6.16', 29, 32)}; RP {R('6.17', 1)} against {S('6.17', 1)}. The "
    f"close at 7:1 and the far face at 7:2 read alike in both witnesses apart from capitals and punctuation (MEASURED "
    f"on accent-stripped word lists).")
assert [norm(w) for w in RP[(7, 1)].split()] == [norm(w) for w in SBL[(7, 1)].split()]
assert [norm(w) for w in RP[(7, 2)].split()] == [norm(w) for w in SBL[(7, 2)].split()]

# ================================================================ W2-4  7:2-4
row(4, "7.2", "7.4",
    f"Onset near: {R('7.2', 0, 2)} (EXTRACTED), a request with no connecting particle whose object is the writers, "
    f"supported by three denials that each open with the same word, {R('7.2', 2, 8)} (MEASURED: that word 3 times in "
    f"7:2). The appeal of 6:11-13 is taken up: {R('7.3', 4, 5)} announces something already said, and what follows, "
    f"{R('7.3', 7, 12)}, returns to the heart of {R('6.11', 7, 11)} (EXTRACTED; that the back-reference is to 6:11-13 is "
    f"INFERRED). Onset far: {R('7.1', 14, 19)} ended the exhortation that rests on the citation chain (see W2-3). Onset "
    f"seam grade A. "
    f"Close near: four short clauses with no connecting particles, {R('7.4', 0, 5)}, {R('7.4', 5, 10)}, "
    f"{R('7.4', 10, 13)} and {R('7.4', 13, 21)} (EXTRACTED), in the first person singular like {R('7.3', 3)} before them "
    f"(person label INFERRED from the forms). Close far: {R('7.5', 0, 6)} (EXTRACTED) starts a report of past events with "
    f"a place name. The Macedonia stem stands in the book at {vl(h_mak)} (MEASURED), so 7:5 is its first return since "
    f"{R('2.13', 17, 20)}, and the report repeats the words of that verse: {R('2.13', 0, 3)} there, {R('7.5', 6, 9)} here "
    f"(EXTRACTED). Close seam grade B, and the difficulty is stated: the far face opens with {R('7.5', 0, 2)}, which "
    f"gives a ground for what stands before it, and three words of 7:4 return in 7:5-7, affliction at {R('7.5', 15)}, "
    f"comfort at {R('7.6', 5)} and joy at {R('7.7', 32)} (EXTRACTED). 7:4 therefore also prepares 7:5-16. The seam is "
    f"kept at 7:4/7:5 because 7:4 has no connective of its own and continues the first-singular address of 7:3, while "
    f"7:5 changes to narrative, to the first person plural and to the scene left at 2:13 (INFERRED).",
    [f"{R('7.2', 0, 2)} [WARRANT-onset:near] request without connective, resuming the appeal of 6:11-13",
     f"{R('7.1', 14, 19)} [WARRANT-onset:far] end of the exhortation resting on the citations",
     f"{R('7.4', 13, 21)} [WARRANT-close:near] last of four asyndetic clauses",
     f"{R('7.5', 0, 6)} [WARRANT-close:far] narrative of the arrival in Macedonia, resuming 2:13",
     f"{R('7.3', 0, 4)} disclaimer on the manner of speaking",
     f"{R('7.3', 4, 5)} back-reference to an earlier statement",
     f"{R('2.13', 17, 20)} last earlier place of the Macedonia stem",
     "web:2Cor.7.2-2Cor.7.4 make room for us; you are in our hearts; I overflow with joy"],
    f"Cut one verse earlier, at 7:3/7:4, and let 7:4 head the Titus report: its comfort, joy and affliction all return in "
    f"7:5-7, its boasting word returns at {R('7.14', 18, 20)}, and {R('7.5', 0, 2)} grounds it (EXTRACTED). This is a "
    f"serious rival, and some readers begin the new unit at 7:4. Rejected with medium confidence (INFERRED): 7:4 has no "
    f"connecting particle, continues the first-singular voice of 7:3 and speaks of the present, so it reads as the "
    f"climax of the appeal; the report that grounds it begins with the place name and the change of number at 7:5. A "
    f"second rival, no seam at all between 7:2 and 7:16, is rejected (INFERRED) because the resumption of 2:13 at 7:5 is "
    f"the most strongly marked narrative onset in this part.",
    "Pauline personal appeal resumed, closing on a declaration of confidence and joy", "appeal", P03, "medium",
    f"Threefold denial at 7:2. Pair of compound verbs of dying and living together at {R('7.3', 12, 17)}. Four "
    f"asyndetic clauses at 7:4, the first two opening with the same word. 7:4 is a hinge verse: its vocabulary is taken "
    f"up in 7:5-16 (see the rationale). Witness pair: RP {R('7.3', 0, 3)} stands against {S('7.3', 0, 3)}, the same "
    f"three words in another order inside a critical sign pair (EXTRACTED); no seam depends on it. The far face "
    f"{R('7.5', 0, 6)} reads alike in SBLGNT; the words quoted from later in that verse, {R('7.5', 6, 9)}, include the word before which "
    f"SBLGNT sets a critical sign, {S('7.5', 7)}, the same word as RP's (EXTRACTED).")
assert [norm(w) for w in RP[(7, 5)].split()[:6]] == [norm(w) for w in SBL[(7, 5)].split()[:6]]

# ================================================================ W2-5  7:5-7
row(5, "7.5", "7.7",
    f"Onset near: {R('7.5', 0, 6)} (EXTRACTED) opens a report of the arrival in Macedonia; the opening construction is "
    f"read as a genitive absolute (INFERRED; no morphology layer staged). The report resumes the travel account broken "
    f"off at 2:13: the Macedonia stem stands at {vl(h_mak)} and the Titus stem at {vl(h_tit)} (MEASURED, book-wide, "
    f"prefix of the accent-stripped forms), so both return here for the first time since 2:13, and {R('7.5', 6, 12)} "
    f"repeats {R('2.13', 0, 6)} with flesh for spirit and the plural for the singular (EXTRACTED). Onset far: "
    f"{R('7.4', 13, 21)} ended four asyndetic clauses of present confidence (see W2-4). Onset seam grade B: the report is "
    f"tied back by {R('7.5', 0, 2)} and by three words of 7:4 (W2-4 states this in full). "
    f"Close near: the report of God's comfort by the coming of Titus, {R('7.6', 0, 13)}, runs on through 7:7 (RP ends "
    f"7:6 with a raised point, MEASURED) to the threefold news {R('7.7', 18, 29)} and the result {R('7.7', 29, 33)} "
    f"(EXTRACTED), where RP has a full stop. Close far: {R('7.8', 0, 8)} (EXTRACTED) turns from the arrival to the "
    f"letter. The grief stem stands 0 times in 7:2-7, 8 times in 7:8-11 ({vl(g('7.8', '7.11'))}) and 0 times in 7:12-16 "
    f"(MEASURED, substring of the accent-stripped forms). Close seam grade C: the far face opens with a word that gives "
    f"the ground of the joy just named, so 7:8 explains 7:7 and is not an independent start (INFERRED).",
    [f"{R('7.5', 0, 6)} [WARRANT-onset:near] arrival in Macedonia, travel account resumed",
     f"{R('7.4', 13, 21)} [WARRANT-onset:far] last clause of the declaration of joy",
     f"{R('7.7', 29, 33)} [WARRANT-close:near] result clause ending the report sentence",
     f"{R('7.8', 0, 8)} [WARRANT-close:far] turn to the letter and the grief it caused",
     f"{R('2.13', 0, 6)} the sentence that 7:5 repeats",
     f"{R('7.6', 0, 13)} God's comfort by the coming of Titus",
     f"{R('7.5', 16, 20)} two-member summary of the affliction",
     "web:2Cor.7.5-2Cor.7.7 no rest in Macedonia; God comforted us by the coming of Titus"],
    f"Keep 7:5-16 as one row. The strategy lists it as one parent unit; the comfort verb of {R('7.6', 5)} returns at "
    f"{R('7.13', 0, 3)}, and joy runs through it ({R('7.7', 32)}, {R('7.9', 0, 2)}, {R('7.13', 10)}, {R('7.16', 0, 1)}) "
    f"(EXTRACTED). This is a serious rival and the two inner seams of this row and the next are the weakest in the part. "
    f"Rejected with medium-low confidence (INFERRED): 7:5-7 is a narrative report with its own result clause; 7:8-12 "
    f"reflects on the letter, holds every token of the grief stem in the chapter (MEASURED) and reaches its own "
    f"conclusion at {R('7.12', 0, 1)}; 7:13-16 turns to Titus's joy. The three stretches are distinct steps, each "
    f"joined to the last by a grounding word, and that joining is recorded in the grades.",
    "Epistolary travel report resumed from 2:13", "narrative_report", P04, "medium_low",
    f"Resumption of 2:12-13 after the long treatment of the ministry (2:14-7:4). Two-member asyndetic summary at "
    f"{R('7.5', 16, 20)}. Description of God by a participle at {R('7.6', 1, 5)}. Threefold list with repeated pronoun "
    f"at 7:7. WEB carries one sentence from 7:6 into 7:7; both are in the row. Witness pair: at 7:5 SBLGNT has a "
    f"critical sign before {S('7.5', 7)}, the same word as RP's (EXTRACTED), and ends 7:5 with a dash where RP has a "
    f"full stop, so that in SBLGNT 7:5-7 is one sentence (EXTRACTED punctuation); the row holds all three verses either "
    f"way. The onset words and the close words quoted read alike in both witnesses (MEASURED on accent-stripped word "
    f"lists of 7:5 words 1-6 and 7:7).")
assert [norm(w) for w in RP[(7, 7)].split()] == [norm(w) for w in SBL[(7, 7)].split()]
assert last(RP, "7.6") == "·" and last(RP, "7.7") == "." and last(RP, "7.5") == "." and last(SBL, "7.5") == "—"

# ================================================================ W2-6  7:8-12
row(6, "7.8", "7.12",
    f"Onset near: {R('7.8', 0, 8)} (EXTRACTED) turns to the letter and the grief it caused. The grief stem begins here: "
    f"0 tokens in 7:2-7, 8 in 7:8-11 ({vl(g('7.8', '7.11'))}), 0 in 7:12-16 (MEASURED, substring of the accent-stripped "
    f"forms). Onset far: {R('7.7', 29, 33)} ended the report of Titus's coming with a result clause (see W2-5). Onset "
    f"seam grade C: 7:8 opens with a word that grounds the joy of 7:7. "
    f"Middle: the present joy, {R('7.9', 0, 2)}; a two-member maxim on the two griefs, {R('7.10', 0, 10)} against "
    f"{R('7.10', 10, 17)}; and a catalogue of what the grief produced, in which one adversative word stands 6 times "
    f"(MEASURED, 7:11), from {R('7.11', 9, 13)} to {R('7.11', 23, 25)}, followed by the verdict {R('7.11', 25, 34)} "
    f"(EXTRACTED). The catalogue is whole inside the row. "
    f"Close near: {R('7.12', 0, 5)} (EXTRACTED) draws the conclusion about the purpose of the letter, with one "
    f"preposition 3 times (MEASURED, 7:12), and ends on {R('7.12', 25, 28)}. The writing of the letter is named at "
    f"both ends of the row, {R('7.8', 5, 8)} and {R('7.12', 3)} (EXTRACTED), and the row is read as framed by it "
    f"(INFERRED). Close far: 7:13 holds two sentences in RP, {R('7.13', 0, 3)} with a full stop and then "
    f"{R('7.13', 3, 15)} (EXTRACTED). The first, three words long, brings back the comfort of 7:6-7 and by its content "
    f"concludes 7:5-12; the second begins the account of Titus's joy. A seam cannot fall inside a WEB verse, so it is "
    f"set before 7:13 and the three-word sentence stands at the head of the next row as its link backward (INFERRED). "
    f"Close seam grade C.",
    [f"{R('7.8', 0, 8)} [WARRANT-onset:near] turn to the letter, first token of the grief stem",
     f"{R('7.7', 29, 33)} [WARRANT-onset:far] result clause ending the report",
     f"{R('7.12', 0, 5)} [WARRANT-close:near] inferential conclusion on the purpose of the letter",
     f"{R('7.13', 3, 15)} [WARRANT-close:far] new sentence on the joy of Titus",
     f"{R('7.13', 0, 3)} three-word conclusion standing in the same verse as the far face",
     f"{R('7.10', 0, 10)} maxim, first member",
     f"{R('7.11', 25, 34)} verdict after the catalogue",
     "web:2Cor.7.8-2Cor.7.12 the letter grieved you to repentance; godly sorrow and worldly sorrow"],
    f"Set the close one verse later, at 7:13/7:14, so that {R('7.13', 0, 3)} stands in the row it concludes. Rejected "
    f"(INFERRED): the second sentence of 7:13, on Titus's joy, would then be cut from {R('7.14', 0, 7)} and "
    f"{R('7.15', 0, 4)}, which give its grounds and continue its subject; one verse cannot be divided, and the longer "
    f"sentence with its sequel outweighs the three-word one. A second rival is no seam before 7:13 at all (one row "
    f"7:8-16); it is rejected with medium confidence (INFERRED) because {R('7.12', 0, 1)} and the return to the act of "
    f"writing close the reflection on the letter, and Titus, unnamed in 7:8-12, is the subject of 7:13-15 (MEASURED, "
    f"Titus stem at {vl(h_tit)}).",
    "Pauline reflection on an earlier letter and its effect, with maxim and catalogue", "argument_step", P04, "medium",
    f"Concessive clauses repeated at 7:8 ({R('7.8', 1, 3)} three times in the verse, EXTRACTED and counted by script). "
    f"Maxim in two members at 7:10. Catalogue of seven results at 7:11 (the first noun and six more, each after the "
    f"adversative word; MEASURED). Threefold preposition at 7:12. Earnestness stem at {vl(h_spo)} (MEASURED), which "
    f"links 7:11-12 forward to chapter 8. Witness pair (EXTRACTED): at 7:8 SBLGNT reads {S('7.8', 13, 15)} after an "
    f"opening parenthesis and a critical sign where RP reads {R('7.8', 13, 16)}, and punctuates 7:8-9 as one sentence; "
    f"RP {R('7.10', 8, 10)} stands against {S('7.10', 8, 10)} with a sign; in 7:11 RP {R('7.11', 7, 9)} stands against "
    f"{S('7.11', 7, 9)} and RP {R('7.11', 30, 34)} against {S('7.11', 29, 32)}, each with a sign; RP's preposition "
    f"{R('7.12', 6)} stands against {S('7.12', 6)} at all three places, with signs. At the far face RP reads "
    f"{R('7.13', 5, 8)} and SBLGNT {S('7.13', 5, 8)} with a sign: the comfort is the readers' in RP and the writers' in "
    f"SBLGNT. Both witnesses put a full stop after the third word of 7:13 (MEASURED), which is the fact the seam "
    f"discussion uses.")
assert len(hits(lambda n: n == W("7.8", 1), "7.8", "7.8")) == 3
assert vl(g("7.2", "7.7")) == ""

# ================================================================ W2-7  7:13-16
row(7, "7.13", "7.16",
    f"Onset near: 7:13 holds two sentences in RP (EXTRACTED): {R('7.13', 0, 3)}, which concludes what precedes, and "
    f"{R('7.13', 3, 15)}, which opens the account of Titus's joy and gives its cause, {R('7.13', 15, 23)}. The verse "
    f"cannot be divided, and it is placed here because its longer sentence is grounded and continued by "
    f"{R('7.14', 0, 7)} and {R('7.15', 0, 4)} (EXTRACTED; the placing is INFERRED and is argued in W2-6). Onset far: "
    f"{R('7.12', 25, 28)} ended the conclusion about the purpose of the letter. Onset seam grade C. "
    f"Close near: {R('7.16', 0, 7)} (EXTRACTED), a single clause with no connecting particle, in the first person "
    f"singular and the present (INFERRED labels), sums up the joy named at 7:7, 7:9 and 7:13 and states confidence in "
    f"the readers. Close far: {R('8.1', 0, 4)} (EXTRACTED) is a disclosure formula with a vocative: the verb's stem "
    f"stands only here in the book, and this vocative form stands at {vl(h_ad)} (MEASURED, exact accented form). Its "
    f"object is a new subject, {R('8.1', 4, 15)} (EXTRACTED). Close seam grade A.",
    [f"{R('7.13', 3, 15)} [WARRANT-onset:near] sentence opening the account of Titus's joy",
     f"{R('7.12', 25, 28)} [WARRANT-onset:far] end of the conclusion on the letter's purpose",
     f"{R('7.16', 0, 7)} [WARRANT-close:near] asyndetic summary of joy and confidence",
     f"{R('8.1', 0, 4)} [WARRANT-close:far] disclosure formula with vocative",
     f"{R('7.13', 0, 3)} three-word conclusion of 7:5-12 standing at the head of the verse",
     f"{R('7.14', 0, 7)} ground: the boast to Titus was not shamed",
     f"{R('7.15', 8, 13)} Titus's memory of the readers' obedience",
     "web:2Cor.7.13-2Cor.7.16 the joy of Titus; our boasting proved true; I am confident in you"],
    f"Read 7:16 forward, as the opening of the collection chapters: confidence in the readers is what the request of "
    f"chapter 8 builds on. Rejected (INFERRED): 7:16 has no link to 8:1, its verb of joy is the fourth of the series at "
    f"{R('7.7', 32)}, {R('7.9', 0, 2)} and {R('7.13', 10)} (EXTRACTED), and 8:1 has its own connective and formula. The "
    f"rival for the onset, a seam at 7:13/7:14 or none before 7:13, is stated in W2-6.",
    "Epistolary report of an envoy's joy, closing on a statement of confidence", "narrative_report", P04, "medium",
    f"Boasting word at 7:14 twice ({R('7.14', 6)} and {R('7.14', 18, 20)}), taking up {R('7.4', 5, 10)} (EXTRACTED). "
    f"Truth pair at {R('7.14', 11, 14)} and {R('7.14', 24, 26)}. Fixed pair {R('7.15', 14, 18)}. Comparative adverb at "
    f"7:13 and 7:15 ({R('7.15', 4)}). Witness pair (EXTRACTED): RP {R('7.13', 5, 8)} against {S('7.13', 5, 8)} with a "
    f"critical sign (the readers' comfort in RP, the writers' in SBLGNT); the full stop after the third word of 7:13 is "
    f"in both. At 7:14 SBLGNT has a sign before {S('7.14', 21, 24)}, which reads as RP's {R('7.14', 21, 24)}. The close "
    f"verse 7:16 and the formula of 8:1 read alike in both (MEASURED on accent-stripped word lists).")
assert [norm(w) for w in RP[(7, 16)].split()] == [norm(w) for w in SBL[(7, 16)].split()]
assert [norm(w) for w in RP[(8, 1)].split()] == [norm(w) for w in SBL[(8, 1)].split()]

# ================================================================ W2-8  8:1-7
h_per_a = hits(lambda n: per in n, "8.3", "8.6"); h_per_b = hits(lambda n: per in n, "8.8", "8.12")
assert not h_per_a and not h_per_b
YM = {W("6.1", 12), W("6.12", 9), W("6.13", 9), W("7.7", 15)}; assert len(YM) == 4
ym = lambda a, b: hits(lambda n: n in YM, a, b)
assert vl(ym("8.1", "8.7")) == "8:1, 8:6, 8:7"
row(8, "8.1", "8.7",
    f"Onset near: {R('8.1', 0, 4)} (EXTRACTED), a disclosure formula with a vocative (the verb's stem only here in the "
    f"book; the vocative form at {vl(h_ad)}; MEASURED), and a new subject, {R('8.1', 4, 15)}. The grace stem, last met "
    f"at 6:1, stands 10 times from here to 9:15 ({vl(h_char)}; MEASURED, prefix of the accent-stripped forms). Onset "
    f"far: {R('7.16', 0, 7)} summed up the joy over Titus's report in one asyndetic clause (see W2-7). Onset seam grade "
    f"A. "
    f"Middle: the Macedonians' giving is told in the third person, {R('8.2', 5, 17)}, and in one long sentence that RP "
    f"carries from 8:3 to its full stop at 8:6 (MEASURED: RP ends 8:3 with a comma, 8:4 with a raised point, 8:5 with "
    f"no mark, 8:6 with a full stop), ending on the request to Titus, {R('8.6', 0, 5)} with {R('8.6', 9, 17)} "
    f"(EXTRACTED). "
    f"Close near: {R('8.7', 0, 5)} turns the example on the readers, and the verse ends {R('8.7', 20, 27)} (EXTRACTED). "
    f"The abounding stem frames the row: it stands at {vl(h_per)} in 8:1-15 (MEASURED, substring of the accent-stripped "
    f"forms), that is twice in 8:2 of the Macedonians and twice in 8:7 of the readers, with none in 8:3-6 and none in "
    f"8:8-12. The closing words take up {R('8.6', 13, 17)} from the verse before (EXTRACTED). Close far: "
    f"{R('8.8', 0, 4)} (EXTRACTED) has no connecting particle, is in the first person singular (INFERRED label), and "
    f"comments on the manner of what has just been said. Close seam grade B: the comment looks back at 8:7, and two "
    f"nouns of 8:7, {R('8.7', 12)} and {R('8.7', 19)}, return in 8:8 as {R('8.8', 8)} and {R('8.8', 13)} "
    f"(EXTRACTED).",
    [f"{R('8.1', 0, 4)} [WARRANT-onset:near] disclosure formula with vocative",
     f"{R('7.16', 0, 7)} [WARRANT-onset:far] asyndetic summary closing the Titus report",
     f"{R('8.7', 20, 27)} [WARRANT-close:near] request to the readers, abounding stem returning from 8:2",
     f"{R('8.8', 0, 4)} [WARRANT-close:far] asyndetic comment on the manner of speaking",
     f"{R('8.2', 5, 17)} the Macedonians' joy and poverty abounding",
     f"{R('8.6', 0, 5)} the request to Titus, end of the sentence begun at 8:3",
     f"{R('8.5', 4, 10)} they gave themselves first to the Lord",
     "web:2Cor.8.1-2Cor.8.7 the grace given in the assemblies of Macedonia; abound in this grace also"],
    f"Cut at 8:6/8:7, ending the row with the sentence about the Macedonians and Titus and beginning the next with "
    f"{R('8.7', 0, 5)}: the second-person verb and the adversative mark a turn to the readers, and the second-person "
    f"plural pronoun (four forms counted) stands in 8:1-7 only at {vl(ym('8.1', '8.7'))} (MEASURED). This is a serious "
    f"rival. Rejected with medium confidence (INFERRED): 8:7 has no main clause apart from its closing request and "
    f"leans on the example before it; its abounding verb answers 8:2 and its last words repeat the end of 8:6; and "
    f"{R('8.8', 0, 4)}, asyndetic and in another person, is the more marked start. The comment of 8:8 could also be "
    f"read as closing 8:7, as {R('7.3', 0, 4)} closes 7:2; against that, 8:8 goes on to its ground in 8:9 and to its "
    f"counterpart {R('8.10', 0, 5)} (EXTRACTED), which 8:7 does not contain.",
    "Epistolary disclosure of an example, turned into a request", "example_with_request", P05, "medium",
    f"Disclosure formula at 8:1. Paradox of joy and poverty abounding into wealth at 8:2. Aside {R('8.3', 3)} at 8:3. "
    f"List of five things the readers abound in at 8:7. WEB makes 8:5 and 8:6 separate sentences where RP has one "
    f"sentence 8:3-6; both stay inside the row. Witness pair (EXTRACTED): RP {R('8.2', 18, 20)} against "
    f"{S('8.2', 18, 20)} inside a critical sign pair; RP {R('8.3', 4, 7)} against {S('8.3', 4, 7)} with a sign; in the "
    f"close verse RP {R('8.7', 14, 20)} stands against {S('8.7', 14, 20)} inside a sign pair, so the love is the "
    f"readers' for the writers in RP and the writers' for the readers in SBLGNT. SBLGNT ends 8:6 with a raised point and "
    f"puts its full stop at the end of 8:7 (MEASURED), which makes 8:3-7 one sentence there; RP ends 8:6 with a full "
    f"stop. The close words quoted, {R('8.7', 20, 27)}, read alike in both, and the far face {R('8.8', 0, 4)} differs "
    f"only in the form of the elision mark (MEASURED on accent-stripped word lists). The verse quoted from chapter 7 in "
    f"the rejected alternative, {R('7.3', 0, 3)}, has its first three words in another order in SBLGNT, "
    f"{S('7.3', 0, 3)}, inside a sign pair; it is cited as a parallel of manner only.")
assert [norm(w) for w in RP[(8, 7)].split()[20:27]] == [norm(w) for w in SBL[(8, 7)].split()[20:27]]
assert last(SBL, "8.6") == "·" and last(SBL, "8.7") == "." and last(RP, "8.7") == "."

# ================================================================ W2-9  8:8-15
iso = W("8.13", 10)[:4]; h_iso = hits(lambda n: n.startswith(iso), *BOOK); assert vl(h_iso) == "8:13, 8:14"
row(9, "8.8", "8.15",
    f"Onset near: {R('8.8', 0, 4)} (EXTRACTED), with no connecting particle and in the first person singular (INFERRED "
    f"label), says in what manner the request is made. Onset far: {R('8.7', 20, 27)} closed the Macedonian example on "
    f"a request that returns to the abounding verb of 8:2 (see W2-8). Onset seam grade B: the comment refers to the "
    f"request of 8:7 and shares two nouns with it. "
    f"Middle: the denial of 8:8 has its ground in {R('8.9', 0, 9)} and its positive counterpart in {R('8.10', 0, 5)}, "
    f"where {R('8.10', 2, 4)} points back (EXTRACTED; that command and advice form one antithesis is INFERRED). The "
    f"advice comes to its one direct request at {R('8.11', 0, 6)} and is then guarded against misreading, "
    f"{R('8.13', 0, 8)}, by the principle {R('8.13', 8, 11)}, which returns as {R('8.14', 10, 13)} (EXTRACTED); the "
    f"stem of that noun stands in the book only at {vl(h_iso)} (MEASURED). "
    f"Close near: {R('8.15', 0, 2)} with the cited words {R('8.15', 2, 13)} (EXTRACTED) ends the sentence that RP "
    f"carries from 8:13 (RP ends 8:13 and 8:14 with commas and 8:15 with a full stop, MEASURED). The citation is the "
    f"last word of the equality argument and stays with it. Close far: {R('8.16', 0, 4)} (EXTRACTED), a thanksgiving "
    f"formula; these four words stand together in RP only at 8:16 and 9:15 (MEASURED). With it the subject changes to "
    f"Titus, {R('8.16', 11, 15)}. Close seam grade A.",
    [f"{R('8.8', 0, 4)} [WARRANT-onset:near] asyndetic comment, first person singular",
     f"{R('8.7', 20, 27)} [WARRANT-onset:far] request closing the example",
     f"{R('8.15', 0, 2)} [WARRANT-close:near] citation formula; the citation ends the equality sentence",
     f"{R('8.16', 0, 4)} [WARRANT-close:far] thanksgiving formula, new subject Titus",
     f"{R('8.9', 0, 9)} appeal to what the readers know of Christ's grace",
     f"{R('8.10', 0, 5)} advice, the counterpart of the denied command",
     f"{R('8.11', 0, 6)} the direct request",
     f"{R('8.14', 10, 13)} equality, second statement",
     "web:2Cor.8.8-2Cor.8.15 not a command; Christ became poor; complete the doing; equality"],
    f"Cut at 8:9/8:10 into 8:8-9 (not a command; the grace of Christ) and 8:10-15 (advice, completion, equality). The "
    f"statement about Christ at 8:9 is a weighty close, with its rich and poor words crossed ({R('8.9', 12, 15)} and "
    f"{R('8.9', 17, 21)}, EXTRACTED). Rejected (INFERRED): the denial {R('8.8', 0, 4)} waits for its counterpart "
    f"{R('8.10', 0, 5)}, which is joined by a simple connective and points back with {R('8.10', 2, 4)}; a seam between "
    f"them would divide one antithesis. A cut at 8:12/8:13 before the equality argument is rejected (INFERRED) because "
    f"{R('8.13', 0, 2)} grounds what precedes.",
    "Pauline advice with a christological ground and a scriptural close", "argument_step", P05, "high",
    f"Antithesis of command and advice at 8:8 and 8:10. Rich and poor crossed at 8:9, taking up the poverty and wealth "
    f"of the Macedonians at 8:2. Willing and doing pair at 8:10-11. Citation at 8:15 (Exodus 16:18 by its wording; "
    f"source identification INFERRED, no cross-reference layer staged). Verse division: RP's 8:13 runs to "
    f"{R('8.13', 15, 22)}; SBLGNT's 8:13 ends at {S('8.13', 7, 10)} and its 8:14 begins {S('8.14', 0, 4)}; WEB's 8:13 "
    f"ends before the equality phrase with a comma (EXTRACTED from the three staged files). The sentence runs across "
    f"8:13-15 in all three and lies wholly inside the row, so no seam meets the divergence. Witness pair (EXTRACTED): "
    f"RP {R('8.12', 5, 10)} against {S('8.12', 5, 9)} with a critical sign; RP {R('8.13', 5, 8)} against "
    f"{S('8.13', 5, 7)} with a sign. The onset words, the citation formula and the cited words read alike in both apart "
    f"from accents before punctuation, the elision mark and punctuation (MEASURED on accent-stripped word lists of "
    f"8:8 words 1-4 and 8:15). The count of the thanksgiving string is RP's: SBLGNT has it at 8:16 only, because at "
    f"9:15 it reads {S('9.15', 0, 3)} with a sign and without the connective (MEASURED, EXTRACTED).")
assert [norm(w) for w in RP[(8, 15)].split()] == [norm(w) for w in SBL[(8, 15)].split()]
assert [norm(w) for w in RP[(8, 8)].split()[:4]] == [norm(w) for w in SBL[(8, 8)].split()[:4]]

# ================================================================ W2-10  8:16-24
row(10, "8.16", "8.24",
    f"Onset near: {R('8.16', 0, 4)} (EXTRACTED), a thanksgiving formula (these four words together in RP only at 8:16 "
    f"and 9:15, MEASURED), with a new subject, {R('8.16', 4, 15)}. Onset far: {R('8.15', 0, 2)} and its citation "
    f"closed the equality argument (see W2-9). Onset seam grade A. "
    f"Middle: three envoys are presented in turn. Titus: {R('8.17', 8, 12)}. A brother: {R('8.18', 0, 6)}. A second "
    f"brother: {R('8.22', 0, 6)} (EXTRACTED). The joint-sending verb stands in the book only at {vl(hits(lambda n: n == syn, *BOOK))} "
    f"(MEASURED). A two-member summary names them again, {R('8.23', 0, 3)} and {R('8.23', 9, 16)} (EXTRACTED). "
    f"Close near: {R('8.24', 0, 3)} draws the consequence with an inferential particle and asks the readers to act "
    f"toward the envoys, {R('8.24', 11, 18)} (EXTRACTED). Close far: {R('9.1', 0, 9)} (EXTRACTED) names the subject of "
    f"the whole section again in full; the six words after the particles stand together in the book only at 8:4 and "
    f"9:1 (MEASURED), and the writer adds {R('9.1', 9, 15)}. From 9:1 the first person is singular ({R('9.2', 0, 1)}, "
    f"{R('9.3', 0, 1)}, {R('9.5', 2)}; person labels INFERRED) where 8:16-24 used the plural ({R('8.18', 0, 1)}, "
    f"{R('8.22', 0, 1)}). Close seam grade B, and the difficulty is stated: the far face is tied to 8:24 by a "
    f"grounding particle in {R('9.1', 0, 3)}, and the boasting of {R('8.24', 7, 11)} is taken up at {R('9.2', 5, 9)} "
    f"(EXTRACTED).",
    [f"{R('8.16', 0, 4)} [WARRANT-onset:near] thanksgiving formula, new subject Titus",
     f"{R('8.15', 0, 2)} [WARRANT-onset:far] citation formula closing the equality argument",
     f"{R('8.24', 11, 18)} [WARRANT-close:near] request to the readers about the envoys, after an inferential particle",
     f"{R('9.1', 0, 9)} [WARRANT-close:far] the subject named again in full",
     f"{R('8.18', 0, 6)} the first brother sent with Titus",
     f"{R('8.22', 0, 6)} the second brother",
     f"{R('8.20', 0, 6)} the reason for the precaution",
     f"{R('8.23', 0, 3)} summary of the envoys, first member",
     "web:2Cor.8.16-2Cor.8.24 Titus and the two brothers commended; show them the proof of your love"],
    f"One row 8:16-9:5: the brothers are still the subject at {R('9.3', 0, 4)} and {R('9.5', 3, 6)}, and "
    f"{R('9.1', 0, 3)} grounds 8:24 (EXTRACTED). This is a serious rival. Rejected with medium confidence (INFERRED): "
    f"8:16-24 commends three envoys and closes on a request introduced by an inferential particle; 9:1-5 explains, in "
    f"the first person singular, why they are sent ahead, with the readiness of Achaia and the Macedonians as its "
    f"matter; and the subject of the section is announced again in full at 9:1. Whether chapter 9 was once a separate "
    f"note is a question of the letter's history that the row does not decide.",
    "Epistolary commendation of envoys", "commendation", P05, "medium",
    f"Commendation of three envoys with a two-member summary at 8:23. Precaution stated twice, at {R('8.20', 0, 6)} and "
    f"{R('8.21', 0, 2)} (the latter echoes Proverbs 3:4; source identification INFERRED). Earnestness stem at "
    f"{vl(h_spo)} (MEASURED), running from the Corinthians at 7:11-12 to Titus and the brother here. WEB makes 8:21 a "
    f"sentence fragment after a full stop at 8:20; RP carries 8:18-21 as one sentence (RP ends 8:18, 8:19 and 8:20 with "
    f"raised points, MEASURED); all of it is inside the row. Witness pair (EXTRACTED): in the close verse RP reads "
    f"{R('8.24', 11, 14)} and SBLGNT {S('8.24', 11, 14)} with a critical sign, a different form of the same verb; the "
    f"description of 8:24 as a request is a reading of RP's form (INFERRED), and in both witnesses the verse opens "
    f"with the same inferential particle and ends the sentence. SBLGNT has a sign before {S('8.16', 5)} at 8:16, the "
    f"same word as RP's. At 8:19 SBLGNT has two signs; at 8:21 RP {R('8.21', 0, 1)} stands against {S('8.21', 0, 2)} "
    f"inside a sign pair. The thanksgiving string count is RP's (SBLGNT: 8:16 only; see W2-9).")
assert [last(RP, f"8.{v}") for v in (18, 19, 20, 21)] == ["·", "·", "·", "."]

# ================================================================ W2-11  9:1-5
row(11, "9.1", "9.5",
    f"Onset near: {R('9.1', 0, 9)} (EXTRACTED) names the subject of the section in full, in the words of "
    f"{R('8.4', 10, 16)} (the six words stand together in the book only at 8:4 and 9:1, MEASURED), and says of it "
    f"{R('9.1', 9, 15)}. The first particle of 9:1 is answered by {R('9.3', 0, 2)} (EXTRACTED; that the two form one "
    f"pair is INFERRED). Onset far: {R('8.24', 11, 18)} closed the commendation of the envoys with a request (see "
    f"W2-10). Onset seam grade B: 9:1 is tied to 8:24 by a grounding particle and the boasting word crosses the seam "
    f"(boasting stem at {vl(h_kau)} in this part; MEASURED, substring of the accent-stripped forms). "
    f"Middle: RP carries 9:1-2 as one sentence and 9:3-4 as another (RP ends 9:1 and 9:3 with raised points and 9:2 "
    f"and 9:4 with full stops, MEASURED); WEB does the same; both pairs are inside the row. "
    f"Close near: {R('9.5', 0, 6)} (EXTRACTED) concludes with an inferential particle why the brothers go ahead, and "
    f"the sentence ends on the contrast {R('9.5', 19, 26)}. Close far: {R('9.6', 0, 2)} introduces a saying in two "
    f"matched members, {R('9.6', 2, 8)} and {R('9.6', 8, 17)} (EXTRACTED), a general statement in the third person "
    f"with a new image, sowing (sowing stem in the book only at {vl(hits(lambda n: n.startswith(spe), *BOOK))}; "
    f"MEASURED). The four forms of the word for God counted in this chapter stand 0 times in 9:1-5 and 7 times in "
    f"9:6-15 ({vl(gd('9.6', '9.15'))}; MEASURED, nominative, genitive, dative and accusative singular). Close seam "
    f"grade B: the blessing stem stands twice in 9:5 and twice in 9:6 (MEASURED) and so crosses the seam as a link "
    f"word.",
    [f"{R('9.1', 0, 9)} [WARRANT-onset:near] subject named again in full",
     f"{R('8.24', 11, 18)} [WARRANT-onset:far] request closing the commendation",
     f"{R('9.5', 0, 6)} [WARRANT-close:near] inferential conclusion on sending the brothers ahead",
     f"{R('9.6', 0, 2)} [WARRANT-close:far] introduction of the sowing saying",
     f"{R('9.3', 0, 4)} the brothers sent, answering the particle of 9:1",
     f"{R('9.2', 10, 15)} what is boasted of Achaia",
     f"{R('9.4', 11, 16)} aside sparing the readers",
     "web:2Cor.9.1-2Cor.9.5 I know your readiness; I sent the brothers so that the gift may be ready"],
    f"No seam at 9:5/9:6, one row 9:1-15: the blessing word of {R('9.5', 19, 22)} is the word of {R('9.6', 11, 13)}, "
    f"and the saying of 9:6 could be read as the comment on 9:5 (EXTRACTED words, INFERRED reading). Rejected "
    f"(INFERRED): 9:1-5 is about arrangements (the brothers, the Macedonians, readiness) in the first person singular, "
    f"and does not name God in the four forms counted; 9:6-15 is teaching about giving, with God as the giver, a "
    f"saying at its head and a citation in its middle (MEASURED counts as in the rationale). The rival seam at "
    f"8:24/9:1 is discussed in W2-10.",
    "Epistolary explanation of travel arrangements", "explanation_of_arrangements", P05, "medium",
    f"Topic formula at 9:1. The onset far face is quoted from RP, {R('8.24', 11, 14)}; SBLGNT reads "
    f"{S('8.24', 11, 14)} there with a critical sign (EXTRACTED; see W2-10). Readiness word-family at {R('9.2', 12)}, {R('9.3', 20)} and {R('9.4', 9)} (EXTRACTED). "
    f"Aside at 9:4 set between dashes in RP, {R('9.4', 12, 16)}. Three compound words with the same prefix at 9:5 "
    f"({R('9.5', 7)}, {R('9.5', 11)}, {R('9.5', 13)}; that they share a prefix is INFERRED from the spelling). Witness "
    f"pair (EXTRACTED): RP {R('9.2', 15, 20)} against {S('9.2', 15, 19)} with a critical sign; RP ends 9:4 "
    f"{R('9.4', 16, 22)} where SBLGNT ends {S('9.4', 17, 21)} with a sign and without the last two words, so the "
    f"boasting stem list above is RP's at 9:4; RP {R('9.5', 13)} against {S('9.5', 13)} with a sign, and a sign before "
    f"{S('9.5', 8, 10)}. The onset words {R('9.1', 0, 9)} and the far-face words {R('9.6', 0, 2)} read alike in both "
    f"(MEASURED on accent-stripped word lists of 9:1 and of 9:6).")
assert [norm(w) for w in RP[(9, 1)].split()] == [norm(w) for w in SBL[(9, 1)].split()]
assert [norm(w) for w in RP[(9, 6)].split()] == [norm(w) for w in SBL[(9, 6)].split()]

# ================================================================ W2-12  9:6-15
dik = W("9.9", 7)[:8]; assert vl(hits(lambda n: n.startswith(dik), "9.1", "9.15")) == "9:9, 9:10"
row(12, "9.6", "9.15",
    f"Onset near: {R('9.6', 0, 2)} introduces a saying in two matched members, {R('9.6', 2, 8)} and {R('9.6', 8, 17)} "
    f"(EXTRACTED), a general statement in the third person with the image of sowing (sowing stem in the book only at "
    f"{vl(hits(lambda n: n.startswith(spe), *BOOK))}; MEASURED). Onset far: {R('9.5', 19, 26)} ended the explanation of "
    f"why the brothers go ahead (see W2-11). Onset seam grade B: the blessing stem crosses the seam (9:5 twice, 9:6 "
    f"twice; MEASURED). "
    f"Middle: the saying is applied to each giver and grounded in {R('9.7', 11, 17)}; God's power to supply follows, "
    f"{R('9.8', 0, 9)}, and is confirmed by a citation, {R('9.9', 0, 2)} with {R('9.9', 2, 13)} (EXTRACTED). The next "
    f"verse takes up the citation's righteousness word and the sower of 9:6: {R('9.10', 0, 6)} and "
    f"{R('9.10', 18, 23)} (EXTRACTED; the righteousness stem stands in this chapter only at 9:9 and 9:10, MEASURED). "
    f"The outcome is thanksgiving to God (stem at 9:11 and 9:12 in this part, MEASURED), {R('9.11', 6, 13)} and "
    f"{R('9.12', 16, 22)}. "
    f"Close near: {R('9.15', 0, 4)} with {R('9.15', 4, 9)} (EXTRACTED), a thanksgiving in one clause, read as having no verb (INFERRED). "
    f"Its four opening words stand together in RP only at 8:16 and 9:15, and the grace stem, 10 times in 8:1-9:15, has "
    f"its first token at 8:1 and its last here ({vl(h_char)}; MEASURED). The exclamation closes this row and, by that "
    f"frame, the whole treatment of the collection (INFERRED). Close far: {R('10.1', 0, 6)} (EXTRACTED), the writer "
    f"naming himself with an emphatic pronoun and beginning an appeal; 10:1 is the first verse of writer part W3 and "
    f"was read, not edited. Close seam grade A.",
    [f"{R('9.6', 0, 2)} [WARRANT-onset:near] introduction of the sowing saying",
     f"{R('9.5', 19, 26)} [WARRANT-onset:far] contrast ending the explanation of the arrangements",
     f"{R('9.15', 0, 4)} [WARRANT-close:near] thanksgiving exclamation, last token of the grace stem in 8:1-9:15",
     f"{R('10.1', 0, 6)} [WARRANT-close:far] emphatic self-naming and appeal (W3's first verse)",
     f"{R('9.9', 0, 2)} citation formula",
     f"{R('9.10', 0, 6)} the supplier of seed to the sower, taking up 9:6 and 9:9",
     f"{R('9.7', 11, 17)} ground: God loves a cheerful giver",
     f"{R('9.12', 0, 6)} ground: what this service does",
     "web:2Cor.9.6-2Cor.9.15 sowing and reaping; God is able; thanks be to God for his gift"],
    f"Cut at 9:9/9:10 into 9:6-9 (saying, application, citation) and 9:10-15 (wish, outcome, thanksgiving): a "
    f"citation closes a unit at 8:15 in this part, a WEB paragraph mark stands at 9:10, and RP's verbs in 9:10 "
    f"({R('9.10', 10)}, {R('9.10', 12)}, {R('9.10', 17)}) are read as wishes (INFERRED label), which would make 9:10 "
    f"a turn to prayer. Rejected with medium confidence (INFERRED): 9:10 repeats the citation's righteousness word and "
    f"the sower of 9:6 and so applies the citation instead of leaving it; the connective of 9:10 is the simple one; and "
    f"unlike 8:16, 9:10 brings no formula and no new subject. The translation paragraph licenses nothing. A second "
    f"rival, 9:15 as a row of its own closing chapters 8-9, is rejected (INFERRED) because the thanksgiving of 9:11-12 "
    f"leads into it and its gift word answers the giving of the whole passage.",
    "Pauline teaching on giving: saying, application, citation, promise and closing thanksgiving",
    "teaching_with_doxology", P05, "high",
    f"Two-member saying with each adverb doubled at 9:6. Run of all-words at 9:8 ({R('9.8', 10, 14)}). Citation at 9:9 "
    f"(Psalm 112:9 by its wording) and wording close to Isaiah 55:10 at 9:10 (source identifications INFERRED, no "
    f"cross-reference layer staged). RP carries 9:8-9 as one sentence, 9:10-11 as one and 9:12-14 as one (RP "
    f"verse-final marks from 9:8 to 9:15: raised point, full stop, raised point, full stop, raised point, raised "
    f"point, full stop, full stop; MEASURED); WEB runs 9:10-11 and 9:12-14 as sentences across verses; all are inside "
    f"the row. Witness pair (EXTRACTED): RP {R('9.7', 2)} against {S('9.7', 2)} with a critical sign; RP "
    f"{R('9.8', 0, 1)} against {S('9.8', 0, 1)} with a sign; at 9:10 RP {R('9.10', 3)} against {S('9.10', 3)}, and RP's "
    f"three verbs {R('9.10', 10)}, {R('9.10', 12)}, {R('9.10', 17)} against {S('9.10', 10)}, {S('9.10', 12)}, "
    f"{S('9.10', 17)}, each with a sign, so the reading of 9:10 as a wish is a reading of RP's forms only and is not "
    f"used against the rival. SBLGNT encloses 9:9-10 in one pair of parentheses (MEASURED: opening mark at the start "
    f"of 9:9, closing mark at the end of 9:10), an editor's punctuation recorded here and not used as a warrant. In the "
    f"close verse RP reads {R('9.15', 0, 4)} and SBLGNT {S('9.15', 0, 3)} with a sign and without the connective, so "
    f"the four-word string count is RP's (SBLGNT: 8:16 only, MEASURED); the grace stem count and its first and last "
    f"places are the same in both (MEASURED).")
h_char_s = hits(lambda n: n.startswith(char), "8.1", "9.15", SBL)
assert vl(h_char_s) == vl(h_char)

# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    # 1 tiling
    keys = [k for k in sorted(WEB) if (6, 1) <= k <= (9, 15)]
    covered = []
    for r in ROWS:
        m = re.fullmatch(r"2Cor\.(\d+)\.(\d+)-2Cor\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        covered += [k for k in sorted(WEB) if a <= k <= b]
        endtxt = WEB[b].rstrip().rstrip("”’\"')")
        if not endtxt.endswith((".", "?", "!")) and not r["continuation"]:
            errs.append(f"{r['decision_id']} last WEB verse {b} does not end a sentence: ...{WEB[b][-30:]}")
    if covered != keys:
        errs.append(f"tiling: covered {len(covered)} vs expected {len(keys)}")
    # 2 every slice collates (already asserted at slice time) - recount
    for name, k, q in QUOTES:
        if q not in (RP if name == "rp" else SBL)[k]:
            errs.append(f"slice not in witness {name} {k} {q}")
    # 3 disclosure report: RP quotations in warrant fields that do not collate to SBLGNT, or fall on a sign
    rep = []
    tok = re.compile(r"rp:2Cor\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ ,·;.]*)")
    for r in ROWS:
        s_span = re.fullmatch(r"2Cor\.(\d+)\.(\d+)-2Cor\.(\d+)\.(\d+)", r["span"])
        for f in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative"):
            txt = r[f] if isinstance(r[f], str) else " | ".join(r[f])
            for m in tok.finditer(txt):
                k = (int(m.group(1)), int(m.group(2)))
                q = [norm(w) for w in m.group(3).split()]; q = [w for w in q if w]
                sw = SBL[k].split(); sn = [norm(w) for w in sw]
                # sign state per word: inside a ⸂ ⸃ pair or carrying ⸀ ⸁
                flag, inpair = [], False
                for w in sw:
                    if "⸂" in w: inpair = True
                    flag.append(inpair or any(s in w for s in SIGNS))
                    if "⸃" in w: inpair = False
                pos = [i for i in range(len(sn) - len(q) + 1) if sn[i:i + len(q)] == q]
                if not pos:
                    rep.append((r["decision_id"], f, f"{k[0]}:{k[1]}", "NOT CONTIGUOUS IN SBL", m.group(3).strip()))
                elif all(any(flag[i:i + len(q)]) for i in pos):
                    rep.append((r["decision_id"], f, f"{k[0]}:{k[1]}", "ON SIGN", m.group(3).strip()))
    return errs, rep


if __name__ == "__main__":
    errs, rep = checks()
    for e in errs:
        print("ERROR", e)
    print(f"slices made and collated: {len(QUOTES)} (rp {sum(q[0] == 'rp' for q in QUOTES)}, sbl {sum(q[0] == 'sbl' for q in QUOTES)})")
    print("disclosure report (RP quotations in warrant fields differing from SBLGNT or on a sign):")
    for x in rep:
        print("  ", *x)
    if errs:
        sys.exit("refusing to write")
    out = HERE / "W2.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {out} rows={len(ROWS)}")
    for r in ROWS:
        print(r["decision_id"], r["span"], r["confidence"])
