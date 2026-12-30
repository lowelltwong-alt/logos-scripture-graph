import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); C = json.load(open(sys.argv[1], encoding="utf-8")); kinds = sys.argv[2].split("|"); how = sys.argv[3]; flag = sys.argv[4] == "FLAG"; n = 0
for o in C:
    if o["k"] in kinds and o.get("how") and (how == "*" or o["how"] == how) and bool(o["flags"]) == flag:
        n += 1; q = re.sub(r"\s*\((INFERRED|EXTRACTED|MEASURED|REPORTED)[^)]*\)", "", o["s"]); print("%s %s | %s | %s | %s" % (o["row"], o["field"][:6], q[:int(sys.argv[5])], "; ".join(o["flags"])[:120], " / ".join("%s RP%d[%s] S%d[%s]" % (x, a, b[:int(sys.argv[6])], c, "same" if d == b else d[:int(sys.argv[6])]) for x, a, b, c, d in o["words"][:4])))
print(n)
