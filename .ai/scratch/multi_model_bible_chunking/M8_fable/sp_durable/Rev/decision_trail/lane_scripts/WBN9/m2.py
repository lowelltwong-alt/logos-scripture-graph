import json, re, unicodedata, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN9\work"
R = SP + "\\Rev\\"

def inpart(c, v):
    return (19, 11) <= (c, v) <= (21, 9)

def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower().replace("\u03c2", "\u03c3")
    return "".join(ch if ("\u03b1" <= ch <= "\u03c9") else " " for ch in s)

def words(s):
    return norm(s).split()

def load_wit(name):
    d = {}
    first = None
    for line in open(R + name, encoding="utf-8"):
        line = line.rstrip("\n")
        m = re.search(r"(\d+)[.:](\d+)", line[:20])
        if not m:
            continue
        if first is None:
            first = ascii(line[:24])
        d[(int(m.group(1)), int(m.group(2)))] = line[m.end():].lstrip(" \t|:")
    return d, first

rp, f1 = load_wit("Rev_rp.txt")
sbl, f2 = load_wit("Rev_sbl.txt")
web, f3 = load_wit("Rev_web_clean.txt")
print("FMT", f1, f2, f3, len(rp), len(sbl), len(web))

def cv_list(x):
    out = []
    def walk(y):
        if isinstance(y, str):
            m = re.search(r"(\d+)[.:](\d+)", y)
            if m:
                out.append((int(m.group(1)), int(m.group(2))))
        elif isinstance(y, dict):
            if "ref" in y or "verse" in y:
                walk(y.get("ref", y.get("verse")))
            else:
                for k, v in y.items():
                    walk(k)
        elif isinstance(y, list):
            for z in y:
                walk(z)
    walk(x)
    return sorted(set(p for p in out if inpart(*p)))

pm = json.load(open(R + "pmarks_Rev.json", encoding="utf-8"))
print("PMARKS keys", list(pm.keys()))
PM = {}
for k in ("rp_paragraph_starts", "rp_paragraph_midverse", "sbl_variant_sites", "rp_sbl_differences", "web_footnote_verses"):
    if k in pm:
        PM[k] = cv_list(pm[k])
        print("PM", k, type(pm[k]).__name__, ["%d:%d" % p for p in PM[k]])
mydiff = sorted(p for p in rp if inpart(*p) and p in sbl and words(rp[p]) != words(sbl[p]))
print("OWN_DIFF", ["%d:%d" % p for p in mydiff])
print("OWN_DIFF == pmarks", mydiff == PM.get("rp_sbl_differences"), "only_own", [p for p in mydiff if p not in PM.get("rp_sbl_differences", [])], "only_pm", [p for p in PM.get("rp_sbl_differences", []) if p not in mydiff])
SIGN = re.compile("[\u2e00-\u2e0f]")
print("OWN_SIGNS", ["%d:%d" % p for p in sorted(sbl) if inpart(*p) and SIGN.search(sbl[p])])

