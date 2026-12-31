import json, re, sys, unicodedata
from pathlib import Path
D = Path('/home/user/logos-scripture-graph/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom')
nfc = lambda s: unicodedata.normalize('NFC', s)
def load(w):
    d = {}
    for l in (D / f'Rom_{w}.txt').read_text(encoding='utf-8').splitlines():
        r, _, t = l.partition('\t'); _, c, v = r.split('.'); d[(int(c), int(v))] = nfc(t)
    return d
RP, SBL, WEB = load('rp'), load('sbl'), load('web')
PUN = ' ,.;:··-'
QUOTES = []  # (witness,c,v,text)
def sl(wit, name, c, v, i, j):
    ws = wit[(c, v)].split(' ')
    if j is None: j = len(ws)
    q = ' '.join(ws[i:j]).strip(PUN)
    assert q and q in wit[(c, v)], (name, c, v, i, j)
    QUOTES.append((name, c, v, q))
    return q
def R(c, v, i, j=None, verb='reads'):
    return f"rp:Rom.{c}.{v} {verb} {sl(RP,'rp',c,v,i,j)}"
def S(c, v, i, j=None, verb='reads'):
    return f"sbl:Rom.{c}.{v} {verb} {sl(SBL,'sbl',c,v,i,j)}"
norm = lambda t: ''.join(ch for ch in unicodedata.normalize('NFD', re.sub(r'[^\w]|[ʼ’]', '', t).lower()) if not unicodedata.combining(ch))
KEYS = [k for k in sorted(RP) if 9 <= k[0] <= 11]
def census(c, v, i, j):
    """verses of RP 9-11 holding the word sequence sliced from c.v[i:j] (punctuation and case ignored)."""
    pat = [norm(x) for x in RP[(c, v)].split(' ')[i:j]]
    out = []
    for k in KEYS:
        ws = [norm(x) for x in RP[k].split(' ')]
        if any(ws[a:a+len(pat)] == pat for a in range(len(ws))): out.append(f"{k[0]}:{k[1]}")
    return out
def stemverses(c, v, i, n, lo, hi):
    st = norm(RP[(c, v)].split(' ')[i])[:n]
    return [f"{k[0]}:{k[1]}" for k in KEYS if lo <= k <= hi and any(norm(x).startswith(st) for x in RP[k].split(' '))]
SIGN = re.compile(r'[⸀⸁⸂⸃⸄⸅]')
def signs(a, b):
    return [f"{k[0]}.{k[1]}" for k in KEYS if a <= k <= b and k in SBL and SIGN.search(SBL[k])]
lst = lambda x: ', '.join(x)

c_ti = census(9,14,0,3); c_mg = census(9,14,8,10); c_ara = census(9,16,0,2); c_ereis = census(9,19,0,2)
c_lego = census(11,1,0,2); c_alla = census(10,18,0,2); c_tioun = census(11,7,0,2)
c_kathos = census(9,13,0,2)
gar2 = [f"{k[0]}:{k[1]}" for k in KEYS if (10,2) <= k <= (10,13) and norm(RP[k].split(' ')[1]) in (norm(RP[(10,2)].split(' ')[1]),)]
pos = sum(norm(x) == norm(RP[(10,14)].split(' ')[0]) for k in [(10,14),(10,15)] for x in RP[k].split(' '))
klad = stemverses(11,16,15,4,(11,11),(11,36)); riza = stemverses(11,16,11,3,(11,11),(11,36))
elai = stemverses(11,24,24,4,(11,11),(11,36))
tis = sum(norm(x) == norm(RP[(11,34)].split(' ')[0]) for k in [(11,34),(11,35)] for x in RP[k].split(' '))
assert c_ti == ['9:14','9:30'] and c_mg == ['9:14','11:1','11:11'] and c_ereis == ['9:19','11:19'] and c_lego == ['11:1','11:11'] and c_alla == ['10:18','10:19'], (c_ti,c_mg,c_ereis,c_lego,c_alla)
print('census', c_ara, c_tioun, c_kathos, gar2, pos, klad, riza, elai, tis, file=sys.stderr)

P = "P07 (Israel and the promise)"
CEN = "(MEASURED, word-sequence census over rp:Rom.9.1-Rom.11.36 by the W3 build script)"
rows = []
def row(span, rat, refs, rej, lit, unit, conf, dev, cont=False):
    (c1, v1), (c2, v2) = span
    sg = signs((c1, v1), (c2, v2))
    dev = dev + (" Critical-sign verses of the secondary inside the span, as bare locations (they support no seam; variant content UNAVAILABLE, no apparatus staged): " + lst(sg) + "." if sg else " No verse of the span carries a critical sign in the staged secondary (MEASURED, sign scan by the W3 build script).")
    dev += " Greek sliced from Robinson-Pierpont (primary); SBLGNT quoted only to disclose."
    rows.append({"decision_id": f"W3-{len(rows)+1}", "book": "Rom", "model_id": "M8_fable", "writer_part": "W3",
        "span": f"Rom.{c1}.{v1}-Rom.{c2}.{v2}", "boundary_rationale": rat, "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": rej, "literature_type_guess": lit, "unit_type": unit, "parent_collection": P,
        "confidence": conf, "device_notes": dev, "wj_or_red_letter_considered": False, "frontier_flag_considered": False,
        "non_authorizing": True, "language": "G", "continuation": cont})

# 1 ---------------------------------------------------------------- 9:1-5
row(((9,1),(9,5)),
 f"Onset near: {R(9,1,0,6)} (EXTRACTED), a first-person oath of truthfulness standing with no connective at its head (EXTRACTED: the verse-initial word is the object noun of the oath). Onset far: {R(8,39,-7,None,'ends')} (EXTRACTED), the full christological title closing the 'who shall separate us' confession, so the preceding unit has reached its own close before the oath begins (INFERRED). The speaker shifts from the first-person plural of 8:31-39 to the singular (INFERRED from the verb endings; no morphology layer is staged). Close near: {R(9,5,15,21,'ends')} (EXTRACTED), a blessing with Amen, one of the book's Amen closes named in the strategy census. Close far: {R(9,6,0,9)} (EXTRACTED), a denial that turns from the grief to a thesis about God's word (INFERRED). Inside: oath (9:1), its content of sorrow (9:2), the wish to be accursed for the kinsmen (9:3), and the list of Israel's privileges hung on those kinsmen by a relative chain that begins where {R(9,4,0,3)} (EXTRACTED) and runs on to the Amen (INFERRED: one period from 9:3 to 9:5). Seam grades: onset A (asyndetic oath formula after a closed confession); close A (blessing and Amen, then a denial formula).",
 ["web:Rom.9.1-Rom.9.5 oath, sorrow, wish, privileges of Israel, blessing",
  "rp:Rom.9.1 [WARRANT-onset:near] oath formula with no connective",
  "rp:Rom.8.39 [WARRANT-onset:far] christological title ends the preceding confession",
  "rp:Rom.9.5 [WARRANT-close:near] blessing and Amen",
  "rp:Rom.9.6 [WARRANT-close:far] denial formula opens the thesis on God's word"],
 f"Split 9:1-3 (oath and wish) from 9:4-5 (the privileges list and blessing), treating the list as a separate catalogue. Rejected: 9:4 opens on a relative pronoun whose antecedent is the kinsmen of 9:3 ({R(9,4,0,3)}, EXTRACTED; the dependence is INFERRED), and WEB runs 9:3 into 9:4 without a stop (EXTRACTED), so the cut would fall inside a clause chain. A merge with 9:6-13 is rejected on the Amen at 9:5 (EXTRACTED).",
 "Pauline lament with oath, intercessory wish and privilege catalogue, closed by a blessing", "lament", "high",
 "Oath formula; wish of self-anathema; six-member privilege list joined by repeated conjunctions; relative-pronoun chain; blessing with Amen. Whether the blessing of 9:5 is said of Christ or is an independent sentence of praise is a punctuation question on which the seam does not depend (INFERRED). The secondary orders the words of the wish differently at 9:3 (EXTRACTED: sbl sign pair there); no quotation in this row touches those words.")

