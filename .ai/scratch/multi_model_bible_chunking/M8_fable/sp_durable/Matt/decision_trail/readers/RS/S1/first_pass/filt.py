import sys,re
base=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\review\r1"
files={'P02':base+r"\packets\P02_rows.md",'P03':base+r"\packets\P03_rows.md",'P04':base+r"\packets\P04_rows.md",'P91':base+r"\joins\packets\P91_rows.md"}
for k,p in files.items():
    out=[];skip=False
    for line in open(p,encoding='utf-8'):
        if line.startswith('**Evidence**'): skip=True; out.append('[evidence list omitted]\n'); continue
        if line.startswith('**Rival set aside**'): skip=False
        if skip: continue
        out.append(line)
    open(k+'_f.md','w',encoding='utf-8').write(''.join(out))
    print(k,len(out))
