import json, re, unicodedata
from collections import Counter, defaultdict
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W2\work"
out = []
def P(*a): out.append(" ".join(str(x) for x in a))

def load_wit(fn):
    d = {}
    for ln in open(SP + "\\Rev\\" + fn, encoding="utf-8").read().split("\n"):
        if "\t" in ln:
            k, t = ln.split("\t", 1)
            d[k] = t
    return d
RP, SBL = load_wit("Rev_rp.txt"), load_wit("Rev_sbl.txt")
webraw = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read()
WEB = load_wit("Rev_web_clean.txt")
P("witness lines", len(RP), len(SBL), len(WEB), "web sample key", list(WEB)[:2])
P("wj count in Rev_web_clean.txt:", len(re.findall(r"\\wj", webraw)), "'wj' substr:", webraw.count("wj"))
rows = [json.loads(l) for l in open(W + r"\W2_rows.jsonl", encoding="utf-8") if l.strip()]

def ref_key(s):
    return "Rev." + s
def vkey(c, v): return "Rev.%d.%d" % (c, v)
def span_verses(span):
    a, b = span.split("-")
    ca, va = map(int, a.split(".")[1:]); cb, vb = map(int, b.split(".")[1:])
    order = [k for k in RP]
    i, j = order.index(vkey(ca, va)), order.index(vkey(cb, vb))
    return order[i:j + 1], (order[i - 1] if i > 0 else None), (order[j + 1] if j + 1 < len(order) else None)

GREEK = r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F]"
RUN = re.compile(GREEK + r"(?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u00B7\u0387, ]*" + GREEK + r")?")
CITE = re.compile(r"\((rp|sbl|web):(Rev\.\d+\.\d+)\)")
PREFIX = re.compile(r"^(rp|sbl|web):(Rev\.\d+\.\d+)")

def strings(row):
    for k, v in row.items():
        if isinstance(v, str):
            yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str):
                    yield k, i, x

greek_checked = 0; greek_bad = []
web_checked = 0; web_bad = []
for r in rows:
    for k, i, s in strings(r):
        for m in RUN.finditer(s):
            g = m.group(0).strip(" ,")
            if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", g):
                continue
            # cited ref: next (xx:Rev.C.V) within the same sentence, else the entry prefix
            tail = s[m.end():m.end() + 200]
            c = CITE.search(tail)
            pre = PREFIX.match(s) if k == "boundary_evidence_refs" else None
            if c and (k != "boundary_evidence_refs"):
                face, ref = c.group(1), c.group(2)
            elif pre:
                face, ref = pre.group(1), pre.group(2)
            elif c:
                face, ref = c.group(1), c.group(2)
            else:
                face, ref = "?", "?"
            src = SBL if face == "sbl" else RP
            greek_checked += 1
            ok = ref in src and g in src[ref]
            if not ok:
                rp_hits = [x for x in RP if g in RP[x]]
                sb_hits = [x for x in SBL if g in SBL[x]]
                greek_bad.append((r["decision_id"], k, i, g, face, ref, rp_hits[:4], sb_hits[:4]))
        for m in re.finditer(r"\u201c([^\u201d]+)\u201d\s*\(web:(Rev\.\d+\.\d+)\)", s):
            q, ref = m.group(1), m.group(2)
            web_checked += 1
            t = WEB.get(ref, "")
            t2 = re.sub(r"\[fn\]", "", t)
            if q not in t and q not in t2:
                web_bad.append((r["decision_id"], k, q, ref, t[:120]))
P("GREEK runs checked", greek_checked, "not exact in cited verse:", len(greek_bad))
for b in greek_bad: P("  BAD", b)
P("WEB quotes checked", web_checked, "bad", len(web_bad))
for b in web_bad: P("  WBAD", b)

pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
starts = set(pm["rp_paragraph_starts"]); mid = pm["rp_paragraph_midverse_offsets"]
signs = pm["sbl_variant_sites"]; diffs = set(pm["rp_sbl_differences"]); fns = pm["web_footnote_verses"]
webst = set(pm["web_paragraph_starts"])
di = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = di["citation_sweep_constants"]
fam = {}
for key, val in csc.items():
    if key.endswith("_PAIRS") and not key.endswith("_SBL_ONLY_PAIRS"):
        vs = set()
        for p in val:
            if isinstance(p, (list, tuple)) and len(p) == 2:
                vs.add(vkey(int(p[0]), int(p[1])))
            elif isinstance(p, str):
                vs.add(p if p.startswith("Rev.") else "Rev." + p.replace(":", "."))
        fam[key[:-6]] = vs
