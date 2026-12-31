"""Summarise CK1's proof_results.json (read-only): keys, the 'copied' list shape, stubs, commands."""
import json, sys, collections
sys.stdout.reconfigure(encoding="utf-8")
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\close\landed\CK1_e1\work\proof_results.json"
d = json.load(open(P, encoding="utf-8"))
print("keys", list(d))
c = d["copied"]
print("copied type", type(c).__name__, len(c))
items = c if isinstance(c, list) else [{"path": k, **(v if isinstance(v, dict) else {"sha256": v})} for k, v in c.items()]
print("first", json.dumps(items[0])[:300])
ks = collections.Counter()
for it in items:
    p = (it.get("path") or it.get("rel") or "").replace("\\", "/")
    ks["/".join(p.split("/")[:2])] += 1
print(dict(ks))
for it in items:
    p = (it.get("path") or it.get("rel") or "").replace("\\", "/")
    if p.startswith("..") or "sp_durable" not in json.dumps(it) and not p.split("/")[0] in ("Rev", "Rom", "campaign", "John", "Dan"):
        print("ODD", json.dumps(it)[:200])
for k in d:
    if k != "copied":
        s = json.dumps(d[k], ensure_ascii=False)
        print("--", k, len(s), s[:700])
