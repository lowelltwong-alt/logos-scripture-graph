import json, re, sys, io, contextlib
sys.argv = ["x", "Luke/close/rows_final.v2.jsonl", sys.argv[1]]
src = open("Luke/review/count_claims.py", encoding="utf-8").read(); ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "cc", "exec"), ns)
find, gnum, CL, R = ns["find"], ns["gnum"], ns["CL"], ns["R"]
for p in ("τῇ μητρὶ αὐτοῦ", "μήτηρ αὐτοῦ", "ἐν μιᾷ τῶν ἡμερῶν", "μιᾷ τῶν ἡμερῶν", "κατὰ πόλιν", "τὸ πῶς", "Σίμων Σίμων", "ὅτε ἐπλήσθησαν", "Ζακχαῖος", "τὸ πρόσωπον"):
    v = find(p); print(p, "| RP any form", " ".join(v["rp"]["any_form"]), "| SBL", "=" if v["sbl"]["any_form"] == v["rp"]["any_form"] else " ".join(v["sbl"]["any_form"]))
print("scribes from 20", [x for x in gnum("G1122")["rp"] if x.startswith(("20", "21", "22"))], "| day 17", [x for x in gnum("G2250")["rp"] if x.startswith("17:")])
cl = lambda s: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|RP|WEB|SBLGNT)\)|\b(?:rp|web|sbl):Luke\.", "", s)
ST = re.compile(r"\b(?:stands?|standing|comes? back|returns?|recur\w*|again|repeat\w*|same (?:word|words|phrase|verb|noun|formula|opening|wording)|shares?|echo\w*|also at|is at|are at|both (?:places|verses)|as at|like)\b", re.I); n = 0
for r in R:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "boundary_evidence_refs"):
        x = r.get(f); x = " ".join(map(str, x)) if isinstance(x, list) else str(x or "")
        for s in re.split(r"(?<=[.;?!])\s+(?=[A-ZΑ-Ω0-9“])", x):
            if CL.search(s) or not ST.search(s): continue
            c = cl(s); vs = set(re.findall(r"\b(\d+)[:.](\d+)\b", c)); vs = {"%s:%s" % v for v in vs}
            if len(vs) < 2: continue
            for g in dict.fromkeys(m.strip(" ,.;·") for m in re.findall(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿ʼ’'⸀⸂⸃⸄⸅·,;.\[\]⟦⟧ ]*", s)):
                w = ns["bare"](g).split()
                if not 1 <= len(w) <= 7: continue
                v = find(g); allv = set(v["rp"]["any_form"]) | set(v["sbl"]["any_form"]); miss = sorted(allv - vs, key=lambda t: tuple(map(int, t.split(":"))))
                if miss and len(allv) <= 9 and len(allv & vs) >= 1: n += 1; print(n, r["decision_id"][-3:], f[:5], "|", g[:45], "| also at", " ".join(miss), "|", c[:330])
            for g in dict.fromkeys(re.findall(r"\bG\d{1,5}\b", s)):
                v = gnum(g); allv = set(v["rp"]) | set(v["sbl"]); miss = sorted(allv - vs, key=lambda t: tuple(map(int, t.split(":"))))
                if miss and len(allv) <= 9 and len(allv & vs) >= 2: n += 1; print(n, r["decision_id"][-3:], f[:5], "|", g, "| also at", " ".join(miss), "|", c[:330])
