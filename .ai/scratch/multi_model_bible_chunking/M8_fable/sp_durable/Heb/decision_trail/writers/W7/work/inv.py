import json,re
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb"
d=json.load(open(SP+r"\heb_device_inventory.json",encoding="utf-8"))
print(list(d.keys()))
fk=None
for k,v in d.items():
    if isinstance(v,(dict,list)): print(k,type(v).__name__,len(v),(list(v.keys())[:40] if isinstance(v,dict) else ""))
