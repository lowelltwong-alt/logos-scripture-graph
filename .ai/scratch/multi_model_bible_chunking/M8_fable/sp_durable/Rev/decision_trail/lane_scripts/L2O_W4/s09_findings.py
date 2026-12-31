"""Findings of lane L2O on part W4. No Greek is typed here: every Greek string is sliced by script (S) from a witness
line or cut (cut) from a row field between ASCII anchors."""
import sys, json, re
B = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
sys.path.insert(0, B + 'tools')
import rev_lib as R
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/'
W = R.load_witnesses()
ROWS = {}
for l in open(OUT + 'work/W4_rows.copy.jsonl', encoding='utf-8'):
    r = json.loads(l); ROWS[r['decision_id']] = r
PUN = ',.;\u00b7\u0387'

def S(face, c, v, i, j):
    """exact substring of the verse: whitespace tokens i..j-1, trailing punctuation left off"""
    t = W[face][(c, v)]; ms = list(re.finditer(r'\S+', t))
    s = t[ms[i].start():ms[j - 1].end()].rstrip(PUN)
    assert s in t
    return s

def ev(face, c, v, i, j, note=''):
    f = {'rp': 'Rev_rp.txt', 'sbl': 'Rev_sbl.txt'}[face]
    return '%s Rev.%d.%d: %s%s' % (f, c, v, S(face, c, v, i, j), (' -- ' + note) if note else '')

def cut(text, a, b=None):
    assert text.count(a) == 1, (text.count(a), a)
    i = text.index(a)
    if b is None: return a
    j = text.index(b, i) + len(b)
    return text[i:j]

F = []
def add(row, field, kind, tier, evidence, old=None, new=None, reason=None):
    cur = ROWS[row][field]
    e = {'id': 'L2O-W4-%03d' % (len(F) + 1), 'row_id': row, 'field': field, 'kind': kind, 'tier': tier, 'evidence': evidence}
    if old is None:
        e['exact_correction'] = None; e['no_correction_reason'] = reason
    else:
        if isinstance(cur, str): assert cur.count(old) == 1, (row, field, cur.count(old), old[:80])
        else: assert old == cur
        assert new != old
        e['exact_correction'] = {'field': field, 'old': old, 'new': new}
    F.append(e); return e['id']
def relist(row, idx, a, b):
    cur = list(ROWS[row]['boundary_evidence_refs']); assert cur[idx].count(a) == 1
    cur[idx] = cur[idx].replace(a, b); return list(ROWS[row]['boundary_evidence_refs']), cur
br = lambda r: ROWS[r]['boundary_rationale']
sr = lambda r: ROWS[r]['strongest_rejected_alternative']
dn = lambda r: ROWS[r]['device_notes']
SIGN = 'strategy §8 rule 10 calls the content of a sign UNAVAILABLE only where the sign stands without a difference; TOOLKIT.md (fabrication classes) says what no staged file gives is WHICH manuscripts stand behind a sign. s08_more.py: of the 41 sign sites in 6:1-8:5, 39 meet an RP/SBLGNT token difference; the two without one are in 7:4 and 7:16'

# ---- W4-002
ID = {}
ID['red'] = add('W4-002', 'boundary_rationale', 'DEFECT', 'row', [
    ev('rp', 6, 4, 0, 5, 'the row glosses this RP string as "the red horse"'),
    'extract word row rp:Rev.6.4:4: lemma key G4442, parse code N-GSN (tier REPORTED, src A:REV.csv), a genitive noun; lemma row G4442: gloss "fire" (REPORTED, C:TBESG), Abbott-Smith "fire" (REPORTED, K_AS_STRONG)',
    ev('sbl', 6, 4, 0, 5, 'the colour adjective is SBLGNT\'s: word row sbl:Rev.6.4:4, A- ----NSM- (REPORTED, B:87-Re-morphgnt.txt); its link to lemma row G4450 is INFERRED (K_B_STRONG_TBESG_FORM), whose gloss in TBESG is "fiery red" (REPORTED as that lexicon\'s claim)'),
    'extract lemma row G4450, book_occurrences (MEASURED): rp count 0, sbl count 2 (Rev.6.4, Rev.12.3). RP never prints the colour word in this book; at 12:3 too it prints the noun (Rev_rp.txt Rev.12.3, s08_more.py)',
    'Rev_web_clean.txt 6:4: "a red horse" -- the WEB reads with SBLGNT here, so the row quotes RP and argues the other witness\'s and the WEB\'s word (§8 rules 10 and 13). No seam turns on it'],
    'and the red horse,', 'and another horse,')