# 2 ---------------------------------------------------------------- 9:6-13
row(((9,6),(9,13)),
 f"Onset near: {R(9,6,0,9)} (EXTRACTED), a denial that states the thesis the next verses defend: God's word has not failed, because not all from Israel are Israel. Onset far: the Amen of rp:Rom.9.5 (EXTRACTED) has closed the lament. Inside: first case, Abraham's seed counted through Isaac (9:7-9), where {R(9,9,0,5)} (EXTRACTED) repeats the 'word' noun of the thesis sentence (INFERRED link); second case, joined by a step-up formula where {R(9,10,0,6)} (EXTRACTED), Rebecca's twins and the oracle about the elder and the younger (9:10-12). Close near: {R(9,13,0,2)} (EXTRACTED) introduces the Jacob and Esau citation, and the unit ends on that citation with no inference drawn from it (INFERRED). Close far: {R(9,14,0,3)} (EXTRACTED) followed by a question and where {R(9,14,8,10)} (EXTRACTED); the question formula stands at {lst(c_ti)} and the rejection formula at {lst(c_mg)} in these chapters {CEN}. Seam grades: onset A (Amen behind, denial formula ahead); close A (citation close, then the question-and-rejection formula).",
 ["web:Rom.9.6-Rom.9.13 thesis, Isaac, Rebecca's twins, Jacob and Esau",
  "rp:Rom.9.6 [WARRANT-onset:near] denial formula and thesis",
  "rp:Rom.9.5 [WARRANT-onset:far] Amen",
  "rp:Rom.9.13 [WARRANT-close:near] citation formula and citation end the second case",
  "rp:Rom.9.14 [WARRANT-close:far] question formula with rejection formula",
  "rp:Rom.9.10 step-up formula joining the second case, cited for the split option"],
 f"Split at 9:9/9:10 into an Isaac row (9:6-9) and a Jacob row (9:10-13), since 9:10 opens with a step-up formula. Rejected: the formula adds a second example to the same thesis rather than starting a new claim (INFERRED); the thesis sentence of 9:6 is the only statement of what both cases prove, so 9:10-13 alone would be an example without its claim (INFERRED); and rp:Rom.9.10 ends on a dash with its sentence suspended into 9:11-12 (EXTRACTED), which shows the second case leaning on what precedes rather than standing as a fresh onset (INFERRED).",
 "Scriptural argument from the patriarchal narratives: thesis and two cases with citations", "argument_step", "high",
 f"Denial formula; four scripture citations (9:7, 9:9, 9:12, 9:13), the last with the 'as it is written' formula; step-up formula at 9:10; suspended sentence 9:10-12. The secondary prints a sign before the written-formula of 9:13 (EXTRACTED; content UNAVAILABLE); both texts have the formula's two words, and the close is argued from the formula and the citation's end. WEB 9:11 runs into 9:12 (EXTRACTED), inside the row. Verse-division difference: {R(9,11,-7,None,'ends')} (EXTRACTED), while {S(9,12,0,7,'begins')} (EXTRACTED), so the pair place the 'not of works' phrase in different verses; the row holds both verses and no seam is near.")

# 3 ---------------------------------------------------------------- 9:14-18
row(((9,14),(9,18)),
 f"Onset near: {R(9,14,0,3)} (EXTRACTED), then the question whether there is injustice with God, then where {R(9,14,8,10)} (EXTRACTED). Onset far: rp:Rom.9.13 ends on the Jacob and Esau citation (EXTRACTED), which the question takes up as an objection (INFERRED). Inside: two scripture proofs, each followed by an inference with the same particle pair. The word to Moses ({R(9,15,0,4)}, EXTRACTED) is followed where {R(9,16,0,5)} (EXTRACTED); the word to Pharaoh ({R(9,17,0,6)}, EXTRACTED) is followed where {R(9,18,0,9)} (EXTRACTED). The particle pair stands at {lst(c_ara)} and nowhere else in these chapters {CEN}. Close near: the second inference at 9:18 gathers both proofs, mercy and hardening, into one sentence (INFERRED). Close far: {R(9,19,0,3)} (EXTRACTED), an imagined second-person objector replacing the 'we' of 9:14 (INFERRED from the verb endings). Seam grades: onset A (question and rejection formulae); close B (summary inference, then a change of speaker frame).",
 ["web:Rom.9.14-Rom.9.18 question, rejection, Moses and Pharaoh proofs, two inferences",
  "rp:Rom.9.14 [WARRANT-onset:near] question formula and rejection formula",
  "rp:Rom.9.13 [WARRANT-onset:far] citation closes the preceding step",
  "rp:Rom.9.18 [WARRANT-close:near] second inference sums up mercy and hardening",
  "rp:Rom.9.19 [WARRANT-close:far] second-person objector formula"],
 f"Read 9:14-24 as one theodicy unit, since the objection of 9:19 arises directly from the hardening sentence of 9:18. Rejected: the speaker frame changes at 9:19 from a 'we' question to an imagined 'you' ({R(9,19,0,3)}, EXTRACTED), the form changes from paired scripture proofs to a potter comparison (INFERRED), and 9:18 is a completed inference, so these are two question-and-answer moves rather than one (INFERRED). The secondary orders two of the three quoted words at 9:19 differently (see W3-4); the rejection rests on the verb of address, which both texts print (EXTRACTED).",
 "Diatribe question with rejection, answered by two scripture proofs and their inferences", "diatribe_exchange", "high",
 f"Question formula; rejection formula; two citations with speech formulae; twice-used inferential particle pair. Pair disclosure for the quotation at 9:15: {S(9,15,0,4)} (EXTRACTED), the same four words in another order and one in another spelling, inside a sign pair; the quotation identifies the proof and carries no seam. Pair disclosure for the far-close quotation at 9:19: {S(9,19,0,3)} (EXTRACTED), the second and third words in the other order, inside a sign pair; the seam rests on the verb of address, which both texts print first.")

