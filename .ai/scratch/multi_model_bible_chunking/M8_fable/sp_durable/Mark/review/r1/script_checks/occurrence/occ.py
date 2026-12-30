"""Every sentence in the rows that says a word or phrase stands at certain verses, only there, or a number of times. usage: occ.py ROWS OUT"""
import collections, json, re, sys
R = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8") if x.strip()]
NUM = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|once|twice|thrice|single|sole)"
P = [r"\bonly\b", r"\balone\b", r"\bnowhere\b", r"\bno other\b", r"\bnever\b", r"\bonce\b", r"\btwice\b", r"\bthrice\b", r"\bboth (?:places|times|ends)\b", r"\bfirst (?:time|use|occurrence|place)\b", r"\blast (?:time|use|occurrence|place)\b", r"\bunique\b", r"\bsole\b", r"\bsingle\b", r"\belsewhere\b", r"\bevery (?:time|verse|place|occurrence|use)\b", r"\ball (?:its|the|%s) (?:places|uses|verses|occurrences|hits)" % NUM,
     NUM + r" (?:\w+ ){0,3}(?:times|places|verses|occurrences|uses|hits|instances|tokens|forms|instances)\b", r"(?:places|times|verses|occurrences|hits)\b", r"\b(?:stands?|stood|occurs?|recurs?|returns?|appears?|repeat\w*|again|comes back|found|shared|same (?:verb|word|phrase|noun|form)|runs through|also (?:at|in|has)|as (?:at|in)|like (?:that )?(?:at|in)) .{0,80}\d+:\d+", r"\bG\d{1,4}\b.{0,120}\d+:\d+", r"\d+:\d+.{0,120}\bG\d{1,4}\b", r"MEASURED"]
PX = re.compile("|".join("(?:%s)" % p for p in P), re.I)
def lv(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from lv(x, "%s[%d]" % (p, i))
out = []; seen = 0
for r in R:
    for k, v in r.items():
        if k in ("strong_or_hebrew_tags_used", "span", "decision_id", "writer_attempt_id", "writer_decision_id"): continue
        for p, s in lv(v, k):
            for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-ΩἈ-Ὧ\"0-9⸀⸂])", s):
                seen += 1
                if PX.search(q) and not re.search(r"attribution terms travel", q): out.append({"row": r["decision_id"], "field": p, "s": q})
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1)); print(seen, "sentences;", len(out), "candidates;", len({o["row"] for o in out}), "rows")
for o in out:
    if o["row"] in ("W8-001", "W8-002", "W9-007"): print(o["row"], o["field"][:28], "|", o["s"][:420])
