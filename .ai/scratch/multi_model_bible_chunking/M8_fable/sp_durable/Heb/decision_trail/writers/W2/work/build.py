"""Builds the W2 rows. Greek is never typed here: every Greek string is sliced by word index from Heb_rp.txt or
Heb_sbl.txt. Usage: python -B build.py OUT.jsonl"""
import json
import sys

H = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'


def rd(f):
    t = open(H + f, encoding='utf-8', newline='').read()
    return dict(x.split('\t', 1) for x in t.split('\n') if '\t' in x)


W = {'rp': rd('Heb_rp.txt'), 'sbl': rd('Heb_sbl.txt')}
AG = json.load(open(H + 'heb_device_inventory.json', encoding='utf-8'))['attribution']['greek']
TRIM = ' ,.;·'
TRIM = ' ,.;' + chr(0x00B7) + chr(0x0387)


def cut(w, ref, i, j=None):
    v = W[w]['Heb.' + ref]
    toks = v.split()
    q = ' '.join(toks[i:(i if j is None else j) + 1]).strip(TRIM)
    assert q and q in v, (w, ref, i, j)
    return q


def R(ref, i, j=None):
    return '%s (rp:Heb.%s)' % (cut('rp', ref, i, j), ref)


def S(ref, i, j=None):
    return '%s (sbl:Heb.%s)' % (cut('sbl', ref, i, j), ref)


def E(space, ref, note, tier):
    return '%s:Heb.%s (%s) (%s)' % (space, ref, note, tier)


def rng(a, b):
    return '%s-Heb.%s' % (a, b)


def EG(space, ref, i, j, note, tier):
    return '%s:Heb.%s (%s: %s) (%s)' % (space, ref, note, cut(space, ref, i, j), tier)


P05 = 'P05 (Jesus and Moses: faithful over the house)'
P06 = 'P06 (Psalm 95 midrash: today, the rest, and the living word)'
rows = []


def row(span, parent, ut, conf, lit, rat, refs, rival, tags, oss, notes, lxx, why):
    n = len(rows) + 1
    a, b = span.split('-')
    rows.append({
        'decision_id': 'W2-%03d' % n, 'book': 'Heb', 'model_id': 'M8_fable', 'chunk_index_in_book': n,
        'span': 'Heb.%s-Heb.%s' % (a, b),
        'boundary_rationale': ' '.join(rat), 'boundary_evidence_refs': refs,
        'strongest_rejected_alternative': ' '.join(rival), 'literature_type_guess': lit, 'confidence': conf,
        'strong_or_hebrew_tags_used': tags, 'wj_or_red_letter_considered': True, 'frontier_flag_considered': True,
        'non_authorizing': True, 'review_status': 'pending', 'parent_collection': parent, 'unit_type': ut,
        'writer_part': 'W2', 'writer_decision_id': 'W2-%d' % n, 'writer_attempt_id': 'heb_writer_W2_a1',
        'observed_substrate_signals': oss, 'device_notes': ' '.join(notes) + ' ' + AG, 'language': 'G',
        'lxx_vs_mt': lxx, 'confidence_reason': ' '.join(why)})


