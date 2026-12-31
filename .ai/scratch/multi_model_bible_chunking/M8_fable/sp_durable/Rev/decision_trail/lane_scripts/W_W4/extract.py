import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W4\work\extract_out.txt"
o = open(OUT, "w", encoding="utf-8", newline="\n")
def P(*a):
    print(*a, file=o)

wit = R.load_witnesses()
rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
pm = R.load_pmarks()
P("PMARKS KEYS:", list(pm.keys()))
def K(r):
    return tuple(int(n) for n in r.split(".")[1:])
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
pos = {x: i for i, x in enumerate(order)}
lo, hi = pos[(5, 13)], pos[(8, 8)]
rng = order[lo:hi + 1]
starts = {K(r) for r in pm["rp_paragraph_starts"]}
mids = pm["rp_paragraph_midverse_offsets"]
webp = {K(r) for r in pm["web_paragraph_starts"]} if isinstance(pm["web_paragraph_starts"], list) else set()
signs = {K(r) for r in pm["sbl_variant_sites"]}
diff = {K(r) for r in pm["rp_sbl_differences"]}
P("midverse offsets type:", type(mids).__name__)
for k in mids:
    if K(k) in set(rng):
        P("  MID", k, mids[k] if isinstance(mids, dict) else "")
fnkey = [k for k in pm if "footnote" in k]
P("footnote keys:", fnkey)
fn = set()
for k in fnkey:
    v = pm[k]
    if isinstance(v, list):
        for r in v:
            if isinstance(r, str) and r.startswith("Rev."):
                fn.add(K(r))
    elif isinstance(v, dict):
        for r in v:
            if r.startswith("Rev."):
                fn.add(K(r))
dinv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = dinv["citation_sweep_constants"]
role = csc["family_role"]
pairs = {f: {tuple(x) for x in csc[f + "_PAIRS"]} for f in role}
sbl_only_pairs = {f: {tuple(x) for x in csc.get(f + "_SBL_ONLY_PAIRS", [])} for f in role}
for x in rng:
    fams = sorted(f for f in role if x in pairs[f])
    sfams = sorted(f for f in role if x in sbl_only_pairs[f])
    P("=" * 6, "%d:%d" % x,
      "RPstart" if x in starts else "-", "WEBpara" if x in webp else "-",
      "SIGN" if x in signs else "-", "DIFF" if x in diff else "-", "FN" if x in fn else "-")
    P("  fams:", fams, ("sbl_only:" + str(sfams)) if sfams else "")
    P("  RP :", rp[x])
    P("  SBL:", sbl[x])
    P("  WEB:", web[x])
P("ATTR_G:", dinv["attribution"]["greek"])
P("ATTR_E:", dinv["attribution"]["english"])
P("FAMILY ROLES:", json.dumps(role))
deps = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
P("DEPS keys:", list(deps.keys()), "count", deps.get("count"))
for d in deps["departure_list"]:
    if K(d["ref"]) in set(rng):
        P("DEP:", json.dumps(d, ensure_ascii=False))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
P("PLAN keys:", list(plan.keys()))
for p in plan["parents"]:
    if p["id"] in ("P12", "P13", "P14", "P15", "P16"):
        P("PARENT:", json.dumps(p, ensure_ascii=False))
for p in plan["parts"]:
    if p["id"] == "W4":
        P("PART:", json.dumps(p, ensure_ascii=False))
def walk(x, path=""):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, list):
        for i, y in enumerate(x):
            yield from walk(y, "%s[%d]" % (path, i))
    elif isinstance(x, dict):
        for k, y in x.items():
            yield from walk(y, "%s.%s" % (path, k))
hit = re.compile(r"(?<![\d.:])(?:6|7):\d{1,2}(?!\d)|(?<![\d.:])8:[1-5](?!\d)|Rev\.(?:6|7)\.\d|Rev\.8\.[1-5](?!\d)|\bW4\b|\bP1[345]\b")
for k in plan:
    if k in ("parents", "parts"):
        continue
    for path, s in walk(plan[k], k):
        if hit.search(s):
            P("PLAN", path, "::", s[:700])
o.close()
print("written", OUT)
