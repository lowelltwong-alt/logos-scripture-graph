"""Lane C2 Stage B probe: plan structure, Fable list, seam comparison with Stage A, reception-term sweep of the md,
targets per part, uniqueness of candidate find strings. Read-only on pinned files; output bounded."""
import json, re, hashlib, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
pb = open(SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json", "rb").read()
assert hashlib.sha256(pb).hexdigest() == "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e"
mb = open(SP + r"\Acts\strategy_candidate\book_strategy_Acts.a1.md", "rb").read()
assert hashlib.sha256(mb).hexdigest() == "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"
plan = json.loads(pb); md = mb.decode("utf-8"); ML = md.split("\n")
mode = sys.argv[1] if len(sys.argv) > 1 else "all"
def sz(v): return len(json.dumps(v, ensure_ascii=False))
if mode in ("all", "plan"):
    print("== plan keys")
    for k, v in plan.items():
        print(" ", k, type(v).__name__, (len(v) if isinstance(v, (list, dict)) else str(v)[:80]), sz(v))
    for k in ("for_fable_end_review", "cal_no_onset"):
        if k in plan:
            print("==", k); print(json.dumps(plan[k], ensure_ascii=False, indent=0)[:3500])
if mode == "fable":
    for i, it in enumerate(plan["for_fable_end_review"], 1):
        if i >= 8:
            print(i, "Q:", it["question"][:300]); print("   A:", it["working_answer"][:420])
    print("== lens", json.dumps(plan["lens"], ensure_ascii=False)[:900])
    print("== parts[7]", json.dumps(plan["parts"][7], ensure_ascii=False)[:600])
    print("== parent keys", list(plan["parents"][0].keys()))
if mode in ("all", "cmp"):
    A = json.load(open(OUT + r"\c2_independent_reading.json", encoding="utf-8"))
    mine = {s["at"]: (s["level"], s["confidence"]) for s in A["seams"]}
    par = plan.get("parents") or plan.get("parent_architecture")
    starts = []
    for p in par:
        sp = p["start"] + "-" + p["end"]
        starts.append((p.get("id"), sp.split("-")[0]))
    cand = [s for _, s in starts if s != "1:1"]
    print("== candidate parent seams", len(cand))
    print(" also in mine:", [(s, mine[s]) for s in cand if s in mine])
    print(" cand not in mine:", [s for s in cand if s not in mine])
    big = [s for s, (l, c) in mine.items() if l in ("section", "macro") and s not in cand]
    print(" my section/macro seams not parent seams in cand:", [(s, mine[s]) for s in big])
    parts = plan.get("parts") or plan.get("writer_parts")
    print("== parts", [(p["id"], p["start"] + "-" + p["end"]) for p in parts])
if mode in ("all", "grep"):
    terms = r"baptis|tongue|languages|elder|overseer|bishop|blood|deacon|diacon|decree|predestin|ordain|appoint|Sunday|first day|goods|restor|natural|confirm|succession|primacy|regenerat|infant|Pentecostal|cessation|Luke|Gal |Rom 15|1 Cor 16"
    for i, ln in enumerate(ML, 1):
        for m in re.finditer(terms, ln):
            s = max(0, m.start() - 60); print("%d|%s" % (i, ln[s:s + 150])); break
if mode in ("all", "uniq"):
    for f in sys.argv[2:]:
        print(repr(f[:60]), "md:", md.count(f), "plan:", pb.decode("utf-8").count(f))