# 4 ---------------------------------------------------------------- 9:19-24
row(((9,19),(9,24)),
 f"Onset near: {R(9,19,0,3)} (EXTRACTED), an imagined interlocutor's objection in two questions; the same verb of address returns only at 11:19 in these chapters (verses {lst(c_ereis)}; {CEN}). Onset far: rp:Rom.9.18 is a completed inference (EXTRACTED: it opens on the inferential particle pair). Inside: the retort to the objector, where {R(9,20,0,3)} (EXTRACTED), with the question of the thing formed; the potter's right over the clay ({R(9,21,0,6)}, EXTRACTED); then one long conditional question from where {R(9,22,0,5)} (EXTRACTED) through the vessels of wrath and of mercy to 9:24. Close near: {R(9,24,0,12,'is the whole of the verse and')} (EXTRACTED) ends on the question mark of the primary (EXTRACTED), identifying the vessels of mercy as 'us' from Jews and Gentiles and completing the sentence begun at 9:22 (INFERRED). Close far: {R(9,25,0,6)} (EXTRACTED), the first of three introductory formulae of a prophetic citation chain. Seam grades: onset B (change of speaker frame with address formula); close C (the citations that follow prove the last clause of 9:24, so the seam divides a claim from its scripture proof; it is kept because the sentence is complete and the citation chain is a form of its own).",
 ["web:Rom.9.19-Rom.9.24 objection, retort, potter, vessels of wrath and mercy",
  "rp:Rom.9.19 [WARRANT-onset:near] second-person objector formula",
  "rp:Rom.9.18 [WARRANT-onset:far] completed inference",
  "rp:Rom.9.24 [WARRANT-close:near] question ends; 'us' from Jews and Gentiles",
  "rp:Rom.9.25 [WARRANT-close:far] first citation formula of the chain",
  "web:Rom.9.24 ends on a question mark (EXTRACTED)"],
 f"One row 9:19-29, keeping the claim of 9:24 with the citations that prove it, since 9:25 opens on a comparative particle that leans back on 9:24 ({R(9,25,0,2)}, EXTRACTED; the dependence is INFERRED). Not adopted: the primary punctuates 9:24 as a finished question and begins 9:25 with a capital (EXTRACTED), WEB ends 9:24 on a question mark (EXTRACTED), and 9:25-29 is a citation chain with three introductory formulae and its own Hosea-then-Isaiah order (EXTRACTED at 9:25, 9:27, 9:29), which the strategy asks to be kept whole as a unit. This is a close call and is reported as the writer's least secure seam in chapter 9.",
 "Diatribe exchange with an imagined objector: retort, potter comparison and an unfinished-condition question", "diatribe_exchange", "medium",
 f"Imagined interlocutor; vocative of the objector; potter and clay comparison; vessels of wrath and of mercy; a conditional question with no stated main clause (INFERRED). WEB 9:22 and 9:23 each run on into the next verse (EXTRACTED), inside the row. Pair disclosures: {S(9,19,0,3)} (EXTRACTED), the second and third words in the other order, inside a sign pair; {S(9,20,0,3)} (EXTRACTED), the vocative before the particle, inside a sign pair. Both seams rest on the verb of address and the vocative, which both texts print, not on the order.")

# 5 ---------------------------------------------------------------- 9:25-29
row(((9,25),(9,29)),
 f"Onset near: {R(9,25,0,6)} (EXTRACTED), a citation formula naming Hosea. Onset far: rp:Rom.9.24 ends its question on the call 'not only from Jews but also from Gentiles' (EXTRACTED), the two-part claim the chain then documents (INFERRED). Inside: two Hosea sayings on the not-my-people called sons of the living God (9:25-26, the second ending where {R(9,26,12,17)}, EXTRACTED); then {R(9,27,0,6)} (EXTRACTED) with the remnant saying (9:27-28); then {R(9,29,0,4)} (EXTRACTED) with the saying of the seed left over. Three named introductions in five verses (EXTRACTED). Close near: the chain ends inside the last citation, where {R(9,29,8,11)} (EXTRACTED); the 'seed' noun was the key term of the Isaac case at 9:7-8 (EXTRACTED: it stands in rp:Rom.9.7 and rp:Rom.9.8), so the citation rounds off the argument begun at 9:6 (INFERRED). Close far: {R(9,30,0,3)} (EXTRACTED), the question formula, standing at {lst(c_ti)} in these chapters {CEN}. Seam grades: onset C (a proof attached to the preceding claim; see W3-4); close A (end of a citation chain, then the question formula).",
 ["web:Rom.9.25-Rom.9.29 Hosea twice, Isaiah twice",
  "rp:Rom.9.25 [WARRANT-onset:near] citation formula naming Hosea",
  "rp:Rom.9.24 [WARRANT-onset:far] the claim the chain proves",
  "rp:Rom.9.29 [WARRANT-close:near] last citation ends on the seed left over",
  "rp:Rom.9.30 [WARRANT-close:far] question formula",
  "rp:Rom.9.27 second introduction, cited for the split option"],
 f"Split the chain at 9:26/9:27 into a Hosea pair on the calling of Gentiles and an Isaiah pair on Israel's remnant, since {R(9,27,0,6)} (EXTRACTED) changes prophet and subject. Rejected: the two halves answer the two members of one clause in 9:24 (INFERRED), the strategy lists 9:25-29 among the chains that must not be split, and neither half has a close of its own before 9:29 (INFERRED).",
 "Chain of prophetic citations (Hosea, Isaiah) with named introductions", "scriptural_catena", "medium",
 f"Four citations under three named introductions; catchword 'call' joining 9:24 to 9:25-26 (INFERRED); remnant and seed vocabulary. WEB 9:27 runs on into 9:28 (EXTRACTED), inside the row. Pair disclosure: the Isaiah citation is shorter in the secondary, where {S(9,28,0,4)} (EXTRACTED) is followed after a sign by the closing clause, against the longer {R(9,28,0,7)} (EXTRACTED) of the primary; no seam argument uses 9:28. The remnant noun at 9:27 stands after a sign in the secondary and is not quoted here.")