ID['red2'] = add('W4-002', 'literature_type_guess', 'CONCERN', 'wording', [
    ev('rp', 6, 4, 2, 5, 'RP, the primary witness, names another horse with the genitive noun for fire (rp:Rev.6.4:4, N-GSN, REPORTED)'),
    'the title\'s "red" is the word of SBLGNT (sbl:Rev.6.4:4, an adjective in the nominative, REPORTED; lemma row G4450 by an INFERRED link) and of the WEB ("a red horse"); §8 rule 4 has a title name what the text names. The title may stand on the WEB face, which is why this is a concern and not a defect'],
    'the red horse', 'another horse')
ID['s2'] = add('W4-002', 'device_notes', 'CONCERN', 'tier', [
    'the row says which reading stands behind each sign is UNAVAILABLE, and discloses that reading for 6:3 itself: ' + S('sbl', 6, 3, 3, 7) + ' (Rev_sbl.txt Rev.6.3) beside ' + S('rp', 6, 3, 3, 6) + ' (Rev_rp.txt Rev.6.3)',
    ev('sbl', 6, 4, 18, 22, 'both signs of 6:4') + '; ' + ev('rp', 6, 4, 18, 21, 'the RP wording at the same place'), SIGN],
    'Which reading stands behind each sign is UNAVAILABLE', 'Which manuscripts stand behind each sign is UNAVAILABLE')
# ---- W4-003
ID['s3'] = add('W4-003', 'device_notes', 'DEFECT', 'byte', [
    'the row says "The variant behind each sign cannot be recovered from the witness texts at hand"; the two pinned witnesses print the two forms at each of the three sites of the span',
    ev('sbl', 6, 5, 13, 17) + ' / ' + ev('rp', 6, 5, 15, 17),
    ev('sbl', 6, 6, 0, 4) + ' / ' + ev('rp', 6, 6, 0, 3),
    ev('sbl', 6, 6, 15, 18) + ' / ' + ev('rp', 6, 6, 14, 17), SIGN],
    'The variant behind each sign cannot be recovered', 'Which manuscripts stand behind each sign cannot be recovered')
# ---- W4-004
ID['them'] = add('W4-004', 'device_notes', 'CONCERN', 'row', [
    'the close of the row rests on "the fourth rider is given authority" (boundary_rationale; boundary_evidence_refs entry 3 "the fourth rider\'s grant of authority"), one recipient',
    ev('rp', 6, 8, 18, 22, 'rp:Rev.6.8:20, P-DSM, dative singular (REPORTED, A:REV.csv)'),
    ev('sbl', 6, 8, 21, 25, 'sbl:Rev.6.8:23, RP ----DPM-, dative plural (REPORTED, B:87-Re-morphgnt.txt), under a sign'),
    'the WEB reads with RP ("was given to him", Rev_web_clean.txt 6:8). The row discloses SBLGNT for the opening of 6:8 and not for the recipient, a difference its closing warrant rests on (strategy §1: every witness difference a row rests on is disclosed). The quoted words themselves do not meet the sign, so this is a concern. W4-005 takes the same grant for its onset',
    'the correction adds Greek, so the row\'s own re-check count ("15 Greek runs") must be measured again after it is installed'],
    'RP pilcrow at 6:7, at the head of this row,',
    'At 6:8 the grant goes to one recipient in RP, ' + S('rp', 6, 8, 18, 22) + ' (rp:Rev.6.8), where SBLGNT prints ' + S('sbl', 6, 8, 21, 25) + ' (sbl:Rev.6.8), per Rev_rp.txt and Rev_sbl.txt (EXTRACTED). This row argues from RP (INFERRED). RP pilcrow at 6:7, at the head of this row,')
ID['s4'] = add('W4-004', 'device_notes', 'CONCERN', 'tier', [
    'the row says the content of the signs at 6:7 and 6:8 is UNAVAILABLE, and quotes that content itself for two of the sites (sbl:Rev.6.7 in strongest_rejected_alternative, sbl:Rev.6.8 in device_notes)',
    ev('sbl', 6, 7, 7, 10) + ' / ' + ev('rp', 6, 7, 7, 9), ev('sbl', 6, 8, 18, 21) + ' / ' + ev('rp', 6, 8, 16, 18), SIGN],
    'Their content is UNAVAILABLE,', 'Their manuscript support is UNAVAILABLE,')
