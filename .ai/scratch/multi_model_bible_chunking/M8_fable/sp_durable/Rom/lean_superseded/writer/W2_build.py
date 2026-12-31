#!/usr/bin/env python3
"""Generator for writer part W2 (Rom 5:1-8:39). Every Greek run in the rows is SLICED from Rom_rp.txt / Rom_sbl.txt:
the Greek typed in this file is only an accent-insensitive search key; the bytes written come from the witness.
Refuses to write unless every key is found. Read-only on the witnesses."""
import json, re, sys, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC = HERE.parent
nfc = lambda s: unicodedata.normalize("NFC", s)


def load(w):
    d = {}
    for line in (SRC / f"Rom_{w}.txt").read_text(encoding="utf-8").splitlines():
        ref, _, t = line.partition("\t"); _, c, v = ref.split("."); d[(int(c), int(v))] = nfc(t)
    return d


WIT = {w: load(w) for w in ("rp", "sbl", "web")}
NQ = 0


def fold(s):
    """accent/case-insensitive fold with an index map back to the original string"""
    out, idx = [], []
    for i, ch in enumerate(s):
        for d in unicodedata.normalize("NFD", ch):
            if unicodedata.combining(d): continue
            d = d.lower().replace("ς", "σ")
            if d in "’ʼ'": d = "'"
            out.append(d); idx.append(i)
    return "".join(out), idx


def G(w, c, v, key):
    """token + exact slice of the witness verse matching key"""
    global NQ
    t = WIT[w][(c, v)]
    ft, idx = fold(t); fk, _ = fold(nfc(key))
    p = ft.find(fk)
    if p < 0: sys.exit(f"KEY NOT FOUND {w} {c}:{v} {key}")
    if ft.find(fk, p + 1) >= 0 and False: pass
    a, b = idx[p], idx[p + len(fk) - 1] + 1
    while b < len(t) and unicodedata.combining(t[b]): b += 1
    sl = t[a:b]
    assert sl in t
    NQ += 1
    return f"{w}:Rom.{c}.{v} {sl}"


R = lambda c, v, k: G("rp", c, v, k)
S = lambda c, v, k: G("sbl", c, v, k)


def cnt(prefix, a, b, w="rp", exact=False):
    """MEASURED: tokens whose folded form starts with prefix, in verses a..b; returns (n, 'c:v, c:v')"""
    fp, _ = fold(prefix); n, vs = 0, []
    for k in sorted(WIT[w]):
        if a <= k <= b:
            m = sum(1 for tok in re.findall(r"[^\s,.;·:\-—]+", fold(WIT[w][k])[0]) if (tok == fp if exact else tok.startswith(fp)))
            if m: n += m; vs.append(f"{k[0]}:{k[1]}")
    return n, ", ".join(vs)


def phrase_verses(key, a, b, w="rp"):
    fk, _ = fold(nfc(key))
    return ", ".join(f"{k[0]}:{k[1]}" for k in sorted(WIT[w]) if a <= k <= b and fk in fold(WIT[w][k])[0])


SIGN = re.compile("[⸀⸁⸂⸃⸄⸅]")
PARA = ['5:1', '5:6', '5:9', '5:11', '5:15', '5:18', '6:1', '6:5', '6:12', '6:15', '6:19', '7:1', '7:7', '7:13', '8:1',
        '8:9', '8:12', '8:16', '8:18', '8:26', '8:28', '8:31', '8:35', '8:37']  # MEASURED from Rom_web_paras.txt


def tail(a, b):
    ks = [k for k in sorted(WIT["web"]) if a <= k <= b]
    signs = [f"{k[0]}:{k[1]}" for k in ks if k in WIT["sbl"] and SIGN.search(WIT["sbl"][k])]
    paras = [p for p in PARA if a < tuple(map(int, p.split(":"))) <= b]
    s = " SBLGNT critical sign verses in the span (EXTRACTED, Rom_sbl.txt): " + (", ".join(signs) if signs else "none") + "."
    s += " WEB paragraph marks inside the span (MEASURED, Rom_web_paras.txt): " + (", ".join(paras) if paras else "none") + \
         "; none is used as a warrant."
    return s


# ---- measured facts used in the prose ----
assert WIT["rp"][(7, 17)].split("οὐκέτι")[1].rstrip(".") == WIT["rp"][(7, 20)].split("οὐκέτι")[1].rstrip(".")
k81 = "μὴ κατὰ σάρκα περιπατοῦσιν, ἀλλὰ κατὰ πνεῦμα."
assert WIT["rp"][(8, 1)].endswith(k81) and WIT["rp"][(8, 4)].endswith(k81) and "περιπατοῦσιν" not in WIT["sbl"][(8, 1)]
A, Z = (5, 1), (8, 39)
mg = phrase_verses("μὴ γένοιτο", A, Z)
tie = phrase_verses("τί οὖν", A, Z)
_, voc = cnt("ἀδελφοί", A, Z, exact=True)
kau_n, kau_v = cnt("καυχ", (5, 1), (5, 11))
pm = phrase_verses("πολλῷ μᾶλλον", (5, 1), (5, 21))
hen_n, hen_v = cnt("ἑνὸς", (5, 12), (5, 21))
hen_pre, _ = cnt("ἑνὸς", (5, 1), (5, 11))
bas_n, bas_v = cnt("βασιλευ", (5, 12), (6, 23)); bas2_n, bas2_v = cnt("ἐβασιλευ", (5, 12), (6, 23))
doul_n, doul_v = cnt("δουλ", (6, 15), (6, 23)); edoul_n, edoul_v = cnt("ἐδουλ", (6, 15), (6, 23))
doul_pre, doul_pre_v = cnt("δουλ", (6, 1), (6, 14))
ego7_n, ego7_v = cnt("ἐγὼ", (7, 7), (7, 25)); ego8_n, _ = cnt("ἐγὼ", (8, 1), (8, 39)); ego6_n, _ = cnt("ἐγὼ", (5, 1), (7, 6))
pn7_n, pn7_v = cnt("πνευμ", (7, 7), (7, 25)); pn8_n, _ = cnt("πνευμ", (8, 1), (8, 27))
pn811_n, _ = cnt("πνευμ", (8, 1), (8, 11))
nom76_n, _ = cnt("νομ", (7, 1), (7, 6)); nom725_n, _ = cnt("νομ", (7, 21), (7, 25)); nom1320_n, nom1320_v = cnt("νομ", (7, 13), (7, 20))
ent_n, ent_v = cnt("ἐντολ", (7, 7), (7, 13))
sten_n, sten_v = cnt("στενα", (8, 18), (8, 27)); sys_n, sys_v = cnt("συστενα", (8, 18), (8, 27))
kt_n, kt_v = cnt("κτισ", (8, 18), (8, 27)); kt_pre, _ = cnt("κτισ", (5, 1), (8, 17))
elp_n, elp_v = cnt("ἐλπ", (8, 18), (8, 27))
oute_n, oute_v = cnt("οὔτε", (8, 38), (8, 39))
tis_v = ", ".join(f"8:{v}" for v in range(31, 36) if re.search(r"(^|\s)[Ττ]ίς\s", WIT["rp"][(8, v)]))
hui_n, hui_v = cnt("υἱ", (8, 12), (8, 17)); tek_n, tek_v = cnt("τεκν", (8, 12), (8, 17))
ous_n, ous_v = cnt("οὓς", (8, 28), (8, 30), exact=True)
assert cnt("στενα", A, Z)[0] == sten_n and cnt("συστενα", A, Z)[0] == sys_n and cnt("ἐντολ", (7, 14), Z)[0] == 0
assert cnt("ἐντολ", A, (7, 6))[0] == 0
eid_v = phrase_verses("οἴδαμεν", A, Z)

rows = []


def row(span, rationale, refs, alt, lit, unit, parent, conf, dev):
    (c1, v1), (c2, v2) = span
    rows.append({
        "decision_id": f"W2-{len(rows) + 1}", "book": "Rom", "model_id": "M8_fable", "writer_part": "W2",
        "span": f"Rom.{c1}.{v1}-Rom.{c2}.{v2}", "boundary_rationale": rationale, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": alt, "literature_type_guess": lit, "unit_type": unit,
        "parent_collection": parent, "confidence": conf, "device_notes": dev + tail(*span),
        "wj_or_red_letter_considered": False, "frontier_flag_considered": False, "non_authorizing": True,
        "language": "G", "continuation": False})


P05 = "P05 (Peace, Adam and Christ)"
P06 = "P06 (Sin, law and the Spirit)"