# 6 ---------------------------------------------------------------- 9:30-33
row(((9,30),(9,33)),
 f"Onset near: {R(9,30,0,3)} (EXTRACTED). Unlike 9:14, no rejection formula follows; the question is answered by a statement (INFERRED: the next word is read as opening a content clause). Onset far: rp:Rom.9.29 ends the citation chain (EXTRACTED). Inside: an antithesis of Gentiles and Israel, where {R(9,30,4,9)} (EXTRACTED) is set against where {R(9,31,0,5)} (EXTRACTED); a second short question ({R(9,32,0,2)}, EXTRACTED) answered by faith against works and the stumbling stone. Close near: {R(9,33,0,6)} (EXTRACTED), the stone citation introduced by the written-formula, ending on the promise to the one who believes. Close far: {R(10,1,0,7)} (EXTRACTED), a vocative of the brothers followed by Paul's own wish and prayer; the speaker turns from 'we' to 'my' (EXTRACTED in WEB 10:1; INFERRED for the Greek possessive). Seam grades: onset A (question formula after a citation chain); close B (citation close, then vocative and a turn to first-person intercession).",
 ["web:Rom.9.30-Rom.9.33 Gentiles attained, Israel did not; the stumbling stone",
  "rp:Rom.9.30 [WARRANT-onset:near] question formula",
  "rp:Rom.9.29 [WARRANT-onset:far] end of the citation chain",
  "rp:Rom.9.33 [WARRANT-close:near] written-formula and stone citation",
  "rp:Rom.10.1 [WARRANT-close:far] vocative and first-person prayer",
  "rp:Rom.10.11 the last line of the stone citation returns, cited for the merge option"],
 f"Run the row on to 10:4 (or to 10:13), since the righteousness vocabulary continues through 10:3-6 and the last line of the stone citation returns at 10:11 ({R(10,11,4,7)}, EXTRACTED). Rejected at row level: the vocative at 10:1 and the turn to a first-person prayer mark a new onset (EXTRACTED), and 9:33 ends on a completed citation (EXTRACTED). The returning citation shows that 9:30-10:21 holds together as a sub-section of the parent (INFERRED), which the parent code records; it does not make one row of it.",
 "Summary question and antithesis with a composite stone citation", "argument_step", "high",
 f"Question formula; pursuit and attainment imagery; second short question; stone citation. WEB 9:30, 9:31 and 9:32 each run into the next verse (EXTRACTED), inside the row. Pair disclosures: at 9:33 the primary has an 'everyone' word that the secondary lacks, {R(9,33,11,15)} (EXTRACTED) against {S(9,33,11,14)} (EXTRACTED, a sign standing before the first word); the close is argued from the formula and the end of the citation, not from that word. At 9:31 the primary repeats the genitive after the second 'law' and at 9:32 it has 'of law' after 'works'; the secondary has signs at both places and the quotations here stop before them.")

# 7 ---------------------------------------------------------------- 10:1-4
row(((10,1),(10,4)),
 f"Onset near: {R(10,1,0,7)} (EXTRACTED), the vocative of the brothers with Paul's wish and prayer for Israel's salvation. Onset far: rp:Rom.9.33 ends on the stone citation (EXTRACTED). Inside: testimony to their zeal ({R(10,2,0,3)}, EXTRACTED); the ground, their ignorance of God's righteousness and the attempt to set up their own (10:3). Close near: {R(10,4,0,9)} (EXTRACTED), a short thesis sentence with no finite verb (the writer's reading, INFERRED) that names Christ, the law and 'everyone who believes'; it states the claim the following scripture exposition supports (INFERRED). Close far: {R(10,5,0,3)} (EXTRACTED), a named scripture writer introduces the first of two contrasted voices; the third-person plural 'they' of 10:1-3 does not appear again until 10:14 (INFERRED from WEB and the verb endings). Seam grades: onset B (vocative and first-person prayer after a citation close); close C (the next verse is joined by an explanatory particle, so the seam is one of form and reference, not of syntax).",
 ["web:Rom.10.1-Rom.10.4 prayer for Israel, zeal without knowledge, Christ and the law",
  "rp:Rom.10.1 [WARRANT-onset:near] vocative and first-person prayer",
  "rp:Rom.9.33 [WARRANT-onset:far] citation close",
  "rp:Rom.10.4 [WARRANT-close:near] thesis sentence on Christ, law and everyone who believes",
  "rp:Rom.10.5 [WARRANT-close:far] named scripture writer opens the exposition"],
 f"One row 10:1-13. The explanatory particle stands as second word at {lst(gar2)} (MEASURED, second-word scan of rp:Rom.10.2-Rom.10.13 by the W3 build script), and the verses between, 10:6-9, carry on one sequence of citation and gloss joined by contrast and content particles (INFERRED), so nothing from 10:2 to 10:13 opens without a link backward. Not adopted: 10:1-4 is Paul's own testimony about 'them' and ends on a thesis sentence (EXTRACTED), while 10:5-13 is an exposition of scripture voices addressed to a singular 'you' inside the citations (EXTRACTED in WEB 10:6-9), a different form with its own close at 10:13 (INFERRED). The seam is graded C and reported as one of the writer's least secure.",
 "Apostolic testimony and prayer for Israel ending in a christological thesis", "argument_step", "medium",
 "Vocative; wish and prayer; testimony formula; antithesis of God's righteousness and their own; thesis sentence. The secondary has two signs at 10:1, both after the words quoted (the second where the primary names Israel and the secondary has a pronoun), and one at 10:3, a verse not quoted here (EXTRACTED).")

