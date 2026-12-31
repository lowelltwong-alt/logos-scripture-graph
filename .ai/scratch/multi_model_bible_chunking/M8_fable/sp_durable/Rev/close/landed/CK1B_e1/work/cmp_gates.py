import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
c1 = set(json.load(open(os.path.join(SP, "Rev", "close", "landed", "CK1C1_e1", "check.json"), encoding="utf-8"))["mirror_run"]["dry_run_unmet"])
for name in sys.argv[1:]:
    R = json.load(open(os.path.join(OUT, "work", "proof_%s.json" % name), encoding="utf-8"))
    un = {g for g, ok in R["gates"] if not ok}
    print(name, len(R["gates"]), "unmet", len(un), "only mine", sorted(un - c1), "only C1", sorted(c1 - un))
    g = json.load(open(os.path.join(OUT, name + "_dry_close", "gates.json"), encoding="utf-8"))
    for x in g:
        if x["gate"] in un - c1 or "carrier" in x["gate"]:
            print("   ", x["met"], x["gate"][:90], "|", str(x.get("detail"))[:300])