# ---------------- W2-1  5:1-11 ----------------
row(((5, 1), (5, 11)),
    f"Onset near: {R(5,1,'Δικαιωθέντες οὖν ἐκ πίστεως')} (EXTRACTED) gathers the result of the foregoing argument into one opening "
    f"word-group with the inferential particle, and the main verb turns to what 'we' now have, {R(5,1,'εἰρήνην ἔχομεν πρὸς τὸν θεὸν')} "
    f"(EXTRACTED). Onset far: the Abraham argument closes on a two-member relative clause about Jesus, {R(4,25,'ὃς παρεδόθη')} with "
    f"{R(4,25,'καὶ ἠγέρθη διὰ τὴν δικαίωσιν ἡμῶν')} (EXTRACTED); the noun of 4:25 and the opening participle of 5:1 share a stem, so 5:1 "
    f"starts from the point 4:25 reached (INFERRED). Onset seam grade B: a resumptive particle and a change of topic from Abraham's "
    f"reckoning to the present state of the justified, no fixed formula. "
    f"Close near: the unit ends on {R(5,11,'οὐ μόνον δέ, ἀλλὰ καὶ καυχώμενοι ἐν τῷ θεῷ')} and {R(5,11,'δι’ οὗ νῦν τὴν καταλλαγὴν ἐλάβομεν')} "
    f"(EXTRACTED). The boast stem stands {kau_n} times in the span, at {kau_v} (MEASURED), and the mediation phrase of the first verse, "
    f"{R(5,1,'διὰ τοῦ κυρίου ἡμῶν Ἰησοῦ χριστοῦ')}, returns word for word in the last, {R(5,11,'διὰ τοῦ κυρίου ἡμῶν Ἰησοῦ χριστοῦ')} "
    f"(EXTRACTED); the span is framed by its own first and last verse (INFERRED). Close far: {R(5,12,'Διὰ τοῦτο, ὥσπερ δι’ ἑνὸς ἀνθρώπου')} "
    f"(EXTRACTED) leaves the first person plural for a third-person account of one man, sin and death; the genitive of 'one' is absent "
    f"from 5:1-11 ({hen_pre} tokens) and stands {hen_n} times in 5:12-21 (MEASURED). Close seam grade B.",
    [f"{R(5,1,'Δικαιωθέντες οὖν')} [WARRANT-onset:near] resumptive participle with inferential particle",
     f"{R(4,25,'διὰ τὴν δικαίωσιν ἡμῶν')} [WARRANT-onset:far] relative-clause close of the Abraham argument",
     f"{R(5,11,'καυχώμενοι ἐν τῷ θεῷ')} [WARRANT-close:near] third boast and returning mediation phrase",
     f"{R(5,12,'Διὰ τοῦτο')} [WARRANT-close:far] new comparison about the one man",
     f"{R(5,3,'Οὐ μόνον δέ, ἀλλὰ καὶ καυχώμεθα')} boast device inside the span",
     "web:Rom.5.1-Rom.5.11 peace, hope, the love of God shown in Christ's death, reconciliation"],
    f"Cut at 5:5/5:6 into 5:1-5 (peace, boasting, the hope that does not shame) and 5:6-11 (Christ's death for the ungodly and the "
    f"'much more' inference). Rejected (INFERRED): {R(5,6,'Ἔτι γὰρ χριστός')} opens with a grounding particle that explains the love "
    f"named in {R(5,5,'ἡ ἀγάπη τοῦ θεοῦ')}, and the stepping phrase of {R(5,3,'Οὐ μόνον δέ, ἀλλὰ καὶ')} comes back at "
    f"{R(5,11,'οὐ μόνον δέ, ἀλλὰ καὶ')}, so the boast sequence would be cut in two (EXTRACTED for the words).",
    "Pauline argument: consequences of justification, with a lesser-to-greater inference",
    "argument_step", P05, "high",
    f"Chain of four terms at 5:3-5 (affliction, endurance, proof, hope). Lesser-to-greater phrase at {pm} within chapter 5 (MEASURED), "
    f"and with a particle between its two words at {R(5,9,'Πολλῷ οὖν μᾶλλον')}; 5:9 and 5:10 fall in this row. Witness pair: {S(5,1,'ἔχομεν')} agrees with RP in the verb form and carries a critical sign before it; "
    f"{S(5,6,'ἔτι κατὰ καιρὸν')} has a second adverb where RP reads {R(5,6,'κατὰ καιρὸν')} (EXTRACTED). No seam depends on either.")

# ---------------- W2-2  5:12-21 ----------------
row(((5, 12), (5, 21)),
    f"Onset near: {R(5,12,'Διὰ τοῦτο, ὥσπερ δι’ ἑνὸς ἀνθρώπου ἡ ἁμαρτία εἰς τὸν κόσμον εἰσῆλθεν')} (EXTRACTED) opens a comparison whose "
    f"first member is left without its answering member: RP ends the verse on {R(5,12,'ἥμαρτον-')} with a dash (EXTRACTED), and the "
    f"comparison is taken up again and completed only at {R(5,18,'Ἄρα οὖν ὡς δι’ ἑνὸς παραπτώματος')} with {R(5,18,'οὕτως καὶ δι’ ἑνὸς δικαιώματος')} "
    f"(EXTRACTED). The verses between are therefore held inside one suspended construction and cannot be cut off from either end "
    f"(INFERRED). Onset far: the previous unit closed on its own first-verse phrase at 5:11 (see W2-1). Onset seam grade B. "
    f"Close near: a purpose clause sets the two reigns side by side and ends on a full christological title, "
    f"{R(5,21,'ἵνα ὥσπερ ἐβασίλευσεν ἡ ἁμαρτία ἐν τῷ θανάτῳ')} and {R(5,21,'διὰ Ἰησοῦ χριστοῦ τοῦ κυρίου ἡμῶν')} (EXTRACTED). "
    f"Close far: {R(6,1,'Τί οὖν ἐροῦμεν;')} (EXTRACTED) is the letter's question formula, and the question it asks quotes the unit just "
    f"closed ({R(6,1,'ἵνα ἡ χάρις πλεονάσῃ')} against {R(5,20,'ἐπλεόνασεν ἡ ἁμαρτία')}). Close seam grade A (formula on the far face).",
    [f"{R(5,12,'Διὰ τοῦτο, ὥσπερ')} [WARRANT-onset:near] comparison opened and suspended",
     f"{R(5,11,'τὴν καταλλαγὴν ἐλάβομεν')} [WARRANT-onset:far] first-person close of the previous unit",
     f"{R(5,21,'εἰς ζωὴν αἰώνιον')} [WARRANT-close:near] purpose clause with full title",
     f"{R(6,1,'Τί οὖν ἐροῦμεν;')} [WARRANT-close:far] question formula",
     f"{R(5,18,'Ἄρα οὖν ὡς')} resumption of the comparison suspended at 5:12",
     f"{R(5,14,'ὅς ἐστιν τύπος τοῦ μέλλοντος')} Adam named as type",
     "web:Rom.5.12-Rom.5.21 one man's trespass and one man's obedience"],
    f"Cut at 5:17/5:18 into 5:12-17 (the unlikeness of trespass and gift) and 5:18-21 (the summary and the law). The inferential "
    f"{R(5,18,'Ἄρα οὖν')} and the WEB paragraph mark at 5:18 favour it. Rejected (INFERRED): the first member of the comparison at 5:12 "
    f"has no completing member before 5:18, so a cut there would end one row on an unfinished comparison and begin the next with its "
    f"completion; the genitive of 'one' also runs through the whole, {hen_n} tokens at {hen_v} (MEASURED). A cut at 5:14/5:15 fails on "
    f"the same ground.",
    "Pauline argument: Adam and Christ compared, type and antitype",
    "typology", P05, "high",
    f"Two denials of likeness, {R(5,15,'Ἀλλ’ οὐχ ὡς τὸ παράπτωμα')} and {R(5,16,'Καὶ οὐχ ὡς δι’ ἑνὸς ἁμαρτήσαντος')}; lesser-to-greater "
    f"phrase at 5:15 and 5:17; reign verb in the past form at {bas2_v} within 5:12-6:23 (MEASURED). Adam and Moses named at "
    f"{R(5,14,'ἀπὸ Ἀδὰμ μέχρι Μωϋσέως')}. The WEB sentence at 5:20 runs on into 5:21; the row keeps both.")

