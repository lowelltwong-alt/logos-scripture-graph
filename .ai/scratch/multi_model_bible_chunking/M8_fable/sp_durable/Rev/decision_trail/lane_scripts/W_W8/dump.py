import sys, json
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as R
pm = R.load_pmarks()
print("PMARKS KEYS:", list(pm.keys()))
for k,v in pm.items():
    if isinstance(v,(list,dict)):
        s=json.dumps(v,ensure_ascii=False)
        print(k, type(v).__name__, len(v), s[:300])
    else:
        print(k, repr(v)[:300])
