"""occ_claims.py: collect every statement in the accepted rows about WHERE or HOW OFTEN a word or phrase stands, for testing in every form and both editions."""
import json, re, sys
from pathlib import Path
B = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); rows = [json.loads(l) for k in range(1, 11) for l in open(B / ("review/accepted/W%d_rows.jsonl" % k), encoding="utf-8")]
NUM = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|\d{1,3})"
CL = re.compile(r"\b(?:only (?:at|in|here|once)|nowhere else|no other verse|once\b|twice|%s times|(?:in|at|of|has|have|holds?|over|across) (?:the )?%s (?:RP |SBLGNT )?(?:verses|places|sites|occurrences|hits|tokens)|(?:first|second|third|last) of (?:the )?%s|again at|recurs?|repeat(?:s|ed)?|returns? at|stands? (?:also |again |only |first |next )?(?:at|in) \d+:\d+|(?:finds?|found|lists?|counts?|counted|occurs?|appears?|shares?)\b[^.]{0,90}?\d+:\d+)" % (NUM, NUM, NUM), re.I)
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9“\u0370-\u03ff\u1f00-\u1fff])"); GK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff⸀⸂⸃⸁][\u0370-\u03ff\u1f00-\u1fff⸀⸂⸃⸁\s,.·;’ʼ]*[\u0370-\u03ff\u1f00-\u1fff⸃’ʼ]")
F = ["boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "literature_type_guess", "wj_or_red_letter_considered", "frontier_flag_considered"]; out = []
for r in rows:
    for f in F:
        v = r.get(f); v = " ".join(map(str, v)) if isinstance(v, list) else v if isinstance(v, str) else ""
        for s in SENT.split(v):
            m = CL.search(s)
            if m and "pilcrow" not in s: out.append([r["decision_id"], r["span"], f, m[0], GK.findall(s), re.findall(r"\b\d{1,2}:\d{1,2}(?:-\d{1,2}(?::\d{1,2})?)?", s), s])
    for i, s in enumerate(r["boundary_evidence_refs"]):
        m = CL.search(s)
        if m and "pilcrow" not in s: out.append([r["decision_id"], r["span"], "refs[%d]" % i, m[0], GK.findall(s), re.findall(r"\b\d{1,2}:\d{1,2}", s), s])
json.dump(out, open(Path(__file__).parent / "occ_claims.json", "w", encoding="utf-8"), ensure_ascii=False)
g = [x for x in out if x[4]]; print(len(out), "statements in", len({x[0] for x in out}), "rows;", len(g), "quote Greek;", sum(len(x[6]) for x in out), "characters")
import collections; print(collections.Counter(re.sub(r"\d+", "N", x[3].lower())[:22] for x in out).most_common(25))