# ---- W4-005
old = cut(br('W4-005'), "the fourth rider's grant ends 6:8, ", '(rp:Rev.6.8)')
g = old[len("the fourth rider's grant ends 6:8, "):]
ID['ends'] = add('W4-005', 'boundary_rationale', 'CONCERN', 'wording', [
    'the words set beside "ends 6:8" are not the end of the verse: ' + S('rp', 6, 8, 22, 27) + ' is tokens 22 to 26 of 0 to 41 in Rev_rp.txt Rev.6.8',
    ev('rp', 6, 8, 27, 42, 'what follows them to the end of the verse, the infinitive of the grant with its means'),
    'the grant as a whole does run to the verse end, so the near side stands; the quotation is misplaced, not the fact'],
    old, "the fourth rider's grant, " + g + ', runs to the end of 6:8')
# ---- W4-006
ID['sky'] = add('W4-006', 'boundary_rationale', 'CONCERN', 'wording', [
    ev('rp', 6, 14, 7, 17, 'the words the row quotes for "the sky": they name every mountain and island'),
    ev('rp', 6, 14, 0, 4, 'the clause of the same verse that names the sky; the row does not quote it'),
    'word rows rp:Rev.6.14:9 and rp:Rev.6.14:11, lemma keys G3735 and G3520 (REPORTED, A:REV.csv), against rp:Rev.6.14:2, G3772'],
    "the sky and the earth's people answer the sixth seal", "the mountains, the islands and the earth's people answer the sixth seal")
ID['kings'] = add('W4-006', 'boundary_rationale', 'CONCERN', 'wording', [
    ev('rp', 6, 15, 0, 5, 'the first of the groups named'),
    ev('rp', 6, 15, 17, 24, 'the last of them and the verb they share'),
    ev('rp', 6, 16, 0, 7, 'the verb of speech, plural, with no subject of its own: it runs on from the whole list of 6:15, kings to slave and free'),
    'SBLGNT prints the same skeleton in 6:15 and 6:16 (s03_wit.py). "The kings" is the row\'s shorthand for that list; it stands again in this row in boundary_evidence_refs (entries 3 and 9) and in literature_type_guess, and in W4-007'],
    'the kings speak,', 'those named in 6:15 speak,')
ID['plural'] = add('W4-006', 'boundary_evidence_refs', 'DEFECT', 'tier', [
    'entry 7 carries a grammatical label, "its plural verb and pronoun", at the tier EXTRACTED; §8 rule 3: a grammatical label is the writer\'s reading of the bytes and is INFERRED. device_notes of the same row gives the same label its right tier ("my reading of the bytes (INFERRED)")',
    'the installed layer supports the label at REPORTED, not at EXTRACTED: rp:Rev.6.14:16 V-API-3P and rp:Rev.6.14:15 P-GPN (REPORTED, A:REV.csv); sbl twins 3API-P-- and GPN- (REPORTED, B:87-Re-morphgnt.txt)',
    ev('rp', 6, 14, 12, 17, 'the pronoun and the verb')],
    *relist('W4-006', 6, 'in Rev_rp.txt (EXTRACTED)', 'in Rev_rp.txt (INFERRED)'))
ID['depline'] = add('W4-006', 'device_notes', 'CONCERN', 'tier', [
    'the two sentences "RP and SBLGNT have a 3pl verb and a 3pl possessive after the paired subject with \'every\'; the WEB has a singular verb and \'its\'. The referent is unchanged." state two witness readings and a grammatical reading and carry no tier word and no source (§8 rule 3; C9)',
    'they are byte for byte the disclosure_line of rev_web_departures.v1.json for Rev.6.14 (s03_wit.py); the correction leaves that line as it stands and names its file. The label itself holds in the layer (rp:Rev.6.14:15 P-GPN, rp:Rev.6.14:16 V-API-3P, REPORTED)'],
    'The referent is unchanged.', 'The referent is unchanged. That disclosure line is copied from rev_web_departures.v1.json (EXTRACTED).')
