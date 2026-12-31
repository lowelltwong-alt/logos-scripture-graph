import json, os, re, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
WORK = os.path.dirname(os.path.abspath(__file__))
def load(n):
    d = collections.OrderedDict()
    for l in open(os.path.join(R, n), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, t = l.split("\t", 1); d[k] = t
    return d
RP, SBL, WEB = load("Rev_rp.txt"), load("Rev_sbl.txt"), load("Rev_web_clean.txt")
def J(n): return json.load(open(os.path.join(R, n), encoding="utf-8"))
pm, inv, dp = J("pmarks_Rev.json"), J("rev_device_inventory.json"), J("rev_web_departures.v1.json")
rows = [json.loads(l) for l in open(os.path.join(WORK, "W6_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
def key(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", ref); return (int(m.group(1)), int(m.group(2)))
ORDER = [key(k) for k in RP]
def span_verses(a, b): return [v for v in ORDER if a <= v <= b]
def R_(c, v): return "Rev.%d.%d" % (c, v)
out = []
def P(*a): out.append(" ".join(str(x) for x in a))
# ---- 1. Greek collation
G = r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05]"
RUN = re.compile(G + r"(?:[" + r"\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e05" + r" ,;·.’ʼ'\u2019]*" + G + r")?")
BOUND = re.compile(r"(" + RUN.pattern + r")\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
stats = collections.Counter(); bad = []
def face(f): return {"rp": RP, "sbl": SBL}[f]
for r in rows:
    rid = r["decision_id"]
    for f, v in r.items():
        vals = v if isinstance(v, list) else [v]
        for i, s in enumerate(vals):
            if not isinstance(s, str): continue
            if f == "boundary_evidence_refs":
                m = re.match(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?", s)
                fc = m.group(1); a = (int(m.group(2)), int(m.group(3))); b = (int(m.group(4)), int(m.group(5))) if m.group(4) else a
                src = SBL if fc == "sbl" else RP
                vs = [R_(*x) for x in ([key(k) for k in src if a <= key(k) <= b])]
                for g in RUN.finditer(s):
                    q = g.group(0); stats["refs_runs"] += 1
                    if not any(q in src[x] for x in vs): bad.append((rid, f, i, q, fc, vs[:2]))
            else:
                bound_spans = []
                for g in BOUND.finditer(s):
                    q, fc, c, vv = g.group(1), g.group(2), int(g.group(3)), int(g.group(4))
                    stats["bound_" + fc] += 1; bound_spans.append(g.span(1))
                    if fc == "web": bad.append((rid, f, "greek bound to web", q)); continue
                    if q not in face(fc).get(R_(c, vv), ""): bad.append((rid, f, q, fc, R_(c, vv)))
                for g in RUN.finditer(s):
                    if not any(a <= g.start() < b for a, b in bound_spans):
                        stats["unbound_runs"] += 1; bad.append((rid, f, "UNBOUND", g.group(0)))
                for g in re.finditer(r"“([^”]+)”\s*\(web:Rev\.(\d+)\.(\d+)\)", s):
                    stats["web_quotes"] += 1
                    if g.group(1) not in WEB[R_(int(g.group(2)), int(g.group(3)))]: bad.append((rid, f, "WEB", g.group(1)))
                for g in re.finditer(r"[“”\"]", s): stats["dq_chars"] += 1
P("COLLATION", dict(stats), "bad", bad)
# ---- 2. word facts
def has(src, c, v, sub): return sub in src[R_(c, v)]
W6 = span_verses((11, 15), (13, 18))
def verses_with(sub, src=RP, vs=W6): return ["%d:%d" % x for x in vs if sub in src[R_(*x)]]
def slice_(src, c, v, pat):
    m = re.search(pat, src[R_(c, v)]); return m.group(0) if m else None
ophthe = slice_(RP, 12, 1, r"ὤφθη"); P("ophthe verses", verses_with(ophthe), "whole-book", verses_with(ophthe, RP, ORDER))
ebl = slice_(RP, 12, 9, r"ἐβλήθη"); P("eblethe verses", verses_with(ebl), "count12:9", RP["Rev.12.9"].count(ebl))
edo = slice_(RP, 13, 5, r"ἐδόθη"); P("edothe count 13:5-7", sum(RP[R_(13, v)].count(edo) for v in (5, 6, 7)), [RP[R_(13, v)].count(edo) for v in (5, 6, 7, 8)], "in13:11-18", verses_with(edo, RP, span_verses((13, 11), (13, 18))))
poi = slice_(RP, 13, 16, r"ποιεῖ"); P("poiei verses 13:11-18", [(x, RP[R_(*[int(t) for t in x.split(':')])].count(poi)) for x in verses_with(poi, RP, span_verses((13, 11), (13, 18)))])
er = slice_(RP, 12, 6, r"εἰς τὴν ἔρημον"); P("eis ten eremon", verses_with(er, RP, ORDER))
seis = slice_(SBL, 11, 19, r"σεισμ\w*"); P("seismos in SBL11:19", seis is not None, "skeleton-ish in RP 11:19", "σεισμ" in RP["Rev.11.19"], "WEB earthquake 11:19", "an earthquake" in WEB["Rev.11.19"])
em = slice_(RP, 13, 14, r"ἐμοὺς"); P("emous RP13:14", em is not None, "in SBL13:14", bool(em) and em in SBL["Rev.13.14"], "WEB13:14", WEB["Rev.13.14"][:90])
# ---- 3. marks
def inrng(ref, a, b): return a <= key(ref) <= b
A, B = (11, 14), (14, 1)
P("RP starts 11:14..14:1", [x for x in pm["rp_paragraph_starts"] if inrng(x, A, B)])
P("RP midverse in range", [x for x in pm["rp_paragraph_midverse"] if inrng(x, A, B)])
P("WEB starts in range", [x for x in pm["web_paragraph_starts"] if inrng(x, A, B)])
sv = pm["sbl_variant_sites"]; P("SBL sign verses", [x.replace("Rev.", "") for x in sv if inrng(x, (11, 14), (14, 1))])
P("diff verses NOT sign verses in range", [x for x in pm["rp_sbl_differences"] if inrng(x, (11, 15), (13, 18)) and x not in sv])
P("sign verses NOT diff in range", [x for x in sv if inrng(x, (11, 15), (13, 18)) and x not in pm["rp_sbl_differences"]])
P("non-diff non-sign verses in range", ["%d:%d" % x for x in W6 if R_(*x) not in sv and R_(*x) not in pm["rp_sbl_differences"]])
P("WEB footnote verses in range", [x for x in pm["web_footnote_verses"] if inrng(x, (11, 15), (13, 18))])
# per-row sign claims
for r in rows:
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"]); a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
    real = ["%d:%d" % key(x) for x in sv if inrng(x, a, b)]
    mm = re.search(r"SBLGNT sign verses in this span \(pmarks_Rev\.json\): ([^(]*)\(", r["device_notes"])
    claimed = re.findall(r"\d+:\d+", mm.group(1)) if mm else None
    P(r["decision_id"], "signs real==claimed", real == claimed, "" if real == claimed else (real, claimed))
# ---- 4. device inventory families in range
csc = inv["citation_sweep_constants"]
def pairs_of(v):
    res = set()
    def walk(x):
        if isinstance(x, str):
            m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)$", x)
            if m: res.add((int(m.group(1)), int(m.group(2))))
        elif isinstance(x, (list, tuple)):
            if len(x) == 2 and all(isinstance(t, int) for t in x): res.add(tuple(x))
            else:
                for t in x: walk(t)
        elif isinstance(x, dict):
            for t in x.values(): walk(t)
    walk(v); return res
fam = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"):
        hits = sorted(p for p in pairs_of(v) if (11, 14) <= p <= (14, 1))
        if hits: fam[k[:-6]] = ["%d:%d" % p for p in hits]
P("FAMILIES in 11:14-14:1", json.dumps(fam, ensure_ascii=False))
P("family_role", json.dumps({k: v for k, v in csc.get("family_role", {}).items() if k in fam}, ensure_ascii=False)[:900])
P("sbl_only pairs in range", {k: v for k, v in csc.items() if k.endswith("_SBL_ONLY_PAIRS") and [p for p in pairs_of(v) if (11, 14) <= p <= (14, 1)]})
P("THEOPHANY all", sorted(pairs_of(csc.get("THEOPHANY_CATALOGUE_PAIRS", []))), "WOE_DEPARTED", sorted(pairs_of(csc.get("WOE_DEPARTED_PAIRS", []))))
# ---- 5. departures verbatim
for d in dp["departure_list"]:
    if d["ref"] in ("Rev.12.8", "Rev.13.8"):
        texts = [v for v in d.values() if isinstance(v, str) and len(v) > 40]
        rid = "W6-003" if d["ref"] == "Rev.12.8" else "W6-006"
        row = [r for r in rows if r["decision_id"] == rid][0]
        P("departure", d["ref"], "keys", list(d.keys()), "verbatim-in-row", [t in row["device_notes"] for t in texts])
P("departures in W6 range", [d["ref"] for d in dp["departure_list"] if inrng(d["ref"], (11, 15), (13, 18))])
# ---- 6. head / tail facts
def strip_end(t): return re.sub(r"[\s.,;·]+$", "", t)
def q_of(row, field, c, v, idx=0):
    s = row[field]; ms = [g.group(1) for g in BOUND.finditer(s) if int(g.group(3)) == c and int(g.group(4)) == v]; return ms
rw = {r["decision_id"]: r for r in rows}
def head(rid, field, c, v, n): 
    q = q_of(rw[rid], field, c, v)[n]; return RP[R_(c, v)].lstrip("¶ ").startswith(q)
def tail(rid, field, c, v, n):
    q = q_of(rw[rid], field, c, v)[n]; return strip_end(RP[R_(c, v)]).endswith(strip_end(q))
P("11:15 head trumpet", head("W6-001", "boundary_rationale", 11, 15, 0), "11:14 tail woe-departed?", tail("W6-001", "boundary_rationale", 11, 14, 0), "11:19 head", head("W6-001", "boundary_rationale", 11, 19, 0), "11:19 tail catalogue", tail("W6-001", "boundary_rationale", 11, 19, 1))
P("12:1 head", head("W6-002", "boundary_rationale", 12, 1, 0), "12:6 tail time", tail("W6-002", "boundary_rationale", 12, 6, 1), "12:7 head", head("W6-002", "boundary_rationale", 12, 7, 0))
P("12:12 tail", tail("W6-003", "boundary_rationale", 12, 12, 2), "12:13 head", head("W6-003", "boundary_rationale", 12, 13, 0), "12:10 head", head("W6-003", "boundary_rationale", 12, 10, 0))
P("12:17 tail", tail("W6-004", "boundary_rationale", 12, 17, 1), "13:1 head clause", head("W6-004", "boundary_rationale", 13, 1, 0))
P("13:4 tail", tail("W6-005", "boundary_rationale", 13, 4, 0), "13:5 head", head("W6-005", "boundary_rationale", 13, 5, 0))
P("13:9 head", head("W6-006", "boundary_rationale", 13, 9, 0), "13:10 tail", tail("W6-006", "boundary_rationale", 13, 10, 0), "13:11 head", head("W6-006", "boundary_rationale", 13, 11, 0))
P("13:18 head", head("W6-007", "boundary_rationale", 13, 18, 0), "13:18 tail", tail("W6-007", "boundary_rationale", 13, 18, 1), "14:1 head", head("W6-007", "boundary_rationale", 14, 1, 0))
P("sbl 12:18 whole", SBL["Rev.12.18"], "| in rows 004/005:", [SBL["Rev.12.18"].strip() in rw[x]["boundary_rationale"] for x in ("W6-004", "W6-005")])
P("12:18 web/rp token anywhere", [r["decision_id"] for r in rows if re.search(r"(web|rp):Rev\.12\.18|(?<!sbl:)Rev\.12\.18", json.dumps(r, ensure_ascii=False))])
# ---- 7. lexicon checks (rule 4, 5, 8) on own-voice prose
BAN = r"sequel|flashback|recapitulat|parallel account|cycle restart|preteris|historicis|futuris|idealis|millenni|antichrist|Rome|Roman|Nero|papa|church|Israel|Mary|Satan|Christ\b|Daniel|Ezekiel|Isaiah|Genesis|Psalm|Exodus|Old Testament|before|after|during|again|earlier|later|then\b|previous|meanwhile"
for r in rows:
    txt = " ".join(v if isinstance(v, str) else " ".join(v) if isinstance(v, list) and v and isinstance(v[0], str) else "" for k, v in r.items())
    hits = collections.Counter(m.group(0) for m in re.finditer(BAN, txt))
    P(r["decision_id"], "lex", dict(hits))
# tier sentence check: sentences in 3 prose fields lacking a tier word
TIER = r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)"
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        sents = re.split(r"(?<=\))\.\s+|(?<=[a-z])\.\s+(?=[A-Z])", r[f])
        miss = [s[:70] for s in sents if s.strip() and not re.search(TIER, s)]
        if miss: P(r["decision_id"], f, "NO-TIER", miss)
# ---- 8. text to read
for ref in ("Rev.11.15", "Rev.11.16", "Rev.11.17", "Rev.12.10", "Rev.12.12", "Rev.13.1", "Rev.13.4", "Rev.13.9", "Rev.13.10", "Rev.13.18", "Rev.14.1"):
    P("RP", ref, RP[ref][:260])
for ref in ("Rev.11.15", "Rev.11.17", "Rev.13.1", "Rev.13.4", "Rev.13.8", "Rev.12.8"):
    P("WEB", ref, WEB[ref][:230])
# ---- 9. suite report triage
rep = json.load(open(os.path.join(WORK, "W6_rows.jsonl.validator_report.json"), encoding="utf-8"))
P("report keys", list(rep.keys()))
def brief(x, n=700): return json.dumps(x, ensure_ascii=False)[:n]
for k in ("universals", "register"):
    node = rep.get("members", rep.get("checks", rep)).get(k) if isinstance(rep.get("members", rep.get("checks", rep)), dict) else None
    P("MEMBER", k, brief(node, 1500))
open(os.path.join(WORK, "s3_out.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), "lines", sum(len(x) for x in out), "chars")
