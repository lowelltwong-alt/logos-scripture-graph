# s03_flags_tiers.py -- lane L1F / part W5: suite triage flags summary and tier-scope scan.
import json, re

WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W5\work"
rows = [json.loads(x) for x in open(WORK + r"\W5_rows.jsonl", encoding="utf-8").read().split("\n") if x.strip()]
vr = json.load(open(WORK + r"\W5_rows.jsonl.validator_report.json", encoding="utf-8"))


def short(v, n=260):
    return json.dumps(v, ensure_ascii=False)[:n]


for mem in ("universals", "register"):
    m = vr[mem]
    print("=== %s: type=%s keys=%s" % (mem, type(m).__name__, list(m.keys())[:20] if isinstance(m, dict) else ""))
    if not isinstance(m, dict):
        print(short(m, 800))
        continue
    for k, v in m.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            gk = next((g for g in ("rule", "kind", "type", "check", "code", "flag", "id", "name") if g in v[0]), None)
            groups = {}
            for it in v:
                groups.setdefault(str(it.get(gk)) if gk else "?", []).append(it)
            print("  list %s len=%d grouped by %s: %s" % (k, len(v), gk, {g: len(x) for g, x in groups.items()}))
            for g, x in groups.items():
                for it in x[:2]:
                    print("    [%s] %s" % (g, short(it, 330)))
        elif isinstance(v, dict):
            print("  dict %s: %s" % (k, short(v, 700)))
        else:
            print("  %s: %s" % (k, short(v, 300)))

print()
print("=== tier-scope scan: label or judgment words inside a segment closed by EXTRACTED or MEASURED ===")
SEG = re.compile(r"(.*?)\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)\.?\s*", re.S)
LAB = re.compile(r"\b(?:first|second|third)[- ]person\b|\bperson\b|\bplural\b|\bsingular\b|\baorists?\b|\bfuture\b|\bpresent\b|\bperfect\b|\btense\b|"
                 r"\bpassive\b|\bactive\b|\bimperative\b|\bparticiple\b|\bnominative\b|\bgenitive\b|\bdative\b|\baccusative\b|\b[13](?:sg|pl)\b|"
                 r"narrative verb|relative clause|temporal clause|\bdeictic\b|new subject|new participant|set aside because|so that\b|, so\b|"
                 r"\btherefore\b|stays under|differs in kind|no scene of its own|restates|keeps? the|carries on|response by", re.I)
n = 0
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for m in SEG.finditer(r[f]):
            seg, tier = m.group(1).strip(), m.group(2)
            if tier in ("EXTRACTED", "MEASURED"):
                hits = sorted(set(h.group(0).lower() for h in LAB.finditer(seg)))
                if hits:
                    n += 1
                    print("%s %s (%s) %s :: %s" % (r["decision_id"], f[:9], tier, hits, re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+", "~", seg)[:330]))
        tail = SEG.sub("", r[f]).strip()
        if tail and not tail.startswith("Greek witnesses") and not tail.startswith("World English"):
            print("%s %s UNTIERED TAIL :: %s" % (r["decision_id"], f[:9], tail[:200]))
print("segments flagged", n)
# untiered interior segments: a sentence end followed by text that only later meets a tier
print()
print("=== sentences with no tier word of their own (sentence = up to '. ' before a capital, digit or lowercase file name) ===")
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.split(r"(?<=[a-z\)'\u201d\u2019])\. (?=[A-Za-z0-9])", r[f]):
            if not re.search(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)", s) and not s.startswith(("Greek witnesses", "World English")):
                print("%s %s :: %s" % (r["decision_id"], f[:9], re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f]+", "~", s)[:260]))
