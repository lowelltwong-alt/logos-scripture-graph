import sys,json,re
sys.dont_write_bytecode=True
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Matt\tools")
import matt_lib as m
W=m.load_witnesses(); rp,sbl,web=W["rp"],W["sbl"],W["web"]
pm=json.load(open(SP+r"\Matt\pmarks_Matt.json",encoding="utf-8"))
inv=json.load(open(SP+r"\Matt\matt_device_inventory.json",encoding="utf-8"))
plan=json.load(open(SP+r"\Matt\strategy_plan_Matt.json",encoding="utf-8"))
def k(r): return tuple(int(x) for x in r.split(".")[1:])
order=[(c,v) for c in sorted(m.LAST_VERSE) for v in range(1,m.LAST_VERSE[c]+1)]
pos={x:i for i,x in enumerate(order)}
def vr(a,b): return order[pos[a]:pos[b]+1]
