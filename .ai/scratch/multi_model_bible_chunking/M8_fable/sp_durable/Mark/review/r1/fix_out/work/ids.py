import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
load = lambda p: [json.loads(x) for x in open(p, encoding="utf-8").read().split("\n") if x]
b = {r["decision_id"]: r for r in load(SP + r"review\r1\reviewed_rows.jsonl")}; a = load(OUT + "rows_fixed.jsonl")
c = [r["decision_id"] for r in a if {k: v for k, v in r.items() if k != "chunk_index_in_book"} != {k: v for k, v in b.get(r["decision_id"], {}).items() if k != "chunk_index_in_book"}]
print(len(c), json.dumps(c)); print("removed", set(b) - {r["decision_id"] for r in a}, "index ok", [r["chunk_index_in_book"] for r in a] == list(range(1, len(a) + 1)), "book/model kept", {(r["book"], r["model_id"]) for r in a} == {(r["book"], r["model_id"]) for r in b.values()})
