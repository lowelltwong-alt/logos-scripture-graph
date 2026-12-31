import json, sys, re, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B"
mode = sys.argv[1]
def rows(p):
    d = {}
    with open(p, "rb") as f:
        for ln in f.read().decode("utf-8").split("\n"):
            if ln.strip():
                r = json.loads(ln)
                d[r["decision_id"] if "decision_id" in r else r.get("row_id")] = r
    return d
acc = rows(SP + r"\Rev\review\accepted\W4_rows.jsonl")
mine = rows(OUT + r"\work\W4_rows_corrected.jsonl")
landed = rows(OUT + r"\work\W4_rows.jsonl")
ids = [k for k in acc if any(k.endswith(s) for s in ("007", "008", "009", "010", "011"))]
if mode == "keys":
    fr = json.load(open(SP + r"\Rev\review\landed\ruling_PB_W4.json", encoding="utf-8"))
    print("first keys:", sorted(fr.keys()))
    for k in fr:
        if "bound" in k.lower():
            print("boundary key", k, type(fr[k]).__name__, len(fr[k]))
            for b in fr[k]:
                print("  ", json.dumps(b, ensure_ascii=True)[:300])
    print("first n corrections", len(fr.get("corrections_in_order", [])), "fixups", fr.get("fixup_orders"))
    print("acc ids", list(acc.keys()))
    for i in ids:
        a, m, l = acc[i], mine[i], landed[i]
        df = [k for k in a if a.get(k) != m.get(k)]
        dl = [k for k in a if a.get(k) != l.get(k)]
        print(i, a.get("span"), "conf", a.get("confidence"), "| acc!=mine:", df, "| acc!=landed:", dl, "| span same:", a.get("span") == l.get("span") == m.get("span"))
    my = json.load(open(OUT + r"\ruling_PBRW4B.json", encoding="utf-8"))
    for c in my["corrections_in_order"]:
        a = acc[c["row_id"]][c["field"]]
        if isinstance(a, list):
            print(c["n"], c["row_id"], c["field"], "list: acc==old", a == c["old"], "acc==new", a == c["new"])
        else:
            print(c["n"], c["row_id"], c["field"], "old in acc:", a.count(c["old"]), "new in acc:", a.count(c["new"]))
elif mode == "field":
    r = acc[sys.argv[2]][sys.argv[3]]
    s = r if isinstance(r, str) else json.dumps(r, ensure_ascii=False)
    s = re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e2f]+", "G", s)
    lo = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    hi = int(sys.argv[5]) if len(sys.argv) > 5 else 4000
    sys.stdout.buffer.write((s[lo:hi] + "\n").encode("utf-8"))
elif mode == "grep":
    pat = sys.argv[2]
    for i in ids:
        for k, v in acc[i].items():
            s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
            for m_ in re.finditer(pat, s):
                seg = s[max(0, m_.start() - 160): m_.end() + 120]
                seg = re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e2f]+", "G", seg)
                sys.stdout.buffer.write((i + " " + k + ": ..." + seg + "...\n").encode("utf-8"))
elif mode == "brief":
    b = open(SP + r"\Rev\phase0_lanes\BRIEF_PBRW4B.md", encoding="utf-8").read()
    for pat in sys.argv[2:]:
        seen = set()
        for m_ in re.finditer(r"[^\s`'\"]*" + re.escape(pat) + r"[^\s`'\"]*", b):
            if m_.group(0) not in seen:
                seen.add(m_.group(0)); print(m_.group(0))
