import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN6\work"
def load(n):
    d = {}
    order = []
    for l in open(SP + "\\Rev\\" + n, encoding="utf-8", newline="").read().split("\n"):
        if "\t" in l:
            k, t = l.split("\t", 1)
            d[k] = t
            order.append(k)
    return d, order
rp, rpo = load("Rev_rp.txt")
sbl, sblo = load("Rev_sbl.txt")
def cv(k):
    _, c, v = k.split(".")
    return (int(c), int(v))
def inpart(k, lo=(11, 14), hi=(14, 1)):
    return lo <= cv(k) <= hi
PUN = ".,;·:!?()[]\u2019\u02bc\u1fbd\u00b7\u0387"
def words(t):
    return [w.strip(PUN) for w in t.split()]
rows = [json.loads(l) for l in open(W + "\\W6_rows.jsonl", encoding="utf-8") if l.strip()]
R = {r["decision_id"]: r for r in rows}
def alltext(r):
    out = []
    for k, v in r.items():
        if isinstance(v, str):
            out.append(v)
        elif isinstance(v, list):
            out += [x for x in v if isinstance(x, str)]
    return "\n".join(out)
# 1 collation of every Greek run
GT = r"[\u2e00-\u2e05]*[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019\u02bc\u1fbd\u2e00-\u2e05]*"
RUN = re.compile(GT + r"(?:[,.;\u00b7\u0387]? " + GT + r")*")
rpjoin = "\n".join(rp[k] for k in rpo if inpart(k))
sbljoin = "\n".join(sbl[k] for k in sblo if inpart(k))
tot = 0; fails = []
for r in rows:
    for m in RUN.finditer(alltext(r)):
        s = m.group(0)
        tot += 1
        if s not in rpjoin and s not in sbljoin:
            fails.append((r["decision_id"], ascii(s)))
print("1 greek runs", tot, "fails", len(fails), fails[:5])
# 2 RP 11:14 head and tail
t = rp["Rev.11.14"]
m = re.search(r"notice (.+?) \(rp:Rev\.11\.14\)", R["W6-001"]["boundary_rationale"])
m2 = re.search(r"announcement (.+?) \(rp:Rev\.11\.14\)", R["W6-001"]["boundary_rationale"])
print("2 11:14 len", len(t), "notice at", t.find(m.group(1)), "announcement at", t.find(m2.group(1)), "ends on it", t.rstrip(".").endswith(m2.group(1).rstrip(".")) or t.endswith(m2.group(1) + "."))
# 3 word sweeps
def sweep(form, scope=None):
    res = {}
    for k in rpo:
        if scope and not inpart(k, *scope):
            continue
        n = words(rp[k]).count(form)
        if n:
            res[k] = n
    return res
f = re.search(r"second verb, (\S+) \(rp:Rev\.11\.19\)", R["W6-001"]["boundary_rationale"]).group(1)
print("3a sign verb whole book", sweep(f))
f = re.search(r"finds (\S+) \(rp:Rev\.12\.9\) at", R["W6-003"]["boundary_rationale"]).group(1)
print("3b passive form, part", sweep(f, ((11, 15), (13, 18))), "substring count in 12:9", rp["Rev.12.9"].count(f))
f = re.search(r"counts (\S+) \(rp:Rev\.13\.5\) 4 times", R["W6-006"]["boundary_rationale"]).group(1)
print("3c grant verb 13:5-13:10", sweep(f, ((13, 5), (13, 10))), "sbl", {k: words(sbl[k]).count(f) for k in sblo if inpart(k, (13, 5), (13, 10)) and words(sbl[k]).count(f)})
f = re.search(r"finds (\S+) \(rp:Rev\.13\.16\) at", R["W6-007"]["boundary_rationale"]).group(1)
print("3d present verb, part", sweep(f, ((11, 15), (13, 18))))
f = re.search(r"The words (.+?) \(rp:Rev\.12\.6\) stand again", R["W6-002"]["device_notes"]).group(1)
print("3e desert words whole book", [k for k in rpo if f in rp[k]])
# 4 stems by slices of the rows' own quotations
drag = re.search(r"\u1f41 (\S+) \u1f15\u03c3\u03c4\u03b7\u03ba\u03b5\u03bd", rp["Rev.12.4"])
dstem = words(rp["Rev.12.4"])[words(rp["Rev.12.4"]).index("\u1f41") + 1][:4] if False else None
nb = re.search(r"noun, (\S+) (\S+) \(rp:Rev\.13\.4\)", R["W6-006"]["strongest_rejected_alternative"])
beast_dat = nb.group(2)
print("4a beast dative phrase in RP 13:4", (nb.group(1) + " " + nb.group(2)) in rp["Rev.13.4"], "beast stem (first 4 chars) verses in ch13 RP",
      [k for k in rpo if cv(k)[0] == 13 and any(w.startswith(beast_dat[:4]) for w in words(rp[k]))])
