"""L1 W1 lens byte checks. Reads pinned files read-only; writes only l1_check_out.json beside itself."""
import json, re, sys, collections
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as RL
from greek_lib import skeleton

WK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W1\work"
rows = [json.loads(l) for l in open(WK + r"\W1_rows.jsonl", encoding="utf-8") if l.strip()]
W = RL.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
out = {}

GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05 ,.\u00B7;\u02BC\u1FBD]*[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05]|[\u0370-\u03FF\u1F00-\u1FFF]")
CIT = re.compile(r"^[\s,.;:]*\((rp|sbl):Rev\.(\d+)\.(\d+)\)")
LEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
SIG = set("\u2E00\u2E01\u2E02\u2E03\u2E04\u2E05")

def strings_of(row):
    for k, v in row.items():
        if isinstance(v, str):
            yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str):
                    yield k, i, x

def verses_containing(s, src):
    return ["%d:%d" % cv for cv, t in src.items() if s in t]

greek = []
for r in rows:
    for k, i, s in strings_of(r):
        lead = LEAD.match(s) if k == "boundary_evidence_refs" else None
        for m in GR.finditer(s):
            g = m.group(0).strip(" ,.;\u00B7")
            if not g:
                continue
            c = CIT.match(s[m.end():])
            if c:
                face, cv = c.group(1), (int(c.group(2)), int(c.group(3)))
            elif lead:
                face, cv = lead.group(1), (int(lead.group(2)), int(lead.group(3)))
            else:
                face, cv = None, None
            src = SBL if face == "sbl" else RP
            ok = cv is not None and g in src.get(cv, "")
            ent = {"row": r["decision_id"], "field": k, "i": i, "s": g, "cited": (face + ":%d:%d" % cv) if cv else None, "byte_in_cited": ok}
            if not ok:
                ent["found_rp"] = verses_containing(g, RP)[:5]
                ent["found_sbl"] = verses_containing(g, SBL)[:5]
                if cv:
                    ent["collate"] = RL.collate(g, src.get(cv, ""))
            greek.append(ent)
out["greek_total"] = len(greek)
out["greek_unique"] = len(set((g["s"], g["cited"]) for g in greek))
out["greek_fail"] = [g for g in greek if not g["byte_in_cited"]]

# WEB quotes
WQ = re.compile(r"\u201c([^\u201d]+)\u201d\s*\(web:Rev\.(\d+)\.(\d+)\)")
webq = []
for r in rows:
    for k, i, s in strings_of(r):
        for m in WQ.finditer(s):
            q, cv = m.group(1), (int(m.group(2)), int(m.group(3)))
            webq.append({"row": r["decision_id"], "field": k, "q": q, "ref": "%d:%d" % cv,
                         "raw_substring": q in WEB.get(cv, ""), "web_quote_found": RL.web_quote_found(q, [WEB.get(cv, "")])})
out["web_quotes"] = webq

# attribution lines (strategy §3)
A1 = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary; their attribution terms travel with any quotation"
A2 = "World English Bible (WEB); its attribution terms travel with any quotation"
out["attribution"] = {r["decision_id"]: [A1 in r["device_notes"], A2 in r["device_notes"]] for r in rows}

# lexicon scans over all string fields
LEX = {
    "rule4": r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle restart|restart\w*|again|before|after|during|afterwards|earlier|later|then)\b",
    "rule5": r"\b(preterist|historicist|futurist|idealist|premillennial|amillennial|postmillennial|church|Rome|Roman|emperor|Nero|Christ|Jesus|Lord)\b",
    "books": r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Isaiah|Jeremiah|Ezekiel|Daniel|Zechariah|Psalm\w*|Joel|Amos|Hosea|Micah|Malachi|Gospel|Matthew|Mark|Luke|John's Gospel|Hebrews|Romans|Corinthians)\b",
}
lex = collections.defaultdict(list)
for r in rows:
    for k, i, s in strings_of(r):
        for name, pat in LEX.items():
            for m in re.finditer(pat, s):
                a = max(0, m.start() - 70); b = min(len(s), m.end() + 50)
                lex[name].append({"row": r["decision_id"], "field": k, "hit": m.group(0), "ctx": s[a:b]})
