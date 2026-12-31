import json, re, sys, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
out = open(OUT + r"\work\m03.txt", "w", encoding="utf-8", newline="\n")
def P(*a):
    out.write(" ".join(str(x) for x in a) + "\n")
def J(p):
    return json.load(open(p, encoding="utf-8"))
def wit(name):
    d = {}
    for l in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = wit("Rev_rp.txt"); SBL = wit("Rev_sbl.txt")
def trunc(o, n=400):
    s = o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + " ...[%d]" % len(s)

P("##### 1 layer_recheck")
LR = {}
for ln in ("L2", "L2O"):
    d = J(SP + r"\Rev\review\landed\lens_%s_W6.json" % ln)
    for rc in d["rows_checked"]:
        lr = rc.get("layer_recheck")
        P(ln, rc["row_id"], "checks:", type(rc["checks"]).__name__, len(rc["checks"]), "layer_recheck:", type(lr).__name__, len(lr))
        if isinstance(lr, list) and lr:
            if rc["row_id"] == "W6-001":
                P("  keys0", list(lr[0].keys()) if isinstance(lr[0], dict) else lr[0])
                P("  sample", trunc(lr[0], 900))
            cnt = collections.Counter()
            for it in lr:
                v = it.get("verdict") or it.get("result") or it.get("status") if isinstance(it, dict) else None
                cnt[str(v)] += 1
                LR.setdefault((ln, rc["row_id"]), []).append(it)
            P("  verdicts", dict(cnt))
            for it in lr:
                v = str(it.get("verdict") or it.get("result") or it.get("status"))
                if v.upper() not in ("CONFIRMS", "CONFIRMED", "CONFIRM", "AGREES"):
                    P("  NONCONFIRM", json.dumps(it, ensure_ascii=False))
        elif isinstance(lr, dict):
            P("  dict", trunc(lr, 1500))
P("##### 1b L1/L1F rows_checked sample")
d = J(SP + r"\Rev\review\landed\lens_L1_W6.json")
P(trunc(d["rows_checked"][4], 2500))

P("##### 2 strategy")
lines = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(lines, 1):
    if l.startswith("## "):
        P("H", i, l[:80])
for i, l in enumerate(lines, 1):
    if "both sides" in l or "KAI_EDOTHE" in l or l.startswith("Woes") or "Woes:" in l or "12:10-12:12" in l or i in (80, 113):
        P("L", i, trunc(l, 900))