# ---------------------------------------------------------------- 3:1-3:6
row('3.1-3.6', P05, 'exposition', 'medium', 'comparison of Jesus and Moses, opened by a direct call to consider',
    [
        f'Onset 3:1, near side: the plan sets the seam of P05 at 3:1, and no listed closure is claimed for 2:18, which is '
        f'an ordinary statement that he can help people under test, {R("2.18", 6, 9)} (INFERRED).',
        f'Far side: {R("3.1", 0, 2)} puts the inferential hothen and a vocative at the head of the verse (EXTRACTED).',
        f'The parsed text of RP gives the main verb, {R("3.1", 6)}, as an aorist imperative in the second person plural '
        f'(REPORTED), so the statements of 2:16-2:18 give way to a direct call (INFERRED).',
        'The high-priest noun stands at 2:17 and 3:1 and the faithful adjective at 2:17, 3:2 and 3:5 (MEASURED): the two '
        'words are a hook on the seam, and the side is settled by the inferential, the vocative and the imperative, which '
        'stand together on the far side (INFERRED).',
        'Unity: the house noun (G3624) stands in RP at 3:2, 3:3, 3:4, 3:5 and 3:6, and its next place in the letter is 8:8 '
        '(MEASURED).',
        f'Moses is named at 3:2, 3:3 and 3:5 (MEASURED), and the pair {R("3.5", 1, 3)} and {R("3.6", 0, 3)} sets servant '
        f'against Son with men and de (INFERRED).',
        f'Close 3:6, near side: the comparison is applied to the hearers, {R("3.6", 8, 11)}, with a condition about holding '
        f'on whose verb the parsed text gives as a first person plural aorist subjunctive (REPORTED).',
        f'SBLGNT reads {S("3.6", 8, 9)} at that place, another form of the pronoun with the same turn to the hearers (EXTRACTED).',
        f'Far side: {R("3.7", 0, 6)} opens with the inferential dio and a citation formula (EXTRACTED), and the speaker '
        f'named there is the Holy Spirit and not the author (INFERRED).',
        f'Evidence against this close: 3:6 and 3:14 share four words in RP, {R("3.6", 20, 23)} (MEASURED), so the condition '
        f'is taken up again at 3:14 (INFERRED).',
        f'SBLGNT ends 3:6 with {S("3.6", 18, 20)} and lacks three of the four, so that tie is RP wording alone (MEASURED).',
        'It is outweighed by the dio, the citation formula and the change of speaker at 3:7 (INFERRED).',
    ],
    [
        EG('rp', '3.1', 0, 2, 'hothen with the vocative at the head of the verse', 'EXTRACTED'),
        EG('rp', '3.1', 6, 6, 'imperative, second person plural, in the parsed text', 'REPORTED'),
        EG('rp', '2.18', 6, 9, 'far side of the onset: an ordinary statement', 'INFERRED'),
        E('rp', rng('2.16', '2.18'), 'statements in the third person before the direct call', 'INFERRED'),
        E('rp', '2.17', 'the high-priest noun and the faithful adjective, taken up at 3:1 and 3:2', 'MEASURED'),
        E('rp', '3.2', 'the faithful adjective, Moses and the house noun', 'MEASURED'),
        E('rp', '3.3', 'gar with the house noun and Moses', 'MEASURED'),
        E('rp', '3.4', 'gar with the house noun', 'MEASURED'),
        E('rp', rng('3.5', '3.6'), 'Moses as servant answered by Christ as Son', 'INFERRED'),
        EG('rp', '3.6', 8, 11, 'near side of the close: the house applied to the hearers', 'INFERRED'),
        EG('sbl', '3.6', 8, 9, 'the SBLGNT pronoun at that place', 'EXTRACTED'),
        EG('rp', '3.7', 0, 6, 'far side of the close: dio with the citation formula', 'EXTRACTED'),
        E('rp', '3.14', 'evidence against the close: four words shared with 3:6 in RP', 'MEASURED'),
        EG('sbl', '3.6', 18, 20, 'the SBLGNT ending, without three of those words', 'MEASURED'),
        E('rp', '8.8', 'the next place of the house noun after 3:6', 'MEASURED'),
    ],
    [
        'The best cut not taken is 3:2/3:3, which would leave 3:1-3:2 as a short exhortation and 3:3-3:6 as the argument '
        'under it (INFERRED).',
        f'For it: the call has its imperative and its object by the end of 3:2, and {R("3.3", 0, 2)} begins the reasoning '
        f'(INFERRED).',
        f'SBLGNT reads {S("3.3", 0, 3)} there, the same words in another order (EXTRACTED).',
        'Against it: gar makes 3:3 the reason for the call, 3:2 already names Moses and the house that 3:3 compares, and the '
        'words about his whole house in RP 3:2 come back in 3:5 (MEASURED).',
        f'SBLGNT reads {S("3.2", 8, 11)} at 3:2, without the word for whole, so that echo is weaker there (EXTRACTED).',
        'A second rival moves the condition of 3:6 forward to 3:7-3:14 on the shared clause (INFERRED); it would divide a '
        'verse, and its ground is in RP alone (MEASURED).',
    ],
    ['G3606', 'G0080', 'G2657', 'G4103', 'G0749', 'G3475', 'G3624', 'G2680', 'G3353', 'G3671', 'G2324', 'G5207', 'G2722',
     'G0949', 'G3954', 'G1437', 'G1352'],
    [
        'INFERENTIAL at 3:1 (hothen), weighed as the onset with the vocative (EXTRACTED)',
        'VOCATIVE at 3:1 (EXTRACTED)',
        'INFERENTIAL and CITATION at 3:7 (dio with the verb of saying), weighed as the far side of the close (EXTRACTED)',
        'RP prints no pilcrow at 3:1 and no pilcrow at 3:7 (EXTRACTED)',
        'WEB paragraph start at 3:1, formatting, given no weight (EXTRACTED)',
        'WEB footnote at 3:6, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign sites at 3:1, 3:2, 3:3, 3:4 and 3:6 (EXTRACTED)',
    ],
    [
        'SBLGNT carries signs at 3:1, 3:2, 3:3, 3:4 and 3:6, and those five verses are also the difference verses of the '
        'span (EXTRACTED).',
        f'At 3:1 RP reads {R("3.1", 14, 15)} and SBLGNT reads {S("3.1", 14)} (EXTRACTED).',
        f'At 3:2 RP reads {R("3.2", 8, 11)} and SBLGNT reads {S("3.2", 8, 10)} (EXTRACTED).',
        f'At 3:3 RP reads {R("3.3", 2, 3)} and SBLGNT reads {S("3.3", 2, 3)} (EXTRACTED).',
        f'At 3:4 RP reads {R("3.4", 7, 9)} and SBLGNT reads {S("3.4", 7, 8)} (EXTRACTED).',
        f'At 3:6 RP reads {R("3.6", 8, 9)} and {R("3.6", 12)}, and SBLGNT reads {S("3.6", 8, 9)} and {S("3.6", 12)} '
        f'(EXTRACTED).',
        f'The two parsings of {R("3.1", 5)} disagree: RP has a nominative (REPORTED) and SBLGNT has a vocative (ASSUMED), '
        f'and this row chooses neither (INFERRED).',
        'The noun for a servant at 3:5 (G2324) has one place in RP\'s New Testament, 3:5 (MEASURED), and Abbott-Smith gives '
        'it as an attendant or servant (REPORTED).',
        'Abbott-Smith gives the verb of 3:1 (G2657) the sense to consider carefully (REPORTED), and its other place in the '
        'letter is 10:24 (MEASURED).',
        'Abbott-Smith gives the adjective at 3:1 (G3353) the sense partaking of and lists 3:14 beside 3:1 (REPORTED), a tie '
        'between this unit and 3:12-3:19 (INFERRED).',
        'The wording about Moses faithful in the house at 3:2 and 3:5 is an allusion, usually traced to Num 12:7, and lacks '
        'an introducing formula (INFERRED); it is not treated as a quotation here (INFERRED).',
        'Whose house is meant by the pronouns of 3:2, 3:5 and 3:6 is a reading, and no seam rests on it (INFERRED).',
        'What the condition of 3:6 implies about perseverance is a divided reading among the traditions, reported here and '
        'not decided (INFERRED).',
    ],
    '',
    [
        'The opening is well signalled by the inferential and the vocative at 3:1 (EXTRACTED) and by the imperative '
        '(REPORTED).',
        'The close is weaker: 3:6 ends on a condition that 3:14 repeats in RP (MEASURED), and the break rests on the dio and '
        'the citation formula of 3:7 (EXTRACTED).',
        'The weaker edge sets the level at medium (INFERRED).',
    ])

