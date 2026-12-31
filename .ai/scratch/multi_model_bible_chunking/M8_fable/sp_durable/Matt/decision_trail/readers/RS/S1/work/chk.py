import json,re
B=r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt"
R={}
for f in ["P01","P02","P03","P04"]:
    t=open(B+r"\review\r1\packets\%s_text.md"%f,encoding='utf-8').read()
    for m in re.finditer(r"^## (\d+:\d+)[^\n]*\n(?:RP: ([^\n]*))",t,re.M):
        R[m[1]]=m[2]
t=open(B+r"\review\r1\joins\packets\P91_text.md",encoding='utf-8').read()
for m in re.finditer(r"^## (\d+:\d+)[^\n]*\n(?:RP: ([^\n]*))",t,re.M): R.setdefault(m[1],m[2])
d=json.load(open(B+r"\pmarks_Matt.json",encoding='utf-8'))
rp=set(x.split('.',1)[1].replace('.',':') for x in d['rp_paragraph_starts'])
web=set(x.split('.',1)[1].replace('.',':') for x in d['web_paragraph_starts'])
def has(v,w): return w in R.get(v,'')
print("verses loaded",len(R))
print("4:25 vs 8:1 same clause:", 'ἠκολούθησαν αὐτῷ ὄχλοι πολλοὶ' in R['4:25'], 'ἠκολούθησαν αὐτῷ ὄχλοι πολλοί' in R['8:1'])
print("λόγους τούτους 7:24 7:26 7:28:", [has(v,'τοὺς λόγους τούτους') for v in ('7:24','7:26','7:28')])
print("Πᾶς οὖν ὅστις 7:24 / 10:32:", has('7:24','Πᾶς οὖν ὅστις'), has('10:32','Πᾶς οὖν ὅστις'))
print("μὴ οὖν φοβεῖσθε 10:31:", R['10:31'][:60], '|', has('10:31','οὖν φοβεῖσθε'))
print("10:26:", R['10:26'][:60])
print("Διὰ τοῦτο λέγω ὑμῖν 6:25:", has('6:25','Διὰ τοῦτο λέγω ὑμῖν'),"; 12:31 loaded?", '12:31' in R)
print("blind/mute words in 12:25-12:30:",[v for v in ['12:%d'%i for i in range(25,31)] if re.search('τυφλ|κωφ',R[v])])
print("RP starts 10:24-10:34:",[v for v in ['10:%d'%i for i in range(24,35)] if v in rp],"WEB:",[v for v in ['10:%d'%i for i in range(24,35)] if v in web])
print("RP 11:25-11:30:",[v for v in ['11:%d'%i for i in range(25,31)] if v in rp],"WEB",[v for v in ['11:%d'%i for i in range(25,31)] if v in web])
print("RP 7:1-7:7:",[v for v in ['7:%d'%i for i in range(1,8)] if v in rp],"WEB",[v for v in ['7:%d'%i for i in range(1,8)] if v in web])
print("RP 9:33-9:36:",[v for v in ['9:%d'%i for i in range(32,37)] if v in rp],"WEB",[v for v in ['9:%d'%i for i in range(32,37)] if v in web])
print("RP 10:9-10:12:",[v for v in ['10:%d'%i for i in range(5,17)] if v in rp],"WEB",[v for v in ['10:%d'%i for i in range(5,17)] if v in web])
print("5:1 vs 9:36 opening:", R['5:1'][:30],'|',R['9:36'][:30])
print("8:22 end:",R['8:22'][-40:],"| 8:19:",R['8:19'][:80])
print("9:9:",R['9:9'][:90]); print("9:18:",R['9:18'][:80]); print("9:27:",R['9:27'][:60]); print("8:28:",R['8:28'][:100])
print("12:9:",R['12:9'][:70]); print("12:25:",R['12:25'][:90])
print("6:21,6:22:",R['6:21'],R['6:22'][:50])
print("6:7,6:6 plural/sing:",R['6:6'][:60],'|',R['6:7'][:60])
print("11:1:",R['11:1'])
print("7:5/7:6:",R['7:5'][-40:],'|',R['7:6'][:60])
