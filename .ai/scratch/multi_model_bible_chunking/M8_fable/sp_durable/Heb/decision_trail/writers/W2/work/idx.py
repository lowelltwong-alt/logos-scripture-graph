import sys
H='C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb'
def rd(f): return dict(l.split('\t',1) for l in open(f'{H}/{f}',encoding='utf-8',newline='').read().split('\n') if '\t' in l)
d={'rp':rd('Heb_rp.txt'),'sbl':rd('Heb_sbl.txt')}
w=sys.argv[1]
for r in sys.argv[2:]: print(w,r,' '.join(f'{i}:{x}' for i,x in enumerate(d[w]['Heb.'+r].split())))
