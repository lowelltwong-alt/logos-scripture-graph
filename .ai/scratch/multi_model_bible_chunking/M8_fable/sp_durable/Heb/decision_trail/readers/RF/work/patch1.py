import re
p='t.py'; s=open(p,encoding='utf-8').read()
old="""            if 'w' in which: print(c, 'WEB', wb[k])"""
new="""            if 'w' in which: print(c, 'WEB', webd().get(c, '?'))"""
assert s.count(old)==1; s=s.replace(old,new)
old2="def cv(k):"
new2='''def webd():
    d = {}; ch = 0; cur = None
    with open(SP + '\\\\Heb\\\\Heb_web_clean.txt', encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\\n').rstrip('\\r')
            m = re.match(r'=+ HEBREWS (\\d+) =+', line)
            if m: ch = int(m.group(1)); continue
            m = re.match(r'\\[v\\] (\\d+) ?(.*)', line)
            if m: cur = '%d:%d' % (ch, int(m.group(1))); d[cur] = m.group(2); continue
            if cur and line.strip(): d[cur] += ' ' + re.sub(r'^\\s*\\|\\w+\\s*', '/ ', line) if line.strip() != '¶' else ' ¶'
    return d
def cv(k):'''
assert s.count(old2)==1; s=s.replace(old2,new2)
s=s.replace("rp, o = load('Heb_rp.txt'); sb, _ = load('Heb_sbl.txt'); wb, _ = load('Heb_web_clean.txt')","rp, o = load('Heb_rp.txt'); sb, _ = load('Heb_sbl.txt')")
s=s.replace("    for n in ('Heb_rp.txt', 'Heb_sbl.txt', 'Heb_web_clean.txt'):","    for n in ('Heb_rp.txt', 'Heb_sbl.txt'):")
open(p,'w',encoding='utf-8',newline='\n').write(s)
