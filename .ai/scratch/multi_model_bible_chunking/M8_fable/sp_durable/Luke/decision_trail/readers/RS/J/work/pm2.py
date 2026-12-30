import json
d=json.load(open(r"Luke/pmarks_Luke.json",encoding="utf-8"))
rp=set(d["rp_paragraph_starts"]); wb=set(d["web_paragraph_starts"]); sb=d["sbl_variant_sites"]
vs=[f"8.{i}" for i in range(24,57)]+[f"9.{i}" for i in range(1,12)]+[f"18.{i}" for i in range(14,44)]+["19.1"]
print("RP:",[v for v in vs if "Luke."+v in rp])
print("WEB:",[v for v in vs if "Luke."+v in wb])
print("WEBmid:",[v for v in d["web_paragraph_midverse"] if v.split('.')[1] in("8","9","18")])
print("SBLsites:",[v for v in vs if "Luke."+v in sb])
