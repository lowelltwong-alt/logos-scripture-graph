import re,hashlib
B='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable'
brief=open(B+'/Heb/writer_lanes/BRIEF_W2_e2.md',encoding='utf-8').read()
n=bad=0
for m in re.finditer(r'^\| `(SP[^`]+)` \| `([0-9a-f]{64})` \|',brief,re.M):
    p=m.group(1).replace('\\','/').replace('SP',B,1)
    d=open(p,'rb').read(); n+=1
    ok=hashlib.sha256(d).hexdigest()==m.group(2)
    bad+=not ok
    print('OK ' if ok else 'BAD',len(d),m.group(1))
print(n,'pins',bad,'bad')