# 8 ---------------------------------------------------------------- 10:5-13
row(((10,5),(10,13)),
 f"Onset near: {R(10,5,0,3)} (EXTRACTED), Moses on the righteousness from the law, set against a second, personified voice where {R(10,6,0,7)} (EXTRACTED). Onset far: rp:Rom.10.4 is the thesis sentence these voices support (INFERRED). Inside: the Deuteronomy sayings with three explanatory glosses (10:6, 10:7, 10:8), the third where {R(10,8,17,25)} (EXTRACTED); the confession of mouth and heart (10:9-10); the scripture proof of 10:11; the denial of distinction where {R(10,12,0,8)} (EXTRACTED). Close near: {R(10,13,0,9,'is the whole verse:')} (EXTRACTED), a citation promising salvation to everyone who calls; rp:Rom.10.11 and rp:Rom.10.13 both open their citations on the same 'everyone' word (EXTRACTED), which answers the 'everyone who believes' of 10:4 (INFERRED). Close far: {R(10,14,0,2)} (EXTRACTED) opens a chain of four questions; the form changes from exposition to question chain although the calling verb is carried over as a catchword (INFERRED). Seam grades: onset C (see W3-7); close B (citation close and change of form, weakened by the catchword).",
 ["web:Rom.10.5-Rom.10.13 two righteousnesses, the near word, confession, no distinction",
  "rp:Rom.10.5 [WARRANT-onset:near] named scripture writer",
  "rp:Rom.10.4 [WARRANT-onset:far] thesis sentence",
  "rp:Rom.10.13 [WARRANT-close:near] citation on everyone who calls",
  "rp:Rom.10.14 [WARRANT-close:far] first of four how-questions",
  "rp:Rom.10.11 scripture formula, cited for the split option"],
 f"Split at 10:10/10:11 into the exposition of the near word (10:5-10) and a universality paragraph (10:11-13), since 10:11 brings a fresh scripture formula. Rejected: 10:11 is joined to 10:10 by the explanatory particle and proves its two clauses (INFERRED), the mouth-and-heart pair of 10:8-10 is completed by the calling of 10:12-13 (INFERRED), and neither half closes before the citation of 10:13 (EXTRACTED). The second rival, running on through 10:15 on the calling catchword, is set aside because the question chain there is a different form with its own inferential close at 10:17 (EXTRACTED).",
 "Scripture exposition contrasting two voices of righteousness, with glosses, confession formula and citations", "scriptural_exposition", "medium",
 "Named and personified speakers; three 'that is' glosses on the cited words; chiastic mouth and heart (10:9-10, INFERRED); two citations opening on the same 'everyone' word; denial of distinction between Jew and Greek. WEB 10:6 runs into 10:7 and 10:8 into 10:9 (EXTRACTED), inside the row. The secondary words the Moses citation of 10:5 differently, with a sign pair and three single signs after the three words quoted here, and has signs in 10:9; no quotation in this row reaches them.")

# 9 ---------------------------------------------------------------- 10:14-17
row(((10,14),(10,17)),
 f"Onset near: {R(10,14,0,2)} (EXTRACTED), the first of four questions each opening on the same interrogative, which stands {pos} times in 10:14-15 (MEASURED, token count over rp:Rom.10.14-Rom.10.15 by the W3 build script). The questions climb backward step by step from calling to believing, hearing, preaching and sending (EXTRACTED in WEB 10:14-15). Onset far: rp:Rom.10.13 ends on a citation (EXTRACTED). Inside: the citation of the beautiful feet (10:15); the counter-statement where {R(10,16,0,6)} (EXTRACTED) with Isaiah's complaint. Close near: {R(10,17,0,5)} (EXTRACTED), an inference that gathers the chain into faith from hearing; the same inferential particle closed the two proofs of 9:16 and 9:18 (EXTRACTED). Close far: {R(10,18,0,5)} (EXTRACTED), the first of two parallel first-person questions, which stand at {lst(c_alla)} and nowhere else in these chapters {CEN}. Seam grades: onset B (form change to a question chain); close B (inference close, then a paired question formula).",
 ["web:Rom.10.14-Rom.10.17 how shall they call, believe, hear, preach; faith from hearing",
  "rp:Rom.10.14 [WARRANT-onset:near] first of four how-questions",
  "rp:Rom.10.13 [WARRANT-onset:far] citation close",
  "rp:Rom.10.17 [WARRANT-close:near] inference summing up the chain",
  "rp:Rom.10.18 [WARRANT-close:far] first of two paired first-person questions"],
 f"One row 10:14-21, since the hearing of 10:18 takes up the hearing of 10:17 and the whole answers whether Israel had the chance to believe. Rejected: 10:17 is a completed inference (EXTRACTED), the paired first-person question formula of 10:18 and 10:19 opens a new form (EXTRACTED), and the citation chain 10:18-21 is listed in the strategy as a unit to be kept whole. A seam at 10:15/10:16 on the adversative of 10:16 is rejected because the inference of 10:17 draws on both the chain and Isaiah's 'report' (INFERRED).",
 "Step-ladder chain of rhetorical questions with two citations and a summary inference", "question_chain", "medium",
 f"Four-step question ladder; written-formula citation; adversative statement with Isaiah citation; inferential summary. Pair disclosure: the inference ends where {R(10,17,8,11)} (EXTRACTED), against {S(10,17,8,11)} (EXTRACTED, a sign before the last word, which differs); the close rests on the inferential particle and the first clause, which the pair share. The four verbs of the questions carry signs in the secondary and are not quoted; the secondary's citation at 10:15 is shorter.")

# 10 --------------------------------------------------------------- 10:18-21
row(((10,18),(10,21)),
 f"Onset near: {R(10,18,0,5)} (EXTRACTED), a first-person question answered at once by a psalm line without a formula; the second question begins where {R(10,19,0,2)} (EXTRACTED). Onset far: rp:Rom.10.17 is an inference that closes the question ladder (EXTRACTED). Inside: three introductions in sequence, {R(10,19,6,9)} (EXTRACTED), then {R(10,20,0,5)} (EXTRACTED), then {R(10,21,0,5)} (EXTRACTED): Moses on jealousy by a non-nation, Isaiah on those who did not seek, Isaiah on Israel. Close near: the chain ends inside the last citation on a people where {R(10,21,13,17)} (EXTRACTED), with no comment added (EXTRACTED). Close far: {R(11,1,0,9)} (EXTRACTED) and then where {R(11,1,9,11)} (EXTRACTED). The verb of saying now carries an inferential particle instead of the adversative, the formula stands at {lst(c_lego)} in these chapters {CEN}, and the subject of the question changes from what Israel heard and knew to what God has done with his people (INFERRED). Seam grades: onset B (paired question formula after an inference); close A (end of a citation chain, then question and rejection formulae; this is the strategy's hard seam 10:21/11:1 and both faces are evidenced).",
 ["web:Rom.10.18-Rom.10.21 did they not hear, did Israel not know; psalm, Moses, Isaiah twice",
  "rp:Rom.10.18 [WARRANT-onset:near] first-person question formula",
  "rp:Rom.10.17 [WARRANT-onset:far] inference close",
  "rp:Rom.10.21 [WARRANT-close:near] last citation ends the chain without comment",
  "rp:Rom.11.1 [WARRANT-close:far] inferential question formula and rejection formula",
  "rp:Rom.10.19 second question and first named introduction"],
 f"Read 10:18-11:6 (or to 11:10) as one series of three 'I say' questions, 10:18, 10:19 and 11:1, each denied from scripture. Rejected: the first two share the adversative and the same negative question shape (EXTRACTED), while 11:1 changes the particle, adds the rejection formula, and asks about God's act rather than Israel's hearing ({R(11,1,0,9)}, EXTRACTED; the contrast is INFERRED); the same inferential formula opens 11:11 (EXTRACTED), so in chapter 11 it works as an opener of steps, not as a third member of the 10:18-19 pair (INFERRED). Splitting 10:18 from 10:19-21 would break the pair and the chain.",
 "Two objections answered by a chain of citations (Psalm, Moses, Isaiah, Isaiah)", "scriptural_catena", "high",
 f"Paired first-person questions; four citations, three with named speakers; order Law then Prophets (INFERRED); jealousy motif that returns at 11:11 and 11:14 (EXTRACTED there). Pair disclosure: after the two words quoted from 10:19 the secondary orders the question differently, {S(10,19,2,6)} (EXTRACTED, inside a sign pair), against {R(10,19,2,6)} (EXTRACTED); the seam rests on the formula, not the order.")

