import sys
H=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
def load(f):
    d={}
    for l in open(H+"\\"+f,encoding="utf-8",newline=""):
        if "\t" in l:
            k,t=l.rstrip("\n").split("\t",1); d[k]=t
    return d
rp=load("Heb_rp.txt"); sb=load("Heb_sbl.txt")
for a in sys.argv[1:]:
    f,v=a[0],a[1:]
    t=(rp if f=="r" else sb)["Heb."+v].split()
    print(a," ".join(f"{i}{w}" for i,w in enumerate(t)))
