import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W6\work"
out = open(W + r"\s5_report.txt", "w", encoding="utf-8", newline="\n")
def P(*a): print(*a, file=out)
def kk(s):
    m = re.search(r"(\d+)[:.](\d+)$", str(s)); return (int(m[1]), int(m[2])) if m else None
rows = [json.loads(l) for l in open(W + r"\W6_rows.jsonl", encoding="utf-8") if l.strip()]
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
f0 = next(iter(dv["formulae"].values()))
P("formula entry keys:", list(f0.keys()))
def vlist(o):
    acc = []
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("verses", "rp_verses", "verses_rp", "hits") or k == "rp":
                acc += vlist(v) if not isinstance(v, list) else [x for x in v]
            elif isinstance(v, (dict, list)): pass
    elif isinstance(o, list): acc += o
    return acc
for key, f in dv["formulae"].items():
    fam = f.get("family")
    rp = f.get("rp", {})
    vs = rp.get("verses") if isinstance(rp, dict) else None
    if vs is None: vs = f.get("rp_verses") or []
    inr = [v for v in vs if kk(v) and (11, 14) <= kk(v) <= (14, 1)]
    if inr: P("FORM", key, "family:", fam, "rp_in_range:", inr)
P("hymn-family keys:", [k for k, f in dv["formulae"].items() if str(f.get("family", "")).startswith("hymn")])
dp = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
for e in dp["departure_list"]:
    if e["ref"] in ("Rev.12.8", "Rev.13.8"):
        hit = [r["decision_id"] for r in rows if e["disclosure_line"] in r["device_notes"]]
        P("DEP verbatim", e["ref"], hit)
P("DEP routed_to_end_review:", json.dumps(dp.get("routed_to_end_review"), ensure_ascii=False)[:500])
P("DEP note:", dp.get("departure_list_note", "")[:500])
t1 = json.load(open(SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", encoding="utf-8"))["writer_brief_rules"]
for k, v in t1.items(): P("T1B", k, ":", json.dumps(v, ensure_ascii=False)[:500])
for nm, p in (("T3B", r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json"), ("FXB", r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json")):
    for i, v in enumerate(json.load(open(SP + p, encoding="utf-8"))["writer_brief_bindings"]):
        P(nm, i, json.dumps(v, ensure_ascii=False)[:500])
out.close(); print("done")