# ---------------- W2-3  6:1-11 ----------------
row(((6, 1), (6, 11)),
    f"Onset near: {R(6,1,'Τί οὖν ἐροῦμεν;')} followed by a false inference put as a question, {R(6,1,'Ἐπιμένομεν τῇ ἁμαρτίᾳ')}, and its "
    f"rejection {R(6,2,'Μὴ γένοιτο.')} (EXTRACTED). In this part the rejection formula stands at {mg} and the question opening at {tie} "
    f"(MEASURED); each of those places is taken as an onset in this part. Onset far: 5:21 closed on a purpose clause with the full "
    f"title (see W2-2). Onset seam grade A. "
    f"Close near: the argument from baptism into Christ's death arrives at a verdict addressed to the readers, "
    f"{R(6,11,'Οὕτως καὶ ὑμεῖς λογίζεσθε ἑαυτοὺς νεκροὺς μὲν εἶναι τῇ ἁμαρτίᾳ, ζῶντας δὲ τῷ θεῷ')} (EXTRACTED), which applies to them the "
    f"two-sided statement about Christ just made, {R(6,10,'τῇ ἁμαρτίᾳ ἀπέθανεν ἐφάπαξ')} and {R(6,10,'ζῇ τῷ θεῷ')} (EXTRACTED), and it "
    f"ends in RP on {R(6,11,'ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν')}. The comparison word that opens 6:11 ties it backward to 6:10, so 6:11 is "
    f"the last step of the reasoning and not the first of the commands (INFERRED). Close far: {R(6,12,'Μὴ οὖν βασιλευέτω')} "
    f"(EXTRACTED) starts a run of prohibitions and commands (6:12-13) with its own inferential particle. Close seam grade C: the seam "
    f"divides the reasoning from its consequence inside one answer, and both verses address the readers in the second person.",
    [f"{R(6,1,'Τί οὖν ἐροῦμεν;')} [WARRANT-onset:near] question formula with false inference",
     f"{R(5,21,'διὰ Ἰησοῦ χριστοῦ τοῦ κυρίου ἡμῶν')} [WARRANT-onset:far] title closing the previous unit",
     f"{R(6,11,'Οὕτως καὶ ὑμεῖς λογίζεσθε')} [WARRANT-close:near] verdict applying 6:10 to the readers",
     f"{R(6,12,'Μὴ οὖν')} [WARRANT-close:far] prohibition with inferential particle",
     f"{R(6,3,'Ἢ ἀγνοεῖτε ὅτι')} appeal to shared knowledge inside the span",
     f"{R(6,2,'Μὴ γένοιτο.')} rejection formula",
     "web:Rom.6.1-Rom.6.11 died with Christ in baptism, alive to God"],
    f"Keep 6:1-14 as one row: the whole is a single answer to the question of 6:1, and 6:14 returns to grace, the word of the question "
    f"({R(6,14,'ἀλλ’ ὑπὸ χάριν')}). This is a serious rival. Rejected, with medium confidence (INFERRED): 6:1-10 argue in the first "
    f"person plural about what happened with Christ, 6:12-14 command; the verdict of 6:11 completes the first by mirroring 6:10. "
    f"A cut one verse earlier, at 6:10/6:11, would put the first second-person verb at the head of the commands, but it would separate "
    f"6:11 from the statement it mirrors.",
    "Pauline diatribe: objection, rejection and answer from baptism",
    "diatribe_exchange", P06, "medium",
    f"Compound verbs of sharing with Christ at 6:4, 6:6 and 6:8 ({R(6,4,'Συνετάφημεν')}, {R(6,6,'συνεσταυρώθη')}, {R(6,8,'συζήσομεν')}). "
    f"WEB sentences at 6:5 and 6:8 run on into the next verse; both stay inside the row. Witness pair: at the question RP reads "
    f"{R(6,1,'Ἐπιμένομεν')} and {S(6,1,'ἐπιμένωμεν')} stands in SBLGNT with a critical sign; at the close {S(6,11,'ἐν Χριστῷ')} is "
    f"followed in SBLGNT by the name alone, with a critical sign, where RP continues with {R(6,11,'τῷ κυρίῳ ἡμῶν')} (EXTRACTED). The "
    f"close is argued from the verdict clause, which both witnesses have.")

# ---------------- W2-4  6:12-14 ----------------
row(((6, 12), (6, 14)),
    f"Onset near: {R(6,12,'Μὴ οὖν βασιλευέτω ἡ ἁμαρτία ἐν τῷ θνητῷ ὑμῶν σώματι')} (EXTRACTED) draws the practical consequence, and two "
    f"further commands follow, {R(6,13,'μηδὲ παριστάνετε τὰ μέλη ὑμῶν ὅπλα ἀδικίας')} and {R(6,13,'ἀλλὰ παραστήσατε ἑαυτοὺς τῷ θεῷ')} "
    f"(EXTRACTED). Onset far: the verdict of {R(6,11,'λογίζεσθε ἑαυτοὺς')} closed the reasoning from Christ's death (see W2-3). Onset "
    f"seam grade C: the readers are already addressed at 6:11, and the particle is inferential, not a new start. "
    f"Close near: the commands are grounded by a promise and a statement of status, {R(6,14,'Ἁμαρτία γὰρ ὑμῶν οὐ κυριεύσει')} and "
    f"{R(6,14,'οὐ γάρ ἐστε ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν')} (EXTRACTED). Close far: {R(6,15,'Τί οὖν;')} opens a new false inference that "
    f"repeats the status clause, {R(6,15,'ὅτι οὐκ ἐσμὲν ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν')}, and rejects it with {R(6,15,'Μὴ γένοιτο.')} "
    f"(EXTRACTED). Close seam grade A (question and rejection formula on the far face).",
    [f"{R(6,12,'Μὴ οὖν βασιλευέτω')} [WARRANT-onset:near] first of three commands",
     f"{R(6,11,'ζῶντας δὲ τῷ θεῷ')} [WARRANT-onset:far] verdict closing the reasoning",
     f"{R(6,14,'ὑπὸ χάριν')} [WARRANT-close:near] status clause grounding the commands",
     f"{R(6,15,'Τί οὖν;')} [WARRANT-close:far] question and rejection formula",
     f"{R(6,13,'ὡς ἐκ νεκρῶν ζῶντας')} command echoing the verdict of 6:11",
     "web:Rom.6.12-Rom.6.14 do not let sin reign; present yourselves to God"],
    f"Attach these three verses to 6:1-11 as the close of one answer (see W2-3), or attach them forward to 6:15-23 because the "
    f"presenting verb of {R(6,13,'παριστάνετε')} returns at {R(6,16,'παριστάνετε ἑαυτοὺς δούλους')} and {R(6,19,'παραστήσατε τὰ μέλη ὑμῶν')} "
    f"(EXTRACTED). The forward join is rejected (INFERRED) because the question and rejection formula of 6:15 is the strongest device "
    f"in the chapter and stands on the far face of this row's close. The backward join is the stronger rival and is recorded as such.",
    "Pauline exhortation grounded in the preceding argument",
    "exhortation", P06, "medium",
    f"Military image of the members as weapons, {R(6,13,'ὅπλα δικαιοσύνης τῷ θεῷ')}. Reign verb at 6:12 links back to 5:21. Witness "
    f"pair: RP reads {R(6,12,'εἰς τὸ ὑπακούειν αὐτῇ ἐν ταῖς ἐπιθυμίαις αὐτοῦ')} and SBLGNT {S(6,12,'ὑπακούειν ταῖς ἐπιθυμίαις αὐτοῦ')} "
    f"with a critical sign; RP {R(6,13,'ὡς ἐκ νεκρῶν')} stands against {S(6,13,'ὡσεὶ ἐκ νεκρῶν')} (EXTRACTED). No seam depends on these.")

