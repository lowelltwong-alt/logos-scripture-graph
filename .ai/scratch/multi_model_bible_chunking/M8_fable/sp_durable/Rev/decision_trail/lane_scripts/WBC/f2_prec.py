import json, os, re, collections
WORK = os.path.dirname(os.path.abspath(__file__))
ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
d = json.load(open(os.path.join(WORK, "dec_D.json"), encoding="utf-8"))
ch = collections.Counter()
for i, e in d["edits"].items():
    for f, r in e["ops"]: ch[re.sub(r"\s+", " ", r)[:48]] += 1
print("CHANGED forms (new text, count):")
print(" | ".join("%s x%d" % (k, v) for k, v in sorted(ch.items())))
FW = r"\b(ends?|ended|closes?|closing|opens?|begins?|resumes?|turns?|completes?|starts?|runs)\b"
kept = collections.Counter()
for i, c in ci.items():
    if i[0] != "D" or i in d["edits"]: continue
    s = re.sub(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2019]+", "~", c["sentence"])
    s = re.sub(r"(~[ ,]*)+", "~ ", s)
    s = re.sub(r"^\S+ \[[^\]]+\] ", "", s)
    for m in re.finditer(FW, s):
        kept[re.sub(r"\d+:\d+", "N", s[max(0, m.start() - 14):m.end() + 26])] += 1
print("KEPT forms:")
print(" | ".join("%s x%d" % (k, v) for k, v in sorted(kept.items(), key=lambda x: -x[1])[:70]))
