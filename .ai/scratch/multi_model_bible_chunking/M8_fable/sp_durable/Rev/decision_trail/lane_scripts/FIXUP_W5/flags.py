import json, sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work" + "\\"
def rep(p):
    return json.load(open(W + p + ".validator_report.json", encoding="utf-8"))
a, b = rep("landed_W5_rows.jsonl"), rep("copy_W5_rows.jsonl")
print("summary landed", json.dumps(a["summary"].get("per_check")), a["summary"].get("triage_flags"))
print("summary new   ", json.dumps(b["summary"].get("per_check")), b["summary"].get("triage_flags"))
print("top keys", list(b))
for name in ("universals", "register"):
    def find(o):
        if isinstance(o, dict):
            if name in o and name != "per_check" and isinstance(o[name], (dict, list)):
                return o[name]
            for v in o.values():
                x = find(v)
                if x is not None:
                    return x
    u = find(b)
    print("==", name, type(u).__name__, (list(u)[:12] if isinstance(u, dict) else len(u)))
    s = json.dumps(u, ensure_ascii=False)
    print(s[:1800])
