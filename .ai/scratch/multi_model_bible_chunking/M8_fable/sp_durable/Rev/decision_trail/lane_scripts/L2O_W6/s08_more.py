import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6\work"
P = R + r"\review\extracts\W6_word_study.v1.jsonl"
dev = json.load(open(R + r"\rev_device_inventory.json", encoding="utf-8"))
def inrng(s, lo, hi):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", s)
    return bool(m) and lo <= (int(m.group(1)), int(m.group(2))) <= hi
for lo, hi in (((12, 13), (12, 17)), ((12, 10), (12, 12))):
    print("formulae with verses in", lo, hi, [(k, v["family"], [x for x in v["verses_rp"] if inrng(x, lo, hi)]) for k, v in dev["formulae"].items() if any(inrng(x, lo, hi) for x in v["verses_rp"])])
s = json.dumps(dev, ensure_ascii=False)
for w in ("KAI_EDOTHE", "closing_candidate", "onset_candidate"):
    print(w, [s[max(0, m.start() - 90):m.end() + 130] for m in re.finditer(w, s)][:5])
print("family keys", {k: (v if isinstance(v, str) else "") for k, v in dev["citation_sweep_constants"].items() if "ROLE" in k.upper() or "FAMIL" in k.upper()})
plan = json.load(open(R + r"\strategy_plan_Rev.json", encoding="utf-8"))
print("plan keys", list(plan))
c = plan.get("cal_no_onset")
print("cal_no_onset", json.dumps(c, ensure_ascii=False)[:1500])
print("zone", json.dumps(plan.get("zone_dispositions"), ensure_ascii=False)[:1500])
for l in open(P, encoding="utf-8"):
    r = json.loads(l)
    if r.get("key") == "G1799":
        for n, es in r["lexicon"].items():
            for e in es: print("\nG1799", n, e["tier"], e["key"], (e.get("text_plain") or e.get("meaning_plain"))[:1500])
    if r.get("key") == "G3754":
        for n, es in r["lexicon"].items():
            for e in es[:1]:
                t = e.get("text_plain") or e.get("meaning_plain") or ""
                print("\nG3754", n, [t[max(0, m.start() - 60):m.end() + 60] for m in re.finditer("because", t)][:3])
    if r.get("id") in ("sbl:Rev.12.3:8", "sbl:Rev.12.12:25", "sbl:Rev.13.2:13"):
        print(r["id"], r["token"], r.get("contested_keys"))
rep = json.load(open(W + r"\W6_rows.copy.jsonl.validator_report.json", encoding="utf-8"))
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (int, str)) and ("count" in k or "status" in k): print(p + "/" + k, str(v)[:100])
            else: walk(v, p + "/" + k)
walk({k: v for k, v in rep.items()})
def find(o, name):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: yield v
            yield from find(v, name)
for name in ("universals", "register"):
    for v in find(rep, name):
        t = json.dumps(v, ensure_ascii=False)
        print(name, len(t), t[:1500]); break