ID['s6'] = add('W4-006', 'device_notes', 'CONCERN', 'tier', [
    'the row says the sign content is UNAVAILABLE, and its next sentence prints that content for 6:17: ' + S('sbl', 6, 17, 7, 9) + ' (Rev_sbl.txt Rev.6.17) beside ' + S('rp', 6, 17, 7, 9) + ' (Rev_rp.txt Rev.6.17)',
    ev('sbl', 6, 12, 14, 17) + ' / ' + ev('rp', 6, 12, 14, 17), ev('sbl', 6, 13, 10, 12) + ' / ' + ev('rp', 6, 13, 10, 12), SIGN],
    'the sign content is UNAVAILABLE with no apparatus staged', 'the manuscript support of the signs is UNAVAILABLE with no apparatus staged')
# ---- W4-007
ID['kings7'] = add('W4-007', 'boundary_rationale', 'CONCERN', 'wording', [
    ev('rp', 6, 16, 0, 2, 'plural verb of speech with no subject of its own; its subject is the whole list of 6:15'),
    ev('rp', 6, 15, 17, 24, 'the list ends on every slave and free, not on the kings'),
    'the same shorthand stands in boundary_evidence_refs entry 2 of this row'],
    "the kings' speech ends on its question,", 'the speech of those named in 6:15 ends on its question,')
old = cut(br('W4-007'), 'The command ', 'is answered by the number heard at 7:4,')
g = old[len('The command '):old.index(' is answered by')]
ID['cmd'] = add('W4-007', 'boundary_rationale', 'DEFECT', 'row', [
    ev('rp', 7, 3, 0, 5, 'the command: rp:Rev.7.3:2 is V-AAS-2P (REPORTED, A:REV.csv), a prohibition addressed to the four angels'),
    ev('rp', 7, 3, 11, 16, 'the words the row calls the command: rp:Rev.7.3:13 is V-AAS-1P, aorist subjunctive, FIRST person plural (REPORTED, A:REV.csv; twin sbl:Rev.7.3:12 1AAS-P--, REPORTED, B:87-Re-morphgnt.txt), inside the "until" clause (lemma row G0891, gloss "until", REPORTED, C:TBESG)'),
    'so 7:3 orders that harm wait; it does not order the sealing, and the sealers are "we", the speaker\'s own party. The row\'s entry 7 of boundary_evidence_refs has it right ("the command to wait for the sealing"). The tie 7:3 to 7:4 stands on the shared lemma G4972 and not on a command obeyed',
    'SBLGNT has the same verb form in the same clause: ' + S('sbl', 7, 3, 11, 15) + ' (Rev_sbl.txt Rev.7.3)'],
    old, 'The command of 7:3 holds until a sealing, ' + g + ', and the number heard at 7:4 counts the sealed,')
ID['part'] = add('W4-007', 'boundary_rationale', 'CONCERN', 'tier', [
    '"the same participle ... as gen_w4_rows.py confirms on the skeleton (MEASURED)": a skeleton comparison measures that the two words are the same, not that they are participles; participle is a grammatical label, INFERRED under §8 rule 3 (the layer gives it at REPORTED: rp:Rev.7.5:5 and rp:Rev.7.8:15, V-RPP-NPF, A:REV.csv)',
    'the same label stands at EXTRACTED in boundary_evidence_refs entry 3 of this row and entry 2 of W4-008 ("framing participle, in Rev_rp.txt (EXTRACTED)")',
    ev('rp', 7, 5, 5, 6) + ' / ' + ev('rp', 7, 8, 15, 16, 'the same word at both ends, measured by s06_an.py')],
    'The tribe list opens and closes on the same participle,', 'The tribe list opens and closes on the same word,')
ID['cmd2'] = add('W4-007', 'strongest_rejected_alternative', 'DEFECT', 'row', [
    '"7:4 counts the sealed whom 7:3 orders to be sealed": 7:3 orders no sealing',
    ev('rp', 7, 3, 1, 5, 'what 7:3 orders, 2nd person plural (rp:Rev.7.3:2, V-AAS-2P, REPORTED, A:REV.csv)'),
    ev('rp', 7, 3, 11, 16, 'the sealing, 1st person plural, in the "until" clause (rp:Rev.7.3:13, V-AAS-1P, REPORTED, A:REV.csv)'),
    'the rejection of the rival at 7:3/7:4 does not need the order: the shared lemma G4972 in 7:3 and 7:4 carries it'],
    'whom 7:3 orders to be sealed', 'whose sealing 7:3 names')