# extract
ext = R + "review\\extracts\\W9_word_study.v1.jsonl"
W = {}
L = {}
with open(ext, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            hdr = json.loads(line)
            print("EXT range", hdr.get("verse_range"), "counts", hdr.get("counts"))
            continue
        o = json.loads(line)
        if "id" in o:
            W[o["id"]] = o
        elif "key" in o:
            L[o["key"]] = o
print("EXT words", len(W), "lemmas", len(L))

def cvof(o):
    m = re.search(r"(\d+)\.(\d+)$", o["ref"])
    return (int(m.group(1)), int(m.group(2)))

def key_verses(key, wit):
    s = set()
    for o in W.values():
        if o["witness"] == wit and (key in (o.get("lexeme_keys") or []) or key in (o.get("contested_keys") or [])):
            s.add(cvof(o))
    return ["%d:%d" % p for p in sorted(s)]

for key, nm in [("G3732", "bird"), ("G4561", "flesh"), ("G4863", "gather"), ("G0012", "abyss"), ("G0032", "angel"), ("G5507", "thousand"), ("G2094", "year"), ("G2342", "beast"), ("G5578", "falseprophet"), ("G1404", "dragon"), ("G1228", "devil"), ("G4567", "satan"), ("G2919", "judge"), ("G3041", "lake"), ("G0565", "passaway"), ("G2537", "new"), ("G0191", "hear"), ("G2521", "seated"), ("G5456", "voice"), ("G3752", "hotan")]:
    a = key_verses(key, "rp")
    b = key_verses(key, "sbl")
    print("KEY", key, nm, "rp", a, "sbl_same" if a == b else ("sbl", b))

def pc(i):
    o = W.get(i)
    if not o:
        return i + "=ABSENT"
    tw = (o.get("twin") or {}).get("value")
    return "%s=%s[%s]tw=%s" % (i.split("Rev.")[1], o["parse_code"]["value"], o["parse_code"]["tier"], (tw or "-").replace("sbl:Rev.", "s").replace("rp:Rev.", "r"))

ids = ["rp:Rev.19.11:21", "rp:Rev.19.11:23", "rp:Rev.19.15:17", "rp:Rev.19.15:24", "rp:Rev.19.17:19", "sbl:Rev.19.17:20", "rp:Rev.20.4:50", "rp:Rev.20.4:52", "rp:Rev.20.4:56", "rp:Rev.20.5:6", "rp:Rev.20.6:20", "rp:Rev.20.6:28", "rp:Rev.20.7:6", "rp:Rev.20.8:1", "rp:Rev.20.8:2", "rp:Rev.20.8:17", "rp:Rev.20.13:22", "sbl:Rev.20.13:22", "rp:Rev.20.13:23", "rp:Rev.20.13:27", "sbl:Rev.20.13:27", "rp:Rev.21.3:6", "sbl:Rev.21.3:6", "rp:Rev.21.3:17", "rp:Rev.21.3:29", "rp:Rev.21.5:1", "rp:Rev.21.5:9", "rp:Rev.21.5:10", "rp:Rev.21.5:12", "rp:Rev.21.6:1", "rp:Rev.21.6:3", "sbl:Rev.21.6:3", "sbl:Rev.21.6:4", "rp:Rev.21.6:17", "rp:Rev.21.7:2", "sbl:Rev.21.7:2"]
print("PARSE", " | ".join(pc(i) for i in ids))
print("21.3:6 keys", W["rp:Rev.21.3:6"].get("lexeme_keys"), W["sbl:Rev.21.3:6"].get("lexeme_keys"), W["sbl:Rev.21.3:6"].get("contested_keys"))

# parse disagreements between twins with the same letters
dis = []
for i, o in W.items():
    if o["witness"] != "rp":
        continue
    tw = (o.get("twin") or {}).get("value")
    if not tw or tw not in W:
        continue
    t = W[tw]
    if norm(o["token"]).strip() != norm(t["token"]).strip():
        continue
    a = {k: str(v).lower() for k, v in (o["parse_decoded"]["value"] or {}).items()} if isinstance(o["parse_decoded"]["value"], dict) else {}
    b = {k: str(v).lower() for k, v in (t["parse_decoded"]["value"] or {}).items()} if isinstance(t["parse_decoded"]["value"], dict) else {}
    diffs = []
    for k in ("case", "gender", "number", "person"):
        if k in a and k in b and a[k][:3] != b[k][:3]:
            diffs.append("%s:%s/%s" % (k, a[k], b[k]))
    pa, pb = a.get("part_of_speech", ""), b.get("part_of_speech", "")
    if (pa.startswith("verb")) != (pb.startswith("verb")):
        diffs.append("pos:%s/%s" % (pa, pb))
    if diffs:
        dis.append("%s|%s %s/%s %s" % (i.replace("rp:Rev.", "r"), tw.replace("sbl:Rev.", "s"), o["parse_code"]["value"], t["parse_code"]["value"], ",".join(diffs)))
print("TWIN_DISAGREE", len(dis))
for d in dis[:40]:
    print("  ", d)

o = L.get("G6059")
if o:
    asm = o["lexicon"].get("abbott_smith") or []
    print("G6059 abbott_smith", [(e.get("key"), e.get("tier")) for e in asm], "headwords", ascii(o["headwords"]["value"])[:10] and len(o["headwords"]["value"]))
else:
    print("G6059 ABSENT from lemma rows")
asu = sorted(k for k, o in L.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in (o["lexicon"].get("abbott_smith") or [])))
print("AS_UNNUMBERED lemma rows in extract", len(asu), asu[:30])

