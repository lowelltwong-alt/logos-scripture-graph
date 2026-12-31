# W06: (1) recurrence of phrases spliced by token position, over RP and SBLGNT skeletons, whole book
#      (2) mark table per planned unit: RP pilcrow / WEB paragraph start / WEB mid-verse / SBLGNT signs / differences / footnotes
import sys,json
T=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\tools"
sys.dont_write_bytecode=True; sys.path.insert(0,T)
import matt_lib as R
w=R.load_witnesses(); pm=R.load_pmarks()
K=lambda r: tuple(int(n) for n in r.split(".")[1:])
def sk(t): return " "+" ".join(R.skeleton(t).split())+" "
SK={x:{k:sk(t) for k,t in w[x].items()} for x in("rp","sbl")}
P=[("14.1",0,3),("14.1",8,10),("13.58",4,5),("14.2",18,19),("14.2",7,9),("14.3",0,2),("14.5",7,11),("14.13",4,4),("14.13",9,10),("14.15",0,2),("14.15",3,3),("14.15",18,20),("14.20",0,4),("14.20",6,10),("14.21",7,10),("14.22",1,1),("14.22",16,16),("14.23",1,3),("14.27",8,9),("14.28",0,1),("14.28",0,4),("14.32",6,8),("14.33",6,7),("14.36",12,13),("15.1",0,1),("15.1",6,6),("15.2",6,9),("15.3",0,4),("15.10",1,1),("15.10",0,3),("15.11",6,8),("15.12",0,1),("15.12",0,3),("15.15",8,9),("15.20",8,9),("15.21",2,2),("15.21",6,8),("15.28",21,24),("15.31",14,17),("15.32",3,5),("15.39",1,3),("15.39",4,7),("16.1",3,5),("16.4",0,5),("16.4",0,3),("16.5",5,7),("16.6",11,14),("16.11",10,16),("16.12",0,1),("16.16",7,8),("16.16",5,8),("16.17",6,7),("16.20",12,13),("16.20",0,3),("16.21",0,4),("16.21",6,8),("16.23",7,8),("16.24",0,6),("16.28",0,2),("16.28",16,18),("16.27",3,5),("17.1",20,20),("16.13",0,3),("14.12",13,15),("14.13",1,3),("15.29",1,2),("15.29",14,15),("15.5",17,20)]
for v,a,b in P:
    q=" ".join(w["rp"][K("M."+v)].split()[a:b+1]).strip(" ,.·;·")
    s=sk(q)
    out={x:[f"{k[0]}:{k[1]}" for k in sorted(SK[x]) if s in SK[x][k]] for x in SK}
    print(f"{v}[{a}-{b}] {q} | RP {len(out['rp'])}: {' '.join(out['rp'][:26])} | SBL {'same' if out['rp']==out['sbl'] else str(len(out['sbl']))+': '+' '.join(out['sbl'][:26])}")
