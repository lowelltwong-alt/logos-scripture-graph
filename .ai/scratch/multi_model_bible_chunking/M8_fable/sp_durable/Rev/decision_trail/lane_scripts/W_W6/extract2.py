import sys, json, re
sys.dont_write_bytecode = True
SPREV = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W6\work\plan_items.txt"
plan = json.loads(open(SPREV + r"\strategy_plan_Rev.json", encoding="utf-8").read())
out = ["plan keys: %s" % list(plan.keys())]
for p in plan["parents"]:
    if p["id"] in ("P19", "P20", "P21", "P22", "P23", "P24"):
        out.append("PARENT " + json.dumps(p, ensure_ascii=False))
for p in plan["parts"]:
    if p["id"] == "W6":
        out.append("PART " + json.dumps(p, ensure_ascii=False))
RX = re.compile(r"\b1[123]:\d+|\bW6\b|P2[0-3]\b|12\.18|13\.1\b|standing clause|11:19")
def walk(x, path):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from walk(v, path + "." + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from walk(v, path + "[%d]" % i)
    else:
        yield path, x
for k in plan:
    if k in ("parents", "parts"):
        continue
    for path, v in walk(plan[k], k):
        if isinstance(v, str) and RX.search(v):
            out.append("%s: %s" % (path, v))
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
# rulings: items mentioning W6 verses
for name in (r"\phase0_landed\SB\strategy_ruling_sb.json", r"\phase0_landed\T1B\t1_ruling_t1b.json",
             r"\phase0_landed\T3B\t3_ruling_t3b.json", r"\phase0_landed\FXB\fx_ruling_fxb.json"):
    d = json.loads(open(SPREV + name, encoding="utf-8").read())
    hits = []
    for path, v in walk(d, ""):
        if isinstance(v, str) and re.search(r"\bW6\b|1[123]:\d+|Rev\.1[123]\.\d+|writer", v):
            hits.append("%s: %s" % (path, v[:400]))
    open(OUT, "a", encoding="utf-8", newline="\n").write("\n#### %s keys=%s hits=%d\n" % (name, list(d.keys()), len(hits)) + "\n".join(hits) + "\n")
print("ok")
