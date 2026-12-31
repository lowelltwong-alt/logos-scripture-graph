import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.path.join(OUT, "work", "proof_mirror_base.json"), encoding="utf-8"))
B = json.load(open(os.path.join(OUT, "work", "proof_mirror_final.json"), encoding="utf-8"))
ma = {g for g, ok in A["gates"] if ok}; mb = {g for g, ok in B["gates"] if ok}
ga = {g for g, _ in A["gates"]}; gb = {g for g, _ in B["gates"]}
res = {"base_gates": len(ga), "base_unmet": len(ga - ma), "corrected_gates": len(gb), "corrected_unmet": len(gb - mb),
       "met_in_base_now_unmet": sorted(ma - mb), "gates_only_in_corrected": sorted(gb - ga), "gates_only_in_base": sorted(ga - gb),
       "newly_met": sorted(mb - ma), "corrected_unmet_list": sorted(gb - mb)}
json.dump(res, open(os.path.join(OUT, "work", "gate_compare.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print({k: v for k, v in res.items() if k != "corrected_unmet_list"})
g = json.load(open(os.path.join(OUT, "mirror_final_dry_close", "gates.json"), encoding="utf-8"))
for x in g:
    if "carrier" in x["gate"]:
        print("  ", x["met"], x["gate"][:110], "|", str(x.get("detail"))[:200])
for L, v in B["briefs"].items():
    print(L, v.get("lane_model_lines"), v.get("fallback_lines"), v.get("other_models_dirs"))
print("steps rc!=0:", {k: (v["rc"], (v["err"] or v["out"])[-200:]) for k, v in B["steps"].items() if v["rc"] != 0})