# ---------------------------------------------------------------- 3:7-3:11
row('3.7-3.11', P06, 'quotation_with_exposition', 'medium', 'psalm quotation with its citation formula, the text of the '
    'midrash that follows',
    [
        'Onset 3:7, near side: the plan sets the seam of P06 at 3:7, and no listed closure is claimed for 3:6, which ends on '
        'a condition about holding on (INFERRED).',
        f'Far side: {R("3.7", 0, 6)} heads the verse with the inferential dio and a citation formula (EXTRACTED).',
        'The speaker changes with it: the formula names the Holy Spirit, and from 3:9 the quoted words speak of God in the '
        'first person (INFERRED).',
        f'Close 3:11, near side: the quotation ends at {R("3.11", 7, 11)}, still in that voice, and the parsed text gives '
        f'{R("3.11", 1)} as a first person singular (REPORTED).',
        f'Far side: at {R("3.12", 0, 1)} the author speaks again to the hearers, with a verb the parsed text gives as a '
        f'present imperative (REPORTED) and a vocative (EXTRACTED).',
        f'God is now named in the third person, {R("3.12", 13, 15)}, so the change of voice lies between 3:11 and 3:12 '
        f'(INFERRED).',
        'Evidence against this close: the dio of 3:7 can be read as waiting for the imperative of 3:12, with the psalm as a '
        'long parenthesis, so the sentence may run across the seam (INFERRED).',
        'The heart, today and the verb to harden come from the psalm and return at 3:12, 3:13 and 3:15 (MEASURED): these are '
        'hook-words on the seam, and the vocative, the imperative and the end of the quotation decide the side (INFERRED).',
        'The warning drawn from the psalm is 3:12-3:19, and the exhortation after it opens the passage 4:1-4:11 (INFERRED).',
        'The seam 3:9/3:10 lies inside the quotation and holds no row boundary (EXTRACTED).',
    ],
    [
        EG('rp', '3.7', 0, 6, 'dio with the citation formula at the head of the verse', 'EXTRACTED'),
        E('rp', '3.6', 'far side of the onset: a condition about holding on', 'INFERRED'),
        E('rp', rng('3.7', '3.11'), 'the extent of the quotation, kept whole', 'INFERRED'),
        EG('rp', '3.11', 7, 11, 'near side of the close: the quotation ends on the oath', 'INFERRED'),
        EG('rp', '3.12', 0, 1, 'far side of the close: the author addresses the hearers', 'INFERRED'),
        EG('rp', '3.12', 13, 15, 'God in the third person after the first person of 3:9-3:11', 'INFERRED'),
        E('rp', '3.8', 'heart and the verb to harden, taken up at 3:12, 3:13 and 3:15', 'MEASURED'),
        E('rp', '3.13', 'today and the verb to harden, after the quotation', 'MEASURED'),
        E('rp', '3.15', 'the opening words quoted again', 'MEASURED'),
        EG('rp', '3.9', 13, 14, 'RP ends the verse with the forty years, at 3:9/3:10', 'EXTRACTED'),
        EG('sbl', '3.10', 0, 1, 'SBLGNT opens the verse with the forty years, at 3:9/3:10', 'EXTRACTED'),
        E('rp', rng('3.12', '3.19'), 'the warning drawn from the psalm', 'INFERRED'),
        E('rp', rng('4.1', '4.11'), 'the passage the following exhortation opens', 'INFERRED'),
    ],
    [
        'The best cut not taken is 3:15/3:16, which would give 3:7-3:15: the psalm, its application and the opening words '
        'quoted again as a frame (INFERRED).',
        'For it: 3:15 shares long runs with 3:7 and 3:8 in both witnesses (MEASURED), and the dio of 3:7 would keep its '
        'possible main verb at 3:12 (INFERRED).',
        f'Against it: the voice changes at 3:12 (INFERRED), where {R("3.12", 0, 1)} carries the warning verb and a vocative (EXTRACTED).',
        f'The words quoted again at 3:15 also lead into {R("3.16", 0, 3)}, which takes up hearing and rebelling, so a cut '
        f'after 3:15 parts a quotation from its comment (INFERRED).',
        f'SBLGNT reads {S("3.16", 0, 3)} there, with a different accent on the opening word (EXTRACTED).',
        'A cut inside 3:7-3:11 was not considered a candidate, because it would divide one quoted text (INFERRED).',
    ],
    ['G1352', 'G4594', 'G4645', 'G2588', 'G3894', 'G4360', 'G2663', 'G3660', 'G1525', 'G2041', 'G0991', 'G0080'],
    [
        'INFERENTIAL at 3:7 (dio), weighed as the onset (EXTRACTED)',
        'CITATION at 3:7, with the Holy Spirit named as speaker (EXTRACTED)',
        'INFERENTIAL at 3:10 (dio), inside the quotation, given no weight (EXTRACTED)',
        'WARNING and VOCATIVE at 3:12, weighed as the far side of the close (EXTRACTED)',
        'RP prints no pilcrow at 3:7 and no pilcrow at 3:12 (EXTRACTED)',
        'WEB paragraph start at 3:12, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign sites at 3:9 and 3:10 (EXTRACTED)',
        'allocation seam at 3:9/3:10, where RP and SBLGNT place the forty years differently (EXTRACTED)',
    ],
    [
        f'Allocation at 3:9/3:10: RP ends 3:9 with {R("3.9", 13, 14)} and SBLGNT opens 3:10 with {S("3.10", 0, 1)}, so RP '
        f'and SBLGNT put the same words on different sides of the verse seam and spell the numeral differently (EXTRACTED).',
        'Whether the forty years go with seeing the works or with the anger is not argued from that placement (INFERRED).',
        'At 3:17 the forty years stand with the verb of anger, in the author\'s own question (INFERRED).',
        'SBLGNT carries signs at 3:9 and 3:10, and both are difference verses (EXTRACTED).',
        f'At 3:9 RP reads {R("3.9", 1, 2)} and {R("3.9", 6, 7)}, and SBLGNT reads {S("3.9", 1)} and {S("3.9", 5, 6)} '
        f'(EXTRACTED).',
        f'At 3:10 RP reads {R("3.10", 3, 4)} and SBLGNT reads {S("3.10", 5, 6)} (EXTRACTED).',
        'The psalm is Ps 95:7-11, quoted here in full and quoted again at 3:15, 4:3, 4:5 and 4:7 (INFERRED).',
        'Extent: the quotation runs from the word today in 3:7 to the end of 3:11 (INFERRED), and no rival extent was found '
        'in either witness (INFERRED).',
        'The dio of 3:10 is part of the quoted words and opens nothing (INFERRED).',
        'The verb of anger at 3:10 (G4360) has two places in RP\'s New Testament, 3:10 and 3:17 (MEASURED), and Abbott-Smith '
        'gives it as to be angry with (REPORTED).',
        'The noun for rest (G2663) has 8 occurrences in the letter in RP, at 3:11, 3:18, 4:1, 4:3 (two), 4:5, 4:10 and 4:11 '
        '(MEASURED).',
        'The comment on the psalm lies in the verses after this row, so the type names what the quotation belongs to and not '
        'a comment inside the span (INFERRED).',
    ],
    'LXX-vs-MT: book_strategy_Heb.md states that the hardness entry names 3:7-3:11 among the quotations whose Greek wording '
    'and Hebrew wording diverge, and it does not list the points of difference (REPORTED). No Old Testament text is '
    'available here, so the Greek is quoted from RP as it stands and is not adjusted (UNAVAILABLE).',
    [
        'The opening has the dio and the citation formula at the head of 3:7 (EXTRACTED), against the RP echo of 3:6 at 3:14 '
        '(MEASURED).',
        'The close has a change of voice that the person of the verbs shows (REPORTED), but the dio may govern 3:12 and the '
        'psalm is separated from its comment (INFERRED).',
        'Neither edge argument rests on how the quoted wording compares with an Old Testament text, so the label lowers '
        'nothing by itself (INFERRED).',
    ])

