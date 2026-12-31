import json, os, re
WORK = os.path.dirname(os.path.abspath(__file__))
a = json.load(open(os.path.join(WORK, "t_base.jsonl.validator_report.json"), encoding="utf-8"))
b = json.load(open(os.path.join(WORK, "t_patched.jsonl.validator_report.json"), encoding="utf-8"))
def mask(s): return re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+", "~", s)
for k in ("web_quotes", "universals"):
    fa = a[k]["flags"]; fb = b[k]["flags"]
    print(k, "keys of a flag:", sorted(fb[0].keys()) if fb and isinstance(fb[0], dict) else type(fb[0]))
    sa = collections = {}
    from collections import Counter
    ca = Counter(json.dumps({q: w for q, w in x.items() if q != "file"}, sort_keys=True, ensure_ascii=False) for x in fa); cb = Counter(json.dumps({q: w for q, w in x.items() if q != "file"}, sort_keys=True, ensure_ascii=False) for x in fb)
    new = list((cb - ca).elements()); gone = list((ca - cb).elements())
    print("  new", len(new), "gone", len(gone))
    for x in new[:40]: y = json.loads(x); print("   +", y.get("path"), "|", mask(" | ".join(str(v)[:150] for q, v in y.items() if q not in ("path", "issue")))[:210], "|", str(y.get("issue"))[:28])
    for x in gone[:6]: print("   -", mask(x)[:160])
