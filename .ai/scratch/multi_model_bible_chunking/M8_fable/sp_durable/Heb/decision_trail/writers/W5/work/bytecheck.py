import json, re, sys
S, f = sys.argv[1], sys.argv[2]
rp, sb = open(S + "/Heb_rp.txt", encoding="utf-8").read(), open(S + "/Heb_sbl.txt", encoding="utf-8").read()
G = "\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u0300-\u036f"
RUN = re.compile(f"[{G}][{G}\u2019\u02bc]*(?:[,.;·]? [{G}][{G}\u2019\u02bc]*)*")
raw = open(f, "rb").read()
assert b"\r" not in raw and raw.endswith(b"\n") and not raw.startswith(b"\xef\xbb\xbf")
rows = [json.loads(l) for l in raw.decode("utf-8").splitlines()]
n = b = inr = ins = 0
tagged = untagged = 0
bad = []
for r in rows:
    for k, v in r.items():
        for t in (v if isinstance(v, list) else [v]):
            if not isinstance(t, str): continue
            for m in RUN.finditer(t):
                n += 1; s = m.group(0)
                a, c = s in rp, s in sb
                inr += a; ins += (c and not a)
                if not (a or c): bad.append((r["decision_id"], k, s))
print("rows", len(rows), "fields", {len(r) for r in rows}, "greek runs", n, "in RP", inr, "SBLGNT only", ins, "bad", bad)
ag = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation"
print("attribution per row", [json.dumps(r, ensure_ascii=False).count(ag) for r in rows], "hebrew chars", len(re.findall("[\u0590-\u05ff]", raw.decode())))
for r in rows: print(r["decision_id"], r["span"], r["parent_collection"][:3], r["unit_type"], r["confidence"], "frontier", r["frontier_flag_considered"])
