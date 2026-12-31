import sys, json, re, unicodedata
B = 'C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/'
sys.path.insert(0, B + 'tools')
import rev_lib as R
OUT = 'C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W4/work/'
ext = [json.loads(l) for l in open(B + 'review/extracts/W4_word_study.v1.jsonl', encoding='utf-8')]
words = {r['id']: r for r in ext[1:] if 'token' in r}
lem = {r['key']: r for r in ext[1:] if 'headwords' in r}
def pc(w): return '%s [%s %s] %s' % (w['parse_code'].get('value'), w['parse_code'].get('tier'), w['parse_code'].get('src'), w['parse_decoded'].get('summary') or json.dumps(w['parse_decoded'].get('value'), ensure_ascii=False))
def show(w):
    t = words.get((w.get('twin') or {}).get('value') or '')
    print('  ', w['id'], w['token'], '| lemma', w['lemma'].get('value'), w['lemma'].get('tier'), w['lemma'].get('src'), '| keys', w['lexeme_keys'], w.get('contested_keys', ''), '|', pc(w), '| alt', {k: v for k, v in w['parse_code'].items() if k not in ('value', 'tier', 'src')})
    if t: print('        twin', t['id'], t['token'], '|', pc(t))
# 1. twins of identical form with different decoded case/gender/number/person/mood
print('=== DISAGREE')
norm = lambda s: unicodedata.normalize('NFC', re.sub('[\u2e00-\u2e05,.;\u00b7\u0387]', '', s)).lower()
def gr(s):  # grave to acute fold
    d = unicodedata.normalize('NFD', s).replace('\u0300', '\u0301'); return unicodedata.normalize('NFC', d)
F = ('case', 'gender', 'number', 'person', 'mood')
n = 0
for w in words.values():
    if w['witness'] != 'rp': continue
    t = words.get((w.get('twin') or {}).get('value') or '')
    if not t: continue
    a = w['parse_decoded'].get('value') or {}; b = t['parse_decoded'].get('value') or {}
    if not isinstance(a, dict) or not isinstance(b, dict): continue
    d = {k: (a.get(k), b.get(k)) for k in F if a.get(k) and b.get(k) and str(a.get(k)).lower()[:4] != str(b.get(k)).lower()[:4]}
    if d:
        n += 1
        print(('IDENT ' if gr(norm(w['token'])) == gr(norm(t['token'])) else 'forms differ ') + w['id'], w['token'], w['parse_code']['value'], '//', t['id'], t['token'], t['parse_code']['value'], d)
