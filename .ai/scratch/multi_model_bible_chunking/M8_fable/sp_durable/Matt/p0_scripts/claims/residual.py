"""Second pass over the edition sentences edition_check.py could not type. usage: residual.py SP_MATT EDITION_OUT.jsonl"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.argv, a = [sys.argv[0], sys.argv[1]], sys.argv[1:]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e
O = [json.loads(l) for l in Path(a[1]).read_text(encoding="utf-8").split("\n") if l]; n = {}; say = lambda k, o, d: (n.__setitem__(k, n.get(k, 0) + 1), print("-", k, o["id"][-3:], d, "||", re.sub(r"\s*\((?:EXTRACTED|MEASURED)[^)]*\)", "", o["s"])[:200]))
ok = {}
for o in O:
    t = re.sub(r"(rp|sbl|web):Matt\.(\d+)\.(\d+)(?:-Matt\.(\d+)\.(\d+))?", lambda m: "%s:%s:%s%s" % (m.group(1), m.group(2), m.group(3), "-%s:%s" % (m.group(4), m.group(5)) if m.group(4) else ""), o["s"]); c = o["span"].replace("Matt.", "").replace(".", ":").split("-"); span = e.order[e.idx[c[0]]:e.idx[c[-1]] + 1]
    neg = re.search(r"\bno\b[^,;]{0,14}sign|[Nn]either [^;]* sign|no critical sign|No SBLGNT|sets no|prints no|without (?:a )?sign", t); R = [x for x in e.refs(" ".join(re.findall(r"\d+:\d+(?:-(?:\d+:)?\d+)?", t)))]
    if re.search(r"\bsign", t) and not re.search(r"pilcrow|paragraph|warning sign", t):
        for part in re.split(r"[;.]", t):
            if not re.search(r"\bsign", part): continue
            r = e.refs(" ".join(re.findall(r"(?<!rp:)(?<!web:)\b\d+:\d+(?:-(?:\d+:)?\d+)?", part))); pn = re.search(r"\b(?:no|neither|Neither|No|without|nor)\b", part)
            if not r or "-" in part and not pn: continue
            bad = [x for x in r if e.signed(x)] if pn else [x for x in r if not e.signed(x)]; ok["sign"] = ok.get("sign", 0) + 1
            if bad and not any(k in ("no sign", "signs at") and v == "ok" for k, v, _ in o["tests"]): say("sign", o, ("signed: %s" if pn else "unsigned: %s") % bad)
        if re.search(r"SBLGNT(?:'s)? (?:critical )?sign (?:sites?|verses?)(?: here)?(?: are|:)|SBLGNT signs:|six verses|Nine verses|Critical signs of|SBLGNT critical signs within|signs inside|signs fall on|the 5 verses", t) and not neg:
            miss = [x for x in span if e.signed(x) and x not in R]; ok["complete"] = ok.get("complete", 0) + 1
            if miss: say("list not complete", o, "also signed in the row: %s" % miss)
    m = re.search(r"reads (?:otherwise|differently from RP) at ([\d:, and]+)", t)
    if m: r = e.refs(m.group(1)); ok["otherwise"] = ok.get("otherwise", 0) + 1; bad = [x for x in r if not e.differ(x)]; miss = [x for x in span if e.differ(x) and x not in r]; (bad or miss) and say("otherwise", o, "same: %s; also differ: %s" % (bad, miss))
    m = re.match(r"\s*sbl:(\d+:\d+) ?(?:\[DISCLOSURE-mark\])? ?\(?SBLGNT|\s*(?:rp|sbl):(\d+:\d+) \(SBLGNT", t)
    if m: v = m.group(1) or m.group(2); ok["tag"] = ok.get("tag", 0) + 1; (e.differ(v) or e.signed(v)) or say("tag on a verse that is the same in both", o, v)
print("tested", ok, "flagged", n)
for v in (["4:%d" % i for i in range(17, 23)], ["8:14", "8:15"], ["12:47"], ["26:66"], ["27:6"], ["26:2"], ["18:18"]): print(v[0], v[-1], "differ in:", [x for x in v if e.differ(x)])
print("25:21 = 25:23 in SBL but one word:", set(e.key(e.SB["25:21"])) ^ set(e.key(e.SB["25:23"])), "RP", set(e.key(e.RP["25:21"])) ^ set(e.key(e.RP["25:23"])))