# ---------------- W2-5  6:15-23 ----------------
row(((6, 15), (6, 23)),
    f"Onset near: {R(6,15,'Τί οὖν;')} with the false inference {R(6,15,'Ἁμαρτήσομεν')} and the rejection {R(6,15,'Μὴ γένοιτο.')} "
    f"(EXTRACTED), the second such exchange of the chapter (formula census in W2-3, MEASURED). Onset far: the status clause of 6:14 "
    f"closed the commands and supplies the words of the new question (see W2-4). Onset seam grade A. "
    f"Close near: the slavery argument ends on a two-member maxim, {R(6,23,'Τὰ γὰρ ὀψώνια τῆς ἁμαρτίας θάνατος')} against "
    f"{R(6,23,'τὸ δὲ χάρισμα τοῦ θεοῦ ζωὴ αἰώνιος')}, and on the title phrase {R(6,23,'ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν')} (EXTRACTED). "
    f"The slave stem stands {doul_n} times in 6:15-23, at {doul_v}, against {doul_pre} in 6:1-14 ({doul_pre_v}) (MEASURED), so the span "
    f"has its own governing image. Close far: {R(7,1,'Ἢ ἀγνοεῖτε, ἀδελφοί')} (EXTRACTED) brings the first vocative of this part "
    f"(vocative plural at {voc}; MEASURED), names the law as subject, {R(7,1,'ὁ νόμος κυριεύει τοῦ ἀνθρώπου')}, "
    f"and turns aside to say who is addressed, {R(7,1,'γινώσκουσιν γὰρ νόμον λαλῶ')}. Close seam grade B.",
    [f"{R(6,15,'Τί οὖν;')} [WARRANT-onset:near] question with rejection formula",
     f"{R(6,14,'οὐ γάρ ἐστε ὑπὸ νόμον')} [WARRANT-onset:far] status clause closing the commands",
     f"{R(6,23,'ζωὴ αἰώνιος')} [WARRANT-close:near] wages and gift maxim with title phrase",
     f"{R(7,1,'Ἢ ἀγνοεῖτε, ἀδελφοί')} [WARRANT-close:far] vocative and new subject",
     f"{R(6,17,'Χάρις δὲ τῷ θεῷ')} thanksgiving inside the span",
     f"{R(6,19,'Ἀνθρώπινον λέγω')} aside on the manner of speaking",
     "web:Rom.6.15-Rom.6.23 slaves of sin or of righteousness; the two ends"],
    f"Cut at 6:18/6:19 into 6:15-18 (question, principle, thanksgiving) and 6:19-23 (command and the two fruits); the aside of "
    f"{R(6,19,'Ἀνθρώπινον λέγω')} and the WEB paragraph mark at 6:19 favour it. Rejected (INFERRED): the aside comments on the slave "
    f"image already in use and the same verse continues with a grounding particle, {R(6,19,'ὥσπερ γὰρ παρεστήσατε')}; the freed-and-"
    f"enslaved pair of {R(6,18,'ἐλευθερωθέντες δὲ ἀπὸ τῆς ἁμαρτίας')} is repeated at {R(6,22,'ἐλευθερωθέντες ἀπὸ τῆς ἁμαρτίας')} "
    f"(EXTRACTED), which binds the two halves.",
    "Pauline diatribe: objection, rejection and answer from the image of slavery",
    "diatribe_exchange", P06, "high",
    f"Then-and-now contrast at {R(6,21,'εἴχετε τότε')} and {R(6,22,'Νυνὶ δὲ')}; end-word pair at {R(6,21,'τέλος ἐκείνων θάνατος')} and "
    f"{R(6,22,'τέλος ζωὴν αἰώνιον')}. The eternal-life phrase closes both 5:21 and 6:23 (EXTRACTED). Witness pair: RP "
    f"{R(6,15,'Ἁμαρτήσομεν')} against {S(6,15,'ἁμαρτήσωμεν')}, with a critical sign in SBLGNT (EXTRACTED); the seam rests on the question "
    f"and the rejection, which both have.")

# ---------------- W2-6  7:1-6 ----------------
row(((7, 1), (7, 6)),
    f"Onset near: {R(7,1,'Ἢ ἀγνοεῖτε, ἀδελφοί')} with the parenthesis {R(7,1,'γινώσκουσιν γὰρ νόμον λαλῶ')} (EXTRACTED): a direct address "
    f"and a statement of whom the writer is speaking to. The same appeal to knowledge without a vocative stands inside a unit at "
    f"{R(6,3,'Ἢ ἀγνοεῖτε')}, so the appeal alone is not an onset device; here it comes with the vocative and with a new subject, the "
    f"law's rule over a person for life (INFERRED). Onset far: the wages and gift maxim of 6:23 closed the slavery argument (see W2-5). "
    f"Onset seam grade B. "
    f"Close near: the marriage example (7:2-3) is applied with {R(7,4,'Ὥστε, ἀδελφοί μου, καὶ ὑμεῖς ἐθανατώθητε τῷ νόμῳ')} and the unit "
    f"ends on a then-and-now pair, {R(7,5,'Ὅτε γὰρ ἦμεν ἐν τῇ σαρκί')} and {R(7,6,'Νυνὶ δὲ κατηργήθημεν ἀπὸ τοῦ νόμου')}, closing in an "
    f"antithesis, {R(7,6,'ἐν καινότητι πνεύματος, καὶ οὐ παλαιότητι γράμματος')} (EXTRACTED). Close far: {R(7,7,'Τί οὖν ἐροῦμεν;')} with "
    f"{R(7,7,'Ὁ νόμος ἁμαρτία;')} and {R(7,7,'Μὴ γένοιτο')} (EXTRACTED), the full question formula, and the first person singular "
    f"begins in that verse. Close seam grade A.",
    [f"{R(7,1,'Ἢ ἀγνοεῖτε, ἀδελφοί')} [WARRANT-onset:near] vocative with appeal to knowledge of law",
     f"{R(6,23,'ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν')} [WARRANT-onset:far] title phrase closing the slavery argument",
     f"{R(7,6,'Νυνὶ δὲ κατηργήθημεν')} [WARRANT-close:near] now-clause with closing antithesis",
     f"{R(7,7,'Τί οὖν ἐροῦμεν;')} [WARRANT-close:far] question formula",
     f"{R(7,4,'Ὥστε, ἀδελφοί μου')} application of the example with second vocative",
     "web:Rom.7.1-Rom.7.6 the married woman; dead to the law, joined to another"],
    f"Cut at 7:3/7:4 into the example (7:1-3) and its application (7:4-6), on the second vocative. Rejected (INFERRED): "
    f"{R(7,4,'Ὥστε')} marks 7:4 as the consequence drawn from the example, and the example's own wording is reused in the application "
    f"({R(7,3,'γενομένην ἀνδρὶ ἑτέρῳ')} against {R(7,4,'εἰς τὸ γενέσθαι ὑμᾶς ἑτέρῳ')}, EXTRACTED); an example without what it "
    f"illustrates is not a unit of the argument.",
    "Pauline argument from a legal example (marriage law) with application",
    "example", P06, "high",
    f"Law stem {nom76_n} times in the six verses (MEASURED). Fruit-bearing pair, {R(7,4,'ἵνα καρποφορήσωμεν τῷ θεῷ')} against "
    f"{R(7,5,'εἰς τὸ καρποφορῆσαι τῷ θανάτῳ')}. RP marks the parenthesis of 7:1 with dashes, SBLGNT with commands of punctuation only "
    f"(commas); the words are the same (EXTRACTED). 7:5-6 announce the two states that 7:7-25 and 8:1-17 then treat (INFERRED); that "
    f"forward link is a reason to keep 7:5-6 with their own application, not to move them.")

# ---------------- W2-7  7:7-12 ----------------
row(((7, 7), (7, 12)),
    f"Onset near: {R(7,7,'Τί οὖν ἐροῦμεν;')} with the false inference {R(7,7,'Ὁ νόμος ἁμαρτία;')} and {R(7,7,'Μὴ γένοιτο')} (EXTRACTED). "
    f"The first person singular pronoun is absent from 5:1-7:6 ({ego6_n} tokens) and stands {ego7_n} times in 7:7-25, first at 7:9 "
    f"(verses {ego7_v}) (MEASURED); the singular verb begins at {R(7,7,'οὐκ ἔγνων')}. Onset far: the antithesis of 7:6 closed the "
    f"application of the marriage example (see W2-6). Onset seam grade A. "
    f"Close near: {R(7,12,'Ὥστε ὁ μὲν νόμος ἅγιος, καὶ ἡ ἐντολὴ ἁγία καὶ δικαία καὶ ἀγαθή.')} (EXTRACTED) draws the conclusion and answers "
    f"the question of 7:7 in its own terms: the law is not sin, it is holy (INFERRED). Close far: a new false inference is put from the "
    f"last word of that verdict, {R(7,13,'Τὸ οὖν ἀγαθὸν ἐμοὶ γέγονεν θάνατος;')}, and rejected, {R(7,13,'Μὴ γένοιτο.')} (EXTRACTED). "
    f"Close seam grade B: the far face has the rejection formula but not the full question formula, and 7:13 leans on 7:12.",
    [f"{R(7,7,'Τί οὖν ἐροῦμεν;')} [WARRANT-onset:near] question formula with false inference",
     f"{R(7,6,'παλαιότητι γράμματος')} [WARRANT-onset:far] antithesis closing the previous unit",
     f"{R(7,12,'Ὥστε ὁ μὲν νόμος ἅγιος')} [WARRANT-close:near] verdict answering the question of 7:7",
     f"{R(7,13,'Μὴ γένοιτο.')} [WARRANT-close:far] new false inference rejected",
     f"{R(7,7,'Οὐκ ἐπιθυμήσεις')} citation of the commandment, kept whole in its sentence",
     f"{R(7,11,'ἀφορμὴν λαβοῦσα διὰ τῆς ἐντολῆς')} repeats the phrase of 7:8",
     "web:Rom.7.7-Rom.7.12 the law is not sin; sin took occasion through the commandment"],
    f"Close the unit at 7:13 and begin the next at 7:14 (7:7-13 and 7:14-25). This is the strongest rival in the part. For it: the "
    f"verdict of 7:12 has {R(7,12,'ὁ μὲν νόμος')} with no answering member, which 7:13 may be read as supplying; the commandment stem "
    f"runs {ent_n} times through {ent_v} and stands nowhere else in 5:1-8:39 (MEASURED); and the verbs of 7:14-25 describe a present state where 7:7-13 "
    f"narrate (the writer's reading of the forms, INFERRED). Rejected, with medium confidence (INFERRED): in this part every other "
    f"false inference followed by the rejection formula opens a unit ({mg}, MEASURED), and 7:14 begins with a grounding particle, "
    f"{R(7,14,'Οἴδαμεν γὰρ')}, which gives a reason for the answer of 7:13 and so depends on it. The reviewer should weigh this seam.",
    "Pauline diatribe in the first person singular: the law and sin",
    "diatribe_exchange", P06, "medium",
    f"Narrative of the commandment's coming at {R(7,9,'ἐλθούσης δὲ τῆς ἐντολῆς')}; repeated phrase "
    f"{R(7,8,'ἀφορμὴν δὲ λαβοῦσα ἡ ἁμαρτία διὰ τῆς ἐντολῆς')}. The citation at 7:7 is introduced by {R(7,7,'εἰ μὴ ὁ νόμος ἔλεγεν')} and is "
    f"two words long; SBLGNT prints the same two words, {S(7,7,'Οὐκ ἐπιθυμήσεις')} (EXTRACTED). The WEB sentence at 7:10 runs on into "
    f"7:11; both are inside the row.")

