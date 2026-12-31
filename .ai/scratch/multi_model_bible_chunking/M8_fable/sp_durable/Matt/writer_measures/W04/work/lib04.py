import json,sys,re
from pathlib import Path
sys.dont_write_bytecode=True
SP=Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt")
OUT=Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_w\lane_W04")
W=OUT/"work"
sys.path.insert(0,str(SP/"tools"))
import matt_lib as R
wit=R.load_witnesses(); rp,sbl,web=wit["rp"],wit["sbl"],wit["web"]
pm=json.loads((SP/"pmarks_Matt.json").read_text(encoding="utf-8"))
dinv=json.loads((SP/"matt_device_inventory.json").read_text(encoding="utf-8"))
plan=json.loads((SP/"strategy_plan_Matt.json").read_text(encoding="utf-8"))
def k(r): return tuple(int(x) for x in r.split(".")[1:])