ID['list'] = add('W4-007', 'strongest_rejected_alternative', 'CONCERN', 'tier', [
    'the row sets aside a boundary at "the RP pilcrow of 7:5" on what book_strategy_Rev.md section 6 says of "the pilcrows of the tribe list", tagged EXTRACTED; that section speaks of one mark type only: "the tribe list of 7:5-7:8, where eight mid-verse pilcrows mark list items and not units"',
    'the pilcrow a boundary at 7:4/7:5 would rest on is a verse-start one: pmarks_Rev.json rp_paragraph_starts holds Rev.7.5; the mid-verse ones of 7:5 stand at offsets 48 and 83 (rp_paragraph_midverse_offsets)',
    'the reading may well hold for the verse-start pilcrow too, but it is then the writer\'s reading and not an extract'],
    'section 6 reads the pilcrows of the tribe list as list items (EXTRACTED).',
    'section 6 reads the eight mid-verse pilcrows of the tribe list as list items (EXTRACTED). I read the verse-start RP pilcrow at 7:5 in the same way, since the list spells out the number of 7:4 (INFERRED).')
# ---- W4-008
old = cut(dn('W4-008'), 'SBLGNT prints a sign at 7:9,', 'The content behind the sign is UNAVAILABLE')
new = old.replace('SBLGNT prints a sign at 7:9,', 'SBLGNT prints three signs at 7:9,').replace('The content behind the sign is UNAVAILABLE', 'The manuscript support behind those signs is UNAVAILABLE')
ID['s8'] = add('W4-008', 'device_notes', 'CONCERN', 'byte', [
    'pmarks_Rev.json sbl_variant_sites Rev.7.9 = {"single_word_variant": 3}: three signs, where the row writes "a sign" and "the sign"',
    ev('sbl', 7, 9, 8, 11) + ' / ' + ev('rp', 7, 9, 8, 10), ev('sbl', 7, 9, 21, 22) + ' / ' + ev('rp', 7, 9, 20, 21), ev('sbl', 7, 9, 33, 34) + ' / ' + ev('rp', 7, 9, 32, 33),
    'each of the three meets an RP/SBLGNT difference, so the content is on the page and only its manuscript support is UNAVAILABLE. ' + SIGN],
    old, new)
# ---- W4-009
old = cut(br('W4-009'), ', a narrative verb with a new subject, one of the speech-ending signals', 'names (EXTRACTED).')
ID['subj'] = add('W4-009', 'boundary_rationale', 'CONCERN', 'tier', [
    ev('rp', 8, 1, 0, 3, 'the verse\'s first verb, 3rd singular (rp:Rev.8.1:2, V-AAI-3S, REPORTED, A:REV.csv), with no subject expressed'),
    ev('rp', 8, 1, 7, 9, 'the main clause, whose subject is the silence (rp:Rev.8.1:8, N-NSF, REPORTED, A:REV.csv)'),
    ev('rp', 7, 17, 0, 10, 'the one who opens the seals is named here, in the elder\'s own last sentence (and as the opener at 6:1), so the unexpressed subject of the first verb of 8:1 is no new one'),
    'the signal of §8 rule 6 is therefore met by the main clause, or by the return from the elder\'s speech to narration, and not by the opening verb. Which verb carries it is a reading (INFERRED); the row tags it EXTRACTED and does not say. W4-008 gives the like description of 7:13 the tier INFERRED',
    'SBLGNT has the same verbs: ' + S('sbl', 8, 1, 0, 3) + ' and ' + S('sbl', 8, 1, 7, 9) + ' (Rev_sbl.txt Rev.8.1)'],
    old, ', in Rev_rp.txt (EXTRACTED). Its first verb leaves its subject unexpressed, so I take from the main clause, whose subject is the silence, the narrative verb with a new subject that rule 6 of section 8 in book_strategy_Rev.md names as a speech-ending signal (INFERRED).')
