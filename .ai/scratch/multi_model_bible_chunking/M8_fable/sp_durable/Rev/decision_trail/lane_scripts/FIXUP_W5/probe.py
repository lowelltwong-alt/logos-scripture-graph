import json, re
R = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev" + "\\"
def line(f, ref):
    for l in open(R + f, encoding="utf-8"):
        if l.startswith(ref + "\t"):
            return l.rstrip("\n").split("\t", 1)[1]
O = {o["id"]: o for o in json.load(open(R + r"review\landed\ruling_PB_W5.json", encoding="utf-8"))["fixup_orders"]}
def show(ref, i, j):
    for f in ("Rev_rp.txt", "Rev_sbl.txt"):
        w = line(f, ref).split()
        print(f, ref, list(enumerate(w, 1))[i - 1:j])
show("Rev.9.20", 9, 16); show("Rev.11.4", 1, 3); show("Rev.11.7", 11, 15); show("Rev.11.11", 10, 14); show("Rev.11.6", 28, 36); show("Rev.11.9", 13, 18); show("Rev.11.12", 1, 3)
gr = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u0300-\u036f][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u0300-\u036f ,.\u00b7;]*"
for k, o in O.items():
    for m in re.finditer(r"\((rp|sbl):(Rev\.\d+\.\d+)\)", o["order"]):
        pre = o["order"][:m.start()].rstrip()
        runs = [x for x in re.finditer(gr, pre)]
        s = runs[-1].group().strip()
        t = line({"rp": "Rev_rp.txt", "sbl": "Rev_sbl.txt"}[m.group(1)], m.group(2))
        print(k, m.group(), "IN" if s in t else "NOT IN", s)
