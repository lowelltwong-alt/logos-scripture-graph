"""View for CR5: the two neighbour rows of Acts' fix round that no record reader read whole (M8-Acts-035, M8-Acts-083). Every statement numbered; texts, layout marks and
word counts beside them, all cut from the files by this script, nothing typed. usage, from sp_durable: mk_view_CR5.py OUT.md ITEMS.json   (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
SP = Path.cwd(); sys.path.insert(0, str(SP / 'Acts' / 'tools')); sys.dont_write_bytecode = True; import acts_lib  # noqa: E402
ROWS = 'Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl'; IDS = ('M8-Acts-035', 'M8-Acts-083')
for o in sys.argv[1:3]:
    if Path(o).exists(): sys.exit('REFUSED: exists: ' + o)
rows = [json.loads(l) for l in open(ROWS, encoding='utf-8') if l.strip()]; POS_R = {r['decision_id']: i for i, r in enumerate(rows)}
W = acts_lib.load_witnesses(); ALLV = sorted(set(W['rp']) | set(W['web']) | set(W['sbl'])); POS = {v: i for i, v in enumerate(ALLV)}
PM = json.load(open('Acts/pmarks_Acts.json', encoding='utf-8')); DEV = json.load(open('Acts/acts_device_inventory.json', encoding='utf-8'))
LEM = {}
for x in open('Acts/lexical/acts_lemmas.v1.jsonl', encoding='utf-8'):
    d = json.loads(x); LEM.setdefault(d['key'], d)
TEXT = ('boundary_rationale', 'strongest_rejected_alternative', 'counterevidence', 'device_notes'); LISTS = ('boundary_evidence_refs', 'observed_substrate_signals')
ONE = ('literature_type_guess', 'unit_type', 'parent_collection', 'confidence')
SPLIT = re.compile(r'(?<=\]\.)\s+'); REF = re.compile(r'Acts\.(\d+)\.(\d+)(?:-Acts\.(\d+)\.(\d+))?'); REF2 = re.compile(r'(?<![\w.:])(\d{1,2}):(\d{1,2})(?:-(\d{1,2}))?(?![\d:])')
def wrap(t, n=900):
    out = []
    for line in t.split('\n'):
        while len(line) > n:
            k = line.rfind(' ', 0, n); out.append(line[:k]); line = line[k + 1:]
        out.append(line)
    return out
def run(a, b): return ALLV[POS[a]:POS[b] + 1]
def refs(t):
    s = set()
    for m in REF.finditer(t):
        a = (int(m[1]), int(m[2])); s.update(run(a, (int(m[3]), int(m[4]))) if m[3] else [a])
    for m in REF2.finditer(t):
        a = (int(m[1]), int(m[2]))
        if a in POS: s.update(run(a, (a[0], int(m[3]))) if m[3] else [a])
    return {v for v in s if v in POS}
name = lambda v: 'Acts.%d.%d' % v; short = lambda v: '%d:%d' % v
out = ['# View CR5: two passages of Acts to be checked whole', '', 'Everything here is cut from the files of the record by a script. Part 1 holds the two rows, with every statement numbered. Part 2 holds the verses in the two Greek editions and the English. Part 3 holds the layout marks of those verses. Part 4 holds word counts and one dictionary entry.', '']
items, verses, tags = [], {}, {}
out += ['# PART 1: THE TWO ROWS', '']
for rid in IDS:
    i = POS_R[rid]; r = rows[i]; a, b = [tuple(int(x) for x in s.split('.')[1:]) for s in r['span'].split('-')]
    need = set(run(ALLV[max(0, POS[a] - 8)], ALLV[POS[b] + 6])); tags[rid] = r['strong_or_hebrew_tags_used']
    out += ['======== ROW %s | span %s' % (rid, r['span']), 'The row before: %s, span %s. The row after: %s, span %s.' % (rows[i - 1]['decision_id'], rows[i - 1]['span'], rows[i + 1]['decision_id'], rows[i + 1]['span']), '']
    def item(field, text):
        items.append({'n': 'S%03d' % (len(items) + 1), 'row': rid, 'field': field, 'text': text}); return items[-1]['n']
    out += ['%s | the passage begins at %s: is that a right place to begin it?' % (item('edge_start', short(a)), short(a)), '%s | the passage ends at %s: is that a right place to end it?' % (item('edge_end', short(b)), short(b)), '']
    for f in TEXT:
        out.append('-- ' + f); need |= refs(r[f])
        for s in [x for part in r[f].split('\n') for x in SPLIT.split(part)]: out += wrap('%s | %s' % (item(f, s), s))
        out.append('')
    for f in LISTS:
        out.append('-- ' + f)
        for s in r[f]: need |= refs(s); out.append('%s | %s' % (item(f, s), s))
        out.append('')
    for f in ONE: out.append('%s | %s: %s' % (item(f, r[f]), f, r[f]))
    out += ['%s | strong_or_hebrew_tags_used: %s  (does each number belong to a word this row speaks of? see Part 4)' % (item('strong_or_hebrew_tags_used', ', '.join(tags[rid])), ', '.join(tags[rid])), '', 'Files the row names as its sources (for your information, no statement to judge): ' + '; '.join(r['provenance']), '']
    for t in tags[rid]:
        for w in ('rp', 'sbl'): pass
    verses[rid] = need
out += ['# PART 2: THE VERSES', '', 'RP is Robinson-Pierpont, the primary Greek text. SBLGNT is the second Greek text; its small signs ⸀ ⸁ ⸂ ⸃ stand in the bytes and mark places where editions differ. WEB is the English. "(not printed)" means that edition has no such verse.', '']
for rid in IDS:
    out += ['======== VERSES FOR %s' % rid, '']
    for v in sorted(verses[rid], key=POS.get): out += [name(v)] + [x for w, k in (('RP', 'rp'), ('SBLGNT', 'sbl'), ('WEB', 'web')) for x in wrap('  %s: %s' % (w, W[k].get(v, '(not printed)')))]
    out.append('')
out += ['# PART 3: LAYOUT MARKS OF THESE VERSES', '', 'A pilcrow is RP\'s paragraph sign. "signs" counts the places SBLGNT marks. Marks inside a verse are listed as such.', '']
rs, ws, wm, rm, sg = set(PM['rp_paragraph_starts']), set(PM['web_paragraph_starts']), set(PM['web_paragraph_midverse']), PM['rp_paragraph_midverse'], PM['sbl_variant_sites']
for rid in IDS:
    out += ['======== MARKS FOR %s' % rid]
    for v in sorted(verses[rid], key=POS.get):
        k = name(v); m = [x for x, y in (('RP pilcrow at the start', k in rs), ('RP pilcrow inside', k in rm), ('WEB paragraph start', k in ws), ('WEB paragraph start inside', k in wm)) if y]
        if k in sg: m.append('SBLGNT signs: ' + ', '.join('%s %d' % z for z in sg[k].items()))
        out.append('%s: %s' % (k, '; '.join(m) or 'none'))
    out.append('')
eg = DEV['formulae']['egeneto_de']; dis = [x for x in eg['witness_disagreements'] if x['verse'] == 'Acts.15.39']
out += ['The scene-opening formula «ἐγένετο δέ» as the record\'s own sweep has it at 15:39: ' + json.dumps(dis, ensure_ascii=False), '']
out += ['# PART 4: WORD COUNTS IN ACTS', '', 'One line for each Strong\'s number the rows use: the headword, how often it stands in RP\'s Acts and where, and the same for SBLGNT. A verse is listed once for each time the word stands in it.', '']
for rid in IDS:
    out.append('======== WORDS FOR %s' % rid)
    for t in tags[rid]:
        d = LEM.get(t)
        if not d: sys.exit('REFUSED: no word entry for ' + t)
        o = d['book_occurrences']; f = lambda w: '%d (%s)' % (o[w]['count'], ', '.join(x[5:].replace('.', ':') for x in o[w]['refs']))
        if o['rp']['count'] != len(o['rp']['refs']): sys.exit('REFUSED: count of ' + t)
        out += wrap('%s %s | RP: %s | SBLGNT: %s' % (t, d['headwords']['value'][0], f('rp'), f('sbl')))
    out.append('')
e = LEM['G3948']['lexicon']['abbott_smith'][0]; tx = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', e['text'])).strip()
out += ['Abbott-Smith, Manual Greek Lexicon of the New Testament (public domain), the entry for G3948, with the markup taken out: ' + tx, '', 'END OF VIEW CR5']
t = '\n'.join(out) + '\n'
if '\r' in t: sys.exit('REFUSED: CR')
miss = [x['n'] for x in items if x['text'][:80] not in ' '.join(t.split('\n'))]
if miss: sys.exit('REFUSED: not in the view: %s' % miss)
Path(sys.argv[1]).write_bytes(t.encode('utf-8'))
Path(sys.argv[2]).write_bytes((json.dumps({'schema': 'm8_acts_confirm_items_CR5.v1', 'rows_file': ROWS, 'rows_sha256': hashlib.sha256(Path(ROWS).read_bytes()).hexdigest(), 'view_sha256': hashlib.sha256(t.encode('utf-8')).hexdigest(), 'items': items}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
print('items', len(items), 'per row', [sum(x['row'] == r for x in items) for r in IDS], 'bytes', len(t.encode('utf-8')), 'lines', len(out), 'longest', max(map(len, out)), 'verses', [len(verses[r]) for r in IDS])
