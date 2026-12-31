import json, os, re, ast
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work"
def rd(rel): return open(os.path.join(SP, rel), encoding="utf-8").read()
L = json.load(open(os.path.join(WORK, "label_only.v1.json"), encoding="utf-8"))
for e in (L[0], L[90]):
    print(json.dumps(e, ensure_ascii=False)[:900]); print()
from collections import Counter
print("label fields", Counter(e["field"] for e in L), "old/new lens", Counter((len(e["old"]), len(e["new"])) for e in L))
B = [json.loads(l) for l in open(os.path.join(WORK, "before.jsonl"), encoding="utf-8") if l.strip()]
A = [json.loads(l) for l in open(os.path.join(WORK, "after.jsonl"), encoding="utf-8") if l.strip()]
n = 0
for b, a in zip(B, A):
    if b["boundary_evidence_refs"] != a["boundary_evidence_refs"] and n < 1:
        n += 1
        print("REFS before", json.dumps(b["boundary_evidence_refs"], ensure_ascii=False)[:500])
        print("REFS after ", json.dumps(a["boundary_evidence_refs"], ensure_ascii=False)[:500])
print("index before", [b["chunk_index_in_book"] for b in B][:12], "after", [a["chunk_index_in_book"] for a in A][:12])
print("parts", Counter(a["writer_part"] for a in A))
for f in ("Rev\\Rev_rp.txt", "Rev\\Rev_sbl.txt", "Rev\\Rev_web_clean.txt"):
    t = rd(f).split("\n")
    print(f, len(t), repr(t[0][:90]), repr(t[100][:60]))
def shape(o, d=0, mx=3):
    if isinstance(o, dict):
        for k in list(o)[:14]:
            v = o[k]
            print(" " * d + str(k), type(v).__name__, (len(v) if hasattr(v, "__len__") else v) if not isinstance(v, str) else repr(v[:80]))
            if d < mx * 2 and isinstance(v, (dict, list)): shape(v, d + 2, mx)
    elif isinstance(o, list) and o:
        print(" " * d + "[0]", json.dumps(o[0], ensure_ascii=False)[:200])
for f in ("Rev\\pmarks_Rev.json", "Rev\\rev_device_inventory.json", "Rev\\rev_web_departures.v1.json"):
    print("=====", f); shape(json.loads(rd(f)), 0, 1)
print("===== plan"); shape(json.loads(rd("Rev\\strategy_plan_Rev.json")), 0, 0)
src = rd("Rev\\tools\\rev_lib.py")
print("rev_lib defs", [n.name for n in ast.parse(src).body if isinstance(n, (ast.FunctionDef, ast.ClassDef))])
for f in ("Rev\\tools\\run_validator_suite.py", "Rev\\writer_lanes\\_validate_writer_part_rev.py"):
    s = rd(f)
    print("=====", f)
    for ln in s.split("\n"):
        if "add_argument" in ln or "sys.argv" in ln or ln.startswith("Usage") or "usage:" in ln.lower(): print("  ", ln.strip()[:200])
    print(s[:1200])
