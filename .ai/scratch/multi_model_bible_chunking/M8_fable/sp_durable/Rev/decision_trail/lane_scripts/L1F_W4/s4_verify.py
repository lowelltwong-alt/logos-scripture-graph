# -*- coding: utf-8 -*-
import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W4\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
gl = sys.modules["greek_lib"]
skel = gl.skeleton
W = rev_lib.load_witnesses()
RP, SBL = W["rp"], W["sbl"]
WEB = rev_lib.load_web_clean()
rows = [json.loads(l) for l in open(OUT + r"\W4_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
out = []; P = out.append
P("witness keys %s; rp %d sbl %d web %d" % (sorted(W.keys()), len(RP), len(SBL), len(WEB)))
G = "\u0370-\u03FF\u1F00-\u1FFF"
SIG = "⸀⸁⸂⸃⸄⸅"
RUN = re.compile("[%s%s][%s%s ,·;.\u2019']*[%s%s]|[%s]" % (G, SIG, G, SIG, G, SIG, G))
TOK = re.compile(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
WQ = re.compile("\u201c([^\u201d]*)\u201d\\s*\\((web):Rev\\.(\\d+)\\.(\\d+)\\)")
TIERS = ("MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE")
ATTR = ("Greek witnesses: Robinson-Pierpont", "World English Bible (WEB); its attribution")
tot = 0; fails = []; collected = {}
def check_text(rid, field, s, entry_ref=None):
    global tot
    n = 0
    for m in RUN.finditer(s):
        run = m.group(0)
        t = TOK.match(s, m.end())
        if t: face, c, v = t.group(1), int(t.group(2)), int(t.group(3))
        elif entry_ref: face, c, v = entry_ref
        else:
            fails.append((rid, field, run, "NO TOKEN")); n += 1; continue
        src = RP if face == "rp" else SBL if face == "sbl" else None
        n += 1
        if src is None or (c, v) not in src or run not in src[(c, v)]:
            fails.append((rid, field, run, "%s:%d:%d not substring" % (face, c, v)))
        collected.setdefault(rid, []).append((face, c, v, run, field))
    tot += n
    return n
for r in rows:
    rid = r["decision_id"]; g = 0; wq = 0; wfail = []
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        g += check_text(rid, f, r[f])
        for m in WQ.finditer(r[f]):
            wq += 1
            c, v = int(m.group(3)), int(m.group(4))
            if not rev_lib.web_quote_found(m.group(1), [WEB[(c, v)]]): wfail.append((m.group(1), c, v))
        # curly quotes without web token
        for m in re.finditer("\u201c([^\u201d]*)\u201d", r[f]):
            if not TOK.match(r[f], m.end()): wfail.append(("UNTOKENED QUOTE", m.group(1)))
    for e in r["boundary_evidence_refs"]:
        lm = LEAD.match(e)
        g += check_text(rid, "refs", e, (lm.group(1), int(lm.group(2)), int(lm.group(3))) if lm else None)
    for x in r["observed_substrate_signals"]:
        g += check_text(rid, "signals", x)
    cl = re.search(r"(\d+) Greek runs and (\d+) WEB quotes", r["device_notes"])
    P("%s greek_runs=%d web_quotes=%d webfail=%s row_claims=%s" % (rid, g, wq, wfail, cl.groups() if cl else None))
P("GREEK total %d fails %d: %s" % (tot, len(fails), json.dumps(fails, ensure_ascii=False)))
json.dump({k: [list(x) for x in v] for k, v in collected.items()}, open(OUT + r"\row_greek_runs.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False)
# warrant RP quotes vs SBL
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
diffs = set(pm["rp_sbl_differences"]); signs = set(pm["sbl_variant_sites"].keys())
P("--- WARRANT rp quotes vs SBL (byte / skeleton / row has sbl token for verse)")
for r in rows:
    alltext = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]] + r["boundary_evidence_refs"])
    for e in r["boundary_evidence_refs"]:
        lm = LEAD.match(e)
        if not lm or lm.group(1) != "rp" or "WARRANT" not in e: continue
        c, v = int(lm.group(2)), int(lm.group(3)); ref = "Rev.%d.%d" % (c, v)
        for m in RUN.finditer(e):
            run = m.group(0); sv = SBL.get((c, v), "")
            sv_nosig = "".join(ch for ch in sv if ch not in SIG)
            byte = run in sv; byte_ns = run in sv_nosig; sk = skel(run) in skel(sv_nosig)
            has = ("sbl:" + ref) in alltext
            if not byte:
                P("%s %s diff=%s sign=%s byte=%s byte_nosig=%s skel=%s sbl_token_in_row=%s | %s" % (r["decision_id"], ref, ref in diffs, ref in signs, byte, byte_ns, sk, has, run))
# near/far
P("--- near/far: rationale 'Onset, near side of A/B' vs refs WARRANT-onset:near verse")
for r in rows:
    m = re.search(r"Onset, near side of (\d+:\d+)/(\d+:\d+)", r["boundary_rationale"])
    near = [LEAD.match(e).group(0) for e in r["boundary_evidence_refs"] if "[WARRANT-onset:near]" in e]
    far = [LEAD.match(e).group(0) for e in r["boundary_evidence_refs"] if "[WARRANT-onset:far]" in e]
    seq = re.findall(r"(Onset|Close), (near|far) side", r["boundary_rationale"])
    P("%s span=%s prose_onset_pair=%s refs_onset_near=%s refs_onset_far=%s order=%s" % (r["decision_id"], r["span"], m.groups() if m else None, near, far, seq))
# sentences without tier
P("--- sentences without a tier word")
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        parts = re.split(r"(?<=[.)])\s+(?=[A-Z\u0370-\u03FF\u201c0-9])", s)
        # merge pieces: a sentence ends at ") " tier close or ". "
        sents = re.split(r"(?<=\)\.)\s+|(?<=[a-z\u2019'\u201d]\.)\s+(?=[A-Z])", s)
        for x in sents:
            if not any(t in x for t in TIERS) and not any(a in x for a in ATTR) and x.strip():
                P("%s %s: %s" % (r["decision_id"], f, x[:260]))
        for e in r["boundary_evidence_refs"]:
            pass
    for e in r["boundary_evidence_refs"]:
        if not any(t in e for t in TIERS): P("%s refs no tier: %s" % (r["decision_id"], e[:120]))
# lexicon
LEX = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "restart", "interlude", "preteris", "historicis", "futuris", "idealis", "millenni", "Rome", "Roman", "Nero", "church", "Christ", "antichrist", "tribulation", "rapture", "Daniel", "Ezekiel", "Isaiah", "Zechariah", "Joel", "Exodus", "Psalm", "Old Testament", "allusion", "before the", "afterward", "earlier", "later", "previous", "then ", "again", "Israel", "martyr", "Jewish", "Gentile", "interrupt", "pause", "TODO", "TBD", "{", "%s"]
P("--- lexicon hits")
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        for w in LEX:
            for m in re.finditer(re.escape(w), r[f]):
                P("%s %s [%s]: ...%s..." % (r["decision_id"], f, w, r[f][max(0, m.start() - 70):m.end() + 50]))
    if re.search(r"(?<!Rev\.)\b\d+\.\d+", " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])): P(r["decision_id"] + " DECIMAL-like")
# measured claims
P("--- measured re-checks")
sk = lambda c, v: skel(RP[(c, v)])
P("7:3 sphrag %s; 7:4 sphrag %s" % ("σφραγ" in sk(7, 3), "σφραγ" in sk(7, 4)))
for v in (5, 6, 7, 8):
    t = RP[(7, v)]
    pos = [m.start() for m in re.finditer("[Ἐἐ]κ φυλῆς", t)]
    P("7:%d ek-phyles positions %s len %d; ends-with-participle %s; offsets %s" % (v, pos, len(t), t.rstrip(". ").endswith("ἐσφραγισμέναι"), pm["rp_paragraph_midverse_offsets"]["Rev.7.%d" % v]))
P("7:5 startswith: %s" % RP[(7, 5)][:45])
P("robes: 7:9 %s 7:13 %s; other verses with στολ in 6:1-8:5: %s" % ("στολ" in sk(7, 9), "στολ" in sk(7, 13), [k for k in sorted(RP) if (6, 1) <= k <= (8, 5) and "στολ" in skel(RP[k])]))
for v in (15, 16, 17):
    toks = sk(7, v).split()
    P("7:%d legein-like tokens %s; eip/eirek tokens %s" % (v, [t for t in toks if t.startswith(("λεγοντ", "λεγουσ")) or t == "λεγων" or t.startswith("λεγ")], [t for t in toks if t.startswith(("ειπ", "ειρηκ", "ερω", "ερει"))]))
P("8:2 enopion tou theou %s; 8:4 endswith %s | 8:4 tail: %s" % ("ενωπιον του θεου" in sk(8, 2), sk(8, 4).rstrip(". ").endswith("ενωπιον του θεου"), RP[(8, 4)][-40:]))
P("8:6 angel %s trumpet %s; 8:2 angel %s trumpet %s" % ("αγγελ" in sk(8, 6), "σαλπιγ" in sk(8, 6), "αγγελ" in sk(8, 2), "σαλπιγ" in sk(8, 2)))
P("7:12 amen count RP %d SBL %d | RP 7:12: %s" % (sk(7, 12).split().count("αμην"), skel(SBL[(7, 12)]).split().count("αμην"), RP[(7, 12)]))
# formula-level hits in range
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
P("--- formula-level hits 6:1-8:6 (rp | sbl)")
def inr(ref):
    a = ref.split("."); return (6, 1) <= (int(a[1]), int(a[2])) <= (8, 6)
for k, f in inv["formulae"].items():
    a = [x.replace("Rev.", "") for x in f.get("verses_rp", []) if inr(x)]; b = [x.replace("Rev.", "") for x in f.get("verses_sbl", []) if inr(x)]
    if a or b or f.get("family", "").startswith("septet_seal"):
        P("%s [%s] pattern=%s rp=%s sbl=%s" % (k, f.get("family"), json.dumps(f.get("pattern"), ensure_ascii=False)[:120], " ".join(a), " ".join(b) if b != a else "="))
# selected verse texts
P("--- texts")
for k in ((6, 1), (6, 6), (6, 15), (6, 16), (7, 10), (7, 11), (7, 13), (7, 14), (7, 15), (8, 1), (8, 2), (8, 3), (8, 5), (8, 6)):
    P("RP %d:%d %s" % (k[0], k[1], RP[k]))
for k in ((7, 13), (7, 14), (8, 1)):
    P("WEB %d:%d %s" % (k[0], k[1], WEB[k][:300]))
# tools
P("--- tools")
for f in ("t_suite", "t_tiling", "t_marks", "t_part"):
    t = open(OUT + "\\" + f + ".txt", encoding="utf-8", errors="replace").read()
    P("[%s] len %d: %s" % (f, len(t), t[-900:].replace("\n", " | ")))
try:
    rep = json.load(open(OUT + r"\W4_rows.jsonl.validator_report.json", encoding="utf-8"))
    P("suite report keys %s" % list(rep.keys()))
    P("summary: " + json.dumps(rep.get("summary"), ensure_ascii=False)[:1500])
    mem = rep.get("members") or rep.get("results") or {}
    if isinstance(mem, dict):
        for k, v in mem.items(): P("  member %s: %s" % (k, json.dumps(v, ensure_ascii=False)[:260]))
    elif isinstance(mem, list):
        for v in mem: P("  member: %s" % json.dumps(v, ensure_ascii=False)[:260])
except Exception as ex:
    P("suite report read error %r" % ex)
open(OUT + r"\verify.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("lines", len(out), "chars", sum(len(x) for x in out))