old = cut(br('W4-009'), 'There is no RP pilcrow at 8:1 in pmarks_Rev.json, and book_strategy_Rev.md', 'grades this parent seam C (EXTRACTED).')
ID['p81'] = add('W4-009', 'boundary_rationale', 'CONCERN', 'wording', [
    '§8 rule 9: say what you conclude from each mark separately, and conclude nothing from the absence of a pilcrow at a chapter\'s first verse. The row joins the absence at 8:1 to the grade C in one sentence and draws no separate conclusion; read together they make the absence count against the seam',
    'pmarks_Rev.json rp_paragraph_starts (65 entries) holds no verse numbered 1 of any chapter (s06_an.py), and strategy §4 rules that such an absence counts neither for nor against a seam. W4-001, W4-006, W4-007 and W4-010 write the disclaimer at 6:1, 7:1 and 8:1; this row alone leaves it out'],
    old, 'There is no RP pilcrow at 8:1, where a chapter starts, in pmarks_Rev.json, and I conclude nothing from that (EXTRACTED). book_strategy_Rev.md section 5 grades this parent seam C (EXTRACTED).')
ID['fut'] = add('W4-009', 'strongest_rejected_alternative', 'DEFECT', 'row', [
    'the rival is described as 7:15-7:17 "with verbs I read as future"; in RP four of the eight indicatives of those verses are present',
    ev('rp', 7, 15, 2, 3, 'rp:Rev.7.15:2, V-PAI-3P, present') + '; ' + ev('rp', 7, 15, 9, 10, 'rp:Rev.7.15:9, V-PAI-3P, present'),
    ev('rp', 7, 17, 8, 9, 'rp:Rev.7.17:8, V-PAI-3S, present') + '; ' + ev('rp', 7, 17, 11, 12, 'rp:Rev.7.17:11, V-PAI-3S, present'),
    'future in RP: rp:Rev.7.15:24, rp:Rev.7.16:1, rp:Rev.7.16:4 and rp:Rev.7.17:18 (V-FAI); all parse codes REPORTED, A:REV.csv',
    'SBLGNT has futures at both places of 7:17, ' + S('sbl', 7, 17, 8, 9) + ' and ' + S('sbl', 7, 17, 11, 12) + ' (Rev_sbl.txt Rev.7.17), and the same two presents in 7:15; the row discloses the first pair of 7:17 only. The description fits 7:16 alone, and it understates how far RP\'s verses run on in the present of the elder\'s answer, which favours the row\'s own extent'],
    'with verbs I read as future,', 'with present and future verbs by my reading,')
ID['s9'] = add('W4-009', 'device_notes', 'CONCERN', 'tier', [
    'the row says which reading stands behind each sign is UNAVAILABLE and then prints that reading for 7:14 and 7:17',
    ev('sbl', 7, 14, 0, 3) + ' / ' + ev('rp', 7, 14, 0, 3), ev('sbl', 7, 15, 20, 24) + ' / ' + ev('rp', 7, 15, 20, 24),
    'of the six sites in 7:14-7:17 five meet an RP/SBLGNT difference; the sixth, at 7:16, stands without one and is the only one whose content is UNAVAILABLE. ' + SIGN],
    'Which reading stands behind each sign is UNAVAILABLE', 'Which manuscripts stand behind each sign is UNAVAILABLE')
# ---- W4-010
ID['content'] = add('W4-010', 'boundary_rationale', 'CONCERN', 'tier', [
    '"The seal\'s content is one clause" says what the seventh seal holds and tags it EXTRACTED; Rev_rp.txt Rev.8.1 gives the words of the verse, not the extent of the seal, and §8 rule 12 and strategy §1 leave that extent open. The row itself rejects the rival 8:1-8:2 because it would be "a containment claim"; this is the same claim the other way round',
    ev('rp', 8, 1, 7, 14, 'what the file gives: the main clause of the verse')],
    "The seal's content is one clause,", 'The verse goes on,')
old = cut(br('W4-010'), 'By pmarks_Rev.json the RP paragraph that starts at 7:13 runs on through 8:2,', 'decides nothing by itself (INFERRED).')
ID['layout'] = add('W4-010', 'boundary_rationale', 'DEFECT', 'row', [
    'the row lets the missing pilcrow at 8:1 count against its seam: the RP paragraph of 7:13 "runs on through 8:2" and "informs both seams of this row against it". §8 rule 9: conclude nothing from the absence of a pilcrow at a chapter\'s first verse; strategy §4: that absence "counts neither for nor against a seam"',
    'pmarks_Rev.json rp_paragraph_starts: 65 entries, none at a chapter\'s first verse, with the cause UNAVAILABLE (strategy §4), so the file cannot show that the paragraph of 7:13 runs past 7:17; what it shows is the next start after Rev.7.13, Rev.8.3 (s06_an.py)',
    'the row contradicts itself: four sentences earlier it writes of the same absence "I conclude nothing from that". For 8:2, no chapter opening, the absence is a fact to disclose and is not counter-evidence'],
    old, 'The next RP pilcrow after 7:13 is at 8:3 in pmarks_Rev.json (EXTRACTED). Since the file has no RP pilcrow at any chapter\'s first verse, that run counts neither for nor against the seam at 7:17/8:1, and that 8:2 has no RP pilcrow is disclosed here and weighs nothing against the close (INFERRED).')