# ---------------------------------------------------------------- 3:12-3:19
row('3.12-3.19', P06, 'warning', 'medium_low', 'warning with mutual exhortation, a renewed quotation and a run of questions',
    [
        f'Onset 3:12, near side: the quotation ends at 3:11 with God speaking in the first person, {R("3.11", 7, 11)} '
        f'(INFERRED).',
        f'Far side: {R("3.12", 0, 2)} heads the verse with the verb of the warning family and a vocative (EXTRACTED), and '
        f'the parsed text gives the verb as a present imperative (REPORTED).',
        'The exposition that motivates this warning is the psalm at 3:7-3:11, with the house comparison of 3:1-3:6 behind '
        'it, and the exhortation that follows is the call that opens 4:1-4:11 (INFERRED).',
        f'Unity: {R("3.13", 0, 2)} sets mutual encouragement against the danger, 3:14 gives the reason with gar and a '
        f'condition, and 3:15 quotes the opening of 3:7-3:11 again (INFERRED).',
        'The three steps of 3:16, 3:17 and 3:18 take up hearing and rebelling from 3:15, the anger and the forty years from '
        '3:9-3:10, and the oath and the rest from 3:11 (INFERRED).',
        f'Close 3:19, near side: {R("3.19", 0, 2)} states the result after the questions, and an inclusio closes on unbelief '
        f'(INFERRED).',
        'The noun for unbelief (G0570) stands 2 times in the letter in RP, at 3:12 and 3:19, and the verb of seeing (G0991) '
        'that opens 3:12 stands again at 3:19 (MEASURED).',
        f'Far side: {R("4.1", 0, 1)} opens an exhortation with oun, and the HORTATORY family lists the verse '
        f'(EXTRACTED).',
        'Evidence against the close: the verb of entering (G1525) stands at 3:18, 3:19 and 4:1 and the noun for rest (G2663) '
        'at 3:18 and 4:1 (MEASURED), a catchword chain from 3:7-3:11 that runs over the seam; the hortatory verb and the '
        'turn from them to us are the second signal that places the cut (INFERRED).',
    ],
    [
        EG('rp', '3.12', 0, 2, 'warning verb and vocative at the head of the verse', 'EXTRACTED'),
        EG('rp', '3.11', 7, 11, 'far side of the onset: the quotation ends in the first person of God', 'INFERRED'),
        E('rp', rng('3.7', '3.11'), 'the psalm that motivates the warning, its full quotation', 'INFERRED'),
        E('rp', rng('3.1', '3.6'), 'the house comparison behind the warning', 'INFERRED'),
        E('rp', rng('3.9', '3.10'), 'anger and forty years, taken up at 3:17', 'MEASURED'),
        EG('rp', '3.13', 0, 2, 'mutual encouragement against the danger', 'INFERRED'),
        E('rp', '3.14', 'gar with a condition', 'INFERRED'),
        E('rp', '3.15', 'the citation formula with the opening words of 3:7-3:11 again', 'EXTRACTED'),
        E('rp', '3.16', 'hearing and rebelling, taken up from 3:15', 'INFERRED'),
        E('rp', rng('3.17', '3.18'), 'two questions on the anger and the oath', 'INFERRED'),
        E('rp', '3.18', 'entering and rest, the chain that crosses the close', 'MEASURED'),
        EG('rp', '3.19', 0, 2, 'near side of the close: the result stated after the questions', 'INFERRED'),
        E('rp', '3.19', 'the noun for unbelief, its other place in the letter being 3:12', 'MEASURED'),
        EG('rp', '4.1', 0, 1, 'far side of the close: the hortatory verb with oun', 'EXTRACTED'),
        E('rp', rng('4.1', '4.11'), 'the exhortation after the warning and the argument under it', 'INFERRED'),
    ],
    [
        'The best cut not taken is 3:15/3:16, giving 3:12-3:15 and 3:16-3:19 (INFERRED).',
        f'For it: 3:15 ends on quoted words, and {R("3.16", 0, 1)} begins a new series of sentences about the wilderness '
        f'generation (INFERRED).',
        f'SBLGNT reads {S("3.16", 0, 1)} there, an interrogative where RP has an indefinite (REPORTED), which makes '
        f'3:16 a question in SBLGNT, as 3:17 and 3:18 are in both witnesses (INFERRED).',
        'Against it: gar and the words for hearing and rebelling make 3:16 a comment on the words quoted in 3:15, and a cut '
        'there parts that comment from its text and opens the frame on unbelief at 3:12 without its close at 3:19 '
        '(INFERRED).',
        'A second rival is 3:14/3:15: the phrase that introduces 3:15 can be joined to 3:13, to 3:14 or to 3:16, and the '
        'Greek does not settle which (INFERRED).',
        'Keeping the verses together avoids deciding that question (INFERRED).',
        'A third rival runs 3:12 on to 4:11 as one exhortation on the rest chain (INFERRED); the result stated at 3:19 and the new call of '
        '4:1 stand against it (INFERRED).',
    ],
    ['G0991', 'G0080', 'G3379', 'G0570', 'G0868', 'G2198', 'G2588', 'G3870', 'G4594', 'G4645', 'G3353', 'G1437', 'G5287',
     'G0949', 'G2722', 'G3894', 'G3893', 'G4360', 'G4098', 'G0544', 'G1410', 'G1525', 'G2663', 'G5399', 'G3767'],
    [
        'WARNING at 3:12 (EXTRACTED)',
        'VOCATIVE at 3:12, weighed with the warning verb (EXTRACTED)',
        'CITATION at 3:15, weighed as a renewed quotation and not as an onset (EXTRACTED)',
        'HORTATORY at 4:1, weighed as the far side of the close (EXTRACTED)',
        'RP prints no pilcrow from 3:12 to 4:1 (EXTRACTED)',
        'WEB paragraph starts at 3:12, 3:16 and 4:1, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign sites at 3:13 and 3:14 (EXTRACTED)',
        'edition question marks at 3:17 and 3:18 in RP and at 3:16, 3:17 and 3:18 in SBLGNT, punctuation, given no weight '
        '(MEASURED)',
    ],
    [
        'SBLGNT carries signs at 3:13 and 3:14, and the difference verses of the span are 3:13, 3:14 and 3:17 (EXTRACTED).',
        f'At 3:13 RP reads {R("3.13", 14, 16)} and SBLGNT reads {S("3.13", 14, 16)} (EXTRACTED).',
        f'At 3:14 RP reads {R("3.14", 2, 4)} and SBLGNT reads {S("3.14", 2, 4)} (EXTRACTED).',
        f'At 3:17 RP reads {R("3.17", 3, 4)} and SBLGNT reads {S("3.17", 3, 4)}, a spelling difference (EXTRACTED).',
        f'At 3:16 the witnesses have the same letters with another accent: RP {R("3.16", 0)} and SBLGNT {S("3.16", 0)} '
        f'(EXTRACTED).',
        'The parsed text gives RP an indefinite pronoun and SBLGNT an interrogative (REPORTED), so RP can be read as saying '
        'that some rebelled but not the whole company that left Egypt, and SBLGNT as asking who rebelled if not that whole company (INFERRED).',
        'No seam rests on that difference (INFERRED).',
        'The quotation at 3:15 renews 3:7-3:11 and stops at the word for the rebellion, where 3:8 goes on (EXTRACTED).',
        'Abbott-Smith gives the verb at 3:12 (G0868) with God as fall away, apostatize (REPORTED).',
        'Abbott-Smith places the noun at 3:14 (G5287) under assurance or confidence and gives substance for 1:3 (REPORTED); '
        'the sense at 3:14 is a divided reading, and no seam rests on it (INFERRED).',
        'What 3:12 and the condition of 3:14 imply about falling away and perseverance is read differently among the '
        'traditions, and this row reports that without deciding it (INFERRED).',
        'The condition of 3:14 repeats words of 3:6 in RP (MEASURED), and the adjective for partakers at 3:14 (G3353) stood '
        'at 3:1 (MEASURED).',
    ],
    'LXX-vs-MT: the words quoted at 3:15 renew 3:7-3:11, and no available file compares their wording at 3:15 with any Old '
    'Testament text (UNAVAILABLE). For 3:7-3:11 itself, book_strategy_Heb.md states that the hardness entry names a '
    'divergence (REPORTED).',
    [
        'The opening is clear: a change of voice after the quotation (INFERRED) with a warning verb and a vocative '
        '(EXTRACTED).',
        'The close at 3:19 has the frame on unbelief (MEASURED), but the rest and entering words run on into 4:1 (MEASURED).',
        'Inside the row the rival cut at 3:15/3:16 is a serious one, and the attachment of 3:15 is undecided (INFERRED).',
        'Those two doubts hold the row below medium (INFERRED).',
    ])

