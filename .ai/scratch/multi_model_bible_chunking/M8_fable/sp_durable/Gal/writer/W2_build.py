#!/usr/bin/env python3
"""Build W2.jsonl (Galatians 3:1-6:18) for the M8 lean process (T737).

Every Greek word in a row is sliced from Gal_rp.txt / Gal_sbl.txt by word index (q / s below); no Greek is typed
here, and search keys are themselves cut from witness words. Every count stated in a row is computed here from the
witness and asserted. The script refuses to write unless every slice collates, the spans tile 3:1-6:18 of
Gal_web.txt exactly once in order, and every row's last WEB verse ends a sentence (or the row is a flagged
continuation). Read-only on the witnesses. Writes only writer/W2.jsonl.
"""
import difflib, json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent
SIGNS = "⸀⸁⸂⸃"
PUNCT = ",.;·:-—"
nfc = lambda x: unicodedata.normalize("NFC", x)


def load(w):
    d = {}
    for line in (SRC / f"Gal_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t")
        _, c, v = ref.split(".")
        d[(int(c), int(v))] = nfc(t)
    return d


RP, SBL, WEB = load("rp"), load("sbl"), load("web")
KEYS = sorted(RP)
assert KEYS == sorted(SBL) == sorted(WEB) and len(KEYS) == 149


def key(r):
    c, v = r.split("."); return (int(c), int(v))


def norm(w):
    w = unicodedata.normalize("NFD", w)
    return "".join(ch for ch in w if ch.isalpha() and unicodedata.category(ch) not in ("Mn", "Lm")).lower().replace("ς", "σ")


def sl(wit, r, a, b):
    words = wit[key(r)].split()
    assert 0 <= a <= b < len(words), (r, a, b, len(words))
    text = " ".join(words[a:b + 1]).rstrip(PUNCT)
    assert text and text in wit[key(r)], (r, a, b)
    return text


USED, NSL = [], {"rp": 0, "sbl": 0}


def q(r, a, b=None):
    b = a if b is None else b
    USED.append((r, a, b)); NSL["rp"] += 1
    return f"rp:Gal.{r} {sl(RP, r, a, b)}"


def s(r, a, b=None):
    b = a if b is None else b
    NSL["sbl"] += 1
    return f"sbl:Gal.{r} {sl(SBL, r, a, b)}"


def st(r, i, n=None, wit=RP):
    """search key: accent-stripped lower-case spelling of witness word i of verse r, cut to n letters"""
    return norm(wit[key(r)].split()[i])[:n]


def H(pred, a="1.1", b="6.18", wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) for w in wit[k].split() if norm(w) and pred(norm(w))]


def vl(ks):
    seen = {}
    for k in ks: seen[k] = seen.get(k, 0) + 1
    return ", ".join(f"{c}:{v}" + (f" ({n})" if n > 1 else "") for (c, v), n in sorted(seen.items())) if seen else "none"


def seqhits(r, a, b, lo="1.1", hi="6.18", wit=RP):
    want = [norm(w) for w in RP[key(r)].split()[a:b + 1]]
    out = []
    for k in KEYS:
        if not key(lo) <= k <= key(hi): continue
        n = [norm(w) for w in wit[k].split()]
        out += [k for i in range(len(n) - len(want) + 1) if n[i:i + len(want)] == want]
    return out


def last(r, wit=RP):
    return wit[key(r)][-1]


def qmarks(a, b, wit=RP):
    return sum(wit[k].count(";") for k in KEYS if key(a) <= k <= key(b))


# connectives, cut from witness words
DE, GAR, OUN, ALLA, KAI, ALL = st("3.8", 1), st("3.10", 1), st("3.5", 1), st("3.22", 0), st("4.14", 0), st("4.23", 0)
CONN = {DE, GAR, OUN, ALLA, KAI, ALL}
assert len(CONN) == 6


def noconn(r):
    w = [norm(x) for x in RP[key(r)].split()[:2]]
    return not (set(w) & CONN)


def second(a, b, word, wit=RP):
    return [k for k in KEYS if key(a) <= k <= key(b) and norm(wit[k].split()[1]) == word]


# ---------------------------------------------------------------- measured values (each asserted)
adf = st("3.15", 0)
h_ad = H(lambda n: n == adf); assert vl(h_ad) == "1:2, 1:11, 3:15, 4:12, 4:28, 4:31, 5:11, 5:13, 6:1, 6:18", vl(h_ad)
ad_init = [k for k in KEYS if norm(RP[k].split()[0]) == adf]; assert vl(ad_init) == "3:15, 6:1"
assert vl(H(lambda n: n == adf, wit=SBL)) == vl(h_ad)
gal = st("3.1", 2, 5); assert vl(H(lambda n: n.startswith(gal))) == "1:2, 3:1"
YOU = {st("3.28", 17), st("3.2", 5), st("3.1", 17), st("3.1", 4)}; assert len(YOU) == 4
you = lambda a, b: H(lambda n: n in YOU, a, b)
assert vl(you("2.6", "2.21")) == "none" and vl(you("3.1", "3.5")) == "3:1 (2), 3:2, 3:5 (2)", (vl(you("2.6", "2.21")), vl(you("3.1", "3.5")))
assert qmarks("3.1", "3.5") == 6 and qmarks("3.6", "3.14") == 0 and qmarks("2.15", "2.21") == 1, qmarks("2.15", "2.21")
assert vl(seqhits("3.2", 6, 8)) == "2:16 (3), 3:2, 3:5, 3:10", vl(seqhits("3.2", 6, 8))
assert vl(seqhits("3.2", 13, 15)) == "3:2, 3:5"
pn = st("3.2", 10, 5); h_pn = H(lambda n: n.startswith(pn))
assert vl(h_pn) == "3:2, 3:3, 3:5, 3:14, 4:6, 4:29, 5:5, 5:16, 5:17 (2), 5:18, 5:22, 5:25 (2), 6:1 (2), 6:8 (2), 6:18", vl(h_pn)
ab = st("3.6", 1); h_ab = H(lambda n: n == ab); assert vl(h_ab) == "3:6, 3:7, 3:8, 3:9, 3:14, 3:16, 3:18, 3:29, 4:22", vl(h_ab)
eu = st("3.14", 5, 5); h_eu = H(lambda n: eu in n); assert vl(h_eu) == "3:8, 3:9, 3:14", vl(h_eu)
ka = st("3.10", 7, 6); h_ka = H(lambda n: ka in n); assert vl(h_ka) == "3:10 (2), 3:13 (3)", vl(h_ka)
geg = st("3.10", 9); h_geg = H(lambda n: n == geg); assert vl(h_geg) == "3:10, 3:13, 4:22, 4:27", vl(h_geg)
eth = st("3.8", 9); assert vl(H(lambda n: n == eth, "3.6", "3.14")) == "3:8 (2), 3:14"
pr1, pr2 = st("3.14", 14, 7), st("3.19", 14, 7)
PROM = lambda n: pr1 in n or pr2 in n
h_pr = H(PROM); assert vl(h_pr) == "3:14, 3:16, 3:17, 3:18 (2), 3:19, 3:21, 3:22, 3:29, 4:23, 4:28", vl(h_pr)
dia = st("3.15", 7, 6); h_dia = H(lambda n: n.startswith(dia)); assert vl(h_dia) == "3:15, 3:17, 4:24", vl(h_dia)
sp = st("3.19", 12, 5); h_sp = H(lambda n: n.startswith(sp)); assert vl(h_sp) == "3:16 (3), 3:19, 3:29", vl(h_sp)
assert vl(seqhits("3.7", 3, 5)) == "3:7, 3:9"
kl = st("3.18", 5, 8); h_kl = H(lambda n: kl in n); assert vl(h_kl) == "3:18, 3:29, 4:1, 4:7, 4:30, 5:21", vl(h_kl)
pi = st("3.23", 5, 4); pis = lambda a, b: H(lambda n: n.startswith(pi), a, b)
assert (vl(pis("3.19", "3.21")), vl(pis("3.22", "3.22")), vl(pis("3.23", "3.29"))) == ("none", "3:22 (2)", "3:23 (2), 3:24, 3:25, 3:26"), vl(pis("3.23", "3.29"))
assert vl(pis("3.15", "3.18")) == "none"
assert qmarks("3.15", "3.18") == 0 and qmarks("3.19", "3.22") == 2 and qmarks("3.23", "4.7") == 0
assert vl(second("3.19", "3.22", OUN)) == "3:19, 3:21"
pg = st("3.24", 3, 8); assert vl(H(lambda n: pg in n)) == "3:24, 3:25"
assert len(seqhits("3.28", 0, 1, "3.28", "3.28")) == 3
assert vl(second("3.26", "3.28", GAR)) == "3:26, 3:27"
lego = [k for k in KEYS if [norm(w) for w in RP[k].split()[:2]] == [st("4.1", 0), DE]]; assert vl(lego) == "4:1, 5:16"
ex = st("4.4", 7); assert vl(H(lambda n: n == ex)) == "4:4, 4:6"
kls = st("4.1", 6); assert vl(H(lambda n: n == kls)) == "4:1, 4:7"
do = st("4.1", 11, 4); dl = lambda a, b, wit=RP: H(lambda n: do in n, a, b, wit)
assert vl(dl("4.1", "4.11")) == "4:1, 4:3, 4:7, 4:8, 4:9 (1)".replace(" (1)", ""), vl(dl("4.1", "4.11"))
hu = st("4.7", 5, 2); hui = lambda a, b: H(lambda n: n.startswith(hu), a, b)
assert vl(hui("4.1", "4.7")) == "4:4, 4:5, 4:6 (2), 4:7 (2)" and vl(hui("4.8", "4.20")) == "none", vl(hui("4.1", "4.7"))
sto = st("4.3", 8); assert vl(H(lambda n: n == sto)) == "4:3, 4:9"
eik = st("4.11", 3); assert vl(H(lambda n: n == eik)) == "3:4 (2), 4:11"
assert len(H(lambda n: n == KAI, "4.10", "4.10")) == 3
no = st("4.21", 4, 3); nom = lambda a, b: H(lambda n: n.startswith(no), a, b)
assert vl(nom("4.8", "4.20")) == "none" and vl(nom("4.21", "4.21")) == "4:21 (2)"
ze = st("4.17", 0, 3); assert vl(H(lambda n: n.startswith(ze), "4.12", "4.20")) == "4:17 (2), 4:18"
el = st("4.31", 8, 7)[1:]; assert len(el) == 6
EL = "2:4, 3:28, 4:22, 4:23, 4:26, 4:30, 4:31, 5:1 (2), 5:13 (2)"
assert vl(H(lambda n: el in n)) == EL and vl(H(lambda n: el in n, wit=SBL)) == EL, vl(H(lambda n: el in n))
pa = st("4.22", 10, 7); assert vl(H(lambda n: n.startswith(pa))) == "4:22, 4:23, 4:30 (2), 4:31"
dle = st("4.24", 14, 6); assert vl(H(lambda n: n.startswith(dle))) == "4:24, 5:1" and vl(H(lambda n: n.startswith(dle), wit=SBL)) == "4:24, 5:1"
HM = {st("4.28", 0), st("4.26", 10), st("5.1", 5)}; assert len(HM) == 3
FP = HM | {st("4.31", 3)}
assert vl(H(lambda n: n in FP, "4.21", "5.1")) == "4:26, 4:28 (2), 4:31, 5:1"
assert vl(H(lambda n: n in FP, "4.21", "5.1", SBL)) == "4:26, 4:31, 5:1"
assert vl(H(lambda n: n in FP, "5.2", "5.4")) == "none"
ci = st("5.6", 5, 5); CIRC = "2:3, 2:7, 2:8, 2:9, 2:12, 5:2, 5:3, 5:6, 5:11, 6:12, 6:13 (2), 6:15"
h_ci = H(lambda n: n.startswith(ci)); assert vl(h_ci) == CIRC, vl(h_ci)
ego = st("5.2", 1); assert vl(H(lambda n: n == ego, "5.2", "5.12")) == "5:2, 5:10, 5:11"
kt = st("5.4", 0, 6); assert vl(H(lambda n: n.startswith(kt))) == "5:4, 5:11"
al = st("5.13", 19, 5); h_al = H(lambda n: n.startswith(al)); assert vl(h_al) == "5:13, 5:15 (2), 5:17, 5:26 (2), 6:2", vl(h_al)
sa, sx = st("5.13", 13, 4), st("5.17", 2)
h_sa = H(lambda n: n.startswith(sa) or n == sx, "5.1", "6.18"); assert vl(h_sa) == "5:13, 5:16, 5:17 (2), 5:19, 5:24, 6:8 (2), 6:12, 6:13", vl(h_sa)
pnt = st("5.16", 2); assert vl(H(lambda n: n == pnt, "5.16", "5.26")) == "5:16, 5:18, 5:25 (2)"
assert vl(H(lambda n: n.startswith(pn), "5.13", "5.15")) == "none"
ep = st("5.16", 5, 6); assert vl(H(lambda n: n.startswith(ep))) == "5:16, 5:17, 5:24"
ph = st("5.26", 6, 4); assert vl(H(lambda n: n.startswith(ph))) == "5:21, 5:26"
def items(wit):
    w19 = wit[(5, 19)].split(); i = max(j for j, x in enumerate(w19) if norm(x) == st("5.19", 8))
    w21 = wit[(5, 21)].split(); j = min(j for j, x in enumerate(w21) if norm(x) == KAI)
    v = len(w19[i + 1:]) + len(wit[(5, 20)].split()) + len(w21[:j])
    w22 = wit[(5, 22)].split(); i = [norm(x) for x in w22].index(st("5.22", 5))
    w23 = wit[(5, 23)].split(); j = [norm(x) for x in w23].index(st("5.23", 2))
    return v, len(w22[i + 1:]) + len(w23[:j])
