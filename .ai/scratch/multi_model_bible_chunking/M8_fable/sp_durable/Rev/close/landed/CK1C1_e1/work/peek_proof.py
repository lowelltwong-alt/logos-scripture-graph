import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
d = json.load(open(os.path.join(SP, "Rev", "close", "landed", "CK1_e1", "work", "proof_results.json"), encoding="utf-8"))
print("top keys:", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in d.items()})
c = d["copied"]
print("copied type", type(c).__name__, "n", len(c))
first = c[0] if isinstance(c, list) else list(c.items())[0]
print("first:", json.dumps(first)[:300])
mine = {e["abs"].lower() for e in json.load(open(os.path.join(OUT, "work", "inputs_verified.json"), encoding="utf-8"))["inputs"]}
def path_of(e):
    if isinstance(e, dict):
        for k in ("src", "path", "from", "source", "rel"):
            if k in e:
                return e[k]
    return str(e)
items = c if isinstance(c, list) else [dict(path=k, **(v if isinstance(v, dict) else {"sha256": v})) for k, v in c.items()]
for e in items:
    p = path_of(e)
    print(p.replace(SP, "SP").replace("C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable", "M8"))
for k, v in d.items():
    if k != "copied":
        print("==", k, json.dumps(v, ensure_ascii=False)[:700])
