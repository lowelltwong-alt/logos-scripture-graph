# PB2 W3: re-measure every byte fact the ruling relies on. Output: work\measure_out.txt (sections A..N).
import json, os, re, sys
from collections import Counter, defaultdict
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W3\work"
out = []
def P(*a): out.append(" ".join(str(x) for x in a))
def short(v, n=200):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
def vkey(s):
    m = re.search(r"(\d+)[.:](\d+)$", s)
    return (int(m.group(1)), int(m.group(2)))
def load_wit(name):
    d = {}
    for line in open(os.path.join(R, name), encoding="utf-8"):
        line = line.rstrip("\n")
        if "\t" in line:
            k, t = line.split("\t", 1); d[vkey(k)] = t
    return d
RP = load_wit("Rev_rp.txt"); SBL = load_wit("Rev_sbl.txt"); WEB = load_wit("Rev_web_clean.txt")
rows = [json.loads(l) for l in open(os.path.join(W, "W3_rows_fx1.jsonl"), encoding="utf-8")]
old = [json.loads(l) for l in open(os.path.join(W, "W3_rows.jsonl"), encoding="utf-8")]
inv = json.load(open(os.path.join(R, "rev_device_inventory.json"), encoding="utf-8"))
csc = inv["citation_sweep_constants"]
plan = json.load(open(os.path.join(R, "strategy_plan_Rev.json"), encoding="utf-8"))
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
dep = json.load(open(os.path.join(R, "rev_web_departures.v1.json"), encoding="utf-8"))
# ---------- A schema samples
P("== A schema")
P(" VISION_PAIRS", short(csc.get("VISION_PAIRS"), 160))
P(" DOXOLOGY_PAIRS", short(csc.get("DOXOLOGY_PAIRS"), 160))
for k, v in pm.items(): P(" pmarks", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v, 110))
def find(o, name):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: return v
            r = find(v, name)
            if r is not None: return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, name)
            if r is not None: return r
    return None
cal = find(plan, "cal_no_onset")
P(" cal_no_onset", type(cal).__name__, list(cal.keys()) if isinstance(cal, dict) else "", short(cal, 300))
# ---------- B families
def verses_of(v):
    s = set()
    def walk(x):
        if isinstance(x, str):
            for m in re.finditer(r"(?:Rev\.)?(\d+)[.:](\d+)", x): s.add((int(m.group(1)), int(m.group(2))))
        elif isinstance(x, (list, tuple)):
            if len(x) >= 2 and all(isinstance(i, int) for i in x[:2]) and not isinstance(x[0], bool): s.add((x[0], x[1]))
            else:
                for i in x: walk(i)
        elif isinstance(x, dict):
            for kk, vv in x.items(): walk(kk); walk(vv)
    walk(v); return s
roles = csc["family_role"]
fam_v = {}
for fam in roles:
    fam_v[fam] = verses_of(csc.get(fam + "_PAIRS", []))
P("== B families", len(roles), "roles", dict(Counter(roles.values())), "families without _PAIRS key:", [f for f in roles if fam + "_PAIRS" not in csc and (f + "_PAIRS") not in csc])
part = [(3, 22)] + [(4, v) for v in range(1, 12)] + [(5, v) for v in range(1, 15)] + [(6, 1)]
for cv in part:
    P("  %d:%d" % cv, sorted(f for f in roles if cv in fam_v[f]))
