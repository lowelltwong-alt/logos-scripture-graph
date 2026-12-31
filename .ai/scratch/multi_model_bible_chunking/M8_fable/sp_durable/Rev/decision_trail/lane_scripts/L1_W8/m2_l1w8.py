"""L1 W8 second pass: WEB quotes and quote marks, device pair names, lexicon checks, tool-output summaries."""
import json, re, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"
raw = open(SP + "\\Rev_web_clean.txt", encoding="utf-8").read().split("\n")
print("WEB first line repr:", repr(raw[0][:90]), "| lines:", len(raw))
WEB = {}
for line in raw:
    m = re.match(r"^\s*(?:Rev(?:elation)?[ .]?)?(\d+)[.:](\d+)[\t ]+(.*)$", line)
    if m:
        WEB[(int(m.group(1)), int(m.group(2)))] = m.group(3)
print("WEB verses parsed:", len(WEB))
for q, k in (("Fallen, fallen is Babylon the great", (18, 2)), ("A second said", (19, 3))):
    print("WEBQ", k, q, "FOUND" if q in WEB.get(k, "") else "NOT FOUND: " + WEB.get(k, "")[:200])
def marks(k):
    return "".join(c for c in WEB.get(k, "") if c in "\u201c\u201d\u2018\u2019\"")
print("WEB marks 18:4-18:21:", " ".join("%d:%d[%s]" % ((18, v) + (marks((18, v)),)) for v in range(4, 22)))
print("WEB marks 19:1-19:10:", " ".join("%d:%d[%s]" % ((19, v) + (marks((19, v)),)) for v in range(1, 11)))
print("WEB 19:7 tail:", WEB.get((19, 7), "")[-60:], "| 19:8 head:", WEB.get((19, 8), "")[:60])
print("WEB 18:20 tail:", WEB.get((18, 20), "")[-60:])

DI = json.load(open(SP + "\\rev_device_inventory.json", encoding="utf-8"))
csc = DI["citation_sweep_constants"]
want = ("DOXOLOGY", "VISION_META_TAUTA", "AUDITION", "WOE", "ALLELUIA", "AMEN", "KAI_EDOTHE", "BEATITUDE", "GRAPSON",
        "EN_PNEUMATI", "DEURO_DEIXO", "VISION_PAIRS", "PANTOKRATOR", "TRUE", "HOUTOI", "HYMN", "NATIONS")
def inrange(v):
    out = []
    for x in (v if isinstance(v, list) else []):
        s = json.dumps(x)
        for m in re.finditer(r"(\d{1,2})[.:, ]+(\d{1,2})", s):
            k = (int(m.group(1)), int(m.group(2)))
            if (17, 1) <= k <= (19, 11):
                out.append("%d:%d" % k)
    return sorted(set(out), key=lambda t: tuple(map(int, t.split(":"))))
for k, v in csc.items():
    if any(w in k for w in want) and "_SBL_ONLY" not in k:
        print("CSC", k, inrange(v))
print("CSC keys sample:", [k for k in csc.keys() if k.endswith("_PAIRS")][:60])

rows = [json.loads(l) for l in open(W + "\\W8_rows.jsonl", encoding="utf-8") if l.strip()]
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "boundary_evidence_refs", "observed_substrate_signals")
LEX = {
    "rule4": r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle restart|chronolog\w*|meanwhile|simultaneous\w*|earlier vision|later vision|again)\b",
    "rule5": r"\b(preterist|historicist|futurist|idealist|\w*millennial\w*|Rome|Roman|Nero|papacy|pope|church|Jerusalem|empire|Caesar|antichrist)\b",
    "C11": r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Isaiah|Jeremiah|Ezekiel|Daniel|Zechariah|Psalms?|Joel|Hosea|Amos|Nahum|Matthew|Mark|Luke|John|Old Testament|Hebrew Bible)\b",
    "length": r"\b(\w+ verses? long|run to \w+ verses|three to nine|verses, past|too long|too short|balance)\b",
    "placeholder": r"(TODO|TBD|XXX|\{\}|%s)",
}
for r in rows:
    for f in PROSE:
        v = r.get(f)
        s = v if isinstance(v, str) else " || ".join(v) if isinstance(v, list) else ""
        for name, pat in LEX.items():
            for m in re.finditer(pat, s, flags=re.I):
                a = max(0, m.start() - 70)
                print("LEX", name, r["decision_id"], f, "...", s[a:m.end() + 50].replace("\n", " "))

RPD = {}
for line in open(SP + "\\Rev_rp.txt", encoding="utf-8"):
    if "\t" in line:
        k, v = line.rstrip("\n").split("\t", 1)
        RPD[k.strip()] = v
for k in ("Rev.18.7", "Rev.18.8", "Rev.18.9"):
    v = RPD[k]
    toks = re.findall(r"[Ͱ-Ͽἀ-῿̀-ͯ]+", v)
    sec = [t for t in toks if re.fullmatch(r"(σου|σοῦ|σοι|σοὶ|σε|σέ|σύ|ὑμ\w*|\w+τε)", t)]
    print("RP", k, v, "|| 2nd-person-shaped tokens:", sec)

RPD = {}
for line in open(SP + "\\Rev_rp.txt", encoding="utf-8"):
    if "\t" in line:
        k, v = line.rstrip("\n").split("\t", 1)
        RPD[k.strip()] = v
for k in ("Rev.18.7", "Rev.18.8", "Rev.18.9"):
    v = RPD[k]
    toks = re.findall(r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F]+", v)
    sec = [t for t in toks if re.fullmatch(r"(σου|σοῦ|σοι|σοὶ|σε|σέ|σύ|ὑμ\w*|\w+τε)", t)]
    print("RP", k, v, "|| 2nd-person-shaped tokens:", sec)

# tool outputs
def show(name):
    p = W + "\\" + name
    if not os.path.exists(p):
        print("TOOLOUT", name, "absent"); return
    t = open(p, encoding="utf-8", errors="replace").read()
    print("TOOLOUT", name, len(t), "chars | head:", t[:600].replace("\n", " | "))
for n in ("t_tiling.txt", "t_marks.txt", "t_part.txt", "t_suite.txt"):
    show(n)
try:
    cs = json.load(open(W + "\\t_cs.txt", encoding="utf-8"))
    print("CITATION_SWEEP status:", cs.get("status"), "| keys:", list(cs.keys())[:30])
    for k, v in cs.items():
        if isinstance(v, list) and v:
            print("  CS", k, len(v), json.dumps(v[:3], ensure_ascii=False)[:400])
except Exception as e:
    print("CITATION_SWEEP parse error", e, open(W + "\\t_cs.txt", encoding="utf-8", errors="replace").read()[:400])
rp = W + "\\W8_rows.jsonl.validator_report.json"
if os.path.exists(rp):
    R = json.load(open(rp, encoding="utf-8"))
    print("SUITE keys:", list(R.keys()))
    summ = R.get("summary", {})
    print("SUITE summary:", json.dumps(summ, ensure_ascii=False)[:800])
    mem = R.get("members") or R.get("results") or {}
    if isinstance(mem, dict):
        for k, v in mem.items():
            st = v.get("status") if isinstance(v, dict) else v
            print("  MEMBER", k, st)
    elif isinstance(mem, list):
        for v in mem:
            print("  MEMBER", v.get("name") or v.get("member"), v.get("status"))
    tf = R.get("triage_flags") or summ.get("triage_flags")
    if tf:
        print("TRIAGE", json.dumps(tf, ensure_ascii=False)[:1500])
