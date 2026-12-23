import json,re,hashlib,sys
SP=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H=SP+r"\Heb"
for f in (H+r"\verse_inventory.json",H+r"\web_greek_verse_check.json",H+r"\web_greek_offset_map.json",SP+r"\campaign\grader_models.v1.json"):
    raw=open(f,encoding="utf-8").read(); d=json.loads(raw)
    print("##",f.split("\\")[-1],len(raw),re.sub(r"\s+"," ",json.dumps(d,ensure_ascii=False))[:700])
W={}
for l in open(H+r"\Heb_web_clean.txt",encoding="utf-8"):
    m=re.match(r"(?:Heb[. ])?(\d+)[.:](\d+)\s+(.*)",l.strip())
    if m: W[m.group(1)+":"+m.group(2)]=m.group(3)
for v in("12:17","12:24","12:29","13:6","13:9","13:17","13:19","13:21","13:25"): print(v,ascii(W.get(v,"MISSING")[-30:]))
for g,keys in(("G2675",("10:5","13:21","prepare")),("G3868",("12:19","12:25","beg off")),("G3874",("13:22","13:15")),("G2379",("13:10","7:13")),("G1377",("12:14","3:11")),("G3341",("12:17",)),("G5360",("13:1",))):
    t=open("lex_lemma_%s.txt"%g,encoding="utf-8").read()
    i=t.find("Abbott"); seg=re.sub(r"\s+"," ",t[i:i+2600])
    print("==",g,[seg[max(0,seg.find(k)-110):seg.find(k)+50] for k in keys if k in seg])
