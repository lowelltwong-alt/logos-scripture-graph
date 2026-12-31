import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W10\work"

def vkey(ref):
    # Rev.C.V -> (C, V)
    p = ref.split(".")
    return int(p[1]), int(p[2])

def inrange(ref):
    try:
        c, v = vkey(ref)
    except Exception:
        return False
    return (c == 21 and v >= 1) or c == 22 or (c == 20 and v >= 11)

out = []
rows = [json.loads(l) for l in open(W + r"\W10_rows.jsonl", encoding="utf-8") if l.strip()]
rd = []
for r in rows:
    rd.append("#### " + r["decision_id"])
    for k, v in r.items():
        rd.append("- %s: %s" % (k, json.dumps(v, ensure_ascii=False)))
open(W + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(rd) + "\n")

plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
out.append("== plan parents P34-P38")
for p in plan["parents"]:
    if p.get("id") in ("P34", "P35", "P36", "P37", "P38"):
        out.append(json.dumps(p, ensure_ascii=False))
out.append("== plan part W10")
for p in plan["parts"]:
    if p.get("id") == "W10" or "W10" in json.dumps(p):
        out.append(json.dumps(p, ensure_ascii=False))
out.append("== cal_no_onset rule: " + plan["cal_no_onset"]["rule"])
out.append("verses_web: " + " ".join(plan["cal_no_onset"]["verses_web"]))
out.append("== device_review_items")
for d in plan["device_review_items"]:
    out.append(json.dumps(d, ensure_ascii=False))
out.append("== for_fable_end_review touching 21/22")
for d in plan["for_fable_end_review"]:
    s = json.dumps(d, ensure_ascii=False)
    if "21:" in s or "22:" in s or "W10" in s or "P36" in s or "P37" in s or "P38" in s:
        out.append(s)

pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
out.append("== pmarks in 20:11-22:21")
out.append("rp_paragraph_starts: " + " ".join(x for x in pm["rp_paragraph_starts"] if inrange(x)))
out.append("web_paragraph_starts: " + " ".join(x for x in pm["web_paragraph_starts"] if inrange(x)))
out.append("web_paragraph_midverse: " + " ".join(x for x in pm["web_paragraph_midverse"] if inrange(x.split(":")[0] if ":" in x else x)) + " | all: " + " ".join(pm["web_paragraph_midverse"]))
out.append("sbl_variant_sites: " + json.dumps({k: v for k, v in pm["sbl_variant_sites"].items() if inrange(k)}, ensure_ascii=False))
rsd = pm["rp_sbl_differences"]
if isinstance(rsd, dict):
    out.append("rp_sbl_differences: " + " ".join(k for k in rsd if inrange(k)))
else:
    out.append("rp_sbl_differences: " + " ".join(str(x) for x in rsd if inrange(str(x) if not isinstance(x, dict) else x.get("ref", ""))))
for k in pm:
    if k.startswith("web_footnote") or k.startswith("web_fn"):
        v = pm[k]
        if isinstance(v, dict):
            out.append(k + ": " + " ".join(x for x in v if inrange(x)))
        elif isinstance(v, list):
            out.append(k + ": " + " ".join(str(x) for x in v if inrange(str(x))))
out.append("pmarks keys: " + " ".join(pm.keys()))

dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
out.append("== device attribution: " + json.dumps(dev.get("attribution"), ensure_ascii=False))
fk = next(iter(dev["formulae"]))
out.append("formula entry keys: " + " ".join(dev["formulae"][fk].keys()))
out.append("== device hits in 20:11-22:21 (RP verses / SBL verses)")
for name, e in dev["formulae"].items():
    rv = [x for x in (e.get("rp_verses") or []) if inrange(x)]
    sv = [x for x in (e.get("sbl_verses") or []) if inrange(x)]
    if rv or sv:
        out.append("%s [%s] pattern=%s | rp: %s | sbl: %s" % (name, e.get("family"), json.dumps(e.get("pattern"), ensure_ascii=False), " ".join(rv), " ".join(sv)))
csc = dev.get("citation_sweep_constants", {})
out.append("== csc pairs in range")
for k, v in csc.items():
    if isinstance(v, list):
        hits = [x for x in v if isinstance(x, (list, tuple)) and len(x) == 2 and (x[0] in (20, 21, 22))]
        if hits:
            out.append("%s: %s" % (k, hits))

dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
out.append("== web departures")
for d in dep["departure_list"]:
    out.append(json.dumps(d, ensure_ascii=False)[:400])
out.append(json.dumps(dep["routed_to_end_review"], ensure_ascii=False)[:600])

for p, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    o = json.load(open(SP + "\\" + p, encoding="utf-8"))
    out.append("== " + p + " " + key)
    out.append(json.dumps(o.get(key), ensure_ascii=False, indent=0))
open(W + r"\ctx.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("rows_dump lines", len(rd), "ctx lines", len(out))
