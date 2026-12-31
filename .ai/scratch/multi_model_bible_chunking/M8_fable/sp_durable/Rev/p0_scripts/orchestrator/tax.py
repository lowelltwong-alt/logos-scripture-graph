import collections, json, re
from pathlib import Path
M = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"); J = lambda p: [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
for f, ks in (("frontier_escalation_queue.jsonl", ("concern_type", "suggested_reviewer")), ("low_confidence_register.jsonl", ("category", "type", "class", "reason_code")), ("atlas_candidate_feed.jsonl", ("category", "type", "risk_type", "atlas_category", "issue_type"))):
    R = J(M / f); print("##", f, len(R), list(R[0])[:16])
    for k in ks:
        c = collections.Counter(str(r.get(k))[:70] for r in R if r.get(k)); 
        if c: print("  ", k, "distinct", len(c), c.most_common(14))
w = collections.Counter(); P = {"syntax runs on": r"mid-sentence|subordinate|participle|runs on|same sentence|clause", "speaker or person change": r"speaker|person[- ]shift|address", "hymn or poem inside": r"hymn|acclamation|strophe|refrain", "bracket or repeated words": r"inclusio|bracket|catchword|repeat", "scene or place change": r"scene|itinerary|place", "chapter line or mark": r"chapter|pilcrow|petuchah|setumah|paragraph mark", "witness difference": r"SBLGNT|variant|witness|ketiv|qere", "parallel or list member": r"series|parallel|list", "topic only": r"topic|theme", "size": r"too (short|long)|one-verse|single verse|length"}
R = J(M / "low_confidence_register.jsonl"); key = next((k for k in ("why_low_confidence", "reason", "why") if k in R[0]), None)
for r in R:
    t = str(r.get(key)); 
    for n, p in P.items(): w[n] += bool(re.search(p, t, re.I))
print("doubt words in", len(R), "register reasons:", w.most_common())
p = list((M / "sp_durable/campaign").glob("*taxonom*")) + list(M.glob("*taxonom*")) + list((M / "sp_durable/campaign").glob("*atlas*")); print([q.name for q in p][:12])