P("##### 3 rulings keys")
P("T1B", json.dumps(J(SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json")["writer_brief_rules"], ensure_ascii=False))
P("T3B", json.dumps(J(SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json")["writer_brief_bindings"], ensure_ascii=False))
P("FXB", json.dumps(J(SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json")["writer_brief_bindings"], ensure_ascii=False))

P("##### 4 verses")
for v in ("11.14", "11.19", "12.12", "13.1", "13.4", "13.5", "13.6", "13.7", "13.8", "13.12", "13.15", "13.16"):
    P("RP ", v, RP["Rev." + v])
    P("SBL", v, SBL.get("Rev." + v))
P("SBL 12.18", SBL.get("Rev.12.18"))

P("##### 5 pmarks")
pm = J(SP + r"\Rev\pmarks_Rev.json")
P("keys", list(pm.keys()))
def inrange(k):
    m = re.match(r"Rev\.(\d+)\.(\d+)", k)
    if not m: return False
    c, v = int(m.group(1)), int(m.group(2))
    return (11, 14) <= (c, v) <= (14, 1)
for k, v in pm.items():
    if isinstance(v, (list, dict)):
        items = list(v.keys()) if isinstance(v, dict) else v
        hit = [x for x in items if isinstance(x, str) and inrange(x)]
        if not hit and isinstance(v, list) and v and isinstance(v[0], dict):
            hit = [trunc(x, 200) for x in v if inrange(str(x.get("ref") or x.get("verse") or ""))]
        P(" ", k, type(v).__name__, len(v), "in-range:", hit)
    else:
        P(" ", k, trunc(v, 600))

P("##### 6 device inventory")
di = J(SP + r"\Rev\rev_device_inventory.json")
P("keys", list(di.keys()))
csc = di.get("citation_sweep_constants", {})
for k, v in csc.items():
    if k.endswith("_PAIRS"):
        hit = [p for p in v if (11, 14) <= tuple(p) <= (14, 1)]
        P(" ", k, hit)
    else:
        P(" ", k, trunc(v, 500))
fm = di.get("formulae", {})
for k, v in fm.items():
    vr = v.get("verses_rp", []) if isinstance(v, dict) else []
    hit = [x for x in vr if inrange(x)]
    if hit:
        pos = v.get("positions_rp", {})
        P("  F", k, "family", v.get("family"), hit, {h: (pos.get(h) if isinstance(pos, dict) else None) for h in hit})

P("##### 7 departures")
dp = J(SP + r"\Rev\rev_web_departures.v1.json")
P("keys", list(dp.keys()))
rows = [json.loads(l) for l in open(OUT + r"\work\W6_rows.jsonl", encoding="utf-8") if l.strip()]
dl = dp.get("departure_list")
for e in (dl if isinstance(dl, list) else []):
    ref = e.get("ref") or e.get("verse") or ""
    if inrange(str(ref)):
        line = e.get("disclosure_line", "")
        P(" ", ref, list(e.keys()), "|", line)
        for r in rows:
            if line and line in r["device_notes"]:
                P("    verbatim in", r["writer_decision_id"])
for k, v in dp.items():
    if k != "departure_list":
        P(" ", k, trunc(v, 500))

P("##### 8 stems")
import unicodedata
def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c))
def sweep(stem, W, lo, hi):
    r = []
    for k, t in W.items():
        m = re.match(r"Rev\.(\d+)\.(\d+)", k); cv = (int(m.group(1)), int(m.group(2)))
        if lo <= cv <= hi:
            n = fold(t).count(stem)
            if n: r.append("%d:%d x%d" % (cv[0], cv[1], n))
    return r
for stem, lo, hi in (("δρακ", (12, 13), (13, 18)), ("θηρι", (13, 1), (13, 18)), ("εδοθη", (13, 1), (13, 18)), ("πολεμ", (13, 1), (13, 18)), ("ωφθη", (11, 15), (13, 18)), ("ενωπιον", (13, 11), (13, 18))):
    P(stem, "RP", sweep(stem, RP, lo, hi), "| SBL", sweep(stem, SBL, lo, hi))

P("##### 9 extract schema")
EX = SP + r"\Rev\review\extracts\W6_word_study.v1.jsonl"
n = 0; kinds = collections.Counter(); shown = set()
want_words = set("rp:Rev.11.19:1 rp:Rev.11.19:3 rp:Rev.11.19:10 rp:Rev.12.8:2 rp:Rev.12.8:6 sbl:Rev.12.8:2 sbl:Rev.12.8:6 rp:Rev.12.13:2 rp:Rev.12.13:4 sbl:Rev.12.18:1 sbl:Rev.12.18:2 rp:Rev.13.1:1 rp:Rev.13.1:2 rp:Rev.13.5:1 rp:Rev.13.5:2 rp:Rev.13.5:3 rp:Rev.13.5:12 sbl:Rev.13.5:12 rp:Rev.13.8:9 sbl:Rev.13.8:9 sbl:Rev.13.8:14 rp:Rev.13.15:2 rp:Rev.13.15:13 rp:Rev.13.15:17 sbl:Rev.13.15:17 rp:Rev.13.16:1 sbl:Rev.13.16:1 rp:Rev.13.2:28 sbl:Rev.13.2:28 rp:Rev.13.2:32 sbl:Rev.13.2:32 rp:Rev.13.11:12 sbl:Rev.13.11:12 rp:Rev.12.12:11 rp:Rev.12.12:12 sbl:Rev.12.12:11 sbl:Rev.12.12:12 rp:Rev.13.12:8 rp:Rev.13.12:7 rp:Rev.12.3:8 sbl:Rev.12.3:8 sbl:Rev.12.12:25 sbl:Rev.13.2:13".split())
for l in open(EX, encoding="utf-8"):
    n += 1
    r = json.loads(l)
    kind = r.get("kind") or r.get("row_type") or r.get("type") or ("header" if n == 1 else "?")
    kinds[kind] += 1
    if n == 1:
        P("header keys", list(r.keys())); P(trunc(r, 1200))
    if kind not in shown:
        shown.add(kind); P("first of kind", kind, "keys", list(r.keys())); P(trunc(r, 1500))
    rid = r.get("id") or r.get("word_id") or r.get("row_id")
    if rid in want_words:
        P("W", json.dumps(r, ensure_ascii=False)[:1100])
P("rows", n, dict(kinds))
out.close()
print("ok")
