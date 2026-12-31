import json,sys,importlib.util,difflib
SP=r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom/"
spec=importlib.util.spec_from_file_location("rom_lib",SP+"tools/rom_lib.py"); rl=importlib.util.module_from_spec(spec); sys.modules["rom_lib"]=rl; spec.loader.exec_module(rl)
pm=json.load(open(SP+"pmarks_Rom.json",encoding="utf-8"))
def rd(p):
    d={}
    for l in open(SP+p,encoding="utf-8",newline=""):
        l=l.rstrip("\n");
        if not l: continue
        k,t=l.split("\t",1); d[k]=t
    return d
rp=rd("Rom_rp.txt"); sb=rd("Rom_sbl.txt")
def refs():
    for c,n in ((9,33),(10,21),(11,33)):
        for v in range(29 if c==9 else 1,n+1): yield f"Rom.{c}.{v}"
sk=rl.skeleton if hasattr(rl,'skeleton') else sys.modules['greek_lib'].skeleton
sv=pm['sbl_variant_sites']; diff=set(pm['rp_sbl_differences'])
print("SIGN SITES in range:",[r for r in refs() if r in sv])
print("sample sign entry:",json.dumps(sv.get('Rom.10.1'),ensure_ascii=False))
for r in refs():
    if r in diff or r in sv:
        a=sk(rp[r]).split(); b=sk(sb[r]).split()
        ops=[(t,' '.join(a[i1:i2]),' '.join(b[j1:j2])) for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if t!='equal']
        print(r,'D' if r in diff else '-','S' if r in sv else '-','SBL:',sb[r]); print('   skel ops:',ops)
