# s02_explore.py -- lane L2 W9: structure survey of the pinned data files; writes witness_lines.txt.
# Exact paths only; no listing, no glob, no existence check. Output goes to stdout (redirected into work\).
import json, re, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W9"
WORK = OUT + "\\work"

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)

W = rev_lib.load_witnesses()
ORDER = [(19, v) for v in range(10, 22)] + [(20, v) for v in range(1, 16)] + [(21, v) for v in range(1, 10)]
RANGE_DOT = set("Rev.%d.%d" % cv for cv in ORDER)
RANGE_COL = set("%d:%d" % cv for cv in ORDER)

def short(o, n=300):
    s = json.dumps(o, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + " ...[%d]" % len(s)

def hits_range(o):
    s = json.dumps(o, ensure_ascii=False)
    for m in re.finditer(r"Rev\.(\d+)\.(\d+)", s):
        if "Rev.%s.%s" % (m.group(1), m.group(2)) in RANGE_DOT:
            return True
    for m in re.finditer(r"(?<![\d:])(\d+):(\d+)(?![\d:])", s):
        if "%s:%s" % (m.group(1), m.group(2)) in RANGE_COL:
            return True
    return False

def survey(name, obj, maxitems=60, itemlen=260):
    print("##", name, "top keys:", list(obj.keys()) if isinstance(obj, dict) else type(obj).__name__)
    if not isinstance(obj, dict):
        return
    for k, v in obj.items():
        if isinstance(v, list):
            sel = [x for x in v if hits_range(x)]
            print("  [%s] list len %d; in-range %d; first: %s" % (k, len(v), len(sel), short(v[0], 120) if v else ""))
            for x in sel[:maxitems]:
                print("      ", short(x, itemlen))
        elif isinstance(v, dict):
            sel = [(kk, vv) for kk, vv in v.items() if hits_range(kk) or (not isinstance(vv, (dict, list)) and hits_range(vv))]
            print("  [%s] dict len %d; keys: %s" % (k, len(v), short(list(v.keys())[:12], 200)))
            for kk, vv in sel[:maxitems]:
                print("      ", kk, "=>", short(vv, itemlen))
        else:
            print("  [%s] %s" % (k, short(v, 240)))

# 1 pmarks
pm = rev_lib.load_pmarks()
survey("pmarks", pm)

# 2 departures
with open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8") as f:
    dep = json.load(f)
print("## departures top keys:", list(dep.keys()) if isinstance(dep, dict) else type(dep).__name__)
def walk_dep(o, path=""):
    if isinstance(o, list):
        for i, x in enumerate(o):
            if isinstance(x, dict) and hits_range(x) and not any(isinstance(vv, list) and len(vv) > 3 for vv in x.values()):
                print("   DEP", path, i, json.dumps(x, ensure_ascii=False)[:1500])
            else:
                walk_dep(x, path + "[%d]" % i)
    elif isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                walk_dep(v, path + "." + k)
            else:
                if len(path) < 2:
                    print("   dep%s.%s = %s" % (path, k, short(v, 300)))
walk_dep(dep)

# 3 device inventory
with open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8") as f:
    inv = json.load(f)
print("## device inventory top keys:", list(inv.keys()))
print("   attribution:", short(inv.get("attribution"), 500))
csc = inv.get("citation_sweep_constants", {})
print("   citation_sweep_constants keys (%d)" % len(csc))
for k, v in csc.items():
    if isinstance(v, list):
        sel = [x for x in v if hits_range(x)]
        if sel:
            print("     ", k, "len", len(v), "in-range:", short(sel, 400))
    elif isinstance(v, dict):
        sel = {kk: vv for kk, vv in v.items() if hits_range(kk) or hits_range(vv)}
        if sel:
            print("     ", k, "dict in-range:", short(sel, 400))
    else:
        print("     ", k, "=", short(v, 160))

# 4 strategy plan
with open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8") as f:
    plan = json.load(f)
print("## plan top keys:", list(plan.keys()))
for k, v in plan.items():
    if isinstance(v, list):
        sel = [x for x in v if hits_range(x) or (isinstance(x, dict) and any(str(x.get(a)) in ("W9", "P32", "P33", "P34", "P35") for a in x))]
        print("  [%s] list len %d; relevant %d" % (k, len(v), len(sel)))
        for x in sel[:14]:
            print("      ", short(x, 700))
    elif isinstance(v, dict):
        print("  [%s] dict keys: %s" % (k, short(list(v.keys())[:30], 400)))
        for kk, vv in v.items():
            if kk in ("W9", "P32", "P33", "P34", "P35") or (isinstance(vv, (str, int, float, bool)) and hits_range(vv)) or hits_range(kk):
                print("      ", kk, "=>", short(vv, 700))
            elif isinstance(vv, list):
                sel = [x for x in vv if hits_range(x)]
                if sel:
                    print("      ", kk, "in-range:", short(sel, 700))
    else:
        print("  [%s] %s" % (k, short(v, 200)))

# 5 strategy md grep
pats = ["19:10/19:11", "19:21/20:1", "20:10/20:11", "20:15/21:1", "21:8/21:9", "voice from the throne", "21:5-21:8", "20:12", "21:3", "20:13", "21:7", "one-verse", "P32", "P33", "P34", "P35"]
with open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8") as f:
    sm = f.read().split("\n")
print("## strategy md lines", len(sm))
seen = set()
for i, l in enumerate(sm, 1):
    for p in pats:
        if p in l and i not in seen:
            seen.add(i)
            print("   %4d [%s] %s" % (i, p, l[:520] + (" ...[%d]" % len(l) if len(l) > 520 else "")))

# 6 rulings
for nm, path, key in (("T1B", SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                      ("T3B", SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                      ("FXB", SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    with open(path, encoding="utf-8") as f:
        rj = json.load(f)
    val = rj.get(key)
    print("## ruling", nm, key, type(val).__name__, len(val) if hasattr(val, "__len__") else "")
    if isinstance(val, list):
        for i, x in enumerate(val):
            print("   %s[%d] %s" % (nm, i, short(x, 620)))
    elif isinstance(val, dict):
        for kk, vv in val.items():
            print("   %s.%s %s" % (nm, kk, short(vv, 620)))
    else:
        print("   ", short(val, 1500))

# 7 extract structures
ex = SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl"
shown_sbl = False
dec_keys = {"rp": {}, "sbl": {}}
word_keysets = {}
lemma_shown = False
with open(ex, encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1:
            continue
        o = json.loads(line)
        if "id" in o and "witness" in o:
            w = o["witness"]
            pd = o.get("parse_decoded") or {}
            v = pd.get("value")
            ks = tuple(sorted(v.keys())) if isinstance(v, dict) else (type(v).__name__,)
            dec_keys[w][ks] = dec_keys[w].get(ks, 0) + 1
            kk = (w, tuple(o.keys()))
            word_keysets[kk] = word_keysets.get(kk, 0) + 1
            if w == "sbl" and not shown_sbl and o["ref"] == "Rev.19.15":
                shown_sbl = True
                print("## SBL word sample:")
                for a, b in o.items():
                    print("     ", a, ":", short(b, 300))
        elif o.get("key") == "G2816" and not lemma_shown:
            lemma_shown = True
            print("## lemma row G2816 structure:")
            for a, b in o.items():
                if a == "lexicon":
                    for lk, lv in b.items():
                        print("     lexicon.%s: %d entries" % (lk, len(lv) if isinstance(lv, list) else -1))
                        if isinstance(lv, list):
                            for e in lv:
                                print("         entry keys:", list(e.keys()))
                                for ek, ev in e.items():
                                    print("            ", ek, ":", short(ev, 420))
                else:
                    print("     ", a, ":", short(b, 500))
print("## word key sets:", {("%s|%s" % (k[0], ",".join(k[1]))): v for k, v in word_keysets.items()})
for w in ("rp", "sbl"):
    print("## parse_decoded value key sets", w, {",".join(k): v for k, v in dec_keys[w].items()})

# 8 witness lines file
web = W["web"]
with open(WORK + "\\witness_lines.txt", "w", encoding="utf-8", newline="\n") as f:
    for cv in ORDER:
        f.write("%d:%d RP  %s\n" % (cv[0], cv[1], W["rp"][cv]))
        f.write("%d:%d SBL %s\n" % (cv[0], cv[1], W["sbl"][cv]))
        if cv in ((20, 13), (21, 3), (21, 5), (21, 6), (21, 7), (20, 6), (19, 15)):
            f.write("%d:%d WEB %s\n" % (cv[0], cv[1], web[cv]))
print("witness_lines.txt written for", len(ORDER), "verses")
