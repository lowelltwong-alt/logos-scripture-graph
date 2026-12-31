import sys
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as R
W=R.load_witnesses()
rpv=[(16,21)]+[(17,v) for v in range(1,19)]+[(18,v) for v in range(1,25)]+[(19,v) for v in range(1,12)]
for k in rpv:
    print("RP %d:%d "%k+" ".join("%d%s"%(i,t) for i,t in enumerate(W['rp'][k].split())))
for k in [(17,9),(17,10),(17,17),(18,2),(18,4),(18,11),(18,24),(19,3),(19,4),(19,5),(19,6),(19,7),(19,11)]:
    print("SBL %d:%d "%k+" ".join("%d%s"%(i,t) for i,t in enumerate(W['sbl'][k].split())))