# ---------------------------------------------------------------- 4:1-4:5
row('4.1-4.5', P06, 'quotation_with_exposition', 'medium_low', 'exhortation to fear, grounded in the psalm and in the '
    'seventh-day rest',
    [
        'Onset 4:1, near side: the questions of 3:17-3:18 have been answered, and an inclusio closes on unbelief at 3:19 '
        '(INFERRED).',
        f'Far side: {R("4.1", 0, 1)} heads the verse, and the HORTATORY family lists it (EXTRACTED); the parsed text gives '
        f'the verb as an aorist subjunctive in the first person plural (REPORTED).',
        'The subject turns from the wilderness generation to us, and the promise enters: its noun (G1860) stands 14 times in '
        'the letter in RP, and 4:1 is the earliest place (MEASURED).',
        'Evidence against the onset: oun draws on 3:19, and the entering verb (G1525) at 3:18, 3:19 and 4:1 and the rest '
        'noun (G2663) at 3:11, 3:18 and 4:1 cross the seam as catchwords from 3:7-3:11 (MEASURED); the hortatory verb and '
        'the change of subject are the second signal that places the cut (INFERRED).',
        'This is an edge of the warning 4:1-4:13: the exposition that motivates it is 3:7-3:19, the psalm and its '
        'application, and the exhortation that follows it is 4:14-4:16 (INFERRED).',
        f'Unity: 4:2 sets us beside them with kai gar, 4:3 says that believers enter, {R("4.3", 0, 1)}, and proves it from '
        f'the oath, 4:4 adds the seventh day, and 4:5 sets the oath beside it (INFERRED).',
        f'Close 4:5, near side: the quotation ends at 4:5 with the oath, {R("4.5", 4, 9)}, as at 3:11 and 4:3 (EXTRACTED).',
        f'Far side: the author\'s voice resumes with an inference, {R("4.6", 0, 2)}, and a new step of the argument, that '
        f'some must still enter (INFERRED).',
        f'Evidence against the close: {R("4.6", 5, 6)} has the rest of 4:5 as its antecedent, and oun gathers 4:3-4:5 '
        f'(INFERRED).',
    ],
    [
        EG('rp', '4.1', 0, 1, 'hortatory verb with oun at the head of the verse', 'EXTRACTED'),
        E('rp', rng('3.17', '3.18'), 'the questions answered before the onset', 'INFERRED'),
        E('rp', '3.19', 'far side of the onset: the result stated, and the inclusio closes on unbelief', 'INFERRED'),
        E('rp', rng('3.7', '3.11'), 'the psalm quoted in full, whose oath returns at 4:3 and 4:5', 'INFERRED'),
        E('rp', '3.18', 'entering and rest before the seam', 'MEASURED'),
        E('rp', rng('3.7', '3.19'), 'the exposition that motivates the warning', 'INFERRED'),
        E('rp', rng('4.14', '4.16'), 'the exhortation after the warning', 'INFERRED'),
        E('rp', rng('4.1', '4.13'), 'the warning passage this row opens', 'INFERRED'),
        E('rp', '4.2', 'kai gar, comparing us with them', 'INFERRED'),
        EG('rp', '4.3', 0, 1, 'gar with the entering verb', 'INFERRED'),
        E('rp', rng('4.3', '4.5'), 'three quotations in a row', 'INFERRED'),
        EG('rp', '4.4', 0, 1, 'the citation verb for the seventh-day text', 'EXTRACTED'),
        EG('rp', '4.5', 4, 9, 'near side of the close: the quotation ends on the oath', 'EXTRACTED'),
        EG('rp', '4.6', 0, 2, 'far side of the close: an inference in the author\'s voice', 'INFERRED'),
        E('rp', '3.11', 'the oath in the full quotation', 'EXTRACTED'),
    ],
    [
        'The best cut not taken is 4:2/4:3 (INFERRED).',
        f'For it: {R("4.3", 0, 1)} begins a fresh statement about believers, and a citation verb follows in the verse '
        f'(EXTRACTED).',
        f'Against it: gar ties 4:3 to 4:2, where the hearers of old lacked faith, {R("4.2", 14, 17)}, and 4:3 answers with '
        f'those who believed (INFERRED).',
        f'SBLGNT reads {S("4.2", 14, 17)} at 4:2, another form of the participle in the same case in both parsings '
        f'(REPORTED).',
        'Nothing closes at 4:2, and a cut there would leave 4:1-4:2 without the proof that the rest of 3:11 is still open '
        '(INFERRED).',
        'The entering and rest words stand at 4:1 and 4:3 on both sides of that cut, and the psalm they come from is '
        '3:7-3:11 (MEASURED).',
        'A second rival keeps 4:1-4:11 as one unit between the two hortatory verbs of 4:1 and 4:11 (INFERRED); it is eleven '
        'verses and passes over the new inference at 4:6 (INFERRED).',
    ],
    ['G5399', 'G3767', 'G3379', 'G2641', 'G1860', 'G5302', 'G1525', 'G2663', 'G2097', 'G4786', 'G4102', 'G4100', 'G3660',
     'G2041', 'G2664', 'G3825', 'G1893', 'G0620', 'G3056'],
    [
        'HORTATORY at 4:1, weighed as the onset (EXTRACTED)',
        'CITATION at 4:3 and 4:4, weighed inside the argument and not as onsets (EXTRACTED)',
        'the words kai en touto palin at 4:5 join one quotation to another (INFERRED)',
        'RP prints no pilcrow at 4:1 and no pilcrow at 4:6 (EXTRACTED)',
        'WEB paragraph starts at 4:1 and 4:6, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign sites at 4:2 and 4:3 (EXTRACTED)',
    ],
    [
        'SBLGNT carries signs at 4:2 and 4:3, and both are difference verses (EXTRACTED).',
        f'At 4:2 RP reads {R("4.2", 15)} and SBLGNT reads {S("4.2", 15)} (EXTRACTED).',
        'Both parsings give that participle as accusative plural, agreeing with the hearers of old (REPORTED).',
        f'At 4:3 RP reads {R("4.3", 2, 4)} and SBLGNT reads {S("4.3", 2, 3)}, without the article (EXTRACTED).',
        'The quotations at 4:3 and 4:5 repeat the end of 3:7-3:11, its oath at 3:11, in the same letters in both witnesses '
        '(MEASURED).',
        'The quotation at 4:4 is from the account of the seventh day, Gen 2:2, introduced as said somewhere about that day '
        '(INFERRED).',
        f'Extent at 4:3: the quoted oath ends before {R("4.3", 21, 23)}, which is the author\'s own clause about the works '
        f'and leads into 4:4 (INFERRED).',
        'Whether that clause belongs with the oath or with 4:4 is contested, and no seam rests on it (INFERRED).',
        'At 4:4 the verb of resting (G2664) has God as its subject (INFERRED), and RP has it again at 4:8 and 4:10 '
        '(MEASURED).',
        'Abbott-Smith gives the verb that closes 4:1 (G5302) the sense to come short, fail (REPORTED).',
        'The unit opens with an exhortation, but three of its five verses, 4:3-4:5, are quotation with comment, and '
        'the type follows that weight (INFERRED).',
    ],
    'LXX-vs-MT: at 4:3 and 4:5 the author renews the oath of 3:7-3:11, and no available file compares the wording of these '
    'two verses, or of the seventh-day text at 4:4, with any Old Testament text (UNAVAILABLE). For 3:7-3:11 itself, '
    'book_strategy_Heb.md states that the hardness entry names a divergence (REPORTED).',
    [
        'The entering verb stands on both sides of both edges (MEASURED).',
        'The onset has a hortatory verb at the head of 4:1 (EXTRACTED) after a closed frame at 3:19 (INFERRED), yet its oun '
        'leans on what precedes (INFERRED).',
        'The close has the end of a quotation and a fresh inference, but 4:6 takes its object from 4:5 (INFERRED).',
        'The rival cut at 4:2/4:3 and the larger unit 4:1-4:11 both have real grounds, so the row stays below medium '
        '(INFERRED).',
    ])