# 11 --------------------------------------------------------------- 11:1-6
row(((11,1),(11,6)),
 f"Onset near: {R(11,1,0,9)} (EXTRACTED), then where {R(11,1,9,11)} (EXTRACTED); the rejection formula stands at {lst(c_mg)} in these chapters {CEN}. Onset far: rp:Rom.10.21 ends the citation chain on the disobedient people (EXTRACTED), which prompts the question (INFERRED). Inside: Paul himself as an Israelite (11:1); the denial restated in the question's own words (11:2); the Elijah scripture introduced where {R(11,2,9,18)} (EXTRACTED), with the prophet's complaint (11:3) and the divine answer introduced where {R(11,4,0,6)} (EXTRACTED). Close near: {R(11,5,0,12,'is the whole verse:')} (EXTRACTED), the application of the Elijah example to the present as a remnant by grace, with the grace-not-works corollary where {R(11,6,0,6)} (EXTRACTED). Close far: {R(11,7,0,2)} (EXTRACTED), a fresh short question, followed by a three-way division of Israel, the chosen and the rest (EXTRACTED in WEB 11:7). Seam grades: onset A (question and rejection formulae after a citation chain); close B (application and corollary, then a short question formula).",
 ["web:Rom.11.1-Rom.11.6 has God rejected his people; Elijah; the remnant by grace",
  "rp:Rom.11.1 [WARRANT-onset:near] inferential question formula and rejection formula",
  "rp:Rom.10.21 [WARRANT-onset:far] end of the citation chain",
  "rp:Rom.11.5 [WARRANT-close:near] application of the Elijah example",
  "rp:Rom.11.7 [WARRANT-close:far] short question formula"],
 f"One row 11:1-10, remnant and hardened rest together, since 11:7 draws the result of 11:1-6 and the next inferential question formula does not come until 11:11. Rejected: 11:5 already draws the conclusion of the Elijah example with its own 'so then' opening (EXTRACTED), {R(11,7,0,2)} (EXTRACTED) is a new question, and 11:7-10 turns to 'the rest' and proves their hardening by a citation chain with its own formulae (EXTRACTED at 11:8 and 11:9), a different step with different evidence (INFERRED).",
 "Diatribe question with rejection, personal and scriptural proof (Elijah), and application", "diatribe_exchange", "medium",
 f"Question and rejection formulae; self-reference as evidence; 'do you not know' appeal; scripture dialogue of complaint and oracle; remnant; grace and works antithesis. WEB 11:2 ends on a colon that runs into 11:3 (EXTRACTED), inside the row. Pair disclosure: the primary has a second antithesis at the end of 11:6, where {R(11,6,12,25,'continues')} (EXTRACTED); the staged secondary ends the verse before those words, with a sign on its last word (EXTRACTED). The close is argued from 11:5 and the first clause of 11:6, which the pair share.")

# 12 --------------------------------------------------------------- 11:7-10
row(((11,7),(11,10)),
 f"Onset near: {R(11,7,0,2)} (EXTRACTED), a short question (its two words stand at {lst(c_tioun)} in these chapters, the longer form of the question included; {CEN}) answered by a three-part statement that ends where {R(11,7,12,16)} (EXTRACTED). Onset far: rp:Rom.11.6 completes the grace corollary (EXTRACTED). Inside: the statement runs straight into its proof. The primary ends 11:7 on a raised point and {R(11,8,0,2,'begins in lower case:')} (EXTRACTED), so the hardening claim and the first citation are one sentence in the primary, although WEB sets a full stop at 11:7 (EXTRACTED), a translation choice that licenses nothing. A second citation follows where {R(11,9,0,3)} (EXTRACTED). Close near: the chain ends inside David's words, where {R(11,10,11,14)} (EXTRACTED), with no comment added. Close far: {R(11,11,0,6)} (EXTRACTED) and then where {R(11,11,6,8)} (EXTRACTED), the same question-and-rejection pair that opened 11:1. Seam grades: onset B (short question formula after a completed corollary); close A (end of a citation chain, then question and rejection formulae).",
 ["web:Rom.11.7-Rom.11.10 Israel, the chosen and the rest; the spirit of stupor; David's table",
  "rp:Rom.11.7 [WARRANT-onset:near] short question formula and three-part statement",
  "rp:Rom.11.6 [WARRANT-onset:far] completed corollary",
  "rp:Rom.11.10 [WARRANT-close:near] last citation ends the chain without comment",
  "rp:Rom.11.11 [WARRANT-close:far] inferential question formula and rejection formula",
  "rp:Rom.11.8 written-formula in lower case after a raised point at 11:7"],
 f"Make the citation chain 11:8-10 its own row and leave 11:7 as the conclusion of 11:1-6. Rejected: in the primary 11:7 does not end a sentence; it stops on a raised point and the written-formula of 11:8 follows in lower case (EXTRACTED), so the cut would fall inside a Greek sentence, and the citations prove precisely the last clause of 11:7 (INFERRED). The secondary prints a sign before that formula (EXTRACTED; content UNAVAILABLE); the rejection rests on the punctuation and case of the primary and on the formula both texts have.",
 "Summary statement on Israel, the elect and the hardened rest, proved by a chain of citations", "scriptural_catena", "medium",
 "Short question formula; three-way division; written-formula; a composite citation (11:8) and a psalm citation under David's name (11:9-10); eyes that do not see as the shared image of both citations (EXTRACTED in WEB). WEB 11:9 runs into 11:10 (EXTRACTED), inside the row.")

