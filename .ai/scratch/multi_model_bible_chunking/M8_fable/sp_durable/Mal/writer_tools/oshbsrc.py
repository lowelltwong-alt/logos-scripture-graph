"""Reconstruct OSHB verse lines (pointed text, maqqef joins, ketiv in running text) and per-word
morph/lemma from the pinned OSHB files. Read-only."""
import xml.etree.ElementTree as ET
D='/home/user/logos-scripture-graph/data/candidate/original_language_evidence/canonical_source_views/openscriptures_oshb/files/'
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def load(book):
    out={}
    for v in ET.parse(D+book+'.xml').iter(NS+'verse'):
        s=''; words=[]; qere=[]
        for e in v:
            if e.tag==NS+'w':
                if s and not s.endswith('־'): s+=' '
                s+=e.text.replace('/','')
                words.append({'t':e.text.replace('/',''),'morph':e.get('morph'),'lemma':e.get('lemma'),'type':e.get('type')})
            elif e.tag==NS+'seg':
                if e.get('type')=='x-maqqef': s+='־'
                elif e.get('type')=='x-sof-pasuq': s+='׃'
                elif e.get('type')=='x-paseq': s+=' ׀'
            elif e.tag==NS+'note':
                for w in e.iter(NS+'w'):
                    if w.get('n') is not None or True:
                        p=None
                for r in e.iter(NS+'rdg'):
                    for w in r.iter(NS+'w'):
                        qere.append({'t':w.text.replace('/',''),'morph':w.get('morph'),'lemma':w.get('lemma'),'rdg':r.get('type')})
        o=v.get('osisID').split('.'); out[(int(o[1]),int(o[2]))]={'line':s,'tok':s.rstrip('׃').split(' '),'words':words,'qere':qere}
    return out
