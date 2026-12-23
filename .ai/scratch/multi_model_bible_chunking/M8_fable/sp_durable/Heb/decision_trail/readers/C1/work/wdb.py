import json,pickle,os
EX=r'C:\Users\lowel\AppData\Local\Temp\claude\s\768519703158\scratchpad\heb\review\extracts'
W={}; LM={}
for n in range(1,9):
    for l in open(EX+r'\Heb_extract_P%d.v1.jsonl'%n,encoding='utf-8'):
        if not l.strip(): continue
        x=json.loads(l)
        if 'id' in x and 'witness' in x: W[x['id']]=x
        elif 'schema' in x: pass
        else:
            k=x.get('key') or x.get('lexeme_key') or x.get('id')
            LM.setdefault(str(k),x)
if __name__=='__main__':
    print(len(W),len(LM))
    ks=list(LM.items())[:2]
    for k,v in ks: print(k,json.dumps(v,ensure_ascii=False)[:1800])
