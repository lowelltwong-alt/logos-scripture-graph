import json, os, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
def vmap(name):
    d = {}
    for l in open(os.path.join(SP, "Rev", name), encoding="utf-8").read().splitlines():
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
rp = vmap("Rev_rp.txt"); sbl = vmap("Rev_sbl.txt")
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
dec = json.load(open(os.path.join(WORK, "dec_D.json"), encoding="utf-8"))
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u2019][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f\u2019 ,;\u00b7\u0387.]*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f\u2019]")
def core(s): return re.sub(r"[\s,;.\u00b7\u0387:!?]+$", "", re.sub(r"^[\s,;.\u00b7\u0387]+", "", s))
POS = re.compile(r"\b(heads?|opens|ends?|closes?) (the|its) verse\b|at the head of the verse|headed by|the verse (before )?ends|closing words of the verse|verse's end|is the charge that ends|^.*\] ends on|^.*\] closes on")
n_runs = 0; notfound = []; rows_out = []
for i, c in ci.items():
    if i[0] != "D": continue
    s = c["sentence"]
    m = re.match(r"^(rp|sbl|web):(Rev\.\d+\.\d+)", s)
    face, ref = m.group(1), m.group(2)
    src = rp if face == "rp" else sbl
    line = src.get(ref, "")
    runs = GR.findall(s)
    flags = []
    for r in runs:
        n_runs += 1
        if r not in line:
            # a run may quote another verse; search both witnesses whole
            hit = [k for k, v in rp.items() if r in v] or [k for k, v in sbl.items() if r in v]
            if not hit: notfound.append((i, ref))
            flags.append("other:" + (hit[0] if hit else "NONE"))
        else:
            cl = core(line)
            flags.append(("P" if cl.startswith(core(r)) else "-") + ("S" if cl.endswith(core(r)) else "-"))
    if POS.search(s) and i not in dec["edits"]:
        rows_out.append("%s %s %s | %s" % (i, ref, " ".join(flags), re.sub(GR, "<q>", s)[len(m.group(0)):][:120]))
print("D entries greek runs", n_runs, "not found anywhere", notfound)
print("kept entries with a position claim (P prefix of verse, S suffix of verse):")
open(os.path.join(WORK, "s03_D_positions.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(rows_out) + "\n")
odd = []
for r in rows_out:
    head, tail = r.split(" | ", 1)
    fl = head.split()[2:]
    wantP = bool(re.search(r"head|opens", tail)); wantS = bool(re.search(r"\bends?\b|closes?|closing words", tail))
    okP = any(x.startswith("P") for x in fl); okS = any(x.endswith("S") and not x.startswith("other") for x in fl)
    if (wantP and not okP) or (wantS and not okS): odd.append(r)
print("position rows", len(rows_out), "rows where the claimed position is not met by a quoted run:", len(odd))
for r in odd: print(" ", r[:230])
inv = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
f = inv["formulae"]
print("formulae type", type(f).__name__, (list(f.keys())[:40] if isinstance(f, dict) else len(f)))
def brief(x): return json.dumps(x, ensure_ascii=True)[:260]
if isinstance(f, dict):
    for k in ("HEARING", "AMEN", "LETTER_OPENING", "VISION", "DOXOLOGY"):
        if k in f:
            v = f[k]; print(k, (list(v.keys()) if isinstance(v, dict) else type(v).__name__), brief({kk: vv for kk, vv in v.items() if kk not in ("pairs", "hits", "verses", "verses_web")} if isinstance(v, dict) else v))
print("how_these_are_used:", brief(inv["how_these_are_used"])[:900])
print("position_census keys:", brief(inv["position_census"])[:500])
s = json.dumps(inv)
for w in ("closing", "onset famil", "closing famil", "closing-family"):
    print("inventory mentions", repr(w), s.count(w))
plan = json.load(open(os.path.join(SP, "Rev", "strategy_plan_Rev.json"), encoding="utf-8"))
print("plan cal_no_onset rule:", plan["cal_no_onset"]["rule"] if isinstance(plan["cal_no_onset"], dict) and "rule" in plan["cal_no_onset"] else list(plan["cal_no_onset"])[:5])
print("plan cal_no_onset keys:", list(plan["cal_no_onset"].keys()) if isinstance(plan["cal_no_onset"], dict) else "")