# ---------------- W2-8  7:13-20 ----------------
row(((7, 13), (7, 20)),
    f"Onset near: {R(7,13,'Τὸ οὖν ἀγαθὸν ἐμοὶ γέγονεν θάνατος;')} and {R(7,13,'Μὴ γένοιτο.')} (EXTRACTED), a false inference rejected, as "
    f"at the other onsets of this part (census in W2-3, MEASURED). Onset far: the verdict {R(7,12,'Ὥστε ὁ μὲν νόμος ἅγιος')} closed the "
    f"previous exchange (see W2-7, where the rival placing of 7:13 is argued). Onset seam grade B. "
    f"Close near: the description of willing and not doing is carried to the same conclusion twice. The clause "
    f"{R(7,17,'οὐκέτι ἐγὼ κατεργάζομαι αὐτό, ἀλλ’ ἡ οἰκοῦσα ἐν ἐμοὶ ἁμαρτία')} stands at 7:17 and again, letter for letter in RP, at "
    f"{R(7,20,'οὐκέτι ἐγὼ κατεργάζομαι αὐτό, ἀλλ’ ἡ οἰκοῦσα ἐν ἐμοὶ ἁμαρτία')} (MEASURED by string comparison of the two verses from the "
    f"shared adverb to the end). The second occurrence closes a second round (7:18-20) that restates the first (7:14-17) (INFERRED). "
    f"Close far: {R(7,21,'Εὑρίσκω ἄρα τὸν νόμον')} (EXTRACTED) states a finding with an inferential particle, and from here the law "
    f"word is used with qualifiers for several different laws (7:21-25: {nom725_n} tokens of the stem, against {nom1320_n} in 7:13-20, "
    f"at {nom1320_v}; MEASURED). Close seam grade C: the far face is an inference from what precedes, and the speaker and subject do "
    f"not change.",
    [f"{R(7,13,'Μὴ γένοιτο.')} [WARRANT-onset:near] false inference rejected",
     f"{R(7,12,'καὶ ἡ ἐντολὴ ἁγία καὶ δικαία καὶ ἀγαθή')} [WARRANT-onset:far] verdict closing the previous exchange",
     f"{R(7,20,'ἀλλ’ ἡ οἰκοῦσα ἐν ἐμοὶ ἁμαρτία')} [WARRANT-close:near] refrain of 7:17 repeated",
     f"{R(7,21,'Εὑρίσκω ἄρα')} [WARRANT-close:far] finding with inferential particle",
     f"{R(7,14,'Οἴδαμεν γὰρ ὅτι ὁ νόμος πνευματικός ἐστιν')} ground given for the answer of 7:13",
     f"{R(7,18,'Οἶδα γὰρ ὅτι οὐκ οἰκεῖ ἐν ἐμοί')} opening of the second round",
     "web:Rom.7.13-Rom.7.20 sin working death through the good; willing and not doing"],
    f"Keep 7:13-25 as one row of thirteen verses: one speaker, one topic, and {R(7,21,'ἄρα')} makes 7:21-25 the inference from "
    f"7:14-20. A serious rival. Rejected, with medium confidence (INFERRED): the repeated refrain gives 7:20 a close-grade device of "
    f"the text's own making, and 7:21-25 have their own arc (finding, two laws, cry, thanksgiving, summary) with a changed use of the "
    f"law word. Length is not the reason. A cut at 7:17/7:18 is rejected because the second round is a restatement of the first and "
    f"opens with a grounding particle.",
    "Pauline diatribe in the first person singular: the divided self under sin",
    "argument_step", P06, "medium",
    f"Doing-verbs varied through the span ({R(7,15,'κατεργάζομαι')}, {R(7,15,'πράσσω')}, {R(7,15,'ποιῶ')}). RP marks a break in 7:13 with "
    f"a dash, {R(7,13,'κατεργαζομένη θάνατον-')}. Witness pair at the onset question: RP {R(7,13,'γέγονεν')} against {S(7,13,'ἐγένετο')} "
    f"with a critical sign; at 7:14 RP {R(7,14,'σαρκικός')} against {S(7,14,'σάρκινός')}; at 7:18 RP ends {R(7,18,'οὐχ εὑρίσκω')} where "
    f"SBLGNT ends on the bare negative with a critical sign; at 7:20 RP has {R(7,20,'ὃ οὐ θέλω ἐγώ')} and SBLGNT {S(7,20,'θέλω τοῦτο ποιῶ')} "
    f"without the pronoun (EXTRACTED). The refrain itself differs between the witnesses only in elision and punctuation "
    f"({S(7,20,'οὐκέτι ἐγὼ κατεργάζομαι αὐτὸ ἀλλὰ ἡ οἰκοῦσα ἐν ἐμοὶ ἁμαρτία')}), so the close holds in both.")

# ---------------- W2-9  7:21-25 ----------------
row(((7, 21), (7, 25)),
    f"Onset near: {R(7,21,'Εὑρίσκω ἄρα τὸν νόμον τῷ θέλοντι ἐμοὶ ποιεῖν τὸ καλόν')} (EXTRACTED) sums up the two rounds as a finding and "
    f"introduces the contrast of laws that fills the unit, {R(7,22,'τῷ νόμῳ τοῦ θεοῦ')}, {R(7,23,'ἕτερον νόμον ἐν τοῖς μέλεσίν μου')}, "
    f"{R(7,23,'τῷ νόμῳ τοῦ νοός μου')}, {R(7,23,'τῷ νόμῳ τῆς ἁμαρτίας')} (EXTRACTED). Onset far: the refrain repeated at 7:20 closed the "
    f"second round (see W2-8). Onset seam grade C. "
    f"Close near: a cry, {R(7,24,'Ταλαίπωρος ἐγὼ ἄνθρωπος')} with {R(7,24,'τίς με ῥύσεται')}, a thanksgiving, "
    f"{R(7,25,'Εὐχαριστῶ τῷ θεῷ διὰ Ἰησοῦ χριστοῦ τοῦ κυρίου ἡμῶν.')}, and a summary in two balanced members, "
    f"{R(7,25,'Ἄρα οὖν αὐτὸς ἐγὼ τῷ μὲν νοῒ δουλεύω νόμῳ θεοῦ, τῇ δὲ σαρκὶ νόμῳ ἁμαρτίας.')} (EXTRACTED). Close far: "
    f"{R(8,1,'Οὐδὲν ἄρα νῦν κατάκριμα τοῖς ἐν χριστῷ Ἰησοῦ')} (EXTRACTED) is a verbless verdict about a third-person plural group. The "
    f"first person singular pronoun, {ego7_n} times in 7:7-25, does not occur in 8:1-39 ({ego8_n} tokens), and the spirit stem, "
    f"{pn7_n} time in 7:7-25 (at {pn7_v}), stands {pn8_n} times in 8:1-27 (MEASURED). Close seam grade B: both faces carry an "
    f"inferential particle, so the particle decides nothing; the seam rests on the change of person, the temporal adverb of 8:1 and "
    f"the change of vocabulary (INFERRED).",
    [f"{R(7,21,'Εὑρίσκω ἄρα τὸν νόμον')} [WARRANT-onset:near] finding that opens the contrast of laws",
     f"{R(7,20,'οὐκέτι ἐγὼ κατεργάζομαι αὐτό')} [WARRANT-onset:far] refrain closing the second round",
     f"{R(7,25,'Ἄρα οὖν αὐτὸς ἐγὼ')} [WARRANT-close:near] two-member summary after cry and thanksgiving",
     f"{R(8,1,'Οὐδὲν ἄρα νῦν κατάκριμα')} [WARRANT-close:far] verdict in the third person plural",
     f"{R(7,24,'ἐκ τοῦ σώματος τοῦ θανάτου τούτου')} cry for rescue",
     "web:Rom.7.21-Rom.7.25 two laws at war; who will deliver me"],
    f"Put the seam inside 7:25, after the thanksgiving, so that cry and thanksgiving close the lament and the summary sentence opens "
    f"the next unit; or carry 7:24-25 forward as the opening of chapter 8, since the thanksgiving anticipates the rescue told in "
    f"{R(8,2,'ἠλευθέρωσέν με')}. Rejected (INFERRED): rows are whole verses, and the summary {R(7,25,'αὐτὸς ἐγὼ')} still speaks in the "
    f"singular voice and the mind-and-flesh terms of 7:22-23, which 8:1 abandons; the thanksgiving is a brief exclamation inside the "
    f"lament, not its replacement.",
    "Pauline first-person lament with thanksgiving and summary",
    "lament", P06, "medium",
    f"War and captivity image at {R(7,23,'ἀντιστρατευόμενον')} and {R(7,23,'αἰχμαλωτίζοντά με')}. The WEB sentence at 7:22 runs on into "
    f"7:23; both are inside the row. Witness pair at the close: RP {R(7,25,'Εὐχαριστῶ τῷ θεῷ')} against SBLGNT {S(7,25,'χάρις τῷ θεῷ')} "
    f"with a critical sign, a thanksgiving in either form; RP {R(7,23,'αἰχμαλωτίζοντά με τῷ νόμῳ')} against {S(7,23,'ἐν τῷ νόμῳ')} with a "
    f"critical sign (EXTRACTED). The summary sentence is the same in both, {S(7,25,'Ἄρα οὖν αὐτὸς ἐγὼ')}.")

