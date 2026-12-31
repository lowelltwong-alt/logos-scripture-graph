import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W7"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = sys.modules["greek_lib"].skeleton
RP = rev_lib.load_witnesses()["rp"]
rows = {}
for l in open(OUT + r"\work\W7_rows.jsonl", encoding="utf-8").read().split("\n"):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = r
words = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl", encoding="utf-8") as f:
    n = 0
    for line in f:
        n += 1
        if n == 1: continue
        o = json.loads(line)
        if "id" in o: words[o["id"]] = o
        else:
            lx = o.get("lexicon", {})
            tb = lx.get("tbesg") or []
            lem[o["key"]] = {"gloss": [(e["columns"].get("gloss"), e["tier"], e["src"], e["key"]) for e in tb],
                             "as_keys": [e["key"] for e in (lx.get("abbott_smith") or [])]}
def fieldtext(r, f):
    v = r[f]
    return v if isinstance(v, str) else "\n".join(v)
def alltext(r):
    return "\n".join(fieldtext(r, f) for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs"))
def locate(run, ref):
    c, v = (int(x) for x in ref.split("."))
    vt = RP[(c, v)].split(); q = [skel(t) for t in run.split()]; s = [skel(t) for t in vt]
    hits = [i for i in range(len(s) - len(q) + 1) if s[i:i + len(q)] == q]
    assert len(hits) >= 1, (run, ref)
    return hits[0]
def dec(w):
    if w is None: return None
    pd = w.get("parse_decoded") or {}
    return {"id": w["id"], "token": w["token"], "code": (w.get("parse_code") or {}).get("value"), "decoded": pd.get("value"),
            "tier": pd.get("tier"), "src": pd.get("src"), "lemma": (w.get("lemma") or {}).get("value"),
            "lemma_tier": (w.get("lemma") or {}).get("tier"), "lemma_src": (w.get("lemma") or {}).get("src"),
            "keys": w.get("lexeme_keys"), "contested": w.get("contested_keys"),
            "strongs_tier": (w.get("strongs") or {}).get("tier"), "alt": {k: w[k] for k in w if "alt" in k}}
G = r"[^()]+"
SPEC = [
 (1, "W7-001", "boundary_rationale", r"the causal clause (\S+ \S+ \S+) \(rp:Rev\.14\.5\)", [(None, "14.5", [1])]),
 (2, "W7-001", "boundary_rationale", r"the demonstrative (\S+ \S+) \(rp:Rev\.14\.4\)", [(None, "14.4", [0])]),
 (3, "W7-002", "boundary_rationale", r"tie the later messengers to the earlier by ordinal and verb", [(r"since (" + G + r") \(rp:Rev\.14\.8\)", "14.8", [2, 4]), (r"and (" + G + r") \(rp:Rev\.14\.9\) tie", "14.9", [3, 4])]),
 (4, "W7-002", "strongest_rejected_alternative", r"the command (\S+) \(rp:Rev\.14\.13\)", [(None, "14.13", [0])]),
 (5, "W7-002", "boundary_rationale", r"The repose promised at 14:13, " + G + r" \(rp:Rev\.14\.13\), answers " + G + r" \(rp:Rev\.14\.11\)", [(r"14:13, (" + G + r") \(rp:Rev\.14\.13\)", "14.13", [1]), (r"answers (" + G + r") \(rp:Rev\.14\.11\)", "14.11", [3])]),
 (6, "W7-002", "device_notes", r"for the RP verb of repose", [(r"14:13, (" + G + r") \(rp:Rev\.14\.13\)", "14.13", [1])]),
 (7, "W7-003", "boundary_evidence_refs", r"rp:Rev\.14\.15 \[DISCLOSURE-note\] .+? is the command in Rev_rp\.txt", [(r"rp:Rev\.14\.15 \[DISCLOSURE-note\] (.+?) is the command", "14.15", [0, 5])]),
 (8, "W7-003", "strongest_rejected_alternative", r"an execution verb, (\S+ \S+) \(rp:Rev\.14\.16\)", [(None, "14.16", [1])]),
 (9, "W7-004", "device_notes", r"its onset rests on the new agent and the narrative verb", [(r"opens at 14:17 with (" + G + r") \(rp:Rev\.14\.17\)", "14.17", [3])]),
 (10, "W7-004", "boundary_evidence_refs", r"rp:Rev\.14\.18 \[DISCLOSURE-note\] .+? is the second command in Rev_rp\.txt", [(r"rp:Rev\.14\.18 \[DISCLOSURE-note\] (.+?) is the second command", "14.18", [0, 7])]),
 (11, "W7-005", "boundary_rationale", r"The completion verb returns at 15:8 in " + G + r" \(rp:Rev\.15\.8\)", [(r"returns at 15:8 in (" + G + r") \(rp:Rev\.15\.8\)", "15.8", [1]), (r"and (" + G + r") \(rp:Rev\.15\.1\) gives the reason", "15.1", [3])]),
 (12, "W7-005", "boundary_rationale", r"named here by " + G + r" \(rp:Rev\.15\.1\) and no ordinal", [(r"named here by (" + G + r") \(rp:Rev\.15\.1\)", "15.1", [0])]),
 (13, "W7-005", "boundary_rationale", r"and " + G + r" \(rp:Rev\.15\.1\) gives the reason", [(r"and (" + G + r") \(rp:Rev\.15\.1\) gives the reason", "15.1", [0])]),
 (14, "W7-006", "boundary_rationale", r"the speech verb (\S+) \(rp:Rev\.15\.3\)", [(None, "15.3", [0])]),
 (15, "W7-006", "boundary_rationale", r"the narrator's verb (\S+) \(rp:Rev\.15\.5\)", [(None, "15.5", [0])]),
 (16, "W7-006", "boundary_rationale", r"since 15:2 lacks a speech verb to head a hymn row", []),
 (17, "W7-007", "boundary_rationale", r"The completion verb \S+ \(rp:Rev\.15\.8\) at 15:8 echoes \S+ \(rp:Rev\.15\.1\)", [(r"The completion verb (\S+) \(rp:Rev\.15\.8\)", "15.8", [0]), (r"echoes (\S+) \(rp:Rev\.15\.1\)", "15.1", [0])]),
 (18, "W7-007", "boundary_evidence_refs", r"rp:Rev\.15\.7 \[DISCLOSURE-device\] DOXOLOGY .+? inside a genitive phrase in Rev_rp\.txt", [(r"rp:Rev\.15\.7 \[DISCLOSURE-device\] DOXOLOGY (.+?) inside a genitive", "15.7", [-4, -3, -2, -1])]),
 (19, "W7-008", "boundary_rationale", r"charges them " + G + r" \(rp:Rev\.16\.1\)", [(r"charges them (" + G + r") \(rp:Rev\.16\.1\)", "16.1", [0, 2])]),
 (20, "W7-008", "boundary_rationale", r"The voice addresses the seven together, " + G + r" \(rp:Rev\.16\.1\)", [(r"seven together, (" + G + r") \(rp:Rev\.16\.1\)", "16.1", [1, 3])]),
 (21, "W7-009", "device_notes", r"The ordinal (\S+ \S+) \(rp:Rev\.16\.2\)", [(None, "16.2", [1])]),
 (22, "W7-010", "boundary_rationale", r"the BOWL formula with its ordinal", [(r"16:3 opens with (" + G + r") \(rp:Rev\.16\.3\)", "16.3", [2])]),
 (23, "W7-011", "strongest_rejected_alternative", r"the speech form (\S+) \(rp:Rev\.16\.5\)", [(None, "16.5", [0])]),
 (24, "W7-011", "device_notes", r"RP and SBLGNT have a 3sg verb of becoming with no stated subject after the rivers and springs", [("STRONG:G1096", "16.4", [0])]),
 (25, "W7-011", "boundary_rationale", r"at 16:8 the narrative resumes with a new ordinal", [(r"rp:Rev\.16\.8 \[WARRANT-close:far\] (\S+ \S+ \S+) brings", "16.8", [2])]),
 (26, "W7-012", "strongest_rejected_alternative", r"bowl five has its own ordinal and formula at 16:10", [(r"At 16:10 (\S+ \S+ \S+) \(rp:Rev\.16\.10\)", "16.10", [2])]),
 (27, "W7-013", "device_notes", r"Bowl five is counted by (\S+ \S+) \(rp:Rev\.16\.10\)", [(None, "16.10", [1])]),
 (28, "W7-014", "boundary_rationale", r"so the verb of 16:14 frames the interjection", [(r"the spirits go out (" + G + r") \(rp:Rev\.16\.14\)", "16.14", [0]), (r"resumes the gathering with (\S+ \S+) \(rp:Rev\.16\.16\)", "16.16", [1])]),
 (29, "W7-014", "device_notes", r"a coming saying in the speaker's own voice with a thief simile", [(r"Signal: (" + G + r") \(rp:Rev\.16\.15\)", "16.15", [1, 2, 3])]),
 (30, "W7-014", "boundary_rationale", r"the place name " + G + r" \(rp:Rev\.16\.16\)", [(r"the place name (" + G + r") \(rp:Rev\.16\.16\)", "16.16", [2])]),
 (31, "W7-015", "boundary_rationale", r"the cry (\S+ \S+) \(rp:Rev\.16\.17\)", [(None, "16.17", [0])]),
 (32, "W7-011", "boundary_rationale", r"BOWL with its ordinal in rev_device_inventory\.json", [(r"opens at 16:4 with (" + G + r") \(rp:Rev\.16\.4\)", "16.4", [2])]),
]
out = []
for no, rid, field, cre, toks in SPEC:
    r = rows[rid]; ft = fieldtext(r, field)
    ms = list(re.finditer(cre, ft)); assert len(ms) == 1, (no, len(ms))
    claim = ms[0].group(0); rec = {"no": no, "row_id": rid, "field": field, "text": claim, "tokens": []}
    for run_re, ref, idxs in toks:
        if run_re and run_re.startswith("STRONG:"):
            key = run_re.split(":")[1]
            ids = [w["id"] for w in words.values() if w["witness"] == "rp" and w["ref"] == "Rev." + ref and key in (w.get("lexeme_keys") or [])]
        else:
            run = ms[0].group(1) if run_re is None else re.search(run_re, alltext(r)).group(1)
            st = locate(run, ref); ids = ["rp:Rev.%s:%d" % (ref, st + i) for i in idxs]
        for wid in ids:
            w = words[wid]; assert skel(w["token"]) == skel(RP[tuple(int(x) for x in ref.split("."))].split()[w["index"]]), wid
            tw = words.get((w.get("twin") or {}).get("value") or "")
            d = dec(w); t = dec(tw)
            rec["tokens"].append({"rp": d, "sbl": t, "gloss": {kk: lem.get(kk, {}).get("gloss") for kk in (d["keys"] or [])}, "as_keys": {kk: lem.get(kk, {}).get("as_keys") for kk in (d["keys"] or [])}})
    out.append(rec)
    print("#%d %s %s | %s" % (no, rid, field[:10], re.sub(r"[^\x00-\x7f]+", "~", claim)[:80]))
    for t in rec["tokens"]:
        d, s = t["rp"], t["sbl"]
        print("   ", d["id"], d["code"], json.dumps(d["decoded"]), d["tier"], d["src"], "lemma", d["lemma_tier"], d["keys"], [g[0] for v in t["gloss"].values() for g in (v or [])], "alt", bool(d["alt"]),
              "|| SBL", (s["id"], s["code"], json.dumps(s["decoded"]), s["tier"], s["keys"], s["strongs_tier"], s["contested"]) if s else None)
# claim 16: speech verbs in 15:2
v152 = [(w["id"], (w.get("lexeme_keys") or []), (w.get("parse_decoded") or {}).get("value", {}).get("part_of_speech")) for w in words.values() if w["ref"] == "Rev.15.2"]
verbs = [(i, kk) for i, kk, p in v152 if p and p.lower() == "verb"]
print("15:2 verb tokens:", verbs)
print("15:2 G3004 present:", any("G3004" in kk for i, kk, p in v152), "| lemma G3004 gloss:", lem.get("G3004", {}).get("gloss"))
out.append({"no": 16.5, "v152_verbs": verbs})
# parse disagreement scan over the part
dis = []
pairs = 0
for w in words.values():
    if w["witness"] != "rp": continue
    tw = words.get((w.get("twin") or {}).get("value") or "")
    if not tw: continue
    pairs += 1
    if skel(w["token"]) != skel(tw["token"]): continue
    a = (w.get("parse_decoded") or {}).get("value") or {}; b = (tw.get("parse_decoded") or {}).get("value") or {}
    df = {k2: (a[k2], b[k2]) for k2 in ("case", "gender", "number", "person", "mood") if k2 in a and k2 in b and str(a[k2]).casefold() != str(b[k2]).casefold()}
    miss = {k2: (a.get(k2), b.get(k2)) for k2 in ("case", "gender", "number") if (k2 in a) != (k2 in b)}
    if df or miss: dis.append({"rp": w["id"], "sbl": tw["id"], "rp_code": w["parse_code"]["value"], "sbl_code": tw["parse_code"]["value"], "diff": df, "one_sided": miss,
                               "tiers": [(w.get("parse_decoded") or {}).get("tier"), (tw.get("parse_decoded") or {}).get("tier")], "alt": {k: w[k] for k in w if "alt" in k}})
print("twin pairs:", pairs, "identical-form pairs with case/gender/number/person/mood difference or one-sided:", len(dis))
from collections import Counter
print(Counter((tuple(sorted(d["diff"])), tuple(sorted(d["one_sided"]))) for d in dis))
for d in dis:
    if d["diff"]: print("  ", d["rp"], d["rp_code"], "|", d["sbl"], d["sbl_code"], d["diff"], d["tiers"], "alt" if d["alt"] else "")
print("one-sided sample:", [(d["rp"], d["rp_code"], d["sbl_code"]) for d in dis if not d["diff"]][:6])
json.dump({"claims": out, "disagreements": dis}, open(OUT + r"\work\layer.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
