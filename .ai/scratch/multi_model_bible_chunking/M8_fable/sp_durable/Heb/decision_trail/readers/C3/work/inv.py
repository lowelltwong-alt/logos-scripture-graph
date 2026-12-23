import json,sys
d=json.load(open("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Heb/heb_device_inventory.json",encoding='utf8'))
f=d['formulae']
def key(v): return tuple(map(int,v.replace('Heb.','').split('.')))
def show(a,b,ed='verses_rp'):
    lo,hi=key(a),key(b)
    for fid,val in f.items():
        vs=val.get(ed) or []
        hit=[x for x in vs if lo<=key(x)<=hi]
        if hit: print(fid,'|',val.get('family'),'|',[h.replace('Heb.','') for h in hit])
if __name__=='__main__': show(sys.argv[1],sys.argv[2],*(sys.argv[3:4]))