# ---------------- W2-10  8:1-11 ----------------
row(((8, 1), (8, 11)),
    f"Onset near: {R(8,1,'Οὐδὲν ἄρα νῦν κατάκριμα τοῖς ἐν χριστῷ Ἰησοῦ')} (EXTRACTED), a verdict with a temporal adverb, grounded at once "
    f"by {R(8,2,'Ὁ γὰρ νόμος τοῦ πνεύματος τῆς ζωῆς')} (EXTRACTED). The condemnation noun was last used in the Adam comparison "
    f"({R(5,16,'εἰς κατάκριμα')}, {R(5,18,'εἰς κατάκριμα')}), so the verdict reaches back over chapters 6-7 (INFERRED). Onset far: the "
    f"two-member summary of 7:25 closed the lament in the singular voice (see W2-9, with the pronoun and spirit-stem counts). Onset "
    f"seam grade B. "
    f"Close near: after the contrast of flesh and Spirit in the third person (8:5-8) the readers are addressed, "
    f"{R(8,9,'Ὑμεῖς δὲ οὐκ ἐστὲ ἐν σαρκί, ἀλλ’ ἐν πνεύματι')}, and three conditions follow in a row, {R(8,9,'Εἰ δέ τις πνεῦμα χριστοῦ οὐκ ἔχει')}, "
    f"{R(8,10,'Εἰ δὲ χριστὸς ἐν ὑμῖν')}, {R(8,11,'Εἰ δὲ τὸ πνεῦμα τοῦ ἐγείραντος Ἰησοῦν ἐκ νεκρῶν οἰκεῖ ἐν ὑμῖν')}, the last ending in a "
    f"promise, {R(8,11,'ζῳοποιήσει καὶ τὰ θνητὰ σώματα ὑμῶν')} (EXTRACTED). Close far: {R(8,12,'Ἄρα οὖν, ἀδελφοί, ὀφειλέται ἐσμέν')} "
    f"(EXTRACTED) has a double inferential particle and a vocative and turns to obligation. Close seam grade A.",
    [f"{R(8,1,'Οὐδὲν ἄρα νῦν κατάκριμα')} [WARRANT-onset:near] verdict with temporal adverb",
     f"{R(7,25,'τῇ δὲ σαρκὶ νόμῳ ἁμαρτίας')} [WARRANT-onset:far] summary closing the lament",
     f"{R(8,11,'διὰ τὸ ἐνοικοῦν αὐτοῦ πνεῦμα ἐν ὑμῖν')} [WARRANT-close:near] third condition ending in promise",
     f"{R(8,12,'Ἄρα οὖν, ἀδελφοί')} [WARRANT-close:far] inferential particles with vocative",
     f"{R(8,3,'Τὸ γὰρ ἀδύνατον τοῦ νόμου')} what the law could not do",
     f"{R(8,9,'Ὑμεῖς δὲ')} turn to the readers inside the span",
     "web:Rom.8.1-Rom.8.11 no condemnation; flesh and Spirit; the indwelling Spirit"],
    f"Cut at 8:8/8:9 into 8:1-8 (verdict and the two mindsets, third person) and 8:9-11 (the readers and the indwelling Spirit); the "
    f"emphatic pronoun of 8:9 and the WEB paragraph mark there favour it. Rejected (INFERRED): 8:9 answers 8:8 as its contrast "
    f"({R(8,8,'οἱ δὲ ἐν σαρκὶ ὄντες')} against {R(8,9,'οὐκ ἐστὲ ἐν σαρκί')}, EXTRACTED), so the two verses form one antithesis, and the "
    f"spirit stem runs through the whole, {pn811_n} tokens in eleven verses (MEASURED). A cut at 8:4/8:5 fails because 8:5 opens with "
    f"a grounding particle on the phrase 8:4 ends with.",
    "Pauline argument: verdict and its ground, life in the Spirit",
    "thesis", P06, "high",
    f"Witness pair, disclosed because it touches the onset verse. In RP 8:1 continues after the name with "
    f"{R(8,1,'μὴ κατὰ σάρκα περιπατοῦσιν, ἀλλὰ κατὰ πνεῦμα.')}, the same words that close {R(8,4,'μὴ κατὰ σάρκα περιπατοῦσιν, ἀλλὰ κατὰ πνεῦμα.')} "
    f"(MEASURED: the two RP verses end identically); SBLGNT 8:1 ends at {S(8,1,'τοῖς ἐν Χριστῷ')} and the name, with a critical sign, and "
    f"has no such clause (EXTRACTED). The frame of 8:1 and 8:4 is therefore a feature of RP only and is not used as a warrant. At 8:2 RP "
    f"reads {R(8,2,'ἠλευθέρωσέν με')} and SBLGNT {S(8,2,'ἠλευθέρωσέν')} with the second person singular pronoun after a critical sign "
    f"(EXTRACTED); the RP reading keeps one trace of the singular voice of chapter 7 as an object pronoun, which does not affect the "
    f"count of the nominative pronoun in W2-9. At 8:11 the witnesses differ in the order and form of the names. The WEB sentences at "
    f"8:3 and 8:6 run on into the next verse; both stay inside the row.")

