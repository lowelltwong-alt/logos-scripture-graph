import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def short(v, n=160):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
# extract schema
with open(SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    seen = {}
    for i, line in enumerate(f):
        o = json.loads(line)
        if i == 0:
            print("HEADER keys", list(o.keys()))
            continue
        kind = o.get("kind") or o.get("type") or o.get("row_type") or ("word" if "ref" in o else "?")
        if kind not in seen:
            seen[kind] = 1
            print("KIND", kind, "line", i + 1)
            for k, v in o.items():
                print("   ", k, "=", short(v))
        else:
            seen[kind] += 1
    print("counts", seen)
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("INV keys", {k: type(v).__name__ for k, v in inv.items()})
csc = inv.get("citation_sweep_constants", {})
print("CSC keys", list(csc.keys())[:80])
for k, v in csc.items():
    if k in ("VISION_PAIRS", "family_role"):
        print(k, short(v, 400))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
print("PLAN keys", {k: type(v).__name__ for k, v in plan.items()})
def find(o, key, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if key in k:
                print("PLAN hit", path + "/" + k, short(v, 700))
            find(v, key, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o[:50]):
            find(v, key, path + "[%d]" % i)
find(plan, "cal_no_onset")
t3 = json.load(open(SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", encoding="utf-8"))["writer_brief_bindings"]
for i, b in enumerate(t3):
    s = b if isinstance(b, str) else json.dumps(b, ensure_ascii=False)
    if "no SBL sign" in s:
        print("T3B[%d]" % i, s[:700])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
print("DEP keys", {k: type(v).__name__ for k, v in dep.items()})
for e in dep.get("departure_list", []):
    if "5.10" in json.dumps(e):
        print("DEP 5.10", short(e, 900))
for ln, line in enumerate(open(SP + r"\Rev\tools\TOOLKIT.md", encoding="utf-8"), 1):
    if "cap_sweep" in line:
        print("TOOLKIT", ln, line.strip()[:700])
for ln, line in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8"), 1):
    if line.startswith("## ") or "straddl" in line:
        print("STRAT", ln, line.strip()[:110])