# 13 --------------------------------------------------------------- 11:11-15
row(((11,11),(11,15)),
 f"Onset near: {R(11,11,0,6)} (EXTRACTED), then where {R(11,11,6,8)} (EXTRACTED); the question formula stands at {lst(c_lego)} in these chapters {CEN}. Onset far: rp:Rom.11.10 ends the citation chain (EXTRACTED). Inside: the answer, salvation to the Gentiles in order to make Israel jealous, where {R(11,11,16,20,'ends')} (EXTRACTED); a first how-much-more question ending where {R(11,12,13,18)} (EXTRACTED); the turn to the Gentile hearers, where rp:Rom.11.13 has {sl(RP,'rp',11,13,2,5)} (EXTRACTED); Paul's ministry aimed at the same jealousy, where {R(11,14,0,6)} (EXTRACTED) repeats the verb of 11:11 (EXTRACTED). Close near: 11:15 is a second question built like 11:12, a condition on their loss followed by a question about their restoration, ending where {R(11,15,10,15)} (EXTRACTED); the two parallel questions frame the step (INFERRED). Close far: {R(11,16,0,8)} (EXTRACTED), a pair of maxims that bring in new images, the second of them root and branches, which the following verses develop (INFERRED). Seam grades: onset A (question and rejection formulae after a citation chain); close C (a parallel question closes the step, but 11:16 is a hinge that can be read with either side).",
 ["web:Rom.11.11-Rom.11.15 stumbling not falling; jealousy; how much more their fullness",
  "rp:Rom.11.11 [WARRANT-onset:near] inferential question formula and rejection formula",
  "rp:Rom.11.10 [WARRANT-onset:far] end of the citation chain",
  "rp:Rom.11.15 [WARRANT-close:near] second how-much-more question, parallel to 11:12",
  "rp:Rom.11.16 [WARRANT-close:far] maxims introducing root and branches",
  "rp:Rom.11.13 address to the Gentile hearers, cited for the split option"],
 f"Close the row at 11:16 instead, taking the first-fruit and root maxims as the ground of the hope voiced in 11:15, with the olive tree starting at 11:17 where the singular 'you' begins. Not adopted: the branch word of 11:16 returns at {lst(klad[1:])} and the root word of 11:16 at {lst(riza[1:])} (MEASURED, stem scan of rp:Rom.11.11-Rom.11.36 by the W3 build script; neither stem occurs in 11:11-15), and 11:17 speaks of 'some of the branches' as already known (EXTRACTED; the anaphora is INFERRED), so 11:16 supplies the image that 11:17-24 works out. This is the writer's least secure seam in chapter 11: the first maxim of 11:16 (first-fruit and lump) is not olive imagery, and a reader may fairly keep the verse with 11:11-15. A second rival, a seam at 11:12/11:13 on the address to the Gentiles, is rejected because 11:14 repeats the jealousy verb of 11:11 and 11:15 repeats the form of 11:12 (EXTRACTED), so the address stands inside the step; the connective at the head of 11:13 differs between the pair and is not used for this rejection.",
 "Diatribe question with rejection, answered by a purpose statement and two how-much-more questions", "argument_step", "medium",
 "Question and rejection formulae; jealousy motif from the Moses citation of 10:19; two lesser-to-greater questions; direct address to Gentile hearers; Paul's ministry as instrument. WEB 11:13 runs into 11:14 (EXTRACTED), inside the row. At 11:13 the secondary has signs on the connective of the address and on a particle after the next clause's opening; the three words quoted from 11:13 stand between them and are the same in both texts (EXTRACTED). The secondary spells the 'acceptance' noun of 11:15 differently, outside the quotation.")

# 14 --------------------------------------------------------------- 11:16-24
row(((11,16),(11,24)),
 f"Onset near: {R(11,16,0,8)} (EXTRACTED) and then {R(11,16,9,16,'continues')} (EXTRACTED), two verbless maxims; the second supplies root and branches. Onset far: rp:Rom.11.15 ends on a question that completes the parallel with 11:12 (EXTRACTED). Inside: the image is applied where {R(11,17,0,6)} (EXTRACTED) and the hearer becomes a single wild-olive shoot, where {R(11,17,6,10,'continues')} (EXTRACTED); the branch stem stands in {lst(klad)}, the root stem in {lst(riza)} and the olive-tree noun in {lst(elai)} (MEASURED, stem scan of rp:Rom.11.11-Rom.11.36 by the W3 build script). A prohibition of boasting follows (11:18); an imagined reply where {R(11,19,0,2)} (EXTRACTED), the same device as 9:19 (verses {lst(c_ereis)}; {CEN}); a warning (11:20-21); an inference where {R(11,22,0,6)} (EXTRACTED); and the regrafting of the natural branches (11:23-24). Close near: a how-much-more question ends the image on its last olive word, where {R(11,24,21,25,'ends')} (EXTRACTED). Close far: {R(11,25,0,9)} (EXTRACTED), a disclosure formula with the vocative of the brothers; the address returns from the singular 'you' of 11:17-24 to the plural (EXTRACTED in the pronoun of the formula; INFERRED as a change of addressee frame). Seam grades: onset C (hinge verse; see W3-13); close B (end of the image and return to plural address with a disclosure formula, the next verse being joined by an explanatory particle).",
 ["web:Rom.11.16-Rom.11.24 first-fruit and root; the olive tree; grafting and regrafting",
  "rp:Rom.11.16 [WARRANT-onset:near] maxims supplying root and branches",
  "rp:Rom.11.15 [WARRANT-onset:far] closing how-much-more question",
  "rp:Rom.11.24 [WARRANT-close:near] how-much-more question on the last olive word",
  "rp:Rom.11.25 [WARRANT-close:far] disclosure formula with vocative, plural address",
  "rp:Rom.11.17 the image applied to a singular hearer",
  "rp:Rom.11.22 inference inside the image, cited for the split option"],
 f"Begin the row at 11:17, where the singular address starts, and leave 11:16 with 11:11-15 (weighed in W3-13 and not adopted on the MEASURED return of the root and branch words). Second rival: split at 11:21/11:22 into warning (11:16-21) and prospect (11:22-24), since {R(11,22,0,6)} (EXTRACTED) draws an inference. Rejected: the same image and the same singular hearer run through both halves (EXTRACTED: the olive noun stands in 11:17 and 11:24), the inference of 11:22 is drawn inside the image, and the regrafting of 11:23-24 is the point the image exists to make (INFERRED).",
 "Extended horticultural image applied to a singular Gentile hearer, with imagined objection, warning and prospect", "allegory", "medium",
 "First-fruit and lump; root and branches; wild and cultivated olive; grafting contrary to nature; imagined interlocutor; prohibition and warning; kindness and severity antithesis; lesser-to-greater close. WEB 11:17 runs into 11:18 and 11:20 into 11:21 (EXTRACTED), inside the row. The secondary has signs at 11:17 (after the words quoted), 11:20, 11:21, 11:22 (after the words quoted) and 11:23; none of the quotations here reaches a sign (MEASURED, pair check by the W3 build script).")