P("families", len(fam), "sample pair type", type(csc["HEARING_PAIRS"]).__name__, str(csc["HEARING_PAIRS"])[:80])
for r in rows:
    vs, before, after = span_verses(r["span"])
    sig = " | ".join(r["observed_substrate_signals"])
    P("ROW", r["decision_id"], r["span"], "before", before, "after", after)
    P("  rp_start first/after:", vs[0] in starts, after in starts, "interior starts:", [v for v in vs[1:] if v in starts])
    P("  rp_mid in span:", {v: mid[v] for v in vs if v in mid}, "rp_mid before:", before in mid)
    P("  sign verses:", [v[4:] for v in vs if v in signs], " diffs:", [v[4:] for v in vs if v in diffs])
    P("  web fn verses:", [v[4:] for v in vs if v in fns])
    devs = []
    for f, s in sorted(fam.items()):
        hit = [v[4:] for v in vs if v in s]
        if hit:
            named = f in sig
            devs.append("%s%s%s" % (f, hit, "" if named else "*UNNAMED*"))
    P("  devices in span:", "; ".join(devs))
    edge = []
    for f, s in sorted(fam.items()):
        if before in s or after in s:
            edge.append("%s%s" % (f, [x[4:] for x in (before, after) if x in s]))
    P("  devices at edges:", "; ".join(edge))
# legein / key verses
for v in ("Rev.2.24", "Rev.2.10", "Rev.3.11", "Rev.2.1", "Rev.2.18"):
    P("RP", v, RP[v][:150]); P("SB", v, SBL[v][:150])
P("RP 2:23 vs SBL 2:23:"); P(" ", RP["Rev.2.23"][:200]); P(" ", SBL["Rev.2.23"][:200])
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
for d in dep["departure_list"]:
    if d["ref"] in ("Rev.2.27",):
        P("DEP 2:27:", json.dumps(d, ensure_ascii=False)[:900])
r5 = rows[4]["device_notes"]
dl = [d for d in dep["departure_list"] if d["ref"] == "Rev.2.27"][0]["disclosure_line"]
P("W2-005 departure line verbatim in device_notes:", dl in r5)
# lexicons
banned = ["sequel", "flashback", "recapitul", "parallel account", "cycle", "restart", "preterist", "historicist", "futurist", "idealist", "millenn", "chronolog", "before", "after", "during", "again", "then"]
books = ["Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Psalm", "Isaiah", "Jeremiah", "Ezekiel", "Daniel", "Zechariah", "Hosea", "Joel", "Amos", "Kings", "Proverbs", "Matthew", "Mark ", "Luke", "John", "Romans", "Hebrews", "Balaam", "Balak", "Jezebel", "David", "Satan", "Christ", "Jesus", "church", "Church", "Rome", "Roman", "emperor", "Domitian", "Nero"]
for r in rows:
    for k, i, s in strings(r):
        if k in ("span", "decision_id"): continue
        low = s.lower()
        for w in banned:
            for m in re.finditer(r"\b" + re.escape(w), low):
                P("LEX", r["decision_id"], k, i, w, "|", s[max(0, m.start() - 50):m.end() + 40].replace("\n", " "))
        for w in books:
            if w in s:
                P("BOOK", r["decision_id"], k, i, w)
        if re.search(r"(?<!Rev\.)(?<![\d.])\d+\.\d+", s) and k != "boundary_evidence_refs":
            P("DECIMAL", r["decision_id"], k, i, re.findall(r"(?<!Rev\.)\d+\.\d+", s)[:4])
        for m in re.finditer(r"[Nn]o (verse-start )?(RP )?pilcrow|absence|[Nn]o SBL|[Nn]o WEB", s):
            P("DENIAL", r["decision_id"], k, i, s[m.start():m.start() + 45])
rep = json.load(open(W + r"\W2_rows.jsonl.validator_report.json", encoding="utf-8"))
reg = rep["register"]
P("REGISTER type", type(reg).__name__, (list(reg.keys()) if isinstance(reg, dict) else ""))
txt = json.dumps(reg, ensure_ascii=False)
P("REGISTER head", txt[:1500])
open(W + r"\analysis.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), "lines")