# row quotations
GR = "\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f"
RUN = re.compile("([" + GR + "][" + GR + "\u2019\u02bc\u2e00-\u2e0f ,.;\u00b7\u0387]*[" + GR + "\u2e00-\u2e0f])[\u201d]?,? \\((rp|sbl):Rev\\.(\\d+)\\.(\\d+)\\)")
rows = [json.loads(x) for x in open(OUT + "\\W9_rows.copy.jsonl", encoding="utf-8")]
diffset = set(PM.get("rp_sbl_differences", []))
tot = bad = 0
for r in rows:
    txt = " \n ".join(v if isinstance(v, str) else " \n ".join(map(str, v)) if isinstance(v, list) else "" for v in r.values())
    sblv = set((int(c), int(v)) for c, v in re.findall(r"\(sbl:Rev\.(\d+)\.(\d+)\)", txt))
    n = nd = nf = 0
    und = []
    notsub = []
    for m in RUN.finditer(txt):
        q, w, c, v = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
        n += 1
        src = (rp if w == "rp" else sbl).get((c, v), "")
        if q not in src:
            notsub.append("%s:%d:%d" % (w, c, v))
        if w == "rp" and (c, v) in diffset:
            nd += 1
            qw = words(q)
            raw = [x for x in sbl[(c, v)].split() if norm(x).strip()]
            sw = [norm(x).strip() for x in raw]
            hit = None
            for k in range(len(sw) - len(qw) + 1):
                if sw[k:k + len(qw)] == qw:
                    hit = k
                    break
            flag = hit is None or any(SIGN.search(x) for x in raw[hit:hit + len(qw)])
            if flag:
                nf += 1
                if (c, v) not in sblv:
                    und.append("%d:%d(%dw)" % (c, v, len(qw)))
    tot += n
    bad += len(notsub)
    print("ROW", r["decision_id"], r["span"], "cited_runs", n, "not_substring", notsub, "rp_at_diff", nd, "need_disclosure", nf, "UNDISCLOSED", und, "conf", r["confidence"], "curly", txt.count("\u201c"))
print("RUNS total", tot, "not substring", bad)

# strategy lines
for n, line in enumerate(open(R + "book_strategy_Rev.md", encoding="utf-8"), 1):
    if ("only with a new speaker or scene" in line) or ("21:5-21:8" in line and n > 240) or ("kai eidon" in line.lower() and "21:1" in line and "19:11" in line) or ("19:21/20:1" in line and "[C]" in line):
        print("STRAT", n, ascii(line.strip()[:230]))
plan = json.load(open(R + "strategy_plan_Rev.json", encoding="utf-8"))
print("PLAN keys", list(plan.keys())[:14])
s = json.dumps(plan, ensure_ascii=False)
for pid in ("P32", "P33", "P34", "P35"):
    k = s.find('"' + pid + '"')
    print("PLAN", pid, ascii(s[k:k + 170]))
k = s.find("cal_no_onset")
seg = s[k:k + 6000]
k2 = seg.find("verses_web")
print("cal_no_onset has 21:5", bool(re.search(r"21[.:]5\b", seg[k2:k2 + 3000])), "has 21:1", bool(re.search(r"21[.:]1\b", seg[k2:k2 + 3000])), "has 20:7", bool(re.search(r"20[.:]7\b", seg[k2:k2 + 3000])))
dep = json.load(open(R + "rev_web_departures.v1.json", encoding="utf-8"))
dl = dep.get("departure_list", [])
print("DEPARTURES in part", [(d.get("ref") or d.get("verse"), d.get("class"), d.get("subclass")) for d in dl if cv_list([d.get("ref") or d.get("verse") or ""])])
a = words(rp[(19, 9)])[:4]
b = words(rp[(21, 5)])
print("19:9 first four == 21:5 words 11-14 (1-based 12-15?)", [k for k in range(len(b)) if b[k:k + 4] == a])
print("WEB 21:3 heaven/throne", "heaven" in web[(21, 3)], "throne" in web[(21, 3)], "| WEB 21:7 give", "I will give him these things" in web[(21, 7)], "| WEB 20:13", "each one according to his works" in web[(20, 13)])
