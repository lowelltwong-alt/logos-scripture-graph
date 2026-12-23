from common import *
i=json.load(open(SP+r'\Heb\heb_device_inventory.json',encoding='utf-8'))
fm=i['citation_sweep_constants']['family_members']
FR={};FS={}
for f,ms in fm.items():
    r=set();s=set()
    for m in ms:
        e=i['formulae'][m]; r|=set(x.replace('Heb.','').replace('.',':') for x in e['verses_rp']); s|=set(x.replace('Heb.','').replace('.',':') for x in e['verses_sbl'])
    FR[f]=r;FS[f]=s
if __name__=='__main__':
    R=rows(2)
    fams=sorted(FR,key=len,reverse=True)
    for r in R:
        sig=r['observed_substrate_signals']
        for line in sig:
            m=re.match(r'^((?:[A-Z_]{4,}(?:, | and )?)+) at ([0-9:, and]+?)(?:,? (?:in|on|with|weighed|inside|and not|the verse|so|where|before|after|as|beside|\(|stand)|\s*\(|$)',line)
            if not m: continue
            fl=re.findall(r'[A-Z_]{4,}',m.group(1)); vs=re.findall(r'\d+:\d+',m.group(2))
            for f in fl:
                if f not in FR: print('?fam',r['decision_id'][-3:],f); continue
                for v in vs:
                    if v not in FR[f]: print('MISMATCH',r['decision_id'][-3:],f,v,'| RP verses:',sorted(FR[f],key=lambda x:tuple(map(int,x.split(':'))))[:40] if False else '', line[:120])
    print('done')