ID['done'] = add('W4-010', 'boundary_evidence_refs', 'CONCERN', 'row', [
    'entry 3: "the silence clause completes the seventh seal" at EXTRACTED. boundary_rationale says of the same clause "completes the verse" (INFERRED). Only the second is on the page: that the seal is complete at 8:1 is the question §7 of the strategy leaves to the three rivals inside P15',
    ev('rp', 8, 1, 7, 14)],
    *relist('W4-010', 2, 'completes the seventh seal', 'ends the verse'))
ID['rpl'] = add('W4-010', 'strongest_rejected_alternative', 'CONCERN', 'row', [
    'the rival 8:1-8:2 is said to follow "the RP layout"; pmarks_Rev.json has an RP pilcrow at 7:13 and at 8:3 and none between, so no RP mark opens a unit at 8:1, and the absence at 8:1 is a chapter opening from which nothing follows (§8 rule 9). What RP gives the rival is its far edge, the pilcrow at 8:3'],
    'as one row, following the RP layout, so that', 'as one row, its far edge on the RP pilcrow at 8:3, so that')
# ---- W4-011
ID['meas'] = add('W4-011', 'boundary_rationale', 'DEFECT', 'tier', [
    'one tier word, MEASURED, covers a search result and the conclusion drawn from it: gen_w4_rows.py can find that a phrase recurs, not that "the altar scene keeps the setting that 8:2 names" (§8 rule 3; OW-18)',
    ev('rp', 8, 2, 6, 9) + ' / ' + ev('rp', 8, 4, 14, 17, 'the phrase does recur and ends 8:4 (measured by s06_an.py)'),
    ev('rp', 8, 3, 30, 33, 'the setting phrase of 8:3 itself is another one, before the throne, which shows that the conclusion is a reading')],
    'so the altar scene keeps the setting that 8:2 names (MEASURED).', 'and I read the altar scene as keeping the setting that 8:2 names (INFERRED).')
F[-1]['exact_correction']['old'] = cut(br('W4-011'), 'which gen_w4_rows.py finds on the RP skeleton, so the altar scene', '(MEASURED).')
F[-1]['exact_correction']['new'] = 'which gen_w4_rows.py finds on the RP skeleton (MEASURED). I read the altar scene as keeping the setting that 8:2 names (INFERRED).'
ID['s11'] = add('W4-011', 'device_notes', 'CONCERN', 'tier', [
    'the row says the reading behind the sign at 8:3 is UNAVAILABLE; both forms are in the pinned witnesses',
    ev('sbl', 8, 3, 17, 19) + ' / ' + ev('rp', 8, 3, 17, 19), SIGN],
    'The reading behind that sign is UNAVAILABLE', 'The manuscript support behind that sign is UNAVAILABLE')

if __name__ == '__main__':
    for e in F:
        assert isinstance(ROWS[e['row_id']][e['field']], list) or ROWS[e['row_id']][e['field']].count(e['exact_correction']['old']) == 1
        print(e['id'], e['row_id'], e['field'], e['kind'], e['tier'])
        for x in e['evidence']: print('    -', x[:230])
        c = e['exact_correction']
        if isinstance(c['old'], str): print('    OLD', c['old'][:260]); print('    NEW', c['new'][:330])
    # apply every correction to a private copy
    rows = json.loads(json.dumps(list(ROWS.values()), ensure_ascii=False)); ix = {r['decision_id']: r for r in rows}
    for e in F:
        r = ix[e['row_id']]; c = e['exact_correction']
        if isinstance(c['old'], str):
            assert r[e['field']].count(c['old']) == 1, e['id']; r[e['field']] = r[e['field']].replace(c['old'], c['new'])
        else:
            for k, (a, b) in enumerate(zip(c['old'], c['new'])):
                if a != b: assert r[e['field']][k] == a; r[e['field']][k] = b
    open(OUT + 'work/W4_rows.corrected.jsonl', 'wb').write(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows).encode('utf-8'))