# 15 --------------------------------------------------------------- 11:25-32
row(((11,25),(11,32)),
 f"Onset near: {R(11,25,0,9)} (EXTRACTED), the disclosure formula of the strategy census with the vocative of the brothers and the announcement of a mystery. Onset far: rp:Rom.11.24 ends the olive image on a question (EXTRACTED). Inside: the content of the mystery, a hardening in part until the fullness of the Gentiles, and then {R(11,26,0,5)} (EXTRACTED), proved by a written-formula citation (11:26-27); an antithesis where {R(11,28,0,7)} (EXTRACTED) with its ground in the irrevocable calling (11:29); a just-as and so-also comparison of 'you' and 'they' in disobedience and mercy (11:30-31). Close near: {R(11,32,0,12,'is the whole verse:')} (EXTRACTED), a summary in which 'all' stands twice and disobedience and mercy, the two terms of 11:30-31, are both assigned to God's act (INFERRED). Close far: {R(11,33,0,8)} (EXTRACTED), an exclamation with no connective and no finite verb (the writer's reading, INFERRED); argument gives way to praise. Seam grades: onset B (disclosure formula and vocative, tied back by an explanatory particle); close A (universal summary, then asyndetic exclamation; this is the strategy's hard seam 11:32/11:33 and both faces are evidenced).",
 ["web:Rom.11.25-Rom.11.32 the mystery; all Israel; the Deliverer; mercy on all",
  "rp:Rom.11.25 [WARRANT-onset:near] disclosure formula with vocative",
  "rp:Rom.11.24 [WARRANT-onset:far] end of the olive image",
  "rp:Rom.11.32 [WARRANT-close:near] universal summary with doubled 'all'",
  "rp:Rom.11.33 [WARRANT-close:far] asyndetic exclamation of praise",
  "rp:Rom.11.28 antithesis without a connective, cited for the split option"],
 f"Split at 11:27/11:28 into the mystery with its citation (11:25-27) and a summary on election and mercy (11:28-32), since the citation ends at 11:27 and 11:28 opens without a connective (EXTRACTED). Rejected: 11:28 has no expressed subject ({R(11,28,0,7)}, EXTRACTED), so its 'they' is carried by the pronouns of the citation in 11:27 (INFERRED), and 11:28-32 gives the grounds of the 'all Israel' sentence in a run of explanatory clauses ending at 11:32 (INFERRED); the split would leave the mystery without its reasons.",
 "Disclosure of a mystery with scripture proof and a summary of disobedience and mercy", "mystery_disclosure", "high",
 "Disclosure formula; vocative; mystery; written-formula with a composite Isaiah citation; enemies and beloved antithesis; comparison of 'you' and 'they'; universal summary. WEB 11:25 runs into 11:26, 11:26 into 11:27 and 11:30 into 11:31 (EXTRACTED), inside the row. The secondary has signs at 11:25 and 11:26 after the words quoted from each, and at 11:30 and 11:31, which are not quoted.")

# 16 --------------------------------------------------------------- 11:33-36
row(((11,33),(11,36)),
 f"Onset near: {R(11,33,0,8)} (EXTRACTED), an exclamation with no connective, followed by a second exclamation on God's judgments and ways. Onset far: rp:Rom.11.32 is the universal summary that closes the argument (EXTRACTED). Inside: scripture questions with no citation formula, beginning where {R(11,34,0,5)} (EXTRACTED); the interrogative stands {tis} times in 11:34-35 (MEASURED, token count over rp:Rom.11.34-Rom.11.35 by the W3 build script). A three-preposition confession follows in 11:36. Close near: {R(11,36,-7,None,'ends')} (EXTRACTED), an ascription of glory with Amen, one of the Amen closes of the strategy census; the Amen of rp:Rom.9.5 closed the lament that opened this parent, so the parent is framed by two Amen closes (EXTRACTED for the words, INFERRED for the frame). Close far: {R(12,1,0,4)} (EXTRACTED), the appeal formula with vocative that opens the exhortation, outside this writer's part and cited only as the far face. Seam grades: onset A (asyndetic exclamation after a universal summary); close A (ascription with Amen, then the appeal formula).",
 ["web:Rom.11.33-Rom.11.36 the depth of the riches; who has known; of him, through him, to him",
  "rp:Rom.11.33 [WARRANT-onset:near] asyndetic exclamation",
  "rp:Rom.11.32 [WARRANT-onset:far] universal summary closes the argument",
  "rp:Rom.11.36 [WARRANT-close:near] ascription of glory with Amen",
  "rp:Rom.12.1 [WARRANT-close:far] appeal formula with vocative",
  "rp:Rom.9.5 Amen closing the lament, cited for the parent frame"],
 f"Attach 11:33-36 to 11:25-32 as the climax of the mystery, since the praise answers the 'mercy on all' of 11:32 and has no new topic. Rejected: the form changes from argument addressed to hearers to praise spoken of God in the third person, the onset has no connective ({R(11,33,0,8)}, EXTRACTED), and the unit has its own close in an ascription with Amen (EXTRACTED); a doxology is a form of its own in this book's census (INFERRED from the strategy list).",
 "Hymnic doxology: exclamations, scripture questions, prepositional confession, ascription with Amen", "doxology", "high",
 "Double exclamation; three attributes; three questions drawn from scripture without a formula; triad of prepositions; ascription and Amen. WEB prints 11:34 and 11:35 as quotations (EXTRACTED). The secondary spells one adjective of 11:33 differently and punctuates the Amen with a comma, outside any seam argument (EXTRACTED).")

# ---------------------------------------------------------------- pair check (method 7, rule 3b)
def sbltoks(k):
    out, inside = [], False
    for t in SBL[k].split(' '):
        flag = inside or bool(SIGN.search(t))
        if '⸂' in t or '⸄' in t: inside = True
        if '⸃' in t or '⸅' in t: inside = False
        out.append((norm(t), flag))
    return out
hits = []
for (w, c, v, q) in QUOTES:
    if w != 'rp' or (c, v) not in SBL: continue
    pat = [norm(x) for x in q.split(' ')]; toks = sbltoks((c, v)); ok = False
    for a in range(len(toks)):
        if [t for t, _ in toks[a:a+len(pat)]] == pat:
            ok = not any(f for _, f in toks[a:a+len(pat)]); break
    if not ok: hits.append(f"{c}.{v}: {q}")
print('PAIR HITS (rp quotes not contiguous / on a sign in SBL):', *hits, sep='\n  ', file=sys.stderr)

# ---------------------------------------------------------------- tiling, sentence ends, write
want = [k for k in sorted(WEB) if 9 <= k[0] <= 11]; got = []
for r in rows:
    a, b = [tuple(int(x) for x in s.split('.')[1:]) for s in r['span'].split('-')]
    got += [k for k in sorted(WEB) if a <= k <= b]
    last = WEB[b].rstrip().rstrip('”’"\' )')
    if last[-1] not in '.?!': print('MIDSENTENCE END', r['decision_id'], r['span'], WEB[b][-30:], file=sys.stderr)
assert got == want, 'tiling'
print(f'tiling ok: {len(got)} verses once in order; rows={len(rows)}; quotes sliced={len(QUOTES)}', file=sys.stderr)
out = D / 'writer'; out.mkdir(exist_ok=True)
(out / 'W3.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')

for q in QUOTES: print(*q, file=sys.stderr)
