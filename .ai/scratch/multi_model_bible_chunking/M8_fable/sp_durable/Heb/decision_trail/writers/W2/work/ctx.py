import re
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/'
def L(f):
    d={}
    for l in open(H+f,encoding='utf-8',newline='').read().split('\n'):
        if '\t' in l:
            r,t=l.split('\t',1); d[r]=t
    return d
rp,sb=L('Heb_rp.txt'),L('Heb_sbl.txt')
refs=list(rp)
i=refs.index('Heb.2.16'); j=refs.index('Heb.4.16')
for r in refs[i:j+1]:
    print(r); print('  RP ',rp[r])
    if sb[r]!=rp[r]: print('  SBL',sb[r])
