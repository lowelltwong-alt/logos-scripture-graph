"""W8 self-check: every Greek run byte-exact in one verse of RP or SBLGNT; departure lines; 23 fields; LF; attribution."""
import sys, json, re
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as R
f = sys.argv[1]
raw = open(f, "rb").read()
W = R.load_witnesses(); RP, SB = W["rp"], W["sbl"]
dinv = json.loads(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\rev_device_inventory.json", encoding="utf-8").read())
AG, AE = dinv["attribution"]["greek"], dinv["attribution"]["english"]
GR = "\u0370-\u03ff\u1f00-\u1fff"
RUN = re.compile("[%s\u2e00-\u2e7f\u0300-\u036f](?:[%s\u2e00-\u2e7f\u0300-\u036f\u00b7\u0387\u2019\u02bc ,;]*[%s\u2e00-\u2e7f\u0300-\u036f])?" % (GR, GR, GR))
STRIP = " ,.\u00b7\u0387;\u037e\u2019\u02bc"
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for y in x: yield from strings(y)
    elif isinstance(x, dict):
        for y in x.values(): yield from strings(y)
rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
bad, n, both = [], 0, 0
for r in rows:
    for s in strings(r):
        for m in RUN.finditer(s):
            q = m.group(0).strip(STRIP)
            if sum(ch.isalpha() for ch in q) < 2: continue
            n += 1
            hits = [x for x in RP if q in RP[x]] + [("sbl",) + x for x in SB if q in SB[x]]
            if not hits: bad.append((r["decision_id"], q[:40]))
    for rr in R.GREEK_RUN.findall(json.dumps(r, ensure_ascii=False)):
        pass
DEP = ["Rev.2.27", "Rev.5.10", "Rev.6.14", "Rev.8.7", "Rev.12.8", "Rev.13.8", "Rev.16.4", "Rev.20.13", "Rev.21.7"]
dep_in_span = [d for d in DEP if (17, 1) <= tuple(int(z) for z in d.split(".")[1:]) <= (19, 10)]
print(json.dumps({"rows": len(rows), "greek_runs_checked": n, "greek_runs_not_byte_exact": bad,
                  "fields_23_all": all(len(r) == 23 for r in rows), "crlf": b"\r" in raw,
                  "attribution_both_every_row": all(AG in r["device_notes"] and AE in r["device_notes"] for r in rows),
                  "departure_verses_in_span": dep_in_span}, ensure_ascii=False))