print('n', n)
print('contested', [(w['id'], w['token'], w['contested_keys']) for w in words.values() if w.get('contested_keys')])
print('sample decoded', json.dumps(words['rp:Rev.6.1:1'], ensure_ascii=False)[:1500])
# 2. named tokens
want = {
 '6:1': ['μίαν', 'Ἔρχου', 'ἴδε', 'ἤνοιξεν', 'εἶδον'], '6:2': ['ἐδόθη', 'στέφανος', 'ἐξῆλθεν', 'λευκός', 'ἰδού', 'ἰδοὺ'],
 '6:3': ['δευτέραν', 'Ἔρχου', 'ζῴου'], '6:4': ['πυρός', 'πυρρός', 'μάχαιρα', 'ἐδόθη', 'αὐτῷ'], '6:5': ['τρίτην', 'ζυγὸν', 'μέλας'],
 '6:6': ['φωνὴν', 'λέγουσαν', 'ἀδικήσῃς', 'μέσῳ'], '6:7': ['τετάρτην', 'Ἔρχου', 'ἴδε'], '6:8': ['αὐτῷ', 'αὐτοῖς', 'αὐτοῦ', 'ἐδόθη', 'ἐξουσία', 'τέταρτον', 'χλωρός'],
 '6:9': ['πέμπτην', 'εἶδον', 'θυσιαστηρίου', 'ψυχὰς'], '6:10': ['ἔκραξαν', 'λέγοντες', 'πότε'], '6:11': ['ἐδόθη', 'ἐρρέθη', 'αὐτοῖς', 'ἀναπαύσωνται', 'ἀναπαύσονται', 'χρόνον', 'μικρόν', 'λευκή', 'στολὴ'],
 '6:12': ['ἕκτην', 'σεισμὸς'], '6:14': ['αὐτῶν', 'ἐκινήθησαν', 'ὄρος', 'νῆσος', 'οὐρανὸς', 'ἀπεχωρίσθη'], '6:15': ['βασιλεῖς', 'ἔκρυψαν', 'δοῦλος'], '6:16': ['λέγουσιν'], '6:17': ['αὐτοῦ', 'αὐτῶν', 'δύναται'],
 '7:2': ['ἀγγέλοις', 'ἔκραξεν', 'ἄγγελον'], '7:3': ['ἀδικήσητε', 'ἄχρι', 'οὗ', 'σφραγίσωμεν'], '7:4': ['ἐσφραγισμένων', 'ἐσφραγισμένοι', 'ἀριθμὸν', 'ἤκουσα'], '7:5': ['ἐσφραγισμέναι', 'ἐσφραγισμένοι'], '7:8': ['ἐσφραγισμέναι', 'ἐσφραγισμένοι'],
 '7:9': ['ὄχλος', 'ἑστῶτας', 'ἑστῶτες', 'περιβεβλημένους', 'στολὰς', 'λευκάς', 'φοίνικας', 'φοίνικες'], '7:10': ['κράζουσιν', 'κράζουσι'], '7:11': ['εἱστήκεισαν', 'ἔπεσον', 'ἔπεσαν', 'προσεκύνησαν', 'ἄγγελοι'], '7:12': ['λέγοντες', 'Ἀμήν', 'ἀμήν'],
 '7:13': ['ἀπεκρίθη', 'λέγων', 'μοι', 'περιβεβλημένοι', 'πρεσβυτέρων'], '7:14': ['εἶπον', 'εἴρηκα', 'εἶπέν', 'αὐτῷ', 'μοι'], '7:15': ['Διὰ', 'τοῦτό', 'εἰσιν', 'λατρεύουσιν', 'σκηνώσει'], '7:16': ['πεινάσουσιν', 'διψήσουσιν', 'πέσῃ'],
 '7:17': ['ποιμαίνει', 'ποιμανεῖ', 'ὁδηγεῖ', 'ὁδηγήσει', 'ἐξαλείψει', 'θεὸς'], '8:1': ['ἑβδόμην', 'ἤνοιξεν', 'ἐγένετο', 'σιγὴ', 'ἡμιώριον', 'ὅτε', 'ὅταν'], '8:2': ['εἶδον', 'ἀγγέλους', 'ἐδόθησαν', 'σάλπιγγες', 'ἑστήκασιν'], '8:3': ['ἄλλος', 'ἦλθεν', 'ἐστάθη', 'θυσιαστηρίου', 'λιβανωτὸν'],
 '8:5': ['εἴληφεν', 'λιβανωτόν', 'ἐγέμισεν', 'αὐτὸν', 'πυρὸς', 'ἔβαλεν', 'ἐγένοντο', 'βρονταὶ'] }
strip = lambda s: re.sub('[\u2e00-\u2e05,.;\u00b7\u0387\\[\\]]', '', s)
print('=== TOK')
for vv, toks in want.items():
    ref = 'Rev.' + vv.replace(':', '.'); print(ref)
    for w in words.values():
        if w['ref'] == ref and strip(w['token']) in toks:
            if w['witness'] == 'sbl' and (w.get('twin') or {}).get('value') in words and strip(words[w['twin']['value']]['token']) in toks: continue
            show(w)
def gl(k):
    r = lem.get(k)
    if not r: return print('LEM', k, 'ABSENT')
    L = r['lexicon']
    print('LEM', k, r['headwords'].get('value'), '| TBESG', [(x['tier'], x['columns']['gloss']) for x in L['tbesg']][:2], '| AS', [(x['tier'], x['key'], re.sub(r'\s+', ' ', x['text_plain'])[:420]) for x in L['abbott_smith']][:1])
print('=== LEM')
for k in sorted({k for vv, toks in {'6:4': ['πυρός', 'πυρρός'], '6:5': ['ζυγὸν'], '8:3': ['λιβανωτὸν'], '8:5': ['ἔβαλεν'], '6:1': ['μίαν', 'Ἔρχου'], '7:3': ['σφραγίσωμεν', 'ἄχρι'], '6:8': ['χλωρός', 'ἐξουσία'], '8:1': ['σιγὴ', 'ἡμιώριον'], '7:17': ['ποιμαίνει']}.items() for w in words.values() if w['ref'] == 'Rev.' + vv.replace(':', '.') and strip(w['token']) in toks for k in w['lexeme_keys'] + w.get('contested_keys', [])}): gl(k)
print('GREEK_RUN', R.GREEK_RUN.pattern)
for r in (json.loads(l) for l in open(OUT + 'W4_rows.copy.jsonl', encoding='utf-8')):
    c = 0
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str): c += len([m for m in R.GREEK_RUN.finditer(s) if re.search('[\u0370-\u03ff\u1f00-\u1fff]', m.group(0))])
    print(r['decision_id'], 'GREEK_RUN count', c, 'claimed', re.search(r'(\d+) Greek runs', r['device_notes']).group(1), end='; ')
