import collections, json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); n = collections.Counter(); K = collections.defaultdict(list)
GK = r"[Ͱ-Ͽἀ-῿]"
for o in C:
    q = o["s"]; refs = re.findall(r"\d+:\d+", q)
    if re.search(r"pmarks|sign verses|sign sites|SBLGNT signs|Signs in SBLGNT|critical signs|sign at|signs at|signed at", q): k = "signs (done)"
    elif re.search(r"(?i)paragraph|pilcrow|footnote", q): k = "paragraphs, footnotes"
    elif re.search(r"\bG\d{1,4}\b", q): k = "Strong's number"
    elif re.search(r"\b(?!MEASURED|EXTRACTED|INFERRED|REPORTED|ASSUMED|UNAVAILABLE|SBLGNT|TBESG|TBESH)[A-Z]{4,}[A-Z_]*|inventory|\bs0\d\b", q): k = "cue family"
    elif o["field"].startswith("boundary_evidence_refs"): k = "evidence ref"
    elif "MEASURED" in q: k = "measured, words only"
    elif re.search(r"\bonly\b|\balone\b|nowhere|no other|never|\bonce\b|twice|\btimes\b|elsewhere|single|every", q): k = "only/once wording"
    else: k = "other with a verse"
    n[k] += 1; o["k"] = k; K[k].append(o)
json.dump(C, open(sys.argv[1], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(dict(n))