assert items(RP) == (17, 9) and items(SBL) == (15, 9), (items(RP), items(SBL))
ba = st("6.5", 5, 5); assert vl(H(lambda n: n.startswith(ba))) == "5:10, 6:2, 6:5, 6:17"
ag = st("6.10", 7, 4); assert vl(H(lambda n: n.startswith(ag))) == "5:22, 6:6, 6:10"
ide = st("5.2", 0); assert vl(H(lambda n: n.startswith(ide))) == "5:2, 6:11", vl(H(lambda n: n.startswith(ide)))
assert [norm(w) for w in RP[(5, 6)].split()[:11]] == [norm(w) for w in RP[(6, 15)].split()[:11]]
assert [norm(w) for w in SBL[(5, 6)].split()[:11]] != [norm(w) for w in SBL[(6, 15)].split()[:11]]
sta = st("6.12", 13, 5); assert vl(H(lambda n: sta in n, "6.11", "6.18")) == "6:12, 6:14 (2)"
kau = st("6.14", 4, 4); assert vl(H(lambda n: n.startswith(kau))) == "6:4, 6:13, 6:14"
am = st("6.18", 12); assert vl(H(lambda n: n == am)) == "1:5, 6:18"
spe, the = st("6.8", 2, 5), st("6.8", 10, 5)
assert vl(H(lambda n: n.startswith(spe))) == "6:7, 6:8 (2)" and vl(H(lambda n: n.startswith(the))) == "6:7, 6:8 (2), 6:9"
for r in ("3.1", "3.15", "4.12", "4.21", "5.2", "5.7", "5.25", "5.26", "6.1", "6.11"):
    assert noconn(r), r
