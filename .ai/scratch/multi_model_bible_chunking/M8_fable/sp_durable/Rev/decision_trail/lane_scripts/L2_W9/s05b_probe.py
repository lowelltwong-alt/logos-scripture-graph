# s05b_probe.py -- lane L2 W9: small probe before the deliverable is built. Exact paths only.
import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W9\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses(); pm = rev_lib.load_pmarks()
ORDER = sorted(W["rp"].keys()); POS = {cv: i for i, cv in enumerate(ORDER)}
PART = ORDER[POS[(19, 11)]:POS[(21, 8)] + 1]
def refs(cv): return "Rev.%d.%d" % cv
def cut(o, n=300):
    s = o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
with open(WORK + "\\W9_rows.jsonl.validator_report.json", encoding="utf-8") as f:
    rep = json.load(f)
print("== a. web_quotes flags")
for x in rep["web_quotes"]["flags"]: print("  ", cut(x, 620))
print("== b. universals flags")
for x in rep["universals"]["flags"]: print("  ", cut(x, 420))
print("== c. register by_class:", cut(rep["register"]["by_class"], 300))
m = {}
for x in rep["register"]["flags"]: m[x.get("match")] = m.get(x.get("match"), 0) + 1
print("   register matches:", cut(sorted(m.items(), key=lambda kv: -kv[1]), 700))
print("== d. pmarks:", type(pm).__name__, (list(pm.keys()) if isinstance(pm, dict) else len(pm)))
if isinstance(pm, dict):
    for k, v in pm.items(): print("   %s: %s %s" % (k, type(v).__name__, cut(v, 230)))
words = {}; byid = {}
with open(SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1: continue
        o = json.loads(line)
        if "witness" in o:
            words.setdefault((o["witness"], o["ref"]), []).append(o); byid[o["id"]] = o
for k in words: words[k].sort(key=lambda o: o["index"])
print("== e. decode census on twins of identical skeleton (keys compared after lower())")
KEYS = ("part_of_speech", "case", "gender", "number", "person", "mood", "tense", "voice")
comp = {k: 0 for k in KEYS}; diff = {k: {} for k in KEYS}
for cv in PART:
    for o in words[("rp", refs(cv))]:
        tw = byid.get((o.get("twin") or {}).get("value"))
        if not tw or skel(o["token"]) != skel(tw["token"]): continue
        a = o["parse_decoded"]["value"] or {}; b = tw["parse_decoded"]["value"] or {}
        for k in KEYS:
            if a.get(k) is None or b.get(k) is None:
                if (a.get(k) is None) != (b.get(k) is None) and k in ("case", "gender", "number", "person", "mood"):
                    key = "%s|%s" % (a.get(k), b.get(k)); diff[k].setdefault("ONE-SIDED " + key, []).append(o["id"])
                continue
            comp[k] += 1
            if str(a[k]).lower() != str(b[k]).lower():
                diff[k].setdefault("%s|%s" % (a[k], b[k]), []).append(o["id"])
for k in KEYS:
    print("   %s: compared %d; differing kinds %s" % (k, comp[k], cut({kk: (len(v), v[:3]) for kk, v in diff[k].items()}, 900)))
for i in ("rp:Rev.21.5:10", "rp:Rev.19.17:19", "sbl:Rev.19.17:19", "rp:Rev.19.11:6", "sbl:Rev.19.11:6", "rp:Rev.20.3:18", "sbl:Rev.20.3:18", "rp:Rev.20.13:23"):
    o = byid[i]; print("   %s %s code=%r decoded=%s summary=%r twin=%s" % (i, o["token"], o["parse_code"]["value"], cut(o["parse_decoded"]["value"], 200), o["parse_decoded"].get("summary"), (o.get("twin") or {}).get("value")))
print("== g. s03 section C per row")
with open(WORK + "\\s03_out.txt", encoding="utf-8") as f:
    lines = f.read().split("\n")
a = next(i for i, l in enumerate(lines) if l.startswith("== C.")); b = next(i for i, l in enumerate(lines) if l.startswith("== D."))
per = {}
for l in lines[a + 1:b]:
    mm = re.match(r"\s+(W9-\d+)\s+(\S+)\s+(\d+:\d+)\s+(\S+)\s+\|", l)
    if not mm:
        print("   other:", cut(l, 260)); continue
    d = re.search(r"sbl disclosures at verse (\d+)", l)
    per.setdefault(mm.group(1), []).append((mm.group(3), mm.group(4), int(d.group(1)) if d else None))
for r, v in sorted(per.items()):
    print("   %s cases %d verses %s kinds %s min disclosures %s" % (r, len(v), sorted(set(x[0] for x in v), key=lambda s: tuple(int(t) for t in s.split(":"))), sorted(set(x[1] for x in v)), min(x[2] for x in v)))
print("== h. row text checks")
with open(WORK + "\\W9_rows.jsonl", encoding="utf-8") as f:
    rows = {json.loads(l)["decision_id"]: json.loads(l) for l in f.read().split("\n") if l.strip()}
def show(rid, field, start, n=520):
    t = rows[rid][field]; i = t.find(start)
    print("   %s %s @%d: %s" % (rid, field, i, re.sub("[\u0370-\u03FF\u1F00-\u1FFF\u2019]+", "G", t[i:i + n]) if i >= 0 else "NOT FOUND"))
show("W9-002", "boundary_rationale", "In the same verse a speech begins with", 420)
show("W9-006", "device_notes", "RP and SBLGNT have a 3pl possessive", 520)
show("W9-008", "device_notes", "RP and SBLGNT have a 3sg future verb", 520)
show("W9-001", "device_notes", "", 700)
for rid in sorted(rows):
    r = rows[rid]
    print("   %s wj=%s frontier=%s tags=%s lang=%s status=%s conf=%s type=%s lit=%s" % (rid, r["wj_or_red_letter_considered"], r["frontier_flag_considered"], cut(r["strong_or_hebrew_tags_used"], 80), cut(r["language"], 50), r["review_status"], r["confidence"], r["unit_type"], cut(r["literature_type_guess"], 150)))
    t = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"] + (r["observed_substrate_signals"] if isinstance(r["observed_substrate_signals"], list) else [str(r["observed_substrate_signals"])]))
    print("      tier words: %s | curly-quoted english: %d | 'measure_w9.py' x%d" % ({w: len(re.findall(r"\(%s\)" % w, t)) for w in ("MEASURED", "EXTRACTED", "INFERRED", "REPORTED", "ASSUMED", "UNAVAILABLE")}, len(re.findall("\u201C[A-Za-z]", t)), t.count("measure_w9.py")))