# ---------------- W2-11  8:12-17 ----------------
row(((8, 12), (8, 17)),
    f"Onset near: {R(8,12,'Ἄρα οὖν, ἀδελφοί, ὀφειλέται ἐσμέν')} (EXTRACTED): double inferential particle, vocative, first person plural, "
    f"and a new term, debtors. Onset far: the third condition and its promise closed the previous unit at 8:11 (see W2-10). Onset seam "
    f"grade A. "
    f"Close near: the sonship argument rises by steps to a final pair, {R(8,17,'εἰ δὲ τέκνα, καὶ κληρονόμοι')}, "
    f"{R(8,17,'κληρονόμοι μὲν θεοῦ, συγκληρονόμοι δὲ χριστοῦ')}, {R(8,17,'εἴπερ συμπάσχομεν, ἵνα καὶ συνδοξασθῶμεν')} (EXTRACTED). The son "
    f"stem stands {hui_n} times ({hui_v}) and the child stem {tek_n} times ({tek_v}) in these six verses (MEASURED). Close far: "
    f"{R(8,18,'Λογίζομαι γὰρ ὅτι οὐκ ἄξια τὰ παθήματα τοῦ νῦν καιροῦ')} (EXTRACTED) is a first person singular judgment, and with "
    f"{R(8,19,'τῆς κτίσεως')} a new participant enters; the creation stem is absent from 5:1-8:17 ({kt_pre} tokens) and stands {kt_n} "
    f"times in 8:18-27 ({kt_v}) (MEASURED). Close seam grade B: 8:18 opens with a grounding particle and takes up the suffering and "
    f"glory of 8:17, so the far face leans back; the seam rests on the new participant and the change from sonship to waiting.",
    [f"{R(8,12,'Ἄρα οὖν, ἀδελφοί')} [WARRANT-onset:near] inferential particles with vocative",
     f"{R(8,11,'ζῳοποιήσει')} [WARRANT-onset:far] promise closing the previous unit",
     f"{R(8,17,'ἵνα καὶ συνδοξασθῶμεν')} [WARRANT-close:near] top of the heirs chain",
     f"{R(8,18,'Λογίζομαι γὰρ')} [WARRANT-close:far] first person singular judgment",
     f"{R(8,15,'Ἀββᾶ, ὁ πατήρ')} cry of adoption",
     f"{R(8,14,'οὗτοί εἰσιν υἱοὶ θεοῦ')} sonship statement",
     "web:Rom.8.12-Rom.8.17 debtors not to the flesh; sons, children and heirs"],
    f"Make 8:17 the first verse of the next unit, or cut at 8:13/8:14 so that 8:12-13 conclude the flesh and Spirit contrast and "
    f"8:14-17 stand alone as the sonship paragraph. Rejected (INFERRED): 8:17 opens by repeating the last noun of 8:16 "
    f"({R(8,16,'ὅτι ἐσμὲν τέκνα θεοῦ')}, then {R(8,17,'εἰ δὲ τέκνα')}; EXTRACTED) and WEB prints 8:16-17 as one sentence, so 8:17 cannot "
    f"leave 8:16. And {R(8,14,'Ὅσοι γὰρ πνεύματι θεοῦ ἄγονται')} grounds the promise of life in 8:13 with a grounding particle, while the "
    f"vocative and double particle at 8:12 are the stronger onset.",
    "Pauline argument: obligation, adoption and inheritance",
    "argument_step", P06, "high",
    f"Two received-spirit clauses set against each other at {R(8,15,'πνεῦμα δουλείας')} and {R(8,15,'πνεῦμα υἱοθεσίας')}; Aramaic address "
    f"with its Greek equivalent at 8:15. Compound verbs of sharing at 8:16-17 ({R(8,16,'συμμαρτυρεῖ')}, {R(8,17,'συμπάσχομεν')}). "
    f"Witness pair: at 8:14 SBLGNT has the order {S(8,14,'υἱοί εἰσιν θεοῦ')} inside critical signs against RP {R(8,14,'εἰσιν υἱοὶ θεοῦ')} "
    f"(EXTRACTED). The WEB sentence at 8:16 runs on into 8:17; both are inside the row.")

# ---------------- W2-12  8:18-27 ----------------
row(((8, 18), (8, 27)),
    f"Onset near: {R(8,18,'Λογίζομαι γὰρ ὅτι οὐκ ἄξια τὰ παθήματα τοῦ νῦν καιροῦ πρὸς τὴν μέλλουσαν δόξαν')} (EXTRACTED), a judgment in the "
    f"first person singular that sets present suffering against coming glory, followed by the entry of creation as a participant, "
    f"{R(8,19,'Ἡ γὰρ ἀποκαραδοκία τῆς κτίσεως')} (EXTRACTED; stem counts in W2-11, MEASURED). Onset far: the heirs chain reached its top "
    f"at 8:17 (see W2-11). Onset seam grade B. "
    f"Close near: three groanings are set in sequence by the text's own connectives. Creation: {R(8,22,'πᾶσα ἡ κτίσις συστενάζει')}; "
    f"we ourselves, added by {R(8,23,'Οὐ μόνον δέ, ἀλλὰ καὶ αὐτοὶ')} with {R(8,23,'ἐν ἑαυτοῖς στενάζομεν')}; and the Spirit, added by "
    f"{R(8,26,'Ὡσαύτως δὲ καὶ τὸ πνεῦμα')} with {R(8,26,'στεναγμοῖς ἀλαλήτοις')} (EXTRACTED). The groan stem stands at {sys_v} (compound) "
    f"and {sten_v} (simple) and nowhere else in the part (MEASURED). The adverb at 8:26 means 'in the same way' and needs the preceding "
    f"groanings to be understood, so 8:26-27 belong with 8:18-25 (INFERRED). The last sentence rests on the Spirit's intercession, "
    f"{R(8,27,'ὅτι κατὰ θεὸν ἐντυγχάνει ὑπὲρ ἁγίων')} (EXTRACTED). Close far: {R(8,28,'Οἴδαμεν δὲ ὅτι τοῖς ἀγαπῶσιν τὸν θεὸν')} "
    f"(EXTRACTED) opens on shared knowledge with an adversative particle and begins a chain of God's acts in which groaning and "
    f"waiting no longer appear. Close seam grade C: the same knowing verb stands inside this unit at 8:22 (verses with it in the "
    f"part: {eid_v}; MEASURED), so the verb is not a device, and the seam rests on the end of the groaning sequence and the change "
    f"of subject to God's purpose.",
    [f"{R(8,18,'Λογίζομαι γὰρ')} [WARRANT-onset:near] first person singular judgment on suffering and glory",
     f"{R(8,17,'συγκληρονόμοι δὲ χριστοῦ')} [WARRANT-onset:far] heirs chain closing the previous unit",
     f"{R(8,27,'ἐντυγχάνει ὑπὲρ ἁγίων')} [WARRANT-close:near] end of the third groaning, the Spirit's intercession",
     f"{R(8,28,'Οἴδαμεν δὲ')} [WARRANT-close:far] shared knowledge and a new chain about God's purpose",
     f"{R(8,26,'Ὡσαύτως δὲ καὶ')} adverb binding the third groaning to the first two",
     f"{R(8,25,'δι’ ὑπομονῆς ἀπεκδεχόμεθα')} waiting verb, also at 8:19 and 8:23",
     "web:Rom.8.18-Rom.8.27 creation, we ourselves and the Spirit groan; hope and waiting"],
    f"Cut at 8:25/8:26 into 8:18-25 (suffering, creation, hope) and 8:26-30 (the Spirit's help and God's purpose), which makes the "
    f"hope maxim of {R(8,25,'Εἰ δὲ ὃ οὐ βλέπομεν ἐλπίζομεν')} a close and follows the WEB paragraph mark at 8:26. A second rival keeps "
    f"8:18-30 as one row. The first is rejected (INFERRED) because the adverb of 8:26 and the groan stem tie 8:26-27 to what precedes "
    f"and nothing comparable ties them to 8:28. The second is rejected, with medium confidence, because 8:28-30 form a self-contained "
    f"chain with its own end-stop (see W2-13); it remains a reasonable reading that 8:28-30 are the ground of the hope of 8:18-27.",
    "Pauline argument: present suffering and future glory, three groanings",
    "argument_step", P06, "medium",
    f"Hope stem {elp_n} times at {elp_v} (MEASURED). Birth-pangs image at {R(8,22,'συνωδίνει')}. First-fruits image at "
    f"{R(8,23,'τὴν ἀπαρχὴν τοῦ πνεύματος')}. The WEB verse 8:20 ends without a stop ('in hope') and the sentence finishes in 8:21; both "
    f"are inside the row. Witness pair: at 8:26 RP reads {R(8,26,'ταῖς ἀσθενείαις ἡμῶν')} and adds {R(8,26,'ὑπὲρ ἡμῶν')} after the "
    f"intercession verb, where SBLGNT has the singular {S(8,26,'τῇ ἀσθενείᾳ')} inside critical signs and no such phrase; at 8:24 RP "
    f"{R(8,24,'τί καὶ ἐλπίζει')} against SBLGNT {S(8,24,'ἐλπίζει')} after a critical sign; 8:20 and 8:23 differ in spelling and word order "
    f"(EXTRACTED). The three groaning words are in both witnesses.")

