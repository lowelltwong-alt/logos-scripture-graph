import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1\work"
inv = json.load(open(SP + "\\rev_device_inventory.json", encoding="utf-8"))
F = inv["formulae"]
print("formulae keys:", len(F))
for k, v in F.items():
    blob = json.dumps(v, ensure_ascii=False)
    if re.search(r"theoph|astrap|catalog|ophthe|enoig|naos", k, re.I) or "THEOPHANY" in blob[:400]:
        refs = sorted(set(re.findall(r"Rev\.\d+\.\d+", blob)), key=lambda x: tuple(int(t) for t in x.split(".")[1:]))
        print(" ", k, "| type", type(v).__name__, "| keys", list(v.keys())[:12] if isinstance(v, dict) else "", "| verses:", " ".join(r.replace("Rev.", "") for r in refs)[:300])
blob = json.dumps(inv, ensure_ascii=False)
for m in re.finditer(r"THEOPHANY_CATALOGUE", blob):
    print("ctx:", blob[max(0, m.start() - 120): m.start() + 260].replace("\n", " "))
    break
print("count of the family name in the file:", blob.count("THEOPHANY_CATALOGUE"))
for name in ("base", "A"):
    r = json.load(open(W + "\\v%s_result.json" % name, encoding="utf-8"))
    print(name, r["sha256"][:12], "part_rc", r["part_rc"], "suite_rc", r["suite_rc"])
