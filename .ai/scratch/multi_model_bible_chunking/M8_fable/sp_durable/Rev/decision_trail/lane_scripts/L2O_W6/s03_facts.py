import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
def J(p): return json.load(open(p, encoding="utf-8"))
def inr(tok):
    m = re.search(r"(\d+)[.:](\d+)", str(tok))
    if not m: return False
    c, v = int(m.group(1)), int(m.group(2))
    return (c == 11 and v >= 13) or c in (12, 13) or (c == 14 and v <= 2)
pm = J(R + r"\pmarks_Rev.json")
print("== PMARKS")
for k in ("rp_paragraph_starts", "rp_sbl_differences", "web_paragraph_starts", "web_paragraph_midverse", "sbl_only_verses", "sbl_split_remainder", "rp_paragraph_midverse_without_start"):
    print(k, [x for x in pm[k] if inr(x)])
for k in ("rp_paragraph_midverse", "rp_paragraph_midverse_offsets", "sbl_variant_sites", "web_footnote_verses"):
    print(k, {a: b for a, b in pm[k].items() if inr(a)})
for k in ("numbering", "sbl_only_note", "rp_paragraph_note", "rp_paragraph_midverse_note", "sbl_variant_note", "rp_sbl_note"):
    print(" NOTE", k, ":", pm[k])
dep = J(R + r"\rev_web_departures.v1.json")
print("== DEP", dep["provenance_tier"], "|", dep["departure_list_note"])
for d in dep["departure_list"]:
    print("  ", json.dumps(d, ensure_ascii=False))
print("  routed", json.dumps(dep["routed_to_end_review"], ensure_ascii=False)[:600])
dev = J(R + r"\rev_device_inventory.json")
print("== DEV families at 11:13-14:2")
f = dev["formulae"]
k0 = next(iter(f))
print(k0, json.dumps(f[k0], ensure_ascii=False)[:500])
for name, v in f.items():
    s = json.dumps(v, ensure_ascii=False)
    hits = sorted(set(h for h in re.findall(r"\b(\d+[:.]\d+)\b", s) if inr(h)))
    if hits:
        print("  ", name, hits, {a: b for a, b in v.items() if a in ("role", "kind", "class", "use")} if isinstance(v, dict) else "")
