"""E8 size: for each of the 190 decisions, did the W view (first 2 rival + first 3 reason sentences of the rows before the fix) cut sentences, and did the cut part hold a condition ('if', 'would', 'unless') or a doubt ('unsure', 'doubt', 'close', 'could')?
Also: does the N fact (row now) carry the full text in facts_v11 and was it cut in the packets the writers saw (packet_5)? usage: e8_measure.py FACTS RAW_PACKET_DIR"""
import json, re, sys
from pathlib import Path
F = json.load(open(sys.argv[1], encoding="utf-8")); F = F["entries"] if isinstance(F, dict) else F
spl = lambda s: re.split(r"(?<=[.;?!])\s+(?=[A-Z“\"])", str(s))  # noqa: E731
COND = re.compile(r"\b(?:if|would|unless|were)\b", re.I); DOUBT = re.compile(r"\b(?:unsure|doubt\w*|could|uncertain|close call|may)\b", re.I)
pk = "".join(p.read_text(encoding="utf-8") for p in Path(sys.argv[2]).glob("T*_facts.md")); cut_n = cond_n = doubt_n = 0; short = []
for e in F:
    r = e["row_now"]; ra, wh = spl(r["rival"]), spl(r["why"]); lost = ra[2:] + wh[3:]
    if lost:
        cut_n += 1; c = any(COND.search(s) for s in lost); d = any(DOUBT.search(s) for s in lost); cond_n += c; doubt_n += d
        if c or d: short.append(e["decision_id"][-3:])
print("decisions", len(F), "| row text cut in W", cut_n, "| cut part holds a condition", cond_n, "| a doubt word", doubt_n, "| either", len(short))
print("packet_5 N cut line present:", pk.count("Its reason and rival are the writer's, as under W."))
