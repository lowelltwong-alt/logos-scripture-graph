import json, re, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7\work"
rep = json.load(open(W + r"\W7_rows.jsonl.validator_report.json", encoding="utf-8"))
print("report keys:", list(rep.keys()))
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, path + "/" + k)
    elif isinstance(o, list):
        yield path, o
lists = [(p, v) for p, v in walk(rep) if v and isinstance(v[0], (dict, str))]
for p, v in lists:
    print("LIST", p, len(v), json.dumps(v[0], ensure_ascii=False)[:260])
# group flags by kind/rule if present
for p, v in lists:
    if len(v) > 20 and isinstance(v[0], dict):
        c = collections.Counter((d.get("check") or d.get("rule") or d.get("kind") or d.get("arm") or "?") for d in v)
        print("COUNTS", p, c.most_common(15))
        c2 = collections.Counter(str(d.get("decision_id") or d.get("row") or d.get("id"))[:8] for d in v)
        print("BYROW", p, sorted(c2.items()))
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
b = dev["formulae"]["bowl_execheen_phialen"]
print("BOWL pattern", b["pattern"], "constraints", b["constraints"])
print("BOWL quotes_rp", {k: v for k, v in b["quotes_rp"].items()} if isinstance(b["quotes_rp"], dict) else b["quotes_rp"][:7])
print("BOWL verses_rp", b["verses_rp"])
for h in dev["how_these_are_used"]:
    if "Numerals" in h or "ordinal" in h: print("HOW", h)
rows = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
for r in rows:
    s = json.dumps(r, ensure_ascii=False)
    for m in re.finditer(r"(?:web:|rp:|sbl:)?Rev\.(12\.18|13\.1)\b|12:18|13:1\b", s):
        print("ZONE TOKEN", r["decision_id"], m.group(0))
    for m in re.finditer(r"ordinal[^.]{0,60}rev_device_inventory|rev_device_inventory[^.]{0,40}ordinal", s):
        print("ORD-SRC", r["decision_id"], m.group(0)[:140])
