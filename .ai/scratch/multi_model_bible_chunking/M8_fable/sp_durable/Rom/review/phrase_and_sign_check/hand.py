import re,sys
exec(open('chk.py',encoding='utf-8').read().split('def pv(')[0])
f=lambda D,p:[f'{c}:{v}' for (c,v),t in sorted(D.items()) if re.search(p,' '+t[0]+' ')]
for n,D in ED.items():
    print(n,'Jew+Greek',f(D,r' ιουδαι\S* .*ελλην'))
    print(n,'righteousness of God',f(D,r' δικαιοσυν\S* (γαρ |δε )?(του )?θεου| θεου δικαιοσυν| του θεου δικαιοσυν'))
    print(n,'law stem to 2:16',[x for x in f(D,r' (\S*ανομ\S*|νομ\S*)') if tuple(map(int,x.split(':')))<=(2,16)],'anom in ch.4',[x for x in f(D,r' ανομ') if x[:2]=='4:'])
    print(n,'olive',f(D,r'ελαι'),'root',[x for x in f(D,r' ριζ') if x[:3]=='11:'],'branch',f(D,r'κλαδ'),'graft',f(D,r'κεντρ'))
    print(n,'three words 4:17/18',set('πατερα πολλων εθνων'.split())<=set(D[(4,17)][0].split())&set(D[(4,18)][0].split()))
    print(n,'8:29-30',[w for v in(29,30) for w in D[(8,v)][0].split() if re.search('(ω|ε)σεν$|εγνω$',w)])
