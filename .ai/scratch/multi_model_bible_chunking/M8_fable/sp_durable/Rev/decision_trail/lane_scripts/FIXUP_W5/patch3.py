W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work" + "\\"
def sub(p, pairs):
    t = open(W + p, encoding="utf-8").read()
    for a, b in pairs:
        assert t.count(a) == 1, (p, t.count(a), a)
        t = t.replace(a, b)
    open(W + p, "w", encoding="utf-8", newline="\n").write(t)
sub("build.py", [
    ('"web:Rev.8.6-Rev.8.7 [DISCLOSURE-note] the rival that joins the readiness to the opening sounding (INFERRED)"',
     'f"rp:Rev.8.7 [DISCLOSURE-note] the ground of the rival 8:6-8:7, {S(\'rp\', \'8.7\', 2, 3)} with no noun after the ordinal, by fixup_w5_measure.py (MEASURED)"'),
    ('"web:Rev.8.6-Rev.8.7 [DISCLOSURE-note] the rival that keeps the readiness and the opening sounding in one row (INFERRED)"',
     'f"rp:Rev.8.7 [DISCLOSURE-note] {S(\'rp\', \'8.7\', 2, 3)} has no noun after the ordinal, where the six other TRUMPET verses have one, by fixup_w5_measure.py: the ground of the rival 8:6-8:7 (MEASURED)"'),
])
sub("check.py", [(r'(?<!Rev\.)(?<!\d)\d+\.\d+', r'(?<!Rev\.)(?<!CC BY )(?<!\d)\d+\.\d+')])
open(W + "flags.py", "w", encoding="utf-8", newline="\n").write('''import json, sys
W = r"C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_FIXUP_W5\\work" + "\\\\"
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
''')
print("ok")