out["lexicon"] = lex

# pilcrow offset at 2:1
t21 = RP[(2, 1)]
out["rp_2_1_offset41"] = {"before": t21[30:41], "after": t21[41:52], "starts_tade": t21[41:].startswith("\u03a4\u03ac\u03b4\u03b5")}
out["rp_1_19_tail"] = RP[(1, 19)][-20:]

# contiguity / sign test in SBLGNT for each RP quote at a difference verse
pm = RL.load_pmarks()
diffs = set(pm["rp_sbl_differences"])
def sbl_word_match(q, cv):
    qs = [skeleton(w) for w in q.split()]
    qs = [w for w in qs if w]
    sw = SBL.get(cv, "").split()
    sk = [skeleton(w) for w in sw]
    for i0 in range(len(sk)):
        j, k2 = 0, i0
        while j < len(qs) and k2 < len(sk):
            if sk[k2] == "":
                k2 += 1; continue
            if sk[k2] != qs[j]:
                break
            j += 1; k2 += 1
        if j == len(qs):
            span = sw[i0:k2]
            return {"contiguous": True, "sign_inside": any(ch in SIG for w in span for ch in w), "sbl_words": " ".join(span)}
    return {"contiguous": False}
contig = []
for g in greek:
    if g["cited"] and g["cited"].startswith("rp:"):
        c, v = map(int, g["cited"][3:].split(":"))
        if "Rev.%d.%d" % (c, v) in diffs:
            contig.append({"row": g["row"], "field": g["field"], "ref": "%d:%d" % (c, v), "s": g["s"], **sbl_word_match(g["s"], (c, v))})
out["rp_quotes_at_difference_verses_vs_sbl"] = contig

# family roles from the inventory
di = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\rev_device_inventory.json", encoding="utf-8"))
fr = di["citation_sweep_constants"].get("family_role", {})
out["family_role"] = {f: fr.get(f) for f in ("BEATITUDE", "EPISTOLARY_FRAME", "AMEN", "DOXOLOGY", "ALPHA_OMEGA", "KAGO_IOANNES", "EN_PNEUMATI", "AUDITION", "GRAPSON", "DIVINE_TITLE_HO_ON", "KAI_IDOU", "LETTER_OPENING", "TADE_LEGEI")}

# validator report flags summary
rep = json.load(open(WK + r"\W1_rows.jsonl.validator_report.json", encoding="utf-8"))
def summarize(x, depth=0):
    if isinstance(x, dict):
        return {k: summarize(v, depth + 1) for k, v in x.items()} if depth < 2 else "dict(%d)" % len(x)
    if isinstance(x, list):
        return "list(%d)" % len(x)
    return x
out["report_shape"] = summarize(rep)
json.dump(out, open(WK + r"\l1_check_out.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("greek_total", out["greek_total"], "unique", out["greek_unique"], "fail", len(out["greek_fail"]))
for g in out["greek_fail"]:
    print(" FAIL", json.dumps(g, ensure_ascii=False))
for w in webq:
    print(" WEBQ", json.dumps(w, ensure_ascii=False))
print("attribution", out["attribution"])
for name, hits in lex.items():
    print("LEX", name, len(hits))
    for h in hits:
        print("   ", h["row"], h["field"], h["hit"], "|", h["ctx"].replace("\n", " "))
print("offset41", out["rp_2_1_offset41"], "| 1:19 tail", out["rp_1_19_tail"])
for c in contig:
    print(" CONTIG", json.dumps(c, ensure_ascii=False))
print("family_role", out["family_role"])
print("report_shape", json.dumps(out["report_shape"], ensure_ascii=False)[:1500])