assert [last(r) for r in ("2.21", "3.5", "3.14", "3.18", "3.22", "3.29", "4.7", "4.11", "4.20", "4.31", "5.1", "5.12", "5.15", "5.26", "6.10", "6.18")] == \
    [".", ";", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", ".", "."]
assert [last(r) for r in ("3.11", "3.13", "4.1", "4.3", "4.8", "4.12", "4.19", "4.26", "5.19", "5.20", "5.22", "6.3")] == \
    ["·", "·", "·", "·", "·", "·", ",", "·", ",", ",", ",", "·"]
assert KEYS[-1] == (6, 18)

# ---------------------------------------------------------------- WEB paragraph starts
PARA, ch, flag = set(), None, False
for line in (SRC / "Gal_web_paras.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"=+ GALATIANS (\d+)", line)
    if m: ch = int(m.group(1)); continue
    if line.strip() == "¶": flag = True; continue
    m = re.match(r"(\d+) ", line)
    if m and flag: PARA.add((ch, int(m.group(1))))
    if line.strip(): flag = False


def disclosure(r, a, b):
    """SBLGNT words standing where RP words a..b of verse r stand; None when identical and sign-free."""
    k = key(r)
    rn = [norm(w) for w in RP[k].split()]; want = rn[a:b + 1]
    sw = SBL[k].split(); sn = [norm(w) for w in sw]
    hit = next(((i, i + len(want) - 1) for i in range(len(sn) - len(want) + 1) if sn[i:i + len(want)] == want), None)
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
        if lo > hi:
            nxt = sw[lo].rstrip(PUNCT) if lo < len(sw) else sw[-1].rstrip(PUNCT)
            assert nxt in SBL[k]
            NSL["sbl"] += 1
            return (f"rp:Gal.{r} {sl(RP, r, a, b)} has no counterpart in the staged SBLGNT, whose word at that place "
                    f"is sbl:Gal.{k[0]}.{k[1]} {nxt}")
        lo = min(lo, len(sw) - 1); hi = max(hi, lo)
    J = lambda: " ".join(sw[lo:hi + 1])
    while "⸃" in J().split("⸂")[0] and lo > 0: lo -= 1
    while J().count("⸂") > J().count("⸃") and hi < len(sw) - 1: hi += 1
    raw = J()
    if sn[lo:hi + 1] == want and not any(c in raw for c in SIGNS):
        return None
    text = raw.rstrip(PUNCT)
    assert text in SBL[k]
    NSL["sbl"] += 1
    return f"rp:Gal.{r} {sl(RP, r, a, b)} against sbl:Gal.{k[0]}.{k[1]} {text}"


ROWS = []


def emit(a, b, rationale, refs, rejected, lit, unit, parent, conf, devices, continuation=False):
    global USED
    ks = [k for k in KEYS if key(a) <= k <= key(b)]
    disc, seen = [], set()
    for u in USED:
        if u in seen: continue
        seen.add(u)
        d = disclosure(*u)
        if d: disc.append(d)
    USED = []
    notes = " ".join(devices.split())
    notes += (" Counts in this row are by script (W2_build.py) over the staged RP text on word forms lower-cased with "
              "accents removed; stems are named in Latin letters.")
    if disc:
        notes += (" SBLGNT disclosures, generated by collating the staged pair at every RP quotation in this row (given "
                  "wherever the SBLGNT words at that place differ once accents, case and punctuation are ignored, or "
                  "carry a critical sign): " + "; ".join(disc) + ".")
    else:
        notes += (" No RP quotation in this row falls where the staged SBLGNT differs or carries a critical sign "
                  "(MEASURED by the same collation).")
    sv = [k for k in ks if any(c in SBL[k] for c in SIGNS)]
    notes += (" Critical-sign verses of the staged SBLGNT inside the span, as bare locations (variant content beyond "
              "what the two staged texts show is UNAVAILABLE, no apparatus staged): "
              + (", ".join(f"Gal.{c}.{v}" for c, v in sv) if sv else "none") + ".")
    inner = [k for k in ks[1:] if k in PARA]
    notes += (" WEB paragraph starts inside the span after its first verse (MEASURED, Gal_web_paras.txt): "
              + (", ".join(f"{c}:{v}" for c, v in inner) if inner else "none") + "; the onset verse "
              + ("is" if ks[0] in PARA else "is not") + " a WEB paragraph start; no WEB paragraph mark is used as a warrant.")
    ROWS.append({
        "decision_id": f"W2-{len(ROWS) + 1}", "book": "Gal", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"Gal.{a}-Gal.{b}", "boundary_rationale": " ".join(rationale.split()),
        "boundary_evidence_refs": refs, "strongest_rejected_alternative": " ".join(rejected.split()),
        "literature_type_guess": lit, "unit_type": unit, "parent_collection": parent, "confidence": conf,
        "device_notes": notes, "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": continuation})


P04 = "P04 (The argument from Scripture and experience, 3:1-4:31)"
P05 = "P05 (Freedom and the Spirit, 5:1-6:10)"
P06 = "P06 (Autograph close, 6:11-18)"
ADNOTE = (f"the form adelphoi (one spelling for nominative and vocative) stands in RP at {vl(h_ad)}, and is the first "
          f"word of a verse only at {vl(ad_init)} (MEASURED; that it is an address everywhere but 1:2 is INFERRED)")

# ================================================================ W2-1  3:1-5
emit("3.1", "3.5",
f"""Onset near: an address to the readers by name with an interjection and a reproach, {q('3.1',0,2)}, followed at once
by a question, {q('3.1',3,5)} (EXTRACTED). Forms beginning Galat- stand in RP only at {vl(H(lambda n: n.startswith(gal)))}
(MEASURED). Neither of the first two words of 3:1 is one of the connectives de, gar, oun, alla, kai (MEASURED).
Onset far: {q('2.21',0,5)} and the condition {q('2.21',6,14)} end in a first-person statement about grace and the death
of Christ, with the RP full stop (EXTRACTED); 2:21 is the last verse of writer part W1 and was read, not edited. The
four second-person plural pronoun forms (hymeis, hymon, hymin, hymas) number 0 in 2:6-21 and 5 in 3:1-5
({vl(you('3.1','3.5'))}; MEASURED). Onset seam grade A. Inside: the row is a run of questions (6 Greek question marks
in RP 3:1-5, 1 in 2:15-21, 0 in 3:6-14; MEASURED). The alternative {q('3.2',6,8)} or {q('3.2',13,15)} is put at 3:2 and
again at 3:5 (MEASURED: the second three-word string stands in RP only at {vl(seqhits('3.2',13,15))}; the first at
{vl(seqhits('3.2',6,8))}). The reproach word of 3:1 returns at {q('3.3',0,2)} (EXTRACTED). Forms beginning pneum- have
no token in 1:1-3:1 and stand at 3:2, 3:3 and 3:5 (MEASURED). Close near: {q('3.5',0,5)} resumes the question of 3:2
with an inferential particle as its second word and ends on the repeated alternative, {q('3.5',11,17)}, with the RP
question mark (EXTRACTED). Close far: {q('3.6',0,4)} with {q('3.6',5,9)} (EXTRACTED), the first token of the name
Abraham in the book (that spelling: {vl(h_ab)}; MEASURED), in the wording of a scripture sentence with no citation
formula in the staged text. Close seam grade B: the far face opens on a comparative word and has no main clause of its
own before it, so it leans on the answer expected by 3:5 (INFERRED); the seam rests on the end of the question series
and on the entry of Abraham and of scripture (MEASURED counts above).""",
[f"{q('3.1',0,2)} [WARRANT-onset:near] address by name with interjection and reproach",
 f"{q('2.21',6,14)} [WARRANT-onset:far] closing condition of the preceding first-person statement, full stop (W1's last verse)",
 f"{q('3.5',11,17)} [WARRANT-close:near] the alternative of 3:2 repeated, question mark",
 f"{q('3.6',0,4)} [WARRANT-close:far] comparative opening and first token of Abraham",
 f"{q('3.3',0,2)} the reproach word returns",
 f"{q('3.2',0,5)} introduction of the one question",
 "web:Gal.3.1-Gal.3.5 foolish Galatians; Spirit by works of law or by hearing of faith"],
f"""Close the row at 3:6/3:7 instead (3:1-6), taking {q('3.6',0,1)} as the answer to the question of 3:5 and letting
{q('3.7',0,1)} begin the scriptural argument. In its favour: 3:6 opens on a comparative word with no main clause before
it (INFERRED), and 3:7 has an imperative-or-indicative verb of knowing (the form is the same in both moods, so the mood
is not measured). Not taken (INFERRED): the second word of 3:7 is an inferential particle that draws its conclusion from
3:6, so 3:6 cannot be parted from 3:7 any more easily than from 3:5; and the phrase {q('3.7',3,5)} takes up the believing
verb of 3:6, so the sentence about Abraham is the text that 3:7-9 expound. Keeping the sentence with its exposition
breaks one weak tie instead of one strong one. The rival is fair, and the confidence is medium for that reason.""",
"Rebuke of the readers in a series of rhetorical questions appealing to their experience of the Spirit",
"rebuke_by_questions", P04, "medium",
f"""Address by name with interjection; reproach word at 3:1 and 3:3; six questions; the alternative works of law or
hearing of faith stated twice; antithesis of Spirit and flesh at 3:3 ({q('3.3',3,7)}); in-vain adverb twice at 3:4,
which returns in the book only at 4:11 (that spelling: {vl(H(lambda n: n == eik))}; MEASURED). The onset question in RP
runs {q('3.1',3,9)} and has {q('3.1',15,18)}; the staged SBLGNT is shorter at both places (see the disclosures); the
onset rests on the address, which reads alike in both (EXTRACTED).""")

# ================================================================ W2-2  3:6-14
emit("3.6", "3.14",
f"""Onset near: {q('3.6',0,4)} with {q('3.6',5,9)} (EXTRACTED), a sentence about Abraham's believing in scripture
wording, with no citation formula in the staged text. Onset far: the question series ended at {q('3.5',11,17)} with a
question mark (EXTRACTED); onset seam grade B (the comparative opening leans back; see W2-1). Inside: an inference,
{q('3.7',0,1)}, names a group, {q('3.7',3,5)}, as sons of Abraham; the three-word group phrase stands in RP only at
{vl(seqhits('3.7',3,5))} (MEASURED). Scripture is then made the speaker, {q('3.8',0,3)}, with the promise
{q('3.8',16,21)}, and the result is drawn, {q('3.9',0,4)} (EXTRACTED). The opposite group follows with a ground,
{q('3.10',0,8)}, and a citation formula, {q('3.10',9,10)} (that verb form in RP: {vl(h_geg)}; MEASURED). Two further
scripture sentences are set against each other, {q('3.11',11,15)} and {q('3.12',8,14)}, and then
{q('3.13',0,7)} with a second formula and citation, {q('3.13',12,19)} (EXTRACTED). Forms containing eulog- (blessing)
stand in RP only at {vl(h_eu)}, and forms containing katara- (curse) only at {vl(h_ka)} (MEASURED): the row is the
book's whole blessing and curse vocabulary. Close near: two purpose clauses, {q('3.14',0,11)} and {q('3.14',12,20)},
with the RP full stop (EXTRACTED). The first returns to the blessing, to Abraham and to the nations of 3:8 (the nations
word of 3:8 in this row: {vl(H(lambda n: n == eth,'3.6','3.14'))}; MEASURED); the second returns to the Spirit of 3:2-5
(forms beginning pneum-: none in 3:6-13, one at 3:14; MEASURED) and to faith, so that 3:14 closes both this row and the
question of 3:1-5 (INFERRED). RP ends 3:13 with a raised point and WEB ends it with a comma; the sentence is held whole
inside the row. Close far: {q('3.15',0,3)} (EXTRACTED), an address as the first word of the verse and a remark on the
manner of speaking, with a new subject word at {q('3.15',5,7)} (forms beginning diathek-: {vl(h_dia)}; MEASURED);
{ADNOTE}. Close seam grade A, with one tie stated against it: the promise word-family (forms containing epangel- or
epengel-) has its first token of the book at 3:14 and runs on through 3:15-29 ({vl(h_pr)}; MEASURED), so the last
clause of this row hands a word to the next.""",
[f"{q('3.6',0,4)} [WARRANT-onset:near] Abraham's believing, in scripture wording",
 f"{q('3.5',11,17)} [WARRANT-onset:far] end of the question series",
 f"{q('3.14',0,11)} [WARRANT-close:near] first purpose clause: the blessing of Abraham to the nations",
 f"{q('3.14',12,20)} [WARRANT-close:near] second purpose clause: the promise of the Spirit through faith, full stop",
 f"{q('3.15',0,3)} [WARRANT-close:far] verse-initial address and remark on manner of speaking",
 f"{q('3.10',9,10)} citation formula",
 f"{q('3.13',12,13)} citation formula",
 f"{q('3.8',0,3)} scripture as speaker",
 f"{q('3.9',0,4)} result: those of faith are blessed",
 "web:Gal.3.6-Gal.3.14 Abraham believed; blessing of the nations; curse of the law; Christ redeemed us"],
f"""Cut at 3:9/3:10 into 3:6-9 (the blessing of those of faith) and 3:10-14 (the curse of the law and redemption from
it). In its favour: the result clause {q('3.9',0,4)} rounds off the first part, the blessing stem stops at 3:9 and the
curse stem begins at 3:10 (MEASURED above), and WEB starts paragraphs at 3:10 and 3:13. Not taken (INFERRED): the second
word of 3:10 is the grounding particle ({q('3.10',0,1)}, EXTRACTED), so 3:10 gives the reason for 3:9; and the purpose
clause of 3:14 returns to the blessing, to Abraham and to the nations of 3:8 (MEASURED above), so the curse passage does
not reach its stated aim until the blessing is named again. The frame closes at 3:14, not at 3:9. The translation
paragraphs license nothing. A cut at 3:12/3:13, where 3:13 has no connective, is rejected on the same frame.""",
"Scriptural proof from Abraham: blessing for those of faith, curse on those of works of law, redemption in Christ",
"scriptural_proof", P04, "high",
f"""Chain of scripture sentences at 3:6, 3:8, 3:10, 3:11, 3:12 and 3:13, two of them with a citation formula (3:10,
3:13) and one with scripture personified as speaker (3:8); their sources (by wording, Genesis 15:6; Genesis 12:3;
Deuteronomy 27:26; Habakkuk 2:4; Leviticus 18:5; Deuteronomy 21:23) are INFERRED, no cross-reference layer being
staged. Antithesis of two groups named by matching phrases, {q('3.7',3,5)} and {q('3.10',0,5)}; blessing and curse
word-play; doubled purpose clause at the close. The citation formulae are worded differently in the staged SBLGNT at
3:13, and the name at 3:14 is bracketed by signs (see the disclosures); at 3:10 a sign follows the formula; no seam rests on those words.""")

# ================================================================ W2-3  3:15-18
emit("3.15", "3.18",
f"""Onset near: {q('3.15',0,3)} (EXTRACTED): an address as the first word of the verse, with neither of the first two
words a connective (MEASURED), and a remark that what follows is a human comparison; then the comparison itself,
{q('3.15',4,11)} (EXTRACTED). {ADNOTE[0].upper() + ADNOTE[1:]}. Onset far: the scriptural proof closed on its second
purpose clause, {q('3.14',12,20)}, with the RP full stop (EXTRACTED). Onset seam grade A (with the promise word handed
across; see W2-2). Inside: the promises and their addressee, {q('3.16',0,9)}; a remark on the wording of scripture,
{q('3.16',10,11)}, ending {q('3.16',22,28)}; then a restating formula, {q('3.17',0,2)}, which applies the comparison:
{q('3.17',3,4)} takes up {q('3.15',6,7)}, and the law that came later {q('3.17',17,19)} (EXTRACTED). Forms beginning
diathek- stand in this part only at 3:15, 3:17 and 4:24 (MEASURED), so the covenant word belongs to this row and to the
allegory. Close near: a condition and its denial, {q('3.18',0,8)}, and the statement {q('3.18',9,16)}, with the RP full
stop (EXTRACTED): God as subject, Abraham as recipient, promise as the means. Close far: {q('3.19',0,3)}, a question
about the law, answered at once, {q('3.19',4,7)} (EXTRACTED). RP has no question mark in 3:15-18 and two in 3:19-22
(3:19, 3:21; MEASURED). Close seam grade B: the second word of 3:19 is an inferential particle, and promise, seed and
law all continue (seed, forms beginning sperm-: {vl(h_sp)}; MEASURED), so the question grows out of this row; the seam
rests on the completed comparison (covenant word absent from 3:19-22, MEASURED on forms beginning diathek-) and on the
change to question and answer (INFERRED).""",
[f"{q('3.15',0,3)} [WARRANT-onset:near] verse-initial address and remark on manner of speaking",
 f"{q('3.14',12,20)} [WARRANT-onset:far] second purpose clause closing the proof, full stop",
 f"{q('3.18',9,16)} [WARRANT-close:near] God has granted it to Abraham through promise, full stop",
 f"{q('3.19',0,3)} [WARRANT-close:far] question about the law",
 f"{q('3.17',0,2)} restating formula applying the comparison",
 f"{q('3.17',3,4)} the ratified covenant, taking up 3:15",
 "web:Gal.3.15-Gal.3.18 a man's covenant; the promises to Abraham and his offspring; the law 430 years after"],
f"""Keep 3:15-22 as one row, as the strategy's orientation groups it (covenant and law). In its favour: the question of
{q('3.19',0,3)} is drawn by an inferential particle from 3:15-18, the answer of 3:19 uses the seed and the promise of
3:16 (MEASURED lists above), and 3:21 asks whether the law is against the promises, which is the issue of 3:17. Not
taken (INFERRED): 3:15-18 is a complete argument from one human comparison, announced at 3:15, applied by the formula of
3:17 and concluded at 3:18 with a statement that needs nothing after it; 3:19-22 is a second step in another form, two
questions each with its answer (MEASURED: question marks and the second-word particle at 3:19 and 3:21), about what the
law is for. A reviewer who weighs the shared vocabulary above the change of form could fairly merge; the confidence is
medium.""",
"Argument from a human analogy (a ratified covenant) applied to promise and law",
"argument_from_analogy", P04, "medium",
f"""Verse-initial address; announcement of a human comparison; lesser-to-greater comparison of a man's covenant and
God's; argument from the singular number of a scripture word at 3:16 (the phrase cited, {q('3.16',22,25)}, is identified
by wording with Genesis 13:15 or 17:8, INFERRED); restating formula at 3:17; the 430 years; condition and denial at
3:18. RP reads {q('3.17',5,9)} where the staged SBLGNT has a sign and lacks the last two words (see the disclosure); a further sign-bracketed difference in the number phrase of 3:17 is not
quoted here; no seam rests on those words.""")

# ================================================================ W2-4  3:19-22
emit("3.19", "3.22",
f"""Onset near: {q('3.19',0,3)}, a question about the law with an inferential particle as its second word, and its
answer, {q('3.19',4,14)} (EXTRACTED). Onset far: {q('3.18',9,16)} closed the covenant comparison with the RP full stop
(EXTRACTED). Onset seam grade B (the question grows out of 3:15-18; see W2-3). Inside: the law's delivery through a
mediator, {q('3.19',15,20)}, and a remark on the mediator, {q('3.20',0,5)} with {q('3.20',6,10)}; then a second
question of the same build, {q('3.21',0,7)}, its rejection, {q('3.21',8,9)}, and an unreal condition,
{q('3.21',10,23)} (EXTRACTED). The verses of 3:19-22 whose second word is that inferential particle are 3:19 and 3:21,
and RP's two question marks in 3:19-22 stand in the same two verses (MEASURED). Close near: {q('3.22',0,7)}, an
adversative completing the answer to the second question, and a purpose clause, {q('3.22',8,17)}, with the RP full stop
(EXTRACTED). Close far: {q('3.23',0,5)}, a clause of time, with a first-person plural verb, {q('3.23',6,8)} (EXTRACTED;
the person is INFERRED from the ending), which opens a before-and-after scheme completed at {q('3.25',0,3)}. Close seam
grade C. Against it: 3:23 is joined by the simple connective, its third word (EXTRACTED); the shutting-in verb crosses the seam,
{q('3.22',1)} and {q('3.23',9)}, as does the preposition phrase of confinement, {q('3.22',6,7)} and {q('3.23',6,7)}
(EXTRACTED); and faith, named twice in 3:22, is the subject of 3:23-26 (forms beginning pist-: none in 3:15-21, 2 in
3:22, 5 in 3:23-26; MEASURED). For it: 3:22 is bound to 3:21 as the other half of its answer (INFERRED from the
adversative after the unreal condition), and its purpose clause ends the step on the promise given to those who believe;
3:23 starts a narrative of two periods with its own time clause. The cut is a cut between two steps of one argument.""",
[f"{q('3.19',0,3)} [WARRANT-onset:near] question about the law",
 f"{q('3.18',9,16)} [WARRANT-onset:far] close of the covenant comparison, full stop",
 f"{q('3.22',8,17)} [WARRANT-close:near] purpose clause: the promise given to those who believe, full stop",
 f"{q('3.22',0,7)} [WARRANT-close:near] adversative completing the answer to 3:21",
 f"{q('3.23',0,5)} [WARRANT-close:far] time clause opening the before-and-after scheme",
 f"{q('3.21',0,7)} second question",
 f"{q('3.21',8,9)} rejection formula",
 "web:Gal.3.19-Gal.3.22 why the law; a mediator; is the law against the promises; Scripture imprisoned all under sin"],
f"""Run the row on to 3:25 (3:19-25, the purpose of the law: added until the seed, a guardian until faith) and begin the
next at {q('3.26',0,4)}, where the verbs turn from first person plural to second person plural (EXTRACTED forms; person
INFERRED) and sonship is first stated. In its favour: the confinement words cross 3:22/3:23 (EXTRACTED above), 3:25 ends
on a no-longer statement with the RP full stop, and the law is the topic of 3:19, 3:21 and 3:24 alike (INFERRED). Not taken
(INFERRED): the second word of 3:26 is the grounding particle, as it is at 3:27 (MEASURED: {vl(second('3.26','3.28',GAR))}),
so 3:26 gives the reason for 3:25 and a seam there cuts a ground from its claim; at 3:22/3:23 the tie is by vocabulary
and a simple connective, the weaker of the two. The other rival, 3:15-22 as one row, is treated under W2-3. Confidence
medium_low: this close is among the least secure in the part.""",
"Diatribe step in question and answer on the purpose of the law",
"question_and_answer", P04, "medium_low",
f"""Two questions of matching build, each with an inferential particle as second word; rejection formula at 3:21 (that
two-word string in RP: {vl(seqhits('3.21',8,9))}; MEASURED); play on one and mediator at 3:20; unreal condition;
scripture as agent at 3:22 (compare 3:8). In RP the unreal apodosis runs {q('3.21',17,21)}; the staged SBLGNT orders
those words differently between signs (see the disclosure). The far-face participle {q('3.23',9)} is RP's form; the
staged SBLGNT has another form of the same verb under a sign, {s('3.23',9)} (EXTRACTED), so the catchword tie counted
against the seam holds in both.""")

# ================================================================ W2-5  3:23-29
emit("3.23", "3.29",
f"""Onset near: {q('3.23',0,5)}, a time clause, with {q('3.23',6,8)} (EXTRACTED). Onset far: the purpose clause
{q('3.22',8,17)} with the RP full stop (EXTRACTED). Onset seam grade C (confinement vocabulary and a simple connective
cross it; argued under W2-4). Inside: a result, {q('3.24',0,7)}, and the second period, {q('3.25',0,7)} (EXTRACTED):
the coming of faith is named at both ends of the scheme, and forms containing paidagog- stand in RP only at
{vl(H(lambda n: pg in n))} (MEASURED). The ground then turns to the readers, {q('3.26',0,4)}, {q('3.27',0,6)}, the
three denials of 3:28 (the two-word denial {q('3.28',0,1)} stands 3 times in the verse; MEASURED) and
{q('3.28',15,19)} (EXTRACTED). The first-person plural forms {q('3.23',8)}, {q('3.24',11)} and {q('3.25',7)} give way
to second-person plural forms, {q('3.26',4)}, {q('3.27',4)}, {q('3.27',6)}, {q('3.29',8)} (EXTRACTED forms; the person
labels are INFERRED from the endings). Close near: a condition and its conclusion, {q('3.29',0,3)} and
{q('3.29',4,8)}, extended by {q('3.29',9,12)}, with the RP full stop (EXTRACTED). The conclusion gathers the chapter's
words: Abraham (last token before 4:22: {vl(h_ab)}), seed ({vl(h_sp)}), the promise family and the inheritance family
(forms containing kleronom-: {vl(h_kl)}; all MEASURED). Close far: {q('4.1',0,1)}, a formula of saying, and an
illustration in the third person, {q('4.1',2,8)} (EXTRACTED); the two opening words stand as the first two words of a
verse in RP only at {vl(lego)} (MEASURED). Close seam grade B: the heir word crosses the seam (3:29, 4:1) and 4:1-7
goes over the same ground a second time, so the far face explains this row; the seam rests on the gathering conclusion
of 3:29 and on the formula and new illustration of 4:1 (INFERRED).""",
[f"{q('3.23',0,5)} [WARRANT-onset:near] time clause: before faith came",
 f"{q('3.22',8,17)} [WARRANT-onset:far] purpose clause closing the question and answer, full stop",
 f"{q('3.29',4,8)} [WARRANT-close:near] conclusion: Abraham's seed",
 f"{q('3.29',9,12)} [WARRANT-close:near] heirs according to promise, full stop",
 f"{q('4.1',0,1)} [WARRANT-close:far] formula of saying",
 f"{q('4.1',2,8)} [WARRANT-close:far] illustration of the heir under age",
 f"{q('3.25',0,7)} second period: faith having come",
 f"{q('3.26',0,4)} ground turning to the readers",
 "web:Gal.3.23-Gal.3.29 kept under the law; the law our tutor; all children of God; Abraham's offspring and heirs"],
f"""Keep 3:23-4:7 as one row, as the strategy's orientation groups it (under the law; sons). In its favour: the
inheritance family crosses 3:29/4:1 (MEASURED above); 4:1-7 repeats the pattern of 3:23-29 (a time of confinement, a
coming, sonship, heirs), and the formula {q('4.1',0,1)} marks 4:1 as a further word on the same matter, with a simple
connective. Not taken (INFERRED): the conclusion of 3:29 gathers Abraham, seed and promise, the terms of the whole
chapter, none of which has a token in 4:1-7 (MEASURED: Abraham and seed lists above; promise family
{vl(H(PROM,'4.1','4.7'))} in 4:1-7); and 4:1-7 is complete in itself, with its own illustration at its head and its own
conclusion at 4:7. Two passes over one matter, each ending on the heir, are two units. The same formula opens a row at
5:16. A cut at 3:25/3:26 is rejected under W2-4 (grounding particle). A reviewer could fairly merge 3:23-4:7; the
confidence is medium.""",
"Salvation-historical argument in two periods (before and after the coming of faith), concluded in sonship and heirship",
"argument_step", P04, "medium",
f"""Before-and-after scheme framed by the coming of faith; guardian image; chain of grounds (second word the grounding
particle at {vl(second('3.26','3.28',GAR))}; MEASURED); baptismal clothing image at 3:27; three paired denials at 3:28,
the third joined differently from the first two ({q('3.28',12,14)}, EXTRACTED); change from first to second person
plural at 3:26; concluding condition. RP's participle {q('3.23',9)} has another form in the staged SBLGNT under a sign
(see the disclosure); the onset does not rest on it.""")

# ================================================================ W2-6  4:1-7
emit("4.1", "4.7",
f"""Onset near: {q('4.1',0,1)}, a formula of saying (first two words of a verse in RP only at {vl(lego)}; MEASURED),
and an illustration in the third person, {q('4.1',2,8)} with {q('4.1',9,11)} (EXTRACTED). Onset far: {q('3.29',9,12)}
with the RP full stop (EXTRACTED). Onset seam grade B (the heir word crosses; see W2-5). Inside: RP ends 4:1 with a
raised point and WEB with a comma, and 4:2 completes the illustration, {q('4.2',6,10)}; the application is marked,
{q('4.3',0,2)}, and a new time clause, {q('4.4',0,6)}, brings two sendings in matching words, {q('4.4',7,12)} and
{q('4.6',4,11)} (EXTRACTED; that verb form stands in RP only at {vl(H(lambda n: n == ex))}, MEASURED), with two purpose
clauses between, {q('4.5',0,8)}. RP ends 4:3 with a raised point and 4:4 with a comma; 4:3-5 are held together. Forms
beginning hui- (son, sonship) stand in 4:1-7 at {vl(hui('4.1','4.7'))} and have no token in 4:8-20 (MEASURED). Close
near: a result in the second person singular, {q('4.7',0,5)}, and {q('4.7',6,13)}, with the RP full stop (EXTRACTED;
the person is INFERRED from the verb form {q('4.7',2)}). The exact form of the heir word at {q('4.1',5,6)} stands in RP
only at {vl(H(lambda n: n == kls))} (MEASURED), and the slave word stands beside it in both verses ({q('4.1',11)},
{q('4.7',3)}): the row is framed by heir and slave. Close far: {q('4.8',0,2)}, an adversative with a then that is
answered by {q('4.9',0,1)}, and a second-person plural verb about the readers' past, {q('4.8',6,11)} (EXTRACTED). Close
seam grade B: forms containing doul- cross the seam ({vl(dl('4.1','4.11'))}; MEASURED) and the elements word returns
(that form in RP: {vl(H(lambda n: n == sto))}; MEASURED), so 4:8-11 applies this row to the readers; the seam rests on
the framed conclusion of 4:7 and on the turn at 4:8 from what God did to what the readers are doing (INFERRED).""",
[f"{q('4.1',0,1)} [WARRANT-onset:near] formula of saying",
 f"{q('4.1',2,8)} [WARRANT-onset:near] illustration of the heir under age",
 f"{q('3.29',9,12)} [WARRANT-onset:far] heirs according to promise, full stop",
 f"{q('4.7',0,5)} [WARRANT-close:near] result: no longer a slave but a son",
 f"{q('4.7',6,10)} [WARRANT-close:near] and if a son, an heir; the heir form of 4:1 returns",
 f"{q('4.8',0,2)} [WARRANT-close:far] adversative then, answered by the now of 4:9",
 f"{q('4.3',0,2)} application marker",
 f"{q('4.4',7,12)} first sending",
 f"{q('4.6',4,11)} second sending",
 "web:Gal.4.1-Gal.4.7 the heir as a child; God sent his Son; adoption; Abba, Father; no longer a bondservant but a son"],
f"""Keep 4:1-11 as one row: 4:8-11 applies the illustration to the readers with its own words, slavery and the elements
(MEASURED lists above), 4:8 begins with an adversative and not with a new formula, and the no-longer of 4:7 is what
makes the turning back of 4:9 a reproach. Not taken (INFERRED): 4:7 is a result clause that closes the frame of heir and
slave opened at 4:1 (MEASURED); the sonship vocabulary ends with it (MEASURED); and 4:8-11 changes from statement about
God's acts to a challenge to the readers, with a question at 4:9 and a fear at 4:11. The opposite rival, joining 4:1-7
back to 3:23-29, is treated under W2-5. Confidence medium.""",
"Illustration from guardianship law with application: slavery under the elements, the sending of the Son and of the Spirit, sonship",
"illustration_and_application", P04, "medium",
f"""Legal illustration (heir, guardians, the father's set time); application marker; fullness-of-time clause; two
matching sendings; double purpose clause as at 3:14; Aramaic and Greek address side by side, {q('4.6',17,19)}; shift to
second person singular at 4:7. Witness pair: RP ends the row {q('4.7',10,13)} and the staged SBLGNT ends it between
signs with fewer words; RP reads {q('4.6',12,15)} where SBLGNT has a first-person pronoun under a sign (see the
disclosures). The heir form that frames the row is the same in both (MEASURED on SBLGNT:
{vl(H(lambda n: n == kls, wit=SBL))}).""")
assert vl(H(lambda n: n == kls, wit=SBL)) == "4:1, 4:7"

# ================================================================ W2-7  4:8-11
emit("4.8", "4.11",
f"""Onset near: {q('4.8',0,2)} with its answering {q('4.9',0,1)}, a then-and-now pair, and the readers' past in the
second person plural, {q('4.8',6,11)} (EXTRACTED; RP ends 4:8 with a raised point, and the pair is one sentence).
Onset far: the result and frame of {q('4.7',6,10)} with the RP full stop (EXTRACTED). Onset seam grade B (slavery and
the elements cross it; see W2-6). Inside: a self-correction, {q('4.9',2,8)}; a reproachful question,
{q('4.9',9,17)}, with the elements word of 4:3 (MEASURED above) and a relative clause that repeats the slavery verb;
and a list of observances, {q('4.10',0,1)}, in four members joined by 3 tokens of kai (MEASURED). Close near:
{q('4.11',0,6)}, a first-person statement of fear with the RP full stop (EXTRACTED). Its in-vain adverb stands in RP
only at {vl(H(lambda n: n == eik))} (MEASURED), so the fear of 4:11 answers the question of 3:4 and rounds off the
address begun at 3:1 (INFERRED). Close far: {q('4.12',0,2)}, then an address and a verb of entreaty,
{q('4.12',7,9)} (EXTRACTED); neither of the first two words of 4:12 is a connective (MEASURED). The opening verb of
4:12 has the same form in two moods, so its mood is not used. Close seam grade B: first-person singular speech to the
readers runs across the seam (INFERRED), and what marks it is the absence of a connective, the address and the entreaty,
and the change of matter from the readers' religious past to their past dealings with the writer.""",
[f"{q('4.8',0,2)} [WARRANT-onset:near] adversative then",
 f"{q('4.9',0,1)} [WARRANT-onset:near] answering now",
 f"{q('4.7',6,10)} [WARRANT-onset:far] heir conclusion, full stop",
 f"{q('4.11',0,6)} [WARRANT-close:near] fear of having laboured in vain, full stop",
 f"{q('4.12',0,2)} [WARRANT-close:far] become as I am, with no connective",
 f"{q('4.12',7,9)} [WARRANT-close:far] address and verb of entreaty",
 f"{q('4.9',9,17)} reproachful question: turning back to the elements",
 "web:Gal.4.8-Gal.4.11 then you did not know God; now why turn back; days, months, seasons, years; I am afraid for you"],
f"""Keep 4:8-20 as one row, a single direct appeal: both halves speak to the readers in the second person plural, the
fear of 4:11 leads naturally to the plea of 4:12, and the perplexity of {q('4.20',11,14)} answers the fear of
{q('4.11',0,1)} as a second statement of the writer's feeling. Not taken (INFERRED): 4:8-11 argues from the readers'
standing before God then and now, in the words of 4:1-7 (slavery, the elements; MEASURED), and ends on a verdict-like
fear with the adverb of 3:4; 4:12-20 argues from the history between the readers and the writer and uses none of those
words (forms containing doul-: {vl(dl('4.12','4.20'))} in 4:12-20; MEASURED). The address and the entreaty verb of 4:12
mark the new start. The rival that joins 4:8-11 back to 4:1-7 is treated under W2-6. Confidence medium.""",
"Reproach by contrast of then and now, ending in an expression of fear",
"reproach", P04, "medium",
f"""Then-and-now antithesis; self-correction (knowing and being known); reproachful question; list of four observances;
in-vain adverb echoing 3:4. Witness pair: RP reads {q('4.8',7,11)} where the staged SBLGNT orders two words differently
between signs, and the infinitive {q('4.9',21)} carries a sign in SBLGNT (see the disclosures); RP writes
{q('4.11',2)} as one word and SBLGNT as two, {s('4.11',2,3)} (EXTRACTED, orthography). No seam rests on these.""")
assert vl(dl("4.12", "4.20")) == "none"

# ================================================================ W2-8  4:12-20
emit("4.12", "4.20",
f"""Onset near: {q('4.12',0,6)} with the address and entreaty {q('4.12',7,9)} (EXTRACTED); neither of the first two
words is a connective (MEASURED). Onset far: {q('4.11',0,6)} with the RP full stop (EXTRACTED). Onset seam grade B (see
W2-7). Inside: the denial {q('4.12',10,12)} runs on in RP over a raised point into the recollection of the first
preaching, {q('4.13',0,10)}; WEB ends 4:12 with a comma, and the sentence is held whole. The readers' reception follows,
{q('4.14',13,21)}; a question, {q('4.15',0,5)}; a second, {q('4.16',0,5)}; then the rivals in the third person,
{q('4.17',0,3)}, with a play on one verb (forms beginning zel- in 4:12-20: {vl(H(lambda n: n.startswith(ze),'4.12','4.20'))};
MEASURED) (EXTRACTED). An address with a relative clause, {q('4.19',0,4)}, ends in RP with a comma, and 4:20 goes on
{q('4.20',0,5)}; WEB sets a dash; both verses are in the row. The wish to be present takes up {q('4.18',10,15)}
(EXTRACTED). Close near: {q('4.20',11,14)}, a first-person statement of perplexity with the RP full stop (EXTRACTED).
Close far: {q('4.21',0,1)}, a verb of saying with a first-person pronoun, an address by description,
{q('4.21',2,6)}, and a question about the law, {q('4.21',7,10)} (EXTRACTED); neither of the first two words of 4:21 is
a connective (MEASURED); a citation formula follows as the first word of 4:22 ({q('4.22',0,1)}). Forms beginning nom-
(law) number 0 in 4:8-20 and 2 in 4:21 (MEASURED), and Abraham, last named at 3:29, returns at 4:22 (MEASURED above).
Close seam grade A.""",
[f"{q('4.12',0,6)} [WARRANT-onset:near] become as I am, with no connective",
 f"{q('4.12',7,9)} [WARRANT-onset:near] address and verb of entreaty",
 f"{q('4.11',0,6)} [WARRANT-onset:far] fear of having laboured in vain, full stop",
 f"{q('4.20',11,14)} [WARRANT-close:near] statement of perplexity, full stop",
 f"{q('4.21',0,1)} [WARRANT-close:far] tell me, with no connective",
 f"{q('4.21',2,6)} [WARRANT-close:far] address by description: those wishing to be under law",
 f"{q('4.19',0,4)} address with relative clause, continued in 4:20",
 f"{q('4.17',0,3)} the rivals in the third person",
 "web:Gal.4.12-Gal.4.20 become as I am; you received me as an angel of God; my little children; I am perplexed about you"],
f"""Cut at 4:18/4:19 and make 4:19-20 a row of its own or the head of the next: 4:19 begins with a new address,
{q('4.19',0,1)}, WEB starts a paragraph there, and 4:18 ends in RP with a full stop. Not taken (INFERRED): the address
of 4:19 is followed only by a relative clause and RP ends the verse with a comma, so 4:19 has no main clause of its own
(INFERRED parse, a broken construction), and 4:20 takes up the presence phrase of 4:18 (EXTRACTED above); the two verses
complete the appeal. They cannot head 4:21-31, which has its own asyndetic opening and a different address. A cut at
4:14/4:15 or 4:16/4:17, where WEB also varies its paragraphs, is rejected because the questions of 4:15-16 draw the
consequence of the reception described in 4:13-14 (second word of 4:15 the inferential particle, {q('4.15',0,1)}).""",
"Personal appeal recalling the first visit and contrasting the readers' former welcome with the rivals' courting",
"personal_appeal", P04, "high",
f"""Appeal to imitation; recollection of the founding visit; comparison to an angel and to Christ; hyperbole of the eyes;
rhetorical questions at 4:15 and 4:16; word-play on courting; maternal image with an address and a broken construction
at 4:19; wish to be present and to change tone. Witness pair: RP reads {q('4.14',1,8)} where the staged SBLGNT has a
second-person pronoun under a sign and lacks one article; RP's question {q('4.15',0,5)} differs from SBLGNT's in its
first word and verb; RP's address {q('4.19',0,1)} has another form in SBLGNT under a sign; and SBLGNT ends 4:18 with a
comma and 4:19 with a raised point (EXTRACTED; see the disclosures). The seams rest on none of these.""")
assert last("4.18", SBL) == "," and last("4.19", SBL) == "·" and last("4.18") == "."

# ================================================================ W2-9  4:21-5:1
emit("4.21", "5.1",
f"""Onset near: {q('4.21',0,1)}, an address by description, {q('4.21',2,6)}, and a question, {q('4.21',7,10)}
(EXTRACTED), with no connective among the first two words (MEASURED). Onset far: {q('4.20',11,14)} with the RP full stop
(EXTRACTED). Onset seam grade A. Inside: a citation formula and a summary of the story, {q('4.22',0,6)}; the two sons
contrasted, {q('4.23',1,8)}; the statement of method, {q('4.24',0,2)}, and the key, {q('4.24',3,7)}; the two
Jerusalems, {q('4.25',9,13)} and {q('4.26',0,5)}; a second citation formula with a prophetic text, {q('4.27',0,1)} and
{q('4.27',2,6)}; the application to the hearers, {q('4.28',0,7)}; a then-and-now comparison,
{q('4.29',11,13)}; scripture's command, {q('4.30',0,4)} with {q('4.30',5,11)}; and a conclusion with an address,
{q('4.31',0,8)} (EXTRACTED). The citation verb form stands in RP at {vl(h_geg)} (MEASURED): twice in this row. Forms
beginning paidisk- (slave woman) stand in RP only at {vl(H(lambda n: n.startswith(pa)))} (MEASURED). Close near: 5:1,
{q('5.1',0,6)} with the command {q('5.1',7)} and the prohibition {q('5.1',8,13)}, with the RP full stop (EXTRACTED).
Three things bind 5:1 to the allegory. (1) Forms containing leuther- (free, freedom, to free) stand in the book at
{EL}: seven tokens in 4:22-5:1, none in 5:2-12, and the list is the same in the staged SBLGNT (MEASURED on both). (2)
Forms beginning doulei- (the bondage noun) stand in the book only at 4:24 and 5:1, in both witnesses (MEASURED): the
yoke of 5:1 is named with the allegory's word for Sinai's children. (3) The first-person plural of {q('5.1',5)}
continues {q('4.26',10)} and {q('4.31',3)} (forms counted: three pronoun forms and the one verb form; in RP
{vl(H(lambda n: n in FP,'4.21','5.1'))}, in SBLGNT {vl(H(lambda n: n in FP,'4.21','5.1',SBL))}; none of the four in
5:2-4; MEASURED; person INFERRED). In RP the third word of 5:1 is an inferential particle and the freedom is tied to
Christ's act by a relative; in the staged SBLGNT the first clause stands alone and the particle follows the command,
{s('5.1',0,6)} (EXTRACTED). In both, the command is an inference from freedom. Close far: {q('5.2',0,4)}, an attention
particle, the writer's own name with an emphatic pronoun, and a verb of saying to the readers, with no connective among
the first two words (MEASURED); the condition {q('5.2',6,7)} brings back the circumcision family (forms beginning
perit-: {CIRC}; no token between 2:12 and 5:2; MEASURED). Close seam grade B: 5:1 is a hinge. Against the seam: the
again-a-yoke of 5:1 is made concrete by the circumcision of 5:2-3 (INFERRED), the conclusion formula and address of
4:31 already close the allegory in the indicative, and the command of 5:1 is the first of the exhortations that fill
5:1-6:10 (INFERRED; the strategy's orientation lists 5:1 as the hinge at the head of P05). For it: the three measured
ties above, and the self-contained onset of 5:2.""",
[f"{q('4.21',0,1)} [WARRANT-onset:near] tell me, with no connective",
 f"{q('4.21',2,6)} [WARRANT-onset:near] address by description",
 f"{q('4.20',11,14)} [WARRANT-onset:far] statement of perplexity, full stop",
 f"{q('5.1',0,1)} [WARRANT-close:near] the freedom noun, taking up the free woman of 4:22-31",
 f"{q('5.1',11,12)} [WARRANT-close:near] yoke of bondage: the bondage noun of 4:24, full stop after the prohibition",
 f"{q('5.2',0,4)} [WARRANT-close:far] attention particle and self-naming, with no connective",
 f"{q('5.2',6,7)} [WARRANT-close:far] the circumcision family returns",
 f"{q('4.31',0,8)} conclusion with address: children of the free woman",
 f"{q('4.24',0,2)} statement of allegorical method",
 f"{q('4.22',0,1)} citation formula",
 f"{q('4.27',0,1)} citation formula",
 f"{q('4.30',0,4)} what does the scripture say",
 "web:Gal.4.21-Gal.5.1 Abraham's two sons; two covenants; Jerusalem above; cast out the servant; stand firm in liberty"],
f"""Close the row at 4:31 and let 5:1 open 5:1-12 (or stand alone as the heading of 5:1-6:10), as the strategy's
orientation and the WEB paragraphing have it. In its favour: {q('4.31',0,1)} is a conclusion formula with an address,
and the allegory could end there; 5:1 turns from statement to command; its yoke is the circumcision of 5:2-3 (INFERRED);
and in the staged SBLGNT the first clause of 5:1 has neither the particle nor the relative of RP and reads as a fresh
statement (EXTRACTED above). Not taken, on grounds that hold in both witnesses (INFERRED from MEASURED counts): the
freedom stem and the bondage noun of 5:1 are the allegory's words and neither has a token in 5:2-12; the first-person
plural of 5:1 is the person of 4:26 and 4:31, where 5:2 changes to the writer's own name and the second person; the
command of 5:1 is marked as an inference in both texts; and 5:2 begins with its own attention particle and no
connective, so it does not need 5:1 as its head. Read so, 4:31 states what the hearers are and 5:1 what follows for
them, as the command of 4:30 is followed by 4:31. A third course, 5:1 as a one-verse row, is not taken because the
verse opens on an inference and has no onset device of its own (INFERRED). This is a judgment between two defensible
placements; confidence medium_low, and the seam is reported as one of the least secure in the part.""",
"Scriptural allegory of Hagar and Sarah with its conclusion and the command that follows from it",
"allegory", "P04 (The argument from Scripture and experience, 3:1-4:31), extended by 5:1, which the strategy's orientation lists as the P04/P05 hinge at the head of P05 (Freedom and the Spirit, 5:1-6:10)",
"medium_low",
f"""Address by description; question; two citation formulae and one what-says-the-scripture formula (sources by
wording, Isaiah 54:1 at 4:27 and Genesis 21:10 at 4:30, INFERRED; no cross-reference layer staged); the allegory named
as such at 4:24; paired columns (slave woman and free woman, flesh and promise or Spirit, the present Jerusalem and the
one above); then-and-now comparison at 4:29; conclusion formula with address at 4:31; command and prohibition at 5:1.
Witness pair, beyond 5:1: RP's 4:28 is in the first person plural, {q('4.28',0,7)}, and the staged SBLGNT's whole verse
stands between signs in the second person; RP's conclusion particle at {q('4.31',0,1)} is another word in SBLGNT under a
sign; RP reads {q('4.26',8,10)} where SBLGNT lacks one word; (see the disclosures); two connectives of 4:25 carry signs at places not quoted here (bare location below). The count of first-person plural forms is therefore given for each witness, and no rival is rejected on
RP's 4:28. SBLGNT begins 5:1 with a lower-case letter and ends 4:31 with a full stop (EXTRACTED), editorial features
that are recorded and not used.""")
assert SBL[(5, 1)][0].islower() and last("4.31", SBL) == "."

# ================================================================ W2-10  5:2-12
emit("5.2", "5.12",
f"""Onset near: {q('5.2',0,4)}, an attention particle, the writer's name with an emphatic pronoun and a verb of saying,
with no connective among the first two words (MEASURED), and the warning itself, {q('5.2',5,11)} (EXTRACTED). The
circumcision family (forms beginning perit-) returns here after no token since 2:12 ({CIRC}; MEASURED). Onset far: the
prohibition {q('5.1',8,13)} with the RP full stop (EXTRACTED). Onset seam grade B (5:1 is a hinge; argued under W2-9).
Inside: a testimony, {q('5.3',0,5)}; a verdict, {q('5.4',0,3)} and {q('5.4',8,10)}; the contrary stance of the writer's
side, {q('5.5',0,7)}; and a maxim, {q('5.6',0,14)} (EXTRACTED). Then, with no connective (MEASURED), {q('5.7',0,1)} and
a question, {q('5.7',2,8)}; a proverb, {q('5.9',0,5)}; the writer's confidence, {q('5.10',0,5)}, and the troubler's
judgment, {q('5.10',10,16)}; and a question about the writer himself, {q('5.11',0,9)} (EXTRACTED). Three things run
through both halves: the circumcision family (5:2, 5:3, 5:6, 5:11); the emphatic first-person pronoun (that form in
5:2-12 at {vl(H(lambda n: n == ego,'5.2','5.12'))}); and forms beginning katerg- (made void), in RP only at
{vl(H(lambda n: n.startswith(kt)))} (all MEASURED). Close near: {q('5.12',0,5)}, a wish against the agitators in the
third person, with the RP full stop (EXTRACTED). Close far: {q('5.13',0,5)}, an emphatic second-person pronoun, the
freedom noun and an address (EXTRACTED). Close seam grade B: the second word of 5:13 is the grounding particle, so the
far face is tied back (INFERRED: you, unlike them). For the seam: the circumcision family has no token from 5:12 to
6:11 (MEASURED list above); the freedom stem returns at 5:13 after none in 5:2-12 (MEASURED, W2-9); forms beginning
allel- (one another) number 0 in 5:2-12 and 3 in 5:13-15 ({vl(h_al)}; MEASURED); and the opponents, spoken of in the
third person at 5:10 and 5:12, are not mentioned again until 6:12 (INFERRED).""",
[f"{q('5.2',0,4)} [WARRANT-onset:near] attention particle and self-naming, with no connective",
 f"{q('5.2',5,11)} [WARRANT-onset:near] the warning about circumcision",
 f"{q('5.1',8,13)} [WARRANT-onset:far] prohibition closing the allegory's command, full stop",
 f"{q('5.12',0,5)} [WARRANT-close:near] wish against the agitators, full stop",
 f"{q('5.13',0,5)} [WARRANT-close:far] you were called to freedom, with address",
 f"{q('5.6',0,14)} maxim: neither circumcision nor uncircumcision",
 f"{q('5.7',0,1)} new image, with no connective",
 f"{q('5.11',0,6)} the writer and circumcision",
 "web:Gal.5.2-Gal.5.12 if you receive circumcision Christ will profit you nothing; you were running well; a little yeast"],
f"""Cut at 5:6/5:7 into 5:2-6 (a solemn declaration on circumcision, ending in a maxim) and 5:7-12 (short sayings about
the agitators). In its favour: the maxim of 5:6 is a natural close and recurs as a closing statement at 6:15 (MEASURED:
its first eleven words are the same in RP at 5:6 and 6:15); 5:7 has no connective and a new image (MEASURED, EXTRACTED);
WEB starts paragraphs at 5:7 and 5:11. Not taken (INFERRED): the circumcision family, the emphatic pronoun and the
made-void verb each stand on both sides of 5:6/5:7 (MEASURED above), and 5:11 returns to the writer and circumcision,
the matter of 5:2-3; 5:7-12 is a run of short sentences that makes its point only as the sequel of 5:2-6. A reviewer who weighs the maxim and the asyndeton more heavily could fairly split;
confidence medium. The join of 5:13-15 to this row by its grounding particle is treated under W2-11.""",
"Apostolic warning against circumcision, with verdict, maxim, proverb, and a wish against the agitators",
"warning", P05, "medium",
f"""Attention particle with self-naming; solemn testimony; verdict in the second person plural; maxim on circumcision
and uncircumcision; race image; proverb of the leaven; statement of confidence; judgment saying; rhetorical question;
sarcastic wish with a cutting verb. The question of {q('5.7',2,8)} repeats the last four words of RP's question at
{q('3.1',3,9)} (EXTRACTED; the staged SBLGNT lacks those words at 3:1 and has a sign at 5:7, so the echo is an RP
feature and nothing rests on it). RP reads {q('5.4',1,3)} with an article that SBLGNT lacks under a sign, and
{q('5.10',17,19)} where SBLGNT has another particle under a sign (see the disclosures).""")
assert [norm(w) for w in RP[(5, 7)].split()[5:9]] == [norm(w) for w in RP[(3, 1)].split()[6:10]]

# ================================================================ W2-11  5:13-15
emit("5.13", "5.15",
f"""Onset near: {q('5.13',0,5)} (EXTRACTED): an emphatic second-person pronoun as first word, the freedom noun, and an
address ({ADNOTE}). The freedom stem returns here after no token in 5:2-12 (MEASURED, W2-9). Onset far: the wish
{q('5.12',0,5)} with the RP full stop (EXTRACTED). Onset seam grade B (grounding particle as second word; see W2-10).
Inside: a limit and its positive counterpart, {q('5.13',6,13)} and {q('5.13',14,19)}; the ground, {q('5.14',0,7)},
with the commandment cited, {q('5.14',10,15)} (EXTRACTED). Close near: a warning in a condition, {q('5.15',0,5)} and
{q('5.15',6,10)}, with the RP full stop (EXTRACTED); forms beginning allel- stand at 5:13 and twice at 5:15 (MEASURED),
so the row runs from serving one another to consuming one another. Close far: {q('5.16',0,1)}, a formula of saying
(first two words of a verse in RP only at {vl(lego)}; MEASURED), with a command about the Spirit,
{q('5.16',2,3)} (EXTRACTED); forms beginning pneum- number 0 in 5:13-15 and stand in 5:16-26 at
{vl(H(lambda n: n.startswith(pn),'5.16','5.26'))} (MEASURED). Close seam grade B: the flesh named at 5:13 is the subject
of 5:16-24 (forms beginning sark- or the form sarx, chapter 5 onward: {vl(h_sa)}; MEASURED) and the one-another word
recurs at 5:17 and 5:26, so 5:16-26 develops this row; the seam rests on the formula, on the entry of the Spirit, and on
the completed shape of 5:13-15 (thesis, ground from scripture, warning) (INFERRED).""",
[f"{q('5.13',0,5)} [WARRANT-onset:near] you were called to freedom, with address",
 f"{q('5.12',0,5)} [WARRANT-onset:far] wish against the agitators, full stop",
 f"{q('5.15',6,10)} [WARRANT-close:near] warning: lest you be consumed by one another, full stop",
 f"{q('5.16',0,3)} [WARRANT-close:far] formula of saying and command to walk by the Spirit",
 f"{q('5.14',0,7)} ground: the whole law fulfilled in one word",
 f"{q('5.13',14,19)} through love serve one another",
 "web:Gal.5.13-Gal.5.15 called for freedom; through love be servants to one another; love your neighbor as yourself"],
f"""Keep 5:13-26 as one row: the flesh of 5:13 is what 5:16-24 is about, love heads the list at 5:22, and the
one-another word frames the whole (5:13, 5:15, 5:17, 5:26; MEASURED), with the biting of 5:15 answered by the provoking
and envying of 5:26. Not taken (INFERRED): the formula of 5:16 is the one that opens a row at 4:1 and marks a further
step; the Spirit, the governing term of 5:16-26, has no token in 5:13-15 (MEASURED); and 5:13-15 is complete as a thesis
with its scriptural ground and its warning. A second rival joins 5:13-15 back to 5:2-12 on the grounding particle of
5:13; it is not taken because every measured word-family changes at 5:12/5:13 (W2-10). A reviewer could fairly merge
5:13-26; confidence medium.""",
"Thesis of the exhortation: freedom used in love, grounded in the love commandment, with a warning",
"exhortation_thesis", P05, "medium",
f"""Emphatic pronoun and address; paradox of freedom and mutual slavery (the serving verb {q('5.13',18)} has the stem
of the slavery words of chapter 4; INFERRED from the spelling); whole law in one word with the commandment cited (by
wording Leviticus 19:18; INFERRED, no cross-reference layer staged); animal image of biting and devouring. Witness pair:
RP's verb {q('5.14',7)} and last word {q('5.14',15)} have other forms in the staged SBLGNT under signs (see the
disclosures); RP writes {q('5.15',8)} in full where SBLGNT elides it (EXTRACTED, orthography).""")

# ================================================================ W2-12  5:16-26
emit("5.16", "5.26",
f"""Onset near: {q('5.16',0,1)}, a formula of saying, with a command and a promise, {q('5.16',2,3)} and
{q('5.16',4,9)} (EXTRACTED). Onset far: the warning {q('5.15',6,10)} with the RP full stop (EXTRACTED). Onset seam grade
B (flesh and one-another cross it; see W2-11). Inside: the ground, {q('5.17',0,12)}, and a condition,
{q('5.18',0,7)}; then the first catalogue under its heading, {q('5.19',0,6)}, 17 items in RP from 5:19 to 5:21 and 15
in the staged SBLGNT (MEASURED: words between the heading's verb and the closing phrase), closed by
{q('5.21',4,7)} and a warning, {q('5.21',8,13)} with {q('5.21',14,22)}; and the second catalogue under its heading,
{q('5.22',0,5)}, 9 items in both witnesses (MEASURED), closed by {q('5.23',2,7)} (EXTRACTED). RP ends 5:19, 5:20 and
5:22 with commas; both catalogues are whole inside the row. A statement about those who are Christ's follows,
{q('5.24',0,6)}, with the desire word of 5:16 (forms beginning epithym-: {vl(H(lambda n: n.startswith(ep)))}; MEASURED).
Close near: two sentences with verbs in -men and -metha, {q('5.25',0,5)} and {q('5.26',0,2)} with
{q('5.26',3,6)}, each without a connective among its first two words (MEASURED), ending with the RP full stop
(EXTRACTED; that the three verbs are first person plural is INFERRED from the endings). The second half of 5:25 returns
to the command of 5:16: the form {q('5.16',2)} stands in 5:16-26 at
{vl(H(lambda n: n == pnt,'5.16','5.26'))} (MEASURED), at the start and at the end with a verb of walking each time
(INFERRED that the two verbs are near synonyms). The last word of 5:26 shares its stem with the first word of 5:21
(forms beginning phthon-: {vl(H(lambda n: n.startswith(ph)))}, nowhere else in RP; MEASURED), and its one-another word
answers 5:15 and 5:17 (MEASURED, W2-11). Close far: {q('6.1',0)} as the first word of the verse, a case put in the
third person, {q('6.1',1,7)}, and a command to the readers, {q('6.1',8,11)} (EXTRACTED); {ADNOTE}. Close seam grade B:
syntax does not decide it, since 5:25, 5:26 and 6:1 all lack a connective (MEASURED), and the one-another word goes on
to 6:2 (MEASURED); the seam rests on the verse-initial address of 6:1, the change from first-person plural exhortation
to a second-person command about a particular case, and the backward ties of 5:25-26 (INFERRED).""",
[f"{q('5.16',0,3)} [WARRANT-onset:near] formula of saying and command to walk by the Spirit",
 f"{q('5.15',6,10)} [WARRANT-onset:far] warning closing the thesis, full stop",
 f"{q('5.25',3,5)} [WARRANT-close:near] by the Spirit let us also walk: return to 5:16",
 f"{q('5.26',0,2)} [WARRANT-close:near] let us not become conceited",
 f"{q('5.26',5,6)} [WARRANT-close:near] envying one another: the stem of 5:21, full stop",
 f"{q('6.1',0)} [WARRANT-close:far] verse-initial address",
 f"{q('6.1',1,7)} [WARRANT-close:far] a particular case put in the third person",
 f"{q('5.19',0,6)} heading of the first catalogue",
 f"{q('5.22',0,5)} heading of the second catalogue",
 f"{q('5.24',0,6)} those who are Christ's have crucified the flesh",
 "web:Gal.5.16-Gal.5.26 walk by the Spirit; the deeds of the flesh; the fruit of the Spirit; let us not become conceited"],
f"""Put 5:26 with what follows (5:26-6:10), or begin the next row at 5:25 (5:25-6:10), as WEB's paragraph at 5:25
does. In its favour: 5:25 and 5:26 have no connective (MEASURED); conceit and rivalry at 5:26 are matters of life
together, as are the restoring and burden-bearing of 6:1-5, and the self-estimate of {q('6.3',0,5)} reads as a comment
on the conceit of 5:26 (INFERRED); the one-another word runs from 5:26 to {q('6.2',0,3)} (MEASURED); and the
first-person plural exhortation of 5:25-26 returns at {q('6.9',4,5)} and {q('6.10',5)}, which could frame 5:25-6:10
(EXTRACTED forms; person INFERRED). Not taken (INFERRED): 5:25 repeats the Spirit word and the walking command of 5:16
and so closes a frame; the envy of 5:26 answers the first catalogue (MEASURED stem list); 5:26 has no device of onset,
whereas 6:1 has the address that stands first in a verse only there and at 3:15, where it opens a row; and to move 5:26
alone would part two matching first-person plural sentences. The verse is a bridge, and the placement is a judgment:
confidence medium. A division of the row itself into 5:16-18, 5:19-23 and 5:24-26 is not taken because the second word
of 5:19, 5:22 and 5:24 is each time the simple connective (MEASURED: {vl(second('5.19','5.24',DE))}), the catalogues
illustrate the opposition stated at 5:17, and 5:24 resumes the flesh and desire of 5:16; the catalogues stay whole in
either case.""",
"Exhortation on flesh and Spirit, with a catalogue of vices and a catalogue of virtues",
"exhortation_with_catalogues", P05, "medium",
f"""Formula of saying; command with emphatic negated promise; antithesis of flesh and Spirit; vice catalogue with
heading, closing et-cetera phrase and a warning of exclusion from the kingdom that names an earlier warning; virtue
catalogue with heading and a closing litotes about law; crucifixion image; frame on walking by the Spirit. Witness
pair: the vice catalogue has 17 items in RP and 15 in the staged SBLGNT, which lacks RP's first item {q('5.19',9)} and
{q('5.21',1)} and has two items in another number between signs at 5:20 (not quoted; bare location below); SBLGNT spells {q('5.23',0)} differently; at
5:17 the connective and word order of {q('5.17',13,16)} differ under signs (see the disclosures). The catalogues are
kept whole in both forms; no seam rests on an item.""")
assert vl(second("5.19", "5.24", DE)) == "5:19, 5:22, 5:24"

# ================================================================ W2-13  6:1-10
emit("6.1", "6.10",
f"""Onset near: {q('6.1',0)} as the first word of the verse ({ADNOTE}), with no connective (MEASURED); a case,
{q('6.1',1,7)}, and a command to the readers, {q('6.1',8,16)} (EXTRACTED). Onset far: {q('5.26',0,2)} with
{q('5.26',3,6)} and the RP full stop (EXTRACTED). Onset seam grade B (5:26 is a bridge; argued under W2-12). Inside:
a chain of short instructions and grounds. {q('6.2',0,3)} with {q('6.2',4,10)}; a ground, {q('6.3',0,9)}, running in RP
over a raised point into {q('6.4',0,5)}; and {q('6.5',0,5)} (EXTRACTED). Forms beginning basta- (to bear) stand in RP at
{vl(H(lambda n: n.startswith(ba)))} (MEASURED): 6:2 and 6:5 frame the first instructions. Then {q('6.6',0,10)}; a
warning, {q('6.7',0,4)}, grounded in a saying about sowing and reaping, {q('6.7',5,12)}, which is applied to flesh and
Spirit, {q('6.8',1,11)} and {q('6.8',12,23)} (EXTRACTED; forms beginning speir- at {vl(H(lambda n: n.startswith(spe)))},
forms beginning theris- at {vl(H(lambda n: n.startswith(the)))}; MEASURED); and {q('6.9',0,5)} with its ground,
{q('6.9',6,11)}. Close near: {q('6.10',0,1)}, two inferential particles together, with the summary
{q('6.10',2,9)} and its special case, {q('6.10',10,16)}, and the RP full stop (EXTRACTED). The good word of 6:10 takes
up 6:6 (forms beginning agath- in chapter 6: 6:6, 6:10; MEASURED) and the opportunity word takes up the season of 6:9
({q('6.9',6)}, {q('6.10',3)}; EXTRACTED), and the verbs of 6:9-10 are in -men and -metha as at 5:25-26 (person
INFERRED). Close far: {q('6.11',0,7)} (EXTRACTED): a verb of seeing addressed to the readers, with no connective
(MEASURED), about the letters the writer forms with his own hand. Forms beginning ide- stand in RP only at
{vl(H(lambda n: n.startswith(ide)))} (MEASURED). Nothing in 6:11 continues the instructions. Close seam grade A.""",
[f"{q('6.1',0)} [WARRANT-onset:near] verse-initial address",
 f"{q('6.1',8,16)} [WARRANT-onset:near] command to the spiritual to restore",
 f"{q('5.26',3,6)} [WARRANT-onset:far] provoking and envying one another, full stop",
 f"{q('6.10',0,1)} [WARRANT-close:near] double inferential particle",
 f"{q('6.10',10,16)} [WARRANT-close:near] especially the household of the faith, full stop",
 f"{q('6.11',0,7)} [WARRANT-close:far] see with what letters I wrote with my own hand",
 f"{q('6.2',0,3)} bear one another's burdens",
 f"{q('6.5',0,5)} each will bear his own load",
 f"{q('6.6',0,3)} the one taught is to share",
 f"{q('6.7',5,12)} saying about sowing and reaping",
 "web:Gal.6.1-Gal.6.10 restore such a one; bear one another's burdens; whatever a man sows; do good toward all"],
f"""Cut at 6:5/6:6 into 6:1-5 (restoring and bearing) and 6:6-10 (sharing, sowing and doing good). In its favour: the
bearing verb frames 6:2-5 (MEASURED above) and 6:5 is a rounded maxim with the RP full stop; the good word frames
6:6-10 (MEASURED); the subject changes at 6:6 to teacher and taught; and WEB starts paragraphs at 6:6 and 6:7. Not taken
(INFERRED): 6:6 opens with a third-person verb and the simple connective as second word ({q('6.6',0,1)}, EXTRACTED) and
has no address, formula or other device of onset; it can be read as qualifying the own-load maxim of 6:5 by a duty to
share; the instructions are of one kind throughout, and the double particle of 6:10 concludes all of them, its doing
good to all covering the restoring of 6:1, the bearing of 6:2 and the sharing of 6:6 alike; and Spirit and flesh span
the row (forms beginning pneum- at 6:1 twice and 6:8 twice; MEASURED). The strategy's orientation also takes 6:1-10 as
one. The inner seam would be grade C at best; a reviewer who prefers smaller units could split there without breaking a
sentence. A cut at 6:6/6:7, where 6:7 lacks a connective, is not taken for the same reasons. Confidence medium: the
outer seams are firm and the inner division is the open point.""",
"Chain of community instructions and maxims, closed by a summary exhortation",
"paraenetic_maxims", P05, "medium",
f"""Verse-initial address; case law form at 6:1 with a turn to the second person singular, {q('6.1',17,22)}; law of
Christ; paradox of bearing one another's burdens and bearing one's own load (two different nouns, {q('6.2',2)} and
{q('6.5',4)}; EXTRACTED); self-testing; teacher and taught; warning formula {q('6.7',0,1)}; proverb of sowing and
reaping applied in an antithesis of flesh and Spirit; season and opportunity; summary with the household image.
Witness pair: RP's command {q('6.2',6)} has another form in the staged SBLGNT under a sign; RP's order
{q('6.3',8,9)} is reversed in SBLGNT between signs; RP's verb {q('6.9',5)} and the verb {q('6.10',4)} carry signs in
SBLGNT; RP's {q('6.1',3)} and {q('6.1',16)} are spelled differently in SBLGNT (see the disclosures). No seam rests on
these.""")

# ================================================================ W2-14  6:11-18
emit("6.11", "6.18",
f"""Onset near: {q('6.11',0,7)} (EXTRACTED): a verb of seeing addressed to the readers, with no connective among its
first two words (MEASURED), drawing attention to the writer's own handwriting (forms beginning ide- in RP only at
{vl(H(lambda n: n.startswith(ide)))}; MEASURED). Onset far: the summary exhortation ended at {q('6.10',10,16)} with the
RP full stop (EXTRACTED). Onset seam grade A. Inside: the opponents and their motive, {q('6.12',0,8)} with
{q('6.12',9,16)}, and a second charge, {q('6.13',7,16)}; against them the writer's own boast, {q('6.14',0,14)}
(EXTRACTED). The circumcision family returns after no token since 5:11 (forms beginning perit-, in 6:11-18 at 6:12,
6:13 twice, 6:15), with forms containing staur- (cross, crucify) at {vl(H(lambda n: sta in n,'6.11','6.18'))} and forms
beginning kauch- (boast) at 6:13 and 6:14 (all MEASURED): the close takes up the letter's matter of dispute. A maxim
follows, {q('6.15',0,12)}, whose first eleven words are in RP the first eleven words of 5:6 (MEASURED; not so in the
staged SBLGNT, see the notes), and a conditional blessing on those who keep it, {q('6.16',0,5)} with
{q('6.16',6,16)}; then a closing demand, {q('6.17',0,5)}, and its ground, {q('6.17',6,17)} (EXTRACTED). Close near: the
grace wish, {q('6.18',0,10)}, an address, {q('6.18',11)}, and {q('6.18',12)}, with the RP full stop (EXTRACTED). The
last word stands in RP only at {vl(H(lambda n: n == am))} (MEASURED), the doxology of the opening and here. Close far:
none; 6:18 is the last verse key of the three staged witnesses (MEASURED), the end of the book. Close seam grade A.""",
[f"{q('6.11',0,7)} [WARRANT-onset:near] see with what letters I wrote with my own hand",
 f"{q('6.10',10,16)} [WARRANT-onset:far] end of the summary exhortation, full stop",
 f"{q('6.18',0,10)} [WARRANT-close:near] grace wish",
 f"{q('6.18',11)} [WARRANT-close:near] address in the last sentence",
 f"{q('6.18',12)} [WARRANT-close:near] final word of the book, full stop; close far is the end of the book",
 f"{q('6.14',0,9)} the writer's boast in the cross",
 f"{q('6.15',10,12)} maxim: a new creation",
 f"{q('6.16',0,5)} blessing on those who walk by this rule",
 f"{q('6.17',0,5)} closing demand",
 "web:Gal.6.11-Gal.6.18 large letters with my own hand; boast only in the cross; a new creation; peace and mercy; grace"],
f"""Divide the close: 6:11-16 (the autograph summary, ending in the peace wish), 6:17 (a last demand) and 6:18 (the
grace wish), or at least set 6:18 apart as the letter's benediction; WEB starts paragraphs at 6:17 and 6:18, and
{q('6.17',0,1)} has no connective and sounds a new note. Not taken (INFERRED): the notice of 6:11 that the writer has
taken the pen governs everything to the end of the letter, there being no later change of hand marked; the peace wish
of 6:16, the demand of 6:17 and the grace wish of 6:18 are the ordinary last members of a letter's close and none is a
unit of discourse by itself, the grace wish being one sentence without a verb (INFERRED parse); and 6:17 keeps the
writer's first person and the bearing verb used through chapter 6 (forms beginning basta-, MEASURED under W2-13). The
strategy's orientation takes 6:11-18 as one. Confidence high.""",
"Autograph letter close: handwriting notice, last polemic and summary, rule and peace wish, closing demand, grace wish",
"autograph_close", P06, "high",
f"""Handwriting notice; summary antithesis of the opponents' boast in the flesh and the writer's boast in the cross;
double crucifixion (world to me, I to world); maxim on circumcision and uncircumcision repeated from 5:6 and ended with
new creation; conditional peace wish naming the Israel of God; marks of Jesus; grace wish with address and Amen (strategy
census: Amen at 1:5 and 6:18, confirmed by the count above). Witness pair: the staged SBLGNT begins 6:15 differently,
{s('6.15',0,4)}, so the repetition of 5:6 word for word is an RP feature, and nothing rests on it; RP's participle
{q('6.13',3)} has another form in SBLGNT under a sign; word order differs under signs at 6:12, RP's {q('6.14',20,22)} has an article that SBLGNT lacks after a sign,
and RP's {q('6.17',10,12)} is shorter in SBLGNT (see the disclosures). The close of the row and of the book,
{q('6.18',11,12)}, reads alike in both (MEASURED on accent-stripped word lists of 6:18).""")
assert [norm(w) for w in RP[(6, 18)].split()] == [norm(w) for w in SBL[(6, 18)].split()]


# ---------------------------------------------------------------- self-checks before writing
def checks():
    errs = []
    want = [k for k in sorted(WEB) if (3, 1) <= k <= (6, 18)]
    covered, flags = [], []
    for r in ROWS:
        m = re.fullmatch(r"Gal\.(\d+)\.(\d+)-Gal\.(\d+)\.(\d+)", r["span"])
        a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
        covered += [k for k in sorted(WEB) if a <= k <= b]
        end = WEB[b].rstrip().rstrip("”’\"')")
        if not end.endswith((".", "?", "!")):
            flags.append(r["decision_id"])
            if not r["continuation"]:
                errs.append(f"{r['decision_id']} last WEB verse {b} does not end a sentence")
    if covered != want:
        errs.append(f"tiling: covered {len(covered)} vs expected {len(want)}")
    tok = re.compile(r"(rp|sbl):Gal\.(\d+)\.(\d+) ([Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿̀-ͯ’ʼ⸀⸁⸂⸃ ,·;.]*)")
    n = 0
    def strs(x):
        if isinstance(x, str): yield x
        elif isinstance(x, list):
            for y in x: yield from strs(y)
    for r in ROWS:
        for v in r.values():
            for t in strs(v):
                for m in tok.finditer(nfc(t)):
                    n += 1
                    wit = RP if m.group(1) == "rp" else SBL
                    if m.group(4).strip().rstrip(PUNCT) not in wit[(int(m.group(2)), int(m.group(3)))]:
                        errs.append(f"{r['decision_id']} quote not in {m.group(1)} {m.group(2)}:{m.group(3)}: {m.group(4)}")
    return errs, n, flags


if __name__ == "__main__":
    errs, n, flags = checks()
    for e in errs: print("ERROR", e)
    print(f"slices made: rp {NSL['rp']}, sbl {NSL['sbl']}; quotations re-collated in the finished rows: {n}")
    print(f"rows whose last WEB verse does not end in . ? !: {flags or 'none'}")
    if errs: sys.exit("refusing to write")
    out = HERE / "W2.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in ROWS), encoding="utf-8")
    print(f"wrote {out} rows={len(ROWS)}")
    for r in ROWS: print(r["decision_id"], r["span"], r["confidence"])
