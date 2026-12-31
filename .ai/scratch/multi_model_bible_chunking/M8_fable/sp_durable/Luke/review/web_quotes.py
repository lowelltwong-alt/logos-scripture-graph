"""Every quotation of M8-Luke-018 marked WEB, against Luke_web_clean.txt read verse by verse. usage, from SP: web_quotes.py ROWS OUT"""
import hashlib, json, re, sys
from pathlib import Path
W, ch, vs = {}, None, None
for l in Path("Luke/Luke_web_clean.txt").read_text(encoding="utf-8").split("\n"):
    m, n = re.match(r"===== LUKE (\d+) =====", l), re.match(r"\[v\] (\d+) ?(.*)", l)
    if m: ch, vs = int(m[1]), None
    elif n: vs = int(n[1]); W[ch, vs] = n[2].strip()
    elif vs and l.strip() and l.strip() != "\u00b6": W[ch, vs] = (W[ch, vs] + " " + re.sub(r"^\s*\|\S+\s*", "", l).strip()).strip()
assert len(W) in (1150, 1151), len(W)
r = next(x for x in map(json.loads, filter(str.strip, Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"))) if x["decision_id"] == "M8-Luke-018"); o = []; sq = lambda s: re.sub(r"[\s]+", " ", s.translate({0x2018: 39, 0x2019: 39})).strip()  # noqa: E731
for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
    for q, c, v in re.findall(r"“([^”]+)” \(WEB\) \[web:Luke\.(\d+)\.(\d+)\]", r[f]): o.append({"field": f, "at": "%s:%s" % (c, v), "quotation": q, "stands_in_the_verse": sq(q) in sq(W[int(c), int(v)])})
Path(sys.argv[2]).open("xb").write((json.dumps({"schema": "m8_luke_web_quotes.v1", "rows_sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(), "why": "The packet of the last reader wrongly said that the WEB prints none of the verses 3:21-4:13, because the builder read the WEB file as one verse on a line. The reader said so and judged the Greek only.", "quotations": o}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(o), "quotations,", sum(x["stands_in_the_verse"] for x in o), "stand in their verse", [x["at"] for x in o])
