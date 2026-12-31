import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W2\work"
out = []
def P(*a):
    out.append(" ".join(str(x) for x in a))
def shape(v, d=0):
    if isinstance(v, dict):
        return "dict(%d): %s" % (len(v), list(v.keys())[:12])
    if isinstance(v, list):
        return "list(%d) first=%s" % (len(v), json.dumps(v[0], ensure_ascii=False)[:160] if v else "")
    return repr(v)[:160]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
P("PMARKS keys"); [P(" ", k, shape(v)) for k, v in pm.items()]
di = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("DEVINV keys"); [P(" ", k, shape(v)) for k, v in di.items()]
csc = di.get("citation_sweep_constants", {})
P("CSC sample", [k for k in csc if "LETTER" in k or "HEARING" in k or "COMING" in k][:10])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
P("DEP keys"); [P(" ", k, shape(v)) for k, v in dep.items()] if isinstance(dep, dict) else P(shape(dep))
cite = open(W + r"\out_cite.txt", encoding="utf-8").read()
P("CITE", cite)
rep = json.load(open(W + r"\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
P("REPORT keys", list(rep.keys()))
tf = rep.get("triage_flags")
P("triage shape", shape(tf))
from collections import Counter
if isinstance(tf, list):
    c = Counter()
    for f in tf:
        s = json.dumps(f, ensure_ascii=False)
        c[(f.get("member") if isinstance(f, dict) else None, (f.get("rule") or f.get("kind") or s[:60]) if isinstance(f, dict) else s[:60])] += 1
    for k, n in c.most_common(20): P(" ", n, k)
    P(" sample:", json.dumps(tf[:3], ensure_ascii=False)[:900])
for k in ("t1", "t3", "fx"):
    pass
t1 = json.load(open(SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", encoding="utf-8"))["writer_brief_rules"]
t3 = json.load(open(SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", encoding="utf-8"))["writer_brief_bindings"]
fx = json.load(open(SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", encoding="utf-8"))["writer_brief_bindings"]
with open(W + r"\rulings_keys.txt", "w", encoding="utf-8", newline="\n") as f:
    for name, v in (("T1B writer_brief_rules", t1), ("T3B writer_brief_bindings", t3), ("FXB writer_brief_bindings", fx)):
        f.write("=== " + name + "\n" + json.dumps(v, ensure_ascii=False, indent=1) + "\n")
P("rulings sizes", len(json.dumps(t1, ensure_ascii=False)), len(json.dumps(t3, ensure_ascii=False)), len(json.dumps(fx, ensure_ascii=False)))
print("\n".join(out))
