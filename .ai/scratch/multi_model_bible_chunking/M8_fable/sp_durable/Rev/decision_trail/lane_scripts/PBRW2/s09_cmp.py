import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2\work"
def rows(p):
    return {r["decision_id"]: r for r in (json.loads(x) for x in open(p, encoding="utf-8", newline="").read().split("\n") if x.strip())}
acc = rows(SP + r"\Rev\review\accepted\W2_rows.jsonl"); mine = rows(W + r"\W2_rows_corrected.jsonl"); land = rows(W + r"\W2_rows.jsonl")
for rid in ("W2-003", "W2-006", "W2-007"):
    diff_m = [k for k in set(acc[rid]) | set(mine[rid]) if acc[rid].get(k) != mine[rid].get(k)]
    diff_l = [k for k in acc[rid] if acc[rid].get(k) != land[rid].get(k)]
    print(rid, "span", acc[rid]["span"], "| accepted vs my corrected copy differs in", diff_m, "| accepted vs landed differs in", diff_l)
print("accepted spans", [(k, v["span"]) for k, v in acc.items()])
F = json.load(open(SP + r"\Rev\review\landed\ruling_PB_W2.json", encoding="utf-8"))
print("first ruling keys", list(F.keys()))
MY = {"W2-003", "W2-006", "W2-007"}
for k, v in F.items():
    if isinstance(v, list):
        hit = [e for e in v if isinstance(e, dict) and (e.get("row_id") in MY or MY & set(e.get("rows", []) if isinstance(e.get("rows"), list) else []) or any(t in json.dumps(e) for t in ("W2-003", "W2-006", "W2-007")))]
        print(k, "entries", len(v), "naming my rows", len(hit))
        if k in ("boundary_rulings", "verification", "unresolved_uncertainty", "fixup_orders"):
            for e in hit:
                print("   ", json.dumps({a: (b if len(str(b)) < 200 else str(b)[:200] + "...") for a, b in e.items()}, ensure_ascii=False)[:700])
    else:
        print(k, json.dumps(v, ensure_ascii=False)[:160])
ids = [r["finding_id"] for r in F["rulings"] if any(r["finding_id"] == i for i in ["L1-W2-006","L1-W2-007","L1-W2-015","L1-W2-016","L1-W2-017","L1F-W2-005","L1F-W2-013","L2-W2-004","L2-W2-006","L2O-W2-007","L2O-W2-008","L2O-W2-014"])]
print("my 12 ids in first ruling", len(ids), "PBR ids in first ruling", [r["finding_id"] for r in F["rulings"] if r["finding_id"].startswith("PBR")])
