import sys,json
sys.dont_write_bytecode=True
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0,SP+r"\Matt\tools")
import matt_lib as R
W=R.load_witnesses()
rp,sbl,web=W["rp"],W["sbl"],W["web"]
pm=json.load(open(SP+r"\Matt\pmarks_Matt.json",encoding="utf-8"))
dv=json.load(open(SP+r"\Matt\matt_device_inventory.json",encoding="utf-8"))
plan=json.load(open(SP+r"\Matt\strategy_plan_Matt.json",encoding="utf-8"))
