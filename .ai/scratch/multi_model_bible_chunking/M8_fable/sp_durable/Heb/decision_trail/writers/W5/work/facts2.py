import sys, json, re
sys.path.insert(0, sys.argv[1])
from gen_lib import RP, SB, H, r, s, D
import unicodedata
def sk(t): return re.sub(r"[^α-ω ]", "", "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c)).replace("ς", "σ")).split()
for v, j in (("9.6",4),("9.11",4),("9.15",7),("9.23",5),("9.28",16),("10.1",5),("10.4",6),("10.5",6),("10.11",4),("10.15",8),("10.18",4),("10.19",4)):
    print(v, j, "opening words same on skeleton:", sk(RP["Heb."+v])[:j] == sk(SB["Heb."+v])[:j])
print("whole verse same on skeleton:", {v: sk(RP["Heb."+v]) == sk(SB["Heb."+v]) for v in ("9.3","9.17","9.20","9.22","10.3","10.4","10.5","10.6","10.7","10.14","10.18","10.19")})
for v, a, b in (("9.13",(2,7),(2,7)),("9.14",(16,19),(16,19)),("9.19",(12,18),(13,17)),("9.24",(3,8),(3,7)),("10.8",(16,19),(16,18)),("10.9",(3,11),(3,9)),("10.10",(3,7),(3,6)),("10.17",(8,12),(8,12))): print(D(v, a, b))
w = {}
for l in open(H + r"\Heb_web_clean.txt", encoding="utf-8"):
    m = re.match(r"(?:Heb[ .])?(\d+)[:.](\d+)\s+(.*)", l.strip())
    if m: w[m[1] + "." + m[2]] = m[3]
print(len(w))
for v in ("9.1","9.15","9.16","9.17","9.18","10.15","10.16","10.17"): print(v, "WEB", w.get(v))
p = json.load(open(H + r"\pmarks_Heb.json", encoding="utf-8"))
print(list(p)[:20]); print([ (k, v) for k, v in p.items() if "foot" in k.lower()][:2])
