# -*- coding: utf-8 -*-
import json, re, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4\work"
rep = json.load(open(OUT + r"\W4_rows.jsonl.validator_report.json", encoding="utf-8"))
def shape(x, d=0):
    if isinstance(x, dict): return "{" + ", ".join("%s:%s" % (k, shape(v, d + 1) if d < 1 else type(v).__name__ + (str(len(v)) if hasattr(v, "__len__") else "")) for k, v in list(x.items())[:14]) + "}"
    if isinstance(x, list): return "[%d]" % len(x)
    return repr(x)[:80]
for m in ("universals", "register", "refs_mirror", "mark_symmetry", "web_quotes"):
    v = rep[m]
    print("==", m, shape(v)[:700])
    # find flag lists
    def walk(x, path):
        if isinstance(x, list) and x and isinstance(x[0], dict):
            keys = collections.Counter()
            for it in x:
                k = it.get("rule") or it.get("kind") or it.get("check") or it.get("type") or it.get("code") or it.get("id") or "?"
                keys[str(k)[:70]] += 1
            print("  ", path, len(x), dict(keys.most_common(12)))
            seen = set()
            for it in x:
                k = str(it.get("rule") or it.get("kind") or it.get("check") or it.get("type") or it.get("code") or it.get("id") or "?")[:70]
                if k not in seen:
                    seen.add(k); print("     e.g.", json.dumps(it, ensure_ascii=False)[:330])
        elif isinstance(x, dict):
            for k, y in x.items(): walk(y, path + "/" + k)
    walk(v, m)
rows = [json.loads(l) for l in open(OUT + r"\W4_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
r = rows[0]
t = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
print("decimal-like in W4-001:", [t[max(0, m.start() - 15):m.end() + 5] for m in re.finditer(r"(?<!Rev\.)\b\d+\.\d+", t)][:6])
