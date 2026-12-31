# Lane L1F W2 byte checks: Greek and WEB quotations, devices, marks, departures, C1/C14, lexical scans.
import importlib.util
import json
import re
import sys

sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
SPREV = SP + r"\Rev"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W2\work"

spec = importlib.util.spec_from_file_location("rev_lib", SPREV + r"\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)

out = open(WORK + "\\s2_out.txt", "w", encoding="utf-8", newline="\n")


def P(*a):
    out.write(" ".join(str(x) for x in a) + "\n")


W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
rows = [json.loads(x) for x in open(WORK + "\\W2_rows.jsonl", encoding="utf-8").read().split("\n") if x.strip()]
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
G = "[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]"
RUN = re.compile("(?:[%s]*%s+\u2019?(?:[,\u00b7;.]?[ ](?=[%s]*%s))?)+" % (SIG, G, SIG, G))
LEAD = re.compile(r"^(web|rp|sbl):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
AFTER = re.compile(r"\s*\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)")
STRFIELDS = ["boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"]


def span_of(r):
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    c1, v1, c2, v2 = map(int, m.groups())
    return [(c, v) for (c, v) in sorted(RP) if (c1, v1) <= (c, v) <= (c2, v2)]


def strip_sig(s):
    return "".join(ch for ch in s if ch not in SIG)


# ---------- A. Greek collation
P("== A. GREEK COLLATION")
tot = ok = 0
fails = []
notcontig = []
for r in rows:
    rid = r["decision_id"]
    items = [(f, r[f]) for f in STRFIELDS] + [("boundary_evidence_refs[%d]" % i, e) for i, e in enumerate(r["boundary_evidence_refs"])] + \
            [("observed_substrate_signals[%d]" % i, e) for i, e in enumerate(r["observed_substrate_signals"])]
    for fname, text in items:
        lead = LEAD.match(text) if fname.startswith("boundary_evidence_refs") else None
        for m in RUN.finditer(text):
            run = m.group(0)
            tot += 1
            a = AFTER.match(text, m.end())
            if a:
                wit, verses = a.group(1), [(int(a.group(2)), int(a.group(3)))]
            elif lead:
                wit = lead.group(1)
                c1, v1 = int(lead.group(2)), int(lead.group(3))
                verses = [(c1, v1)]
            else:
                fails.append((rid, fname, run, "NO GOVERNING REF"))
                continue
            src = {"rp": RP, "sbl": SBL}.get(wit)
            if src is None:
                fails.append((rid, fname, run, "governed by web token"))
                continue
            hit = any(run in src.get(cv, "") for cv in verses)
            if hit:
                ok += 1
            else:
                fails.append((rid, fname, run, "NOT IN %s %s" % (wit, verses)))
            if wit == "rp" and hit:
                cv = verses[0]
                s = SBL.get(cv, "")
                if run in s:
                    st = "sbl_exact"
                elif run in strip_sig(s):
                    st = "sbl_exact_across_sign"
                elif run.lower() in strip_sig(s).lower():
                    st = "sbl_case_only" if run.lower() in s.lower() else "sbl_case_only_across_sign"
                else:
                    st = "sbl_differs"
                if st != "sbl_exact" and st != "sbl_case_only":
                    notcontig.append((rid, fname, "%d:%d" % cv, st, run))
P("greek runs total", tot, "byte-found", ok, "fails", len(fails))
for f in fails:
    P("  FAIL", f)
P("rp quotes that meet a sign or differ in SBL (C6 information, other lens owns):", len(notcontig))
seen = set()
for n in notcontig:
    k = (n[0], n[2], n[3], n[4])
    if k in seen:
        continue
    seen.add(k)
    r = [x for x in rows if x["decision_id"] == n[0]][0]
    blob = json.dumps(r, ensure_ascii=False)
    has_sbl = ("sbl:Rev.%s" % n[2].replace(":", ".")) in blob
    P("  ", n[0], n[2], n[3], "| row carries sbl token for the verse: %s |" % has_sbl, n[4])

# ---------- B. WEB quotations
P("== B. WEB QUOTATIONS")
WQ = re.compile("\u201c([^\u201d]+)\u201d")
for r in rows:
    for f in STRFIELDS + ["boundary_evidence_refs"]:
        texts = r[f] if isinstance(r[f], list) else [r[f]]
        for text in texts:
            for m in WQ.finditer(text):
                a = AFTER.match(text, m.end())
                if not a:
                    P("  ", r["decision_id"], f, "curly quote with no web token:", m.group(1)[:60])
                    continue
                cv = (int(a.group(2)), int(a.group(3)))
                v = WEB.get(cv, "")
                P("  ", r["decision_id"], f, "%s:%d:%d" % (a.group(1), cv[0], cv[1]), "exact=%s" % (m.group(1) in v),
                  "folded=%s" % rev_lib.web_quote_found(m.group(1), [v]), "|", m.group(1))

# ---------- C. Devices
P("== C. DEVICES")
inv = json.load(open(SPREV + "\\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
fam = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS"):
        fam[k[:-6]] = set(tuple(x) for x in v)
P("families", len(fam), "attribution keys", list(inv.get("attribution", {}).keys()))
P("family_role sample", {k: csc.get("family_role", {}).get(k) for k in ("HEARING", "VICTOR", "COMING_SOON", "LETTER_OPENING", "AMEN", "REPENT")})
sbl_only = {k[:-15]: v for k, v in csc.items() if k.endswith("_SBL_ONLY_PAIRS") and v}
P("sbl-only pair sets non-empty:", {k: v for k, v in sbl_only.items()})
for r in rows:
    rid = r["decision_id"]
    sp = span_of(r)
    named = set()
    bad = []
    for s in r["observed_substrate_signals"]:
        m = re.match(r"([A-Z_]+) (\d+):(\d+)", s)
        if m and m.group(1) in fam:
            cv = (int(m.group(2)), int(m.group(3)))
            named.add((m.group(1), cv))
            if cv not in fam[m.group(1)]:
                bad.append(s)
    for e in r["boundary_evidence_refs"]:
        lead = LEAD.match(e)
        if lead and not lead.group(4):
            cv = (int(lead.group(2)), int(lead.group(3)))
            for name in re.findall(r"\b[A-Z][A-Z_]{2,}\b", e):
                if name in fam:
                    if cv not in fam[name]:
                        bad.append("refs: %s names %s not at %s" % (e[:40], name, cv))
    hits = sorted((f, cv) for f, s in fam.items() for cv in s if cv in sp)
    unm = [(f, "%d:%d" % cv) for f, cv in hits if (f, cv) not in named]
    blob = " ".join([r[f] for f in STRFIELDS] + r["boundary_evidence_refs"])
    unm2 = [(f, v, "family name in prose: %s" % (f in blob)) for f, v in unm]
    P("  ", rid, "inventory hits in span:", len(hits), "| named-but-absent:", bad, "| in span, not in signals list:", unm2)
for cv in [(1, 17), (1, 18), (1, 19), (1, 20), (2, 10), (2, 24), (2, 25), (4, 1)]:
    P("   families at %d:%d:" % cv, sorted(f for f, s in fam.items() if cv in s))
# formula-level detail for the proclamation families
fe = inv.get("formulae") or inv.get("formulas") or inv.get("entries") or {}
P("top-level inventory keys:", list(inv.keys()))

# ---------- D. Marks
P("== D. MARKS")
pm = rev_lib.load_pmarks()
P("pmarks keys:", list(pm.keys()))
starts = set(pm["rp_paragraph_starts"])


def inr(ref, lo, hi):
    c, v = map(int, ref.split(".")[1:])
    return lo <= (c, v) <= hi


P("rp starts 1:17..4:2:", sorted((x for x in starts if inr(x, (1, 17), (4, 2))), key=lambda x: tuple(map(int, x.split(".")[1:]))))
for ref, offs in pm["rp_paragraph_midverse_offsets"].items():
    if inr(ref, (2, 1), (3, 22)):
        c, v = map(int, ref.split(".")[1:])
        P("   mid", ref, offs, "text at offset:", repr(RP[(c, v)][offs[0]:offs[0] + 11]), "before:", repr(RP[(c, v)][max(0, offs[0] - 8):offs[0]]))
signs = [x for x in pm["sbl_variant_sites"] if inr(x, (2, 1), (3, 22))]
diffkey = [k for k in pm if "differ" in k]
fnkey = [k for k in pm if "footnote" in k or k.startswith("web_fn")]
P("difference keys", diffkey, "footnote keys", fnkey)
diffs = pm[diffkey[0]] if diffkey else []
diffrefs = list(diffs.keys()) if isinstance(diffs, dict) else [d if isinstance(d, str) else d.get("ref") for d in diffs]
fns = pm[fnkey[0]] if fnkey else []
fnrefs = list(fns.keys()) if isinstance(fns, dict) else [d if isinstance(d, str) else d.get("ref") for d in fns]
for r in rows:
    sp = span_of(r)
    refs = ["Rev.%d.%d" % cv for cv in sp]
    s_in = [x.replace("Rev.", "").replace(".", ":") for x in refs if x in signs]
    d_in = [x.replace("Rev.", "").replace(".", ":") for x in refs if x in diffrefs]
    f_in = [x.replace("Rev.", "").replace(".", ":") for x in refs if x in fnrefs]
    m = re.search(r"SBLGNT sign verses in this span: ([0-9:, ]+), per", r["device_notes"])
    claimed = [x.strip() for x in m.group(1).split(",")] if m else None
    m2 = re.search(r"WEB footnote markers stand at ([0-9:, ]+) and", r["device_notes"])
    fclaimed = [x.strip() for x in m2.group(1).split(",")] if m2 else None
    interior = [x for x in refs[1:] if x in starts]
    P("  ", r["decision_id"], "signs", s_in, "claimed_equal=%s" % (claimed == s_in), "| fn", f_in, "claimed", fclaimed,
      "| rp interior starts", interior, "| diff verses", d_in)

# ---------- E. Departures
P("== E. DEPARTURES")
dep = json.load(open(SPREV + "\\rev_web_departures.v1.json", encoding="utf-8"))
for e in dep["departure_list"]:
    if inr(e["ref"] if e["ref"].startswith("Rev.") else "Rev." + e["ref"].replace(":", "."), (2, 1), (3, 22)):
        holder = [r for r in rows if tuple(map(int, re.findall(r"\d+", e["ref"])[-2:])) in span_of(r)]
        P("  ", e["ref"], e["class"], e["subclass"], "| line in holder device_notes verbatim:",
          [(h["decision_id"], e["disclosure_line"] in h["device_notes"]) for h in holder])
        P("     ", e["disclosure_line"])
P("   all departure refs:", [e["ref"] for e in dep["departure_list"]])

# ---------- F. Plan, C1, C14, tiling
P("== F. PLAN / C1 / C14")
plan = json.load(open(SPREV + "\\strategy_plan_Rev.json", encoding="utf-8"))
part = [p for p in plan["parts"] if p["id"] == "W2"][0]
P("part", {k: part[k] for k in part})
cal = set(plan["cal_no_onset"]["verses_web"])
parents = [p for p in plan["parents"] if p["id"] in part["parents"]]
allv = []
for r in rows:
    sp = span_of(r)
    allv += sp
    first = "%d:%d" % sp[0]
    closing_at_first = sorted(f for f in ("HEARING", "WOE_DEPARTED", "AMEN", "DOXOLOGY", "GRACE_BENEDICTION") if sp[0] in fam.get(f, ()))
    P("  ", r["decision_id"], r["span"], "verses", len(sp), "first in cal_no_onset: %s" % (first in cal), "closing family at first verse:", closing_at_first,
      "parent", r["parent_collection"][:3], "unit_type", r["unit_type"], "conf", r["confidence"])
want = [cv for cv in sorted(RP) if (2, 1) <= cv <= (3, 22)]
P("tiling exact, in order, no overlap:", allv == want, "verses", len(allv))
for p in parents:
    mine = [r for r in rows if r["parent_collection"].startswith(p["id"])]
    f0 = span_of(mine[0])[0]
    l1 = span_of(mine[-1])[-1]
    P("   C14", p["id"], p["start"], p["end"], "rows", [m["decision_id"] for m in mine], "first row opens at LETTER_OPENING verse: %s" % (f0 in fam["LETTER_OPENING"]),
      "last row ends at HEARING verse: %s" % (l1 in fam["HEARING"]), "victor verses in parent:", sorted("%d:%d" % cv for cv in fam["VICTOR"] if any(cv in span_of(m) for m in mine)))
for t in plan["scrutiny_targets"]:
    if "W2" in t["disposition"]:
        P("   target:", t["target"], "|", t["section"])

# ---------- G. Texts
P("== G. TEXTS")
for cv in [(1, 17), (1, 19), (1, 20), (2, 5), (2, 10), (2, 16), (2, 20), (2, 21), (2, 22), (2, 23), (2, 24), (2, 25), (2, 26), (2, 27), (2, 28), (3, 3), (3, 11), (3, 19), (3, 20), (4, 1)]:
    P("RP %d:%d" % cv, RP[cv])
for cv in [(2, 1), (2, 5), (2, 16), (2, 23), (2, 24), (2, 27), (2, 28)]:
    P("SBL %d:%d" % cv, SBL[cv])
for cv in [(2, 23), (2, 24), (2, 27), (3, 20), (4, 1)]:
    P("WEB %d:%d" % cv, WEB[cv][:260])

# ---------- H. Tier and lexical scans
P("== H. SCANS")
SENT = re.compile(r"[^.]*?(?:\((?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\))\.")
lex = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "preterist", "historicist", "futurist", "idealist", "millennial",
       "Jesus", "Christ", "Jezebel", "Balaam", "Balak", "Nicolait", "Satan", "Antipas", "Daniel", "Ezekiel", "Isaiah", "Psalm", "Numbers", "Kings", "Genesis",
       "Old Testament", "allusion", "allud", "echo", "only", "never", "always", "every", "all seven", "first", "second", "third", "seventh", "last"]
for r in rows:
    blob = "\n".join([r[f] for f in STRFIELDS] + r["boundary_evidence_refs"] + r["observed_substrate_signals"])
    hits = {w: len(re.findall(w, blob)) for w in lex if re.search(w, blob)}
    P("  ", r["decision_id"], "lexical hits:", hits)
    for f in STRFIELDS[:3]:
        for s in re.split(r"(?<=\)\.) |\n", r[f]):
            if re.search(r" reads? ", s) and s.rstrip().endswith("(INFERRED)."):
                P("      tier?", f, "|", s.strip())
            if re.search(r"verses?|ceiling|range|guidance|halves|tail", s) and re.search(r"[Rr]ejected|above|under|exceed|ceiling", s):
                P("      length?", f, "|", s.strip())
            if not re.search(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)\.?$", s.strip()) and s.strip():
                P("      no-tier sentence:", f, "|", s.strip()[:150])

# ---------- I. Word-study extract probe
P("== I. EXTRACT PROBE")
n = 0
kinds = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        n += 1
        if n == 1:
            h = json.loads(line)
            P("header keys:", list(h.keys()))
            P("header:", json.dumps({k: (v if len(json.dumps(v, ensure_ascii=False)) < 200 else "<%d chars>" % len(json.dumps(v, ensure_ascii=False))) for k, v in h.items()}, ensure_ascii=False)[:1500])
            continue
        d = json.loads(line)
        key = tuple(sorted(d.keys()))[:40]
        if key not in kinds:
            kinds[key] = [0, line[:900]]
        kinds[key][0] += 1
P("lines", n, "distinct key-sets", len(kinds))
for k, (cnt, sample) in list(kinds.items())[:6]:
    P("  count", cnt, "keys", list(k))
    P("    sample:", sample.rstrip())
out.close()
print("s2 done; greek runs", tot, "found", ok, "fails", len(fails))