dq = re.search(r"\u1f41 (\S+) \u1f41 \S+ \(rp:Rev\.12\.9\)", R["W6-003"]["boundary_rationale"])
if dq:
    ds = dq.group(1)[:4]
    print("4b dragon stem verses 12:13-13:18 RP", [k for k in rpo if inpart(k, (12, 13), (13, 18)) and any(w.startswith(ds) for w in words(rp[k]))],
          "SBL", [k for k in sblo if inpart(k, (12, 13), (13, 18)) and any(w.strip("\u2e00\u2e01\u2e02\u2e03").startswith(ds) for w in words(sbl[k]))])
# 5 marks
pm = json.load(open(SP + "\\Rev\\pmarks_Rev.json", encoding="utf-8"))
print("5a rp_paragraph_starts in 11:14-14:1", [k for k in pm["rp_paragraph_starts"] if inpart(k)])
print("5b midverse", [k for k in pm.get("rp_paragraph_midverse", []) if inpart(k)])
for key in pm:
    if "sbl" in key and isinstance(pm[key], (list, dict)):
        ks = list(pm[key]) if isinstance(pm[key], list) else list(pm[key].keys())
        ks = [k for k in ks if isinstance(k, str) and k.startswith("Rev.") and inpart(k)]
        print("5c", key, len(ks), " ".join(k[4:] for k in ks))
# 6 inventory
inv = json.load(open(SP + "\\Rev\\rev_device_inventory.json", encoding="utf-8"))
print("6 top keys", list(inv.keys()))
csc = inv.get("citation_sweep_constants", {})
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        hit = [p for p in v if isinstance(p, list) and len(p) == 2 and (11, 14) <= tuple(p) <= (14, 1)]
        if hit:
            print("6a", k, hit)
print("6b family_role", {k: v for k, v in csc.get("family_role", {}).items()} if isinstance(csc.get("family_role"), dict) else type(csc.get("family_role")).__name__)
fm = inv.get("formulae", {})
it = fm.items() if isinstance(fm, dict) else [(x.get("key") or x.get("id"), x) for x in fm]
for name, x in it:
    vr = x.get("verses_rp", [])
    hits = [v for v in vr if v in ("Rev.11.15", "Rev.12.13", "Rev.12.14", "Rev.12.15", "Rev.12.16", "Rev.12.17")]
    if hits:
        pos = x.get("positions_rp", {})
        print("6c", name, "family", x.get("family"), "role", x.get("role"), [(h, pos.get(h) if isinstance(pos, dict) else None) for h in hits])
for k, v in inv.items():
    if isinstance(v, dict) and "DOXOLOGY" in v:
        print("6d", k, "DOXOLOGY", ascii(json.dumps(v["DOXOLOGY"], ensure_ascii=False)[:300]))
for k, v in csc.items():
    if isinstance(v, dict) and "DOXOLOGY" in v:
        print("6e csc", k, "DOXOLOGY", ascii(json.dumps(v["DOXOLOGY"], ensure_ascii=False)[:300]))
    if isinstance(v, list) and "DOXOLOGY" in v:
        print("6f csc", k, "contains DOXOLOGY")
# 7 strategy woe register, bindings
for i, l in enumerate(open(SP + "\\Rev\\book_strategy_Rev.md", encoding="utf-8").read().split("\n"), 1):
    if l.startswith("Woes:") or "Woes: announced" in l:
        print("7a strategy line", i, ascii(l[:200]))
    if "DOXOLOGY" in l and "|" in l:
        print("7b strategy line", i, ascii(l[:260]))
t3 = json.load(open(SP + "\\Rev\\phase0_landed\\T3B\\t3_ruling_t3b.json", encoding="utf-8"))["writer_brief_bindings"]
fx = json.load(open(SP + "\\Rev\\phase0_landed\\FXB\\fx_ruling_fxb.json", encoding="utf-8"))["writer_brief_bindings"]
t1 = json.load(open(SP + "\\Rev\\phase0_landed\\T1B\\t1_ruling_t1b.json", encoding="utf-8"))["writer_brief_rules"]
print("7c T3B bindings", len(t3), "| [1]:", ascii(str(t3[1])[:420]))
print("7d FXB bindings", len(fx), "| F03:", ascii(str([b for b in fx if "F03" in str(b)][0])[:420]))
print("7e T1B rules", len(t1), "mention tier:", sum(1 for b in t1 if "tier" in str(b).lower() or "INFERRED" in str(b)))
for b in t1:
    if "INFERRED" in str(b) or "conclu" in str(b).lower():
        print("   T1B:", ascii(str(b)[:300]))
# 8 the candidate correction
dn = R["W6-001"]["device_notes"]
old = ", so the onset holds (EXTRACTED)."
print("8 old occurs", dn.count(old), "| context:", ascii(dn[dn.find(old) - 150: dn.find(old) + len(old)]))
print("9 'second beast' count per field W6-007", {k: v.count("second beast") if isinstance(v, str) else sum(x.count("second beast") for x in v if isinstance(x, str)) for k, v in R["W6-007"].items() if isinstance(v, (str, list))})