twelve = ["LETTER_OPENING", "VISION", "VISION_META_TAUTA", "DEURO_DEIXO", "SIGN_OPHTHE", "SEAL", "TRUMPET", "BOWL", "EPISTOLARY_FRAME", "KAGO_IOANNES", "LETTER_COMMISSION", "TADE_LEGEI"]
rng = [(4, v) for v in range(2, 12)]
P(" twelve:", [(f, roles.get(f), (f + "_PAIRS") in csc, sorted(c for c in rng if c in fam_v.get(f, set()))) for f in twelve])
P(" onset_candidate families:", sorted(f for f, r in roles.items() if r == "onset_candidate"))
# ---------- C cal_no_onset
vw = verses_of(cal.get("verses_web") if isinstance(cal, dict) else cal)
P("== C cal_no_onset verses_web n=", len(vw), {"%d:%d" % c: (c in vw) for c in [(4, 1), (4, 2), (4, 9), (4, 10), (5, 1), (5, 2), (5, 6), (5, 8), (5, 11), (5, 14)]})
# ---------- D extract
words = {}; byref = defaultdict(list)
with open(os.path.join(R, r"review\extracts\W3_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        d = json.loads(line)
        if "id" in d and "ref" in d:
            words[d["id"]] = d; byref[(d["witness"], vkey(d["ref"]))].append(d)
def val(x):
    return x.get("value") if isinstance(x, dict) else x
def keys(d):
    k = val(d.get("lexeme_keys")) or []
    return k if isinstance(k, list) else [k]
P("== D extract word rows", len(words))
s = words["rp:Rev.4.10:0"]
P(" sample lexeme_keys", short(s.get("lexeme_keys"), 200)); P(" sample parse_code", short(s.get("parse_code"), 200)); P(" sample parse_decoded", short(s.get("parse_decoded"), 260)); P(" sample twin", short(s.get("twin"), 200))
def has(d, key): return key in json.dumps(d.get("lexeme_keys"), ensure_ascii=False)
for key, name in (("G3004", "legein"), ("G2226", "zoon"), ("G0975", "biblion"), ("G0721", "arnion")):
    hits = defaultdict(list)
    for wid, d in words.items():
        if has(d, key): hits[d["witness"]].append("%d:%d:%d" % (vkey(d["ref"]) + (d["index"],)))
    P(" key", key, name, {w: sorted(v, key=lambda t: tuple(int(x) for x in t.split(":"))) for w, v in hits.items()})
def twin_id(d):
    t = d.get("twin"); js = json.dumps(t, ensure_ascii=False)
    m = re.search(r"(?:rp|sbl):Rev\.\d+\.\d+:\d+", js)
    return m.group(0) if m else None
for wid in ["rp:Rev.4.2:0", "rp:Rev.4.2:1", "sbl:Rev.4.2:0", "rp:Rev.4.8:3", "rp:Rev.4.9:1", "rp:Rev.4.9:2", "sbl:Rev.4.9:2", "rp:Rev.4.9:4", "rp:Rev.4.10:0", "rp:Rev.4.10:12", "rp:Rev.4.10:21", "rp:Rev.4.10:28", "rp:Rev.5.1:1", "rp:Rev.5.7:3", "rp:Rev.5.9:21", "rp:Rev.5.10:2", "rp:Rev.5.10:10", "sbl:Rev.5.10:10", "rp:Rev.5.11:1", "rp:Rev.5.11:3", "rp:Rev.5.14:10", "rp:Rev.5.14:12", "rp:Rev.5.6:15", "rp:Rev.5.6:16", "rp:Rev.5.6:18"]:
    d = words.get(wid)
    if not d: P("  ", wid, "ABSENT"); continue
    t = twin_id(d); td = words.get(t) if t else None
    pc = d.get("parse_code") or {}
    P("  ", wid, d["token"], "|", val(pc), "|", short(val(d.get("parse_decoded")), 70), "| src", pc.get("src") if isinstance(pc, dict) else "", pc.get("tier") if isinstance(pc, dict) else "", "| keys", keys(d), "| twin", t, (td["token"] + " " + str(val(td.get("parse_code"))) + " " + short(val(td.get("parse_decoded")), 60)) if td else "")
# ---------- E witness tails
P("== E witness")
def tail(t, n): return " ".join(t.split()[-n:])
P(" rp 4:1 tail5:", tail(RP[(4, 1)], 5)); P(" sbl 4:1 tail5:", tail(SBL[(4, 1)], 5)); P(" sbl 4:2 head3:", " ".join(SBL[(4, 2)].split()[:3])); P(" rp 4:2 head3:", " ".join(RP[(4, 2)].split()[:3]))
strip = lambda w: re.sub(r"[.,;·\u2E00-\u2E05]", "", w)
P(" tail5 equal w/o punct:", [strip(x) for x in RP[(4, 1)].split()[-5:]] == [strip(x) for x in SBL[(4, 1)].split()[-5:]])
P(" sbl 4:1 sign chars:", len(re.findall(r"[\u2E00-\u2E05]", SBL[(4, 1)])), "| rp 4:1 words", len(RP[(4, 1)].split()))
P(" rp 4:11:", RP[(4, 11)][:110]); P(" sbl 4:11:", SBL[(4, 11)][:100])
P(" rp 4:9 head:", " ".join(RP[(4, 9)].split()[:6]), "| sbl:", " ".join(SBL[(4, 9)].split()[:6]))
P(" rp 4:10 head:", " ".join(RP[(4, 10)].split()[:5]), "| last:", RP[(4, 10)].split()[-1], "| sbl last:", SBL[(4, 10)].split()[-1])
P(" rp 5:8 head:", " ".join(RP[(5, 8)].split()[:5]), "| rp 5:7:", RP[(5, 7)])
# ---------- F pmarks
P("== F pmarks")
for k, v in pm.items():
    vs = verses_of(v)
    if vs:
        for nm, lo, hi in (("4:1-4:11", (4, 1), (4, 11)), ("5:1-5:10", (5, 1), (5, 10)), ("5:11-5:14", (5, 11), (5, 14)), ("3:22..6:1", (3, 22), (6, 1))):
            P("  ", k, nm, ["%d:%d" % c for c in sorted(vs) if lo <= c <= hi])
# ---------- G departure line
P("== G departure")
dl = None
def walkdep(o):
    global dl
    if isinstance(o, dict):
        if "disclosure_line" in o and "5.10" in json.dumps(o.get("ref", o), ensure_ascii=False)[:400]: dl = o["disclosure_line"]
        for v in o.values(): walkdep(v)
    elif isinstance(o, list):
        for v in o: walkdep(v)
walkdep(dep)
P(" disclosure_line found:", dl is not None, "| count in W3-002 device_notes:", rows[1]["device_notes"].count(dl) if dl else None, "| in W3-001:", rows[0]["device_notes"].count(dl) if dl else None, "| in W3-003:", rows[2]["device_notes"].count(dl) if dl else None)
# ---------- H collation of the rows
P("== H collation")
G = r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05\u0300-\u036F]"
RUN = re.compile(G + r"(?:(?:" + G + r"|[ ,.;·’'])*" + G + r")?")
TOK = re.compile(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
WQ = re.compile(r"“([^”]+)” \(web:Rev\.(\d+)\.(\d+)\)")
allv = [(c, v) for (c, v) in RP if (3, 22) <= (c, v) <= (6, 1)]
for r in rows:
    n_ok = n_bad = n_un = 0; bad = []; nweb = nwebbad = 0
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        t = r[fld]
        for m in RUN.finditer(t):
            run = m.group(0); tm = TOK.match(t, m.end() + 1) if t[m.end():m.end() + 1] == " " else None
            if tm:
                src = RP if tm.group(1) == "rp" else SBL
                if run in src.get((int(tm.group(2)), int(tm.group(3))), ""): n_ok += 1
                else: n_bad += 1; bad.append((fld, run[:40], tm.group(0)))
            else:
                n_un += 1; bad.append((fld, "UNBOUND", run[:40]))
        for m in WQ.finditer(t):
            nweb += 1
            if m.group(1) not in WEB.get((int(m.group(2)), int(m.group(3))), ""): nwebbad += 1
    e_ok = e_bad = 0
    for e in r["boundary_evidence_refs"]:
        lm = LEAD.match(e)
        for m in RUN.finditer(e):
            run = m.group(0)
            if lm and lm.group(1) in ("rp", "sbl"):
                src = RP if lm.group(1) == "rp" else SBL
                if run in src.get((int(lm.group(2)), int(lm.group(3))), ""): e_ok += 1
                else: e_bad += 1; bad.append(("refs", run[:40], lm.group(0)))
            else: e_bad += 1; bad.append(("refs-nolead", run[:40], e[:30]))
    stated = re.search(r"Quotation check: (\d+) Greek and (\d+) WEB", r["device_notes"])
    P(" ", r["decision_id"], "prose runs ok", n_ok, "bad", n_bad, "unbound", n_un, "| refs runs ok", e_ok, "bad", e_bad, "| total ok", n_ok + e_ok, "| web ok", nweb - nwebbad, "bad", nwebbad, "| stated", stated.groups() if stated else None, "| CR", json.dumps(r, ensure_ascii=False).count("\\r"))
    for b in bad[:6]: P("    BAD", b)
# ---------- I old exact spans gone
P("== I old spans")
pb = json.load(open(os.path.join(R, r"review\landed\ruling_PB_W3.json"), encoding="utf-8"))
alltext = "\n".join(json.dumps(r, ensure_ascii=False) for r in rows)
for o in pb["fixup_orders"]:
    res = []
    for sp in o["exact_spans"]:
        res.append(alltext.count(json.dumps(sp, ensure_ascii=False)[1:-1]))
    P(" ", o["id"], "span counts in fx1 rows:", res)
# ---------- J diff of the kept rows
P("== J diff")
ch = json.load(open(os.path.join(R, r"review\landed\fixup_W3_changes.json"), encoding="utf-8"))
for oi, ni in ((2, 1), (3, 2)):
    o, n = old[oi], rows[ni]
    diff = [k for k in sorted(set(o) | set(n)) if o.get(k) != n.get(k)]
    P(" ", o["decision_id"], "->", n["decision_id"], "fields differing:", diff)
    for k in diff:
        if isinstance(o.get(k), list):
            P("    ", k, "len", len(o[k]), len(n[k]), "entries differing:", [i for i in range(min(len(o[k]), len(n[k]))) if o[k][i] != n[k][i]])
        elif isinstance(o.get(k), str) and len(o[k]) > 40:
            t = o[k]; applied = []
            for c in ch["changes"]:
                if c.get("row_id") == o["decision_id"] and c.get("field") == k and isinstance(c.get("before"), str):
                    applied.append((c["order"], t.count(c["before"]))); t = t.replace(c["before"], c["after"])
            P("    ", k, "changes applied", applied, "-> equals new:", t == n[k])
        else: P("    ", k, o.get(k), "->", n.get(k))
P("  merged row order of keys equal to old row:", list(rows[0].keys()) == list(old[0].keys()), "| confidence", [r["confidence"] for r in rows], "| frontier", [r["frontier_flag_considered"] for r in rows], "| unit_type", [r["unit_type"] for r in rows], "| parents", [r["parent_collection"][:3] for r in rows], "| spans", [r["span"] for r in rows])
# ---------- K strategy lines
P("== K strategy")
L = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for n in (46, 87, 89, 93, 229, 276):
    P(" L%d: %s" % (n, L[n - 1][:520]))
for i, s in enumerate(L, 1):
    if re.search(r"three to nine|informs|5:9-5:10|^## §|4:9", s): P(" L%d: %s" % (i, s[:260]))
T = open(os.path.join(R, r"tools\TOOLKIT.md"), encoding="utf-8").read().split("\n")
P(" TOOLKIT L230:", T[229][:520])
# ---------- M lens layer_recheck
P("== M layer_recheck")
for nme in ("lens_L2_W3.json", "lens_L2O_W3.json"):
    d = json.load(open(os.path.join(R, r"review\landed", nme), encoding="utf-8"))
    cnt = Counter(); non = []
    def walk(o, rid=None):
        if isinstance(o, dict):
            rid = o.get("row_id", rid)
            for key in ("verdict", "result", "status"):
                if isinstance(o.get(key), str) and o[key] in ("HOLDS", "CONFLICTS", "UNAVAILABLE"):
                    cnt[o[key]] += 1
                    if o[key] != "HOLDS": non.append((rid, short(o, 330)))
            for v in o.values(): walk(v, rid)
        elif isinstance(o, list):
            for v in o: walk(v, rid)
    walk(d["rows_checked"])
    P(" ", nme, dict(cnt))
    for x in non: P("    ", x)
# ---------- N verse inventory
vi = json.load(open(os.path.join(R, "verse_inventory.json"), encoding="utf-8"))
P("== N verse_inventory", short(vi, 300))
open(os.path.join(W, "measure_out.txt"), "wb").write("\n".join(out).encode("utf-8"))
print("lines", len(out), "bytes", len("\n".join(out).encode("utf-8")))