# ---------------------------------------------------------------- 4:6-4:11
row('4.6-4.11', P06, 'quotation_with_exposition', 'medium_low', 'argument from the second today to a rest that remains, '
    'closed by an exhortation',
    [
        f'Onset 4:6, near side: the quotation ends at 4:5 on the oath, {R("4.5", 4, 9)} (EXTRACTED).',
        f'Far side: {R("4.6", 0, 2)} opens a new inference in the author\'s voice, a clause of cause whose main verb comes '
        f'at 4:7, {R("4.7", 0, 3)} (INFERRED).',
        f'Evidence against the onset: {R("4.6", 5, 6)} points back to the rest of 4:5, and those who had good news earlier '
        f'were named at 4:2 (INFERRED).',
        'Unity: 4:7 quotes the opening of 3:7-3:11 again and stresses today, 4:8 argues from it with ei gar, 4:9 concludes '
        'with ara, and 4:10 gives the reason with gar (INFERRED).',
        'The verb for what remains (G0620) has three places in the letter in RP, 4:6, 4:9 and 10:26 (MEASURED), so 4:9 gives the conclusion that 4:6 began '
        '(INFERRED).',
        f'Close 4:11, near side: {R("4.11", 0, 2)} draws the exhortation, and {R("4.11", 4, 6)} points back with its '
        f'demonstrative to the rest of 4:9-4:10 (INFERRED).',
        'The noun for disobedience (G0543) stands 2 times in the letter in RP, at 4:6 and 4:11, beside the entering verb in '
        'both verses (MEASURED), so an inclusio closes at 4:11 (INFERRED).',
        'A wider frame closes there too: 4:1 and 4:11 both have a verb of the HORTATORY family with oun (EXTRACTED), and '
        'both have the entering verb and the rest noun (MEASURED).',
        f'Far side: {R("4.12", 0, 5)} changes the subject from us to the word that God speaks (INFERRED).',
        'Evidence against the close: the gar of 4:12 makes it the ground of 4:11, so the cut parts an exhortation from its '
        'reason (INFERRED).',
        'This row lies inside the warning 4:1-4:13: the psalm of 3:7-3:11 motivates it, and the exhortation that follows '
        'the whole is 4:14-4:16 (INFERRED).',
    ],
    [
        EG('rp', '4.6', 0, 2, 'an inference in the author\'s voice at the head of the verse', 'INFERRED'),
        EG('rp', '4.5', 4, 9, 'far side of the onset: the quotation ends on the oath', 'EXTRACTED'),
        E('rp', '4.2', 'good news preached earlier, the verb shared with 4:6', 'MEASURED'),
        EG('rp', '4.7', 0, 3, 'the main verb that completes 4:6', 'INFERRED'),
        E('rp', rng('3.7', '3.11'), 'the psalm whose opening words are quoted again at 4:7', 'MEASURED'),
        E('rp', '4.8', 'ei gar, arguing from the later day', 'INFERRED'),
        E('rp', '4.9', 'ara with the verb for what remains, as at 4:6', 'MEASURED'),
        E('rp', '4.10', 'gar with the rest and the works', 'INFERRED'),
        E('rp', rng('4.9', '4.10'), 'the rest that 4:11 points back to', 'INFERRED'),
        EG('rp', '4.11', 0, 2, 'near side of the close: hortatory verb with oun', 'EXTRACTED'),
        E('rp', '4.11', 'the noun for disobedience, its other place being 4:6', 'MEASURED'),
        E('rp', '4.1', 'the earlier hortatory verb with oun, entering and rest', 'MEASURED'),
        EG('rp', '4.12', 0, 5, 'far side of the close: a new subject, with gar', 'INFERRED'),
        E('rp', rng('4.1', '4.13'), 'the warning passage that holds this row', 'INFERRED'),
        E('rp', rng('4.14', '4.16'), 'the exhortation after the warning', 'INFERRED'),
    ],
    [
        'The best cut not taken is 4:10/4:11, which would give 4:6-4:10 as argument and 4:11-4:13 as exhortation with its '
        'ground (INFERRED).',
        f'For it: {R("4.11", 0, 1)} turns from exposition to exhortation and heads its verse (EXTRACTED), 4:10 ends, like '
        f'4:4, on God at rest (INFERRED), and the gar of 4:12 would stay with the call it grounds (INFERRED).',
        'Against it: the oun of 4:11 is the conclusion of 4:6-4:10, its demonstrative needs the rest just described, and the '
        'two places of the noun for disobedience would fall in different rows (INFERRED).',
        'The wider form of this rival, 4:11-4:16 as one exhortation, meets the same objections and also crosses the change '
        'at 4:14 (INFERRED).',
        'A further rival is 4:7/4:8, where ei gar begins the argument about Joshua (INFERRED); it would part the words '
        'quoted at 4:7 from their comment (INFERRED).',
    ],
    ['G1893', 'G3767', 'G0620', 'G1525', 'G2097', 'G0543', 'G3825', 'G3724', 'G4594', 'G2588', 'G4645', 'G2424', 'G2664',
     'G0686', 'G4520', 'G2663', 'G2041', 'G4704', 'G5262', 'G4098'],
    [
        'CITATION at 4:7, weighed inside the argument and not as an onset (EXTRACTED)',
        'HORTATORY at 4:11, weighed as the conclusion of the argument (EXTRACTED)',
        'ara at 4:9 belongs to a control list and is not an onset family (EXTRACTED)',
        'RP prints no pilcrow at 4:6 and no pilcrow at 4:12 (EXTRACTED)',
        'WEB paragraph starts at 4:6 and 4:8, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign site at 4:7 (EXTRACTED)',
    ],
    [
        'SBLGNT carries a sign at 4:7, the one difference verse of the span (EXTRACTED).',
        f'At 4:7 RP reads {R("4.7", 11, 12)} and SBLGNT reads {S("4.7", 11, 12)} (EXTRACTED).',
        'The quotation at 4:7 renews the opening of 3:7-3:11 and stops before the rebellion, where 3:8 and 3:15 go on '
        '(EXTRACTED).',
        'The word today stands twice in 4:7, once in the author\'s own clause and once in the quoted words (EXTRACTED); '
        'whether its earlier place is already a quotation is a reading (INFERRED).',
        f'The name {R("4.8", 3)} is the same name as at 3:1 and 4:14 (REPORTED), and Abbott-Smith lists 4:8 under Joshua (REPORTED); whether '
        f'the author plays on the shared name is a reading, and no seam rests on it (INFERRED).',
        'The noun for a sabbath rest at 4:9 (G4520) has one place in RP\'s New Testament, 4:9 (MEASURED), and Abbott-Smith '
        'takes it as a metaphor there (REPORTED).',
        'Whether that rest is present, future or both is a divided reading, reported here and not decided (INFERRED).',
        'Who is meant by the one who has entered at 4:10, a believer or Christ, is also divided and moves no seam '
        '(INFERRED).',
        'Abbott-Smith takes the noun at 4:11 (G5262) as an example for warning (REPORTED), and the verb of falling at 4:11 '
        '(G4098) stood at 3:17 of the dead in the wilderness (MEASURED).',
        'The unit ends in an exhortation, but its weight is a quotation with the argument drawn from it, and the type '
        'follows that weight (INFERRED).',
    ],
    'LXX-vs-MT: at 4:7 the author renews the opening of 3:7-3:11, and no available file compares the wording of 4:7 with '
    'any Old Testament text (UNAVAILABLE). For 3:7-3:11 itself, book_strategy_Heb.md states that the hardness entry names a '
    'divergence (REPORTED).',
    [
        'The onset has the end of a quotation (EXTRACTED) and a fresh inference, but 4:6 leans on 4:5 for its object '
        '(INFERRED).',
        'The close has a measured frame, disobedience and entering at 4:6 and 4:11 (MEASURED), against a gar that ties 4:12 '
        'to 4:11 (INFERRED).',
        'The rival at 4:10/4:11 is close to equal in strength, so the row stays below medium (INFERRED).',
    ])

