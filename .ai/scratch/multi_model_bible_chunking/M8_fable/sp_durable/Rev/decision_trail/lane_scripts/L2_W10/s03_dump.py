# L2 W10 lane: readable dump of the private row copy and the witness lines of the part (plus 21:8). No SP write.
import importlib.util, json, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work"

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)

W = rev_lib.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
PM = rev_lib.load_pmarks()
skel = rev_lib.skeleton
GR = rev_lib.GREEK_RUN

rows = [json.loads(l) for l in open(WORK + r"\W10_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]

def strings(v, path):
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, list):
        for i, e in enumerate(v):
            yield from strings(e, "%s[%d]" % (path, i))
    elif isinstance(v, dict):
        for k, e in v.items():
            yield from strings(e, "%s.%s" % (path, k))

def hits(run, wit):
    return ["%d:%d" % k for k, t in wit.items() if run in t]

out = []
for r in rows:
    out.append("##### %s span=%s unit_type=%s confidence=%s chunk_index=%s" % (r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["chunk_index_in_book"]))
    small = {k: r[k] for k in ("book", "model_id", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered", "non_authorizing", "review_status", "writer_part", "writer_decision_id", "writer_attempt_id")}
    out.append("small: " + json.dumps(small, ensure_ascii=False))
    for k in ("parent_collection", "literature_type_guess", "language", "boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        out.append("[%s] %s" % (k, r[k] if isinstance(r[k], str) else json.dumps(r[k], ensure_ascii=False)))
    for k in ("boundary_evidence_refs", "observed_substrate_signals"):
        out.append("[%s]" % k)
        for i, e in enumerate(r[k]):
            out.append("  (%d) %s" % (i, e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)))
    n = 0
    lines = []
    for k, v in r.items():
        for path, s in strings(v, k):
            for m in GR.finditer(s):
                run = m.group(0).strip()
                if not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", run):
                    continue
                n += 1
                hr = hits(run, RP)
                hs = hits(run, SBL) if not hr else []
                tag = "RP " + ",".join(hr[:6]) + ("+%d" % (len(hr) - 6) if len(hr) > 6 else "") if hr else ("SBL-only " + ",".join(hs[:6]) if hs else "NOT-A-SUBSTRING")
                lines.append("  G%02d %s | %s | %s" % (n, path, run, tag))
    out.append("GREEK RUNS %d" % n)
    out.extend(lines)
    out.append("")
open(WORK + r"\s03_rows.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

wo = []
rps = set(PM["rp_paragraph_starts"])
wps = set(PM["web_paragraph_starts"])
wpm = set(PM["web_paragraph_midverse"])
diff = set(PM["rp_sbl_differences"])
signs = PM["sbl_variant_sites"]
verses = [(21, 8)] + [(21, v) for v in range(9, 28)] + [(22, v) for v in range(1, 22)]
for c, v in verses:
    ref = "Rev.%d.%d" % (c, v)
    marks = []
    if ref in rps: marks.append("RP-PILCROW")
    if ref in wps: marks.append("WEB-PARA")
    if ref in wpm: marks.append("WEB-MIDVERSE-PARA")
    if ref in PM["rp_paragraph_midverse"]: marks.append("RP-MIDVERSE")
    if ref in diff: marks.append("DIFF")
    if ref in signs: marks.append("SIGNS" + json.dumps(signs[ref]))
    wo.append("== %s %s" % (ref, " ".join(marks)))
    wo.append("RP  " + RP[(c, v)])
    sk_same = skel(RP[(c, v)]) == skel(SBL[(c, v)])
    if (not sk_same) or any(ch in SBL[(c, v)] for ch in rev_lib.SIGLA):
        wo.append("SBL " + SBL[(c, v)] + ("   [skeleton EQUAL]" if sk_same else "   [skeleton DIFFERS]"))
    else:
        wo.append("SBL (no sign; skeleton equal to RP)")
    wo.append("WEB " + WEB[(c, v)])
open(WORK + r"\s03_wit.txt", "w", encoding="utf-8", newline="\n").write("\n".join(wo) + "\n")
print("rows", len(rows), "row dump chars", sum(len(x) for x in out), "witness dump chars", sum(len(x) for x in wo))
print("rev_lib exports:", [n for n in dir(rev_lib) if not n.startswith("_") and callable(getattr(rev_lib, n))][:60])
