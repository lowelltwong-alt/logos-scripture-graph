import json, sys, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
def lines(f):
    d = {}
    for l in open(R + f, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = lines("Rev_rp.txt"); SBL = lines("Rev_sbl.txt")
def walk(o, path, ref, alt, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in (ref, alt): out.append(path + "{" + k + "} = " + json.dumps(v, ensure_ascii=False)[:160])
            walk(v, path + "." + k, ref, alt, out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if v in (ref, alt): out.append(path + " (list of %d) has %s" % (len(o), v))
            elif isinstance(v, list) and v and v[0] in (ref, alt): out.append(path + " pair " + json.dumps(v, ensure_ascii=False)[:160])
            else: walk(v, path + "[%d]" % i, ref, alt, out)
cmd = sys.argv[1]
if cmd == "v":
    for a in sys.argv[2:]:
        print("rp ", a, RP.get("Rev." + a, "ABSENT")[:int(600)])
        print("sbl", a, SBL.get("Rev." + a, "ABSENT")[:int(600)])
elif cmd == "head":
    n = int(sys.argv[2])
    for a in sys.argv[3:]:
        print(a, "rp:", " ".join(RP["Rev." + a].split()[:n]), "| sbl:", " ".join(SBL["Rev." + a].split()[:n]))
elif cmd == "tail":
    n = int(sys.argv[2])
    for a in sys.argv[3:]:
        print(a, "rp:", " ".join(RP["Rev." + a].split()[-n:]), "| sbl:", " ".join(SBL["Rev." + a].split()[-n:]))
elif cmd == "refs":
    for a in sys.argv[2:]:
        ref = "Rev." + a; alt = a.replace(".", ":")
        for f in ("pmarks_Rev.json", "rev_device_inventory.json", "strategy_plan_Rev.json", "rev_web_departures.v1.json"):
            out = []
            walk(json.load(open(R + f, encoding="utf-8")), "", ref, alt, out)
            for o in out: print(a, f.split("_")[0] if f.startswith("pm") else f[:14], o[:260])
elif cmd == "find":
    # find <face> <needle copied from a file given as utf-8 text file path> : count per verse
    needle = open(sys.argv[3], encoding="utf-8").read().strip()
    src = RP if sys.argv[2] == "rp" else SBL
    hits = [(k, v.count(needle)) for k, v in src.items() if needle in v]
    print(len(hits), hits[:40])
elif cmd == "rowq":
    # check every Greek run in a row file against cited witness verse: rowq <W3|W5>
    OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN5\work"
    rows = [json.loads(l) for l in open(OUT + "\\%s_rows.jsonl" % sys.argv[2], encoding="utf-8").read().split("\n") if l.strip()]
    pat = re.compile(r"([\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f ,;·.\u2019\u02bc']*[\u0370-\u03ff\u1f00-\u1fff]) \((rp|sbl):Rev\.(\d+\.\d+)\)")
    for r in rows:
        tot = bad = 0
        for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            for m in pat.finditer(r[fld]):
                tot += 1
                src = RP if m.group(2) == "rp" else SBL
                if m.group(1) not in src.get("Rev." + m.group(3), ""):
                    bad += 1; print("  MISS", r["decision_id"], fld, m.group(2), m.group(3), m.group(1)[:60])
        print(r["decision_id"], r["span"], "tokened Greek runs", tot, "misses", bad)
