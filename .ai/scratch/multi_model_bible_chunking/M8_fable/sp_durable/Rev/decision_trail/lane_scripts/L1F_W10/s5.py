import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(rev_lib)
WEB = rev_lib.load_web_clean()
print("WEB verses", len(WEB), "| 22:14:", WEB[(22, 14)][:110])
print("WEB 22:21:", WEB[(22, 21)])
rows = [json.loads(l) for l in open(OUT + r"\work\W10_rows.jsonl", encoding="utf-8") if l.strip()]
LEX = ["sequel", "flashback", "recapitulat", "parallel account", "cycle", "restart", "preteri", "historicis", "futuris", "idealis", "millenni", "Rome", "Roman", "church", "papa", "pope", "Daniel", "Ezekiel", "Isaiah", "Genesis", "Zechariah", "Old Testament", "majuscule", "minuscule", "earlier", "later", "previous", "before", "after", "during", "again", "canon", "tradition"]
for r in rows:
    s = " ".join([r["boundary_rationale"], r["device_notes"], r["strongest_rejected_alternative"], r["literature_type_guess"]] + r["boundary_evidence_refs"] + r["observed_substrate_signals"])
    hits = []
    for w in LEX:
        for m in re.finditer(re.escape(w), s):
            hits.append(s[max(0, m.start() - 45):m.end() + 35].replace("\n", " "))
    dec = re.findall(r"(?<!Rev\.)(?<![\d.])\b\d+\.\d+\b", s)
    cq = len(re.findall(r"[\u201c\u201d\"]", s))
    tiers = {t: len(re.findall(r"\(" + t + r"\)", s)) for t in ("MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE")}
    # sentences in the three prose fields without a tier word at the end
    notier = []
    for f in ("boundary_rationale", "device_notes", "strongest_rejected_alternative"):
        for sent in re.split(r"(?<=[.)])\s+(?=[A-Z\u0370-\u03ff\u1f00-\u1fff])", r[f]):
            if not re.search(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)\.?$", sent.strip()):
                notier.append(f[:8] + ": " + sent.strip()[:110])
    print("==", r["decision_id"], "decimals", dec, "quote-marks", cq, "tiers", {k: v for k, v in tiers.items() if v})
    for h in hits: print("     lex:", h)
    for n in notier: print("     no-tier-end:", n)
