"""Signs whose opening and closing stand in different verses, with the whole span; and every capitalised English name in a sentence about signs, beside the names SBLGNT and RP print in the verse it is tied to."""
import json, re, sys
B = sys.argv[1]; T = {}
for k in ("rp", "sbl"):
    for l in open("%s/Matt_%s.txt" % (B, k), encoding="utf-8"):
        m = re.match(r"Matt\.(\d+)\.(\d+)\t(.*)", l)
        if m: T[k, "%s:%s" % m.groups()[:2]] = m[3]
O = None
for v in [v for k, v in T if k == "sbl"]:
    for i, c in enumerate(T["sbl", v]):
        if c in "⸂⸄": O = (v, i)
        if c in "⸃⸅":
            if O and O[0] != v: print("CROSS", O[0], v, "|", T["sbl", O[0]][O[1]:], "/", T["sbl", v][:i + 1])
            O = None
d = json.load(open("signs3.json", encoding="utf-8")); cap = lambda t: [w.strip(".,;··:()⸀⸁⸂⸃—") for w in t.split()[1:] if w.strip("⸀⸁⸂⸃—(")[:1].isupper()]
W = re.compile(r"\b(?!SBLGNT|WEB|RP|EXTRACTED|MEASURED|The|At|In|On|For|And|Within|Across|Where|Joseph's disc)[A-Z][a-z]+\b")
for x in d["sentences"]:
    s = re.sub(r"\([A-Z]{5,}[^)]*\)|(?:rp|sbl|web):Matt\S+|\"[^\"]*\"", " ", x["s"]); n = sorted(set(w for w in W.findall(s)[0 if not s[:1].isupper() else 0:] if w not in ("Matthew", "Greek", "Critical", "Further", "Garden", "Nine", "Of", "Neither", "Both", "Every", "During", "Counting", "Those", "Verse", "Variant", "So", "Here", "It", "That", "This", "No", "Whether", "Jesus")))
    if n and x["refs"]: print(x["row"], n, "|", s[:230].strip(), "||", " ".join("%s SBL%s RP%s" % (v, cap(T.get(("sbl", v), ""))[:5], cap(T.get(("rp", v), ""))[:5]) for v in x["refs"][:7]))