# ---------------------------------------------------------------- 4:12-4:13
row('4.12-4.13', P06, 'exposition', 'medium_low', 'statement on the living word of God that closes the midrash',
    [
        'Onset 4:12, near side: 4:11 ends the exhortation to enter with a purpose clause against falling into disobedience, '
        'and with it an inclusio closes on the noun of 4:6 (INFERRED).',
        f'Far side: {R("4.12", 0, 5)} puts a new subject in place of the hearers and adds a run of predicates to it '
        f'(INFERRED), and the HORTATORY family lists neither 4:12 nor 4:13 (EXTRACTED).',
        'Evidence against the onset: gar makes 4:12 the ground of 4:11, so the break is one of subject and form and not of '
        'argument (INFERRED).',
        f'Close 4:13, near side: the noun logos (G3056) heads the statement at 4:12 and ends it at 4:13, {R("4.13", 15, 19)} '
        f'(MEASURED), and the repeated noun frames the two verses as an inclusio with a possible change of sense (INFERRED).',
        'The heart of 4:12 stood in the psalm at 3:8 and 3:10 and in its application at 3:12, 3:15 and 4:7 (MEASURED), so '
        'the statement also looks back over the whole exposition of the psalm and not to 4:11 alone (INFERRED).',
        f'Far side: {R("4.14", 0, 3)} is one of the two places of that opening formula in the letter (EXTRACTED), and it '
        f'brings a new topic, the high priest (INFERRED).',
        'RP has a pilcrow at 4:14, which informs the seam and does not decide it (EXTRACTED).',
        'This row ends the warning 4:1-4:13: the exposition that motivates the warning is 3:7-3:19, and the exhortation and '
        'reassurance that follow it are 4:14-4:16 (INFERRED).',
    ],
    [
        EG('rp', '4.12', 0, 5, 'a new subject at the head of the verse, with gar', 'INFERRED'),
        E('rp', '4.11', 'far side of the onset: the exhortation ends on disobedience', 'INFERRED'),
        E('rp', '4.6', 'the noun for disobedience, its other place in the letter', 'MEASURED'),
        E('rp', '4.12', 'the noun logos opens the statement', 'MEASURED'),
        EG('rp', '4.13', 15, 19, 'near side of the close: the noun logos ends the statement', 'MEASURED'),
        E('rp', rng('3.7', '3.11'), 'the psalm that names the heart at 3:8 and 3:10', 'MEASURED'),
        E('rp', '3.12', 'the heart and the living God', 'MEASURED'),
        E('rp', '3.15', 'the heart in the renewed quotation', 'MEASURED'),
        E('rp', '4.7', 'the heart in the renewed quotation', 'MEASURED'),
        EG('rp', '4.14', 0, 3, 'far side of the close: echontes oun with the high priest', 'EXTRACTED'),
        E('rp', rng('3.7', '3.19'), 'the exposition that motivates the warning', 'INFERRED'),
        E('rp', rng('4.1', '4.13'), 'the warning this row ends', 'INFERRED'),
        E('rp', rng('4.14', '4.16'), 'the exhortation and reassurance after the warning', 'INFERRED'),
    ],
    [
        'The best cut not taken is 4:10/4:11, with 4:11-4:13 as one unit of exhortation and ground (INFERRED).',
        'For it: gar at 4:12 gives the reason for the diligence urged at 4:11, and a ground is usually kept with its '
        'exhortation (INFERRED).',
        'Against it: 4:11 is bound backwards by oun, by its demonstrative and by the noun it shares with 4:6, and the two '
        'verses on the word have their own subject and their own frame (INFERRED).',
        'A wider rival runs from 4:11 to 4:16 as one exhortation (INFERRED); the echontes oun at 4:14 (EXTRACTED) and the '
        'new subject there stand against it (INFERRED).',
        'A third rival attaches 4:12-4:13 to the verses that follow, because 4:14-4:16 answers exposure before God with a '
        'high priest (INFERRED); the oun of 4:14 reaches back past 4:13 to 2:17-3:1, where the high priest was named '
        '(INFERRED).',
    ],
    ['G2198', 'G3056', 'G1756', 'G2924', 'G1761', 'G2588', 'G5136', 'G1799', 'G0543', 'G4704', 'G3767', 'G0749'],
    [
        'ECHONTES_OUN at 4:14, weighed as the far side of the close (EXTRACTED)',
        'HORTATORY at 4:14, later in its sentence (EXTRACTED)',
        'no onset family lists 4:12 or 4:13 (EXTRACTED)',
        'RP pilcrow at 4:14, which informs the close (EXTRACTED)',
        'WEB paragraph start at 4:14, formatting, given no weight (EXTRACTED)',
        'SBLGNT sign site at 4:12 (EXTRACTED)',
    ],
    [
        'SBLGNT carries a sign at 4:12, the one difference verse of the span (EXTRACTED).',
        f'At 4:12 RP reads {R("4.12", 18, 21)} and SBLGNT reads {S("4.12", 18, 20)} (EXTRACTED).',
        f'The closing words of 4:13 can be read as our account to him or as our speech about him (INFERRED); the words '
        f'{R("4.13", 17, 19)} come back at 5:11, where the author speaks of what he has to say (MEASURED).',
        'No seam rests on that choice (INFERRED).',
        'The pronouns of 4:13 pass from the word to God without naming him again, and where the change falls is a reading '
        '(INFERRED).',
        'The verb of living (G2198) describes God at 3:12 and the word at 4:12 (MEASURED).',
        'Abbott-Smith calls the sense of the participle at 4:13 (G5136) doubtful and reports laid open among the proposals '
        '(REPORTED), and the verb has one place in RP\'s New Testament (MEASURED).',
        'Whether the word at 4:12 means the psalm just expounded, divine speech in general or Christ is a divided '
        'reading, reported here and not decided (INFERRED).',
        'The two verses also serve the warning around them, but they hold no threat with an argument of their own, so they '
        'are typed by their form as a statement (INFERRED).',
    ],
    '',
    [
        'The close is the better edge: the formula at 4:14 (EXTRACTED) follows a repeated noun at 4:13 (MEASURED).',
        'The onset is weaker: gar binds 4:12 to 4:11, and the rival 4:11-4:13 is close to equal in strength (INFERRED).',
        'The weaker edge sets the level (INFERRED).',
    ])

with open(sys.argv[1], 'w', encoding='utf-8', newline='\n') as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(rows), 'rows written')