# ---------------- W2-13  8:28-30 ----------------
row(((8, 28), (8, 30)),
    f"Onset near: {R(8,28,'Οἴδαμεν δὲ ὅτι τοῖς ἀγαπῶσιν τὸν θεὸν πάντα συνεργεῖ εἰς ἀγαθόν')} with the defining phrase "
    f"{R(8,28,'τοῖς κατὰ πρόθεσιν κλητοῖς οὖσιν')} (EXTRACTED). The subject is no longer the groaning of creation, believers and Spirit "
    f"but what God has done for those he called (INFERRED). Onset far: the Spirit's intercession closed the groaning sequence at 8:27 "
    f"(see W2-12). Onset seam grade C, for the reasons given there. "
    f"Close near: a chain in which each verb is repeated as the next link, {R(8,29,'οὓς προέγνω, καὶ προώρισεν')}, "
    f"{R(8,30,'οὓς δὲ προώρισεν, τούτους καὶ ἐκάλεσεν')}, {R(8,30,'καὶ οὓς ἐκάλεσεν, τούτους καὶ ἐδικαίωσεν')}, "
    f"{R(8,30,'οὓς δὲ ἐδικαίωσεν, τούτους καὶ ἐδόξασεν.')} (EXTRACTED); the relative pronoun that carries the chain stands {ous_n} times at "
    f"{ous_v} (MEASURED). The chain stops at its fifth verb and nothing is added. Close far: {R(8,31,'Τί οὖν ἐροῦμεν πρὸς ταῦτα;')} "
    f"(EXTRACTED), the question formula with a phrase pointing back to what has been said. Close seam grade A.",
    [f"{R(8,28,'Οἴδαμεν δὲ ὅτι')} [WARRANT-onset:near] shared knowledge about those called by purpose",
     f"{R(8,27,'ὁ δὲ ἐρευνῶν τὰς καρδίας')} [WARRANT-onset:far] last sentence of the groaning sequence",
     f"{R(8,30,'τούτους καὶ ἐδόξασεν')} [WARRANT-close:near] last link of the chain",
     f"{R(8,31,'Τί οὖν ἐροῦμεν πρὸς ταῦτα;')} [WARRANT-close:far] question formula pointing back",
     f"{R(8,29,'πρωτότοκον ἐν πολλοῖς ἀδελφοῖς')} purpose of the conforming",
     "web:Rom.8.28-Rom.8.30 all things work for good; foreknew, predestined, called, justified, glorified"],
    f"Join these three verses to 8:18-27 as the confident close of the suffering and glory unit (8:18-30): the glory of "
    f"{R(8,18,'τὴν μέλλουσαν δόξαν')} is answered by the last verb of 8:30, {R(8,30,'ἐδόξασεν')}, a real frame (EXTRACTED for the words, "
    f"INFERRED for the frame). Rejected, with medium confidence (INFERRED): the chain is a complete form in itself, the groaning and "
    f"waiting vocabulary of 8:18-27 does not enter it, and both of its faces are marked (shared-knowledge opening, question formula "
    f"after). The frame is noted here so that a reviewer can weigh the merge.",
    "Pauline argument: chain (sorites) of God's acts for the called",
    "argument_step", P06, "medium",
    f"Step-chain of five verbs at 8:29-30. RP begins 8:29 with a capital and a full stop before it, {R(8,29,'Ὅτι οὓς προέγνω')}; the "
    f"clause still gives the ground of 8:28 (INFERRED). Witness pair: at 8:28 SBLGNT prints a critical sign before the verb, "
    f"{S(8,28,'συνεργεῖ εἰς ἀγαθόν')}, and the verb is the same as RP {R(8,28,'συνεργεῖ εἰς ἀγαθόν')} (EXTRACTED). Three verses is short; "
    f"length is not a reason to merge or to keep apart.")

# ---------------- W2-14  8:31-39 ----------------
row(((8, 31), (8, 39)),
    f"Onset near: {R(8,31,'Τί οὖν ἐροῦμεν πρὸς ταῦτα;')} (EXTRACTED), the question formula, here not followed by a false inference and "
    f"its rejection (the rejection formula stands in this part only at {mg}; MEASURED) but by a run of challenges introduced by the "
    f"interrogative 'who', in verses {tis_v} (MEASURED): {R(8,31,'τίς καθ’ ἡμῶν;')}, {R(8,33,'Τίς ἐγκαλέσει κατὰ ἐκλεκτῶν θεοῦ;')}, "
    f"{R(8,34,'τίς ὁ κατακρίνων;')}, {R(8,35,'Τίς ἡμᾶς χωρίσει ἀπὸ τῆς ἀγάπης τοῦ χριστοῦ;')} (EXTRACTED). Onset far: the five-verb chain "
    f"stopped at 8:30 (see W2-13). Onset seam grade A. "
    f"Close near: the last challenge is answered by a scripture citation, {R(8,36,'Καθὼς γέγραπται ὅτι')}, a triumph statement, "
    f"{R(8,37,'Ἀλλ’ ἐν τούτοις πᾶσιν ὑπερνικῶμεν')}, and a persuasion sentence whose list of {oute_n} negated items "
    f"(verses {oute_v}; MEASURED) ends by repeating the separating verb of 8:35, {R(8,39,'δυνήσεται ἡμᾶς χωρίσαι ἀπὸ τῆς ἀγάπης τοῦ θεοῦ')}, "
    f"and on the title phrase {R(8,39,'τῆς ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν.')} (EXTRACTED). The same title phrase closes 5:21, 6:23 and "
    f"(in RP) 6:11 (EXTRACTED). Close far: {R(9,1,'Ἀλήθειαν λέγω ἐν χριστῷ, οὐ ψεύδομαι')} (EXTRACTED) begins without any connecting "
    f"particle, in the first person singular, with an oath-like assertion and a new subject. Close seam grade A.",
    [f"{R(8,31,'Τί οὖν ἐροῦμεν πρὸς ταῦτα;')} [WARRANT-onset:near] question formula pointing back",
     f"{R(8,30,'τούτους καὶ ἐδόξασεν')} [WARRANT-onset:far] end of the chain",
     f"{R(8,39,'ἐν χριστῷ Ἰησοῦ τῷ κυρίῳ ἡμῶν')} [WARRANT-close:near] title phrase after the returning verb of separation",
     f"{R(9,1,'Ἀλήθειαν λέγω ἐν χριστῷ')} [WARRANT-close:far] connective-free first person singular assertion",
     f"{R(8,36,'Ἕνεκέν σου θανατούμεθα ὅλην τὴν ἡμέραν')} citation kept whole with its formula and its question",
     f"{R(8,38,'Πέπεισμαι γὰρ ὅτι')} persuasion sentence running over 8:38-39",
     "web:Rom.8.31-Rom.8.39 if God is for us; who shall separate us from the love of Christ"],
    f"Cut at 8:34/8:35 into 8:31-34 (the court challenges: against us, accuse, condemn) and 8:35-39 (separation from love), where a "
    f"WEB paragraph mark stands. Rejected (INFERRED): the fourth challenge at 8:35 has the same form as the three before it and "
    f"continues one series; the series is the unit. A cut at 8:36/8:37 (another WEB paragraph mark) would separate the citation from "
    f"the answer that refers to it, {R(8,37,'ἐν τούτοις πᾶσιν')}, and a cut at 8:38/8:39 would fall inside one sentence in both the "
    f"Greek and WEB (EXTRACTED: WEB 8:38 ends on a comma).",
    "Pauline climax: challenges, citation and persuasion formula",
    "climax", P06, "high",
    f"Citation at 8:36 (Psalm 44:22 in the English numbering; the identification is the writer's and no LXX is staged, INFERRED) "
    f"introduced by the written-formula, the only one in this part. Witness pair at the quoted verse: RP "
    f"{R(8,36,'Ἕνεκέν σου')} and SBLGNT {S(8,36,'Ἕνεκεν σοῦ')} differ in accent only, the rest of the citation agreeing in wording "
    f"(EXTRACTED). List of seven hardships at 8:35 ({R(8,35,'ἢ μάχαιρα')} last). At 8:38 the witnesses order the list differently: RP "
    f"{R(8,38,'οὔτε δυνάμεις οὔτε ἐνεστῶτα οὔτε μέλλοντα')}, SBLGNT {S(8,38,'ἐνεστῶτα οὔτε μέλλοντα οὔτε δυνάμεις')} inside critical "
    f"signs (EXTRACTED); WEB follows the SBLGNT order. At 8:34 SBLGNT carries five critical signs and accents the condemning word as "
    f"{S(8,34,'κατακρινῶν')} against RP {R(8,34,'κατακρίνων')}. The creation stem returns once more at {R(8,39,'οὔτε τις κτίσις ἑτέρα')}.")

# ---- self-checks before writing ----
web = WIT["web"]
want = [k for k in sorted(web) if (5, 1) <= k <= (8, 39)]
got = []
for r in rows:
    m = re.match(r"Rom\.(\d+)\.(\d+)-Rom\.(\d+)\.(\d+)$", r["span"])
    a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
    got += [k for k in sorted(web) if a <= k <= b]
    last = web[b].strip()
    if not re.search(r"[.?!][”’\"')\s]*$", last):
        print("NON-TERMINAL END", r["decision_id"], r["span"], last[-30:])
if got != want: sys.exit("TILING FAILURE")
print(f"tiling ok: {len(got)} verses, {len(rows)} rows; sliced_quotes={NQ}")
with open(HERE / "W2.jsonl", "w", encoding="utf-8") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
for r in rows: print(r["decision_id"], r["span"])
