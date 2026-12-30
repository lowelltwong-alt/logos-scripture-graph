import re
P=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\review\r1\packets\P11_text.md"
v=None;out=[]
for ln in open(P,encoding="utf-8").read().splitlines():
    m=re.match(r"## (\d+:\d+)",ln)
    if m: v=m.group(1); continue
    if ln.startswith("SBL:") and re.search("[\u2e00-\u2e0f\u2e02\u2e03\u2e04\u2e05\u2e06\u2e07\u2e08\u2e09\u2e0a\u2e0b\u2e0c\u2e0d\u2e0e\u2e0f]|\u2e00|\u2e01|\u2e02|\u2e03",ln):
        out.append(v)
print("signed:"," ".join(out))
