# -*- coding: utf-8 -*-
# PB W8: which triage flags differ between the validator suite's run on the landed copy and on the corrected copy.
import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8\work"
def load(which):
    return json.loads(open(W + ("\\W8_rows.jsonl.validator_report.json" if which == "landed" else "\\corrected\\W8_rows.jsonl.validator_report.json"), "rb").read().decode("utf-8"))
    t = ""
    try:
        return json.loads(t)
    except ValueError:
        for line in reversed([x for x in t.split("\n") if x.strip()]):
            try:
                return json.loads(line)
            except ValueError:
                continue
    return None
def leaves(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            leaves(v, path + "/" + str(k), out)
    elif isinstance(o, list):
        for v in o:
            if isinstance(v, (dict, list)) and any(isinstance(x, (dict, list)) for x in (v.values() if isinstance(v, dict) else v)):
                leaves(v, path + "[]", out)
            else:
                out.append(path + " :: " + json.dumps(v, ensure_ascii=False, sort_keys=True))
    else:
        out.append(path + " = " + json.dumps(o, ensure_ascii=False))
a, b = [], []
leaves(load("landed"), "", a)
leaves(load("corrected"), "", b)
sa, sb = set(a), set(b)
print("leaves landed", len(a), "corrected", len(b))
for tag, s in (("ONLY IN CORRECTED", sorted(sb - sa)), ("ONLY IN LANDED", sorted(sa - sb))):
    print(tag, len(s))
    for x in s[:9]:
        print("  ", x[:430])
