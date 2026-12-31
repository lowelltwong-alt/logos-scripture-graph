import sys
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
import rom_lib as R
w = R.load_witnesses()
vv = [(8,17),(8,18),(8,19),(8,20),(8,22),(8,23),(8,24),(8,25),(8,26),(8,27),(8,28),(8,29),(8,30),(8,31),(8,32),(8,33),(8,34),(8,35),(8,36),(8,37),(8,38),(8,39),(9,1),(9,3),(9,5),(9,6),(9,9),(9,10),(9,11),(9,12),(9,13),(9,14),(9,15),(9,16),(9,17),(9,18),(9,19),(9,20),(9,22),(9,24),(9,25),(9,26),(9,27),(9,28),(9,29),(9,30)]
for k in vv:
    for wit in ("rp","sbl"):
        t = w[wit].get(k, "").split()
        print("%d:%d %s " % (k + (wit,)) + " ".join("%d=%s" % (i, x) for i, x in enumerate(t)))
