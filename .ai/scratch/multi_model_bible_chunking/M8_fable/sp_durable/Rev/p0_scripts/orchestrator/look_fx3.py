import json, re, sys
from pathlib import Path
O = Path(sys.argv[1]); SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
N = J(O / "fixup_W3_rows.jsonl"); C = json.loads((O / "fixup_W3_changes.json").read_text(encoding="utf-8")); P = json.loads((SP / "Rev/review/landed/ruling_PB_W3.json").read_text(encoding="utf-8"))
print("change keys", {k: (len(v) if isinstance(v, (list, dict)) else str(v)[:60]) for k, v in C.items()})
L = C.get("changes") or []
for c in L: print({k: (str(v)[:50]) for k, v in c.items() if k not in ("before", "after", "old", "new")})
print("orders", [(o.get("order_id") or o.get("id"), str(o.get("field") or o.get("fields"))[:60], o.get("row_id")) for o in P["fixup_orders"]])
a = next((c for c in L if c.get("field") == "strongest_rejected_alternative" and "003" in str(c.get("row_id")) + str(c.get("new_row_id"))), None)
t = json.dumps(N, ensure_ascii=False); print(sorted(set(re.findall(r"[\w/.]+\.(?:py|txt|json|jsonl|tsv)\b", t)))[:40])
old = next((SP / "Rev/writer_landed/W3").glob("*rows*.jsonl")); X = {json.dumps(r.get("boundary_rationale")): r for r in J(old)}; OL = J(old); import difflib
for n, o in ((N[2], OL[3]), (N[1], OL[2])):
    for k in n:
        if n[k] != o.get(k): 
            print("##", k); 
            if isinstance(n[k], str):
                s = difflib.SequenceMatcher(None, o[k], n[k], autojunk=False)
                for op in s.get_opcodes():
                    if op[0] != "equal": print("   -", o[k][max(0, op[1]-30):op[2]+20][:260], "\n   +", n[k][max(0, op[3]-30):op[4]+20][:260])
            else: print("  ", json.dumps(o[k], ensure_ascii=False)[:200], "->", json.dumps(n[k], ensure_ascii=False)[:200])
