# Lane L1F W1: print the suite's triage flags (universals whole; register small classes) from the private report.
import json

WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W1\work"
rep = json.load(open(WORK + r"\W1_rows.jsonl.validator_report.json", encoding="utf-8"))
out = []
u = rep["universals"]
out.append("UNIVERSALS keys %s claims_seen %s flag_count %s" % ([k for k in u.keys()], u.get("claims_seen"), u.get("flag_count")))
for f in u["flags"]:
    out.append("U %s | claim=%r | %s" % (f.get("path"), f.get("claim"), {k: (v if not isinstance(v, str) or len(v) < 90 else v[:90] + "..") for k, v in f.items() if k not in ("file", "path", "claim", "context")}))
r = rep["register"]
out.append("REGISTER by_class %s" % json.dumps(r.get("by_class")))
seen = {}
for f in r["flags"]:
    c = f.get("class")
    if c in ("governance_tooling", "staged_file_stem", "strategy_citation"):
        seen.setdefault(c, f)
        continue
    out.append("R %s | %s | %s" % (c, f.get("path"), {k: (v if not isinstance(v, str) or len(v) < 150 else v[:150] + "..") for k, v in f.items() if k not in ("file", "path", "class")}))
for c, f in seen.items():
    out.append("R-sample %s | %s | %s" % (c, f.get("path"), {k: (v if not isinstance(v, str) or len(v) < 110 else v[:110] + "..") for k, v in f.items() if k not in ("file", "path", "class")}))
out.append("register keys %s" % [k for k in r.keys()])
text = "\n".join(out)
with open(WORK + r"\flags_report.txt", "w", encoding="utf-8", newline="\n") as fh:
    fh.write(text + "\n")
print(text[:7400])
print("total chars", len(text))
