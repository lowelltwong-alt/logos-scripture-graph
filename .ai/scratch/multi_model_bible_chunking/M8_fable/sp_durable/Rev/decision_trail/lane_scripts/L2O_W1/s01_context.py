import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work"
out = []
def w(*a): out.append(" ".join(str(x) for x in a))
J = lambda p: json.load(open(p, encoding="utf-8"))
# bindings
for p, k in [(r"\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    v = J(R + p)[k]
    w("#### BIND", p, k)
    for i, x in enumerate(v if isinstance(v, list) else v.items()):
        w("-", i, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))
# web lines
w("#### WEB first lines")
L = open(R + r"\Rev_web_clean.txt", encoding="utf-8").read().split("\n")
for l in L[:22]: w(repr(l))
# strategy sections
S = open(R + r"\book_strategy_Rev.md", encoding="utf-8").read()
secs = re.split(r"(?m)^(?=## )", S)
w("#### strategy section heads", [s.split("\n", 1)[0] for s in secs])
for s in secs:
    h = s.split("\n", 1)[0]
    if re.match(r"## §(1|2|4|5|6|7)\b", h):
        w("\n#### SECTION", h)
        w(s)
open(W + r"\ctx_strategy.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print(sum(map(len, out)))
# plan, inventory, pmarks, departures
out.clear()
P = J(R + r"\strategy_plan_Rev.json")
w("PLAN keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in P.items()})
for k, v in P.items():
    if "onset" in k or "cal" in k: w("PLAN", k, json.dumps(v, ensure_ascii=False)[:3000])
D = J(R + r"\rev_device_inventory.json")
w("INV keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in D.items()})
M = J(R + r"\pmarks_Rev.json")
w("PM keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in M.items()})
DEP = J(R + r"\rev_web_departures.v1.json")
w("DEP keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in DEP.items()})
w(json.dumps(DEP, ensure_ascii=False)[:2500])
w(json.dumps(M, ensure_ascii=False)[:2500])
open(W + r"\ctx_json.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out))
print(sum(map(len, out)))
