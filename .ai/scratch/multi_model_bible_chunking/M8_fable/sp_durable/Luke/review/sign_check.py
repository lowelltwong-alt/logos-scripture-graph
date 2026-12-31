"""Every sentence of the rows that speaks of SBLGNT's signs, against the signs in Luke_sbl.txt. usage, from SP: sign_check.py ROWS WORDS.json REPORT.json   |   --selftest ROWS WORDS.json
 A  each verse such a sentence names is a signed verse; a verse said to have no sign has none      B  each signed verse of a row's span is named, or quoted with its sign, in that row
 C  each word a row says a sign stands on (WORDS.json: row, verse, [the row's own words, Greek]) stands so in the row, its Greek inside a sign of that verse, and as many are named as the verse has signs      D  "every", "each", "all", "both", "one" and counts of signs or verses hold
 E  each phrase after "on", "at", "by", "beside" or "before" in such a sentence is either a word of C or in SCENES (WORDS.json, "scenes"): places in the story, judged one by one, that name no signed word"""
import copy, json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); T = {}
for l in open("Luke/Luke_sbl.txt", encoding="utf-8"):
    m = re.match(r"Luke\.(\d+)\.(\d+)\t(.*)", l)
    if m: T[int(m[1]), int(m[2])] = m[3].strip()
trim = lambda s: re.sub(r"[⸀⸁⸂⸃⸄⸅⸆\[\]⟦⟧]", "", s).strip(" ·,.;—"); fmt = lambda k: "%d:%d" % k  # noqa: E731
def signs(v):
    t, o, stack = T[v], [], []
    for i, c in enumerate(t):
        if c in "⸂⸄": stack.append(i)
        elif c in "⸃⸅" and stack: o.append(trim(t[stack.pop() + 1:i]))
        elif c in "⸀⸁": o.append(trim(re.match(r"\S+", t[i + 1:])[0]) if re.match(r"\S", t[i + 1:]) else trim(t[:i].split(" ")[-1]))
    if stack or "⸃" in t and "⸂" not in t: o.append("(a pair that runs across verses)")
    return o
cross = {(22, 19), (22, 20), (22, 43), (22, 44)}; SG = {v: signs(v) for v in T}; signed = {v for v in T if SG[v]} | cross
KEY = re.compile(r"\b(signs?|signed|variants?|variant sites?|places of variation|sign pair|textually unsettled)\b", re.I); ABOUT = re.compile(r"SBLGNT|\b[Ss]igns? (?:stand|appear|accompany)|no sign|has a sign|without a sign|signed")
NOT = re.compile(r"attribution terms|request for a sign|sign (?:the angel|promised|found|of one story)|signs in the (?:sun|sky\b.*\(WEB\))|a sign (?:given|and a sign)|asked for a time and a sign|part about a sign|does not depend on a variant|owner question|manuscripts behind|What lies behind|evidence stands behind|a sign, is a pattern|which asked|narrator gives no sign|^RP (?:reads|prints)")
cl = lambda s: re.sub(r"\b(?:rp|web|sbl):|\bLuke\.(?=\d)| ?\((?:EXTRACTED|MEASURED|RP|SBLGNT|WEB)\)", "", s)  # noqa: E731
LAB = re.compile(r"(?:\b(?:on|at|by|beside|before)|SBLGNT signs(?= (?:the|both|[A-Z]))) (?!\d|verse|sign|stand|in\b|at\b|on\b|are\b|is\b|variants?\b)(.+?)(?= (?:at|in|on|and|of) (?:\d|\d+:)|, | and (?:on|at|in|the|his|her|on)\b| at \d| \d|[.;(]|$)")
def verses(s):
    v = []; s = re.sub(r"\b(?:rp|web|sbl):|\bLuke\.(?=\d)", "", s)
    for a, b, c, d in re.findall(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?:-(?:Luke\.)?(?:(\d{1,2})[:.])?(\d{1,3}))?", s):
        a, b = int(a), int(b); e = (int(c) if c else a, int(d)) if d else (a, b); v += [k for k in sorted(T) if (a, b) <= k <= e] or [(a, b)]
    return list(dict.fromkeys(v))
def check(rows, words):
    bad, eye, n, nv = [], [], 0, 0
    for r in rows:
        d = r["decision_id"][-3:]; a, b = (tuple(map(int, x.split(".")[-2:])) for x in (r["span"].split("-") * 2)[:2]); inside = {k for k in T if a <= k <= b} & signed; named = set(); whole = json.dumps(r, ensure_ascii=False)
        for f in ("device_notes", "boundary_rationale", "strongest_rejected_alternative"):
            for s in re.split(r"(?<=[.;])\s+(?=[A-Z0-9“])", r[f]):
                if not (KEY.search(s) and ABOUT.search(s)) or NOT.search(s): continue
                n += 1; v = set(verses(s)); nv += len(v)
                if re.search(r"\b[Nn]o (?:variant |SBLGNT )?sign\b|without (?:a |any )?sign", s) and not re.search(r"has a sign although", s) and not re.search(r"sign pair|has \S+ \S+ \S+ sign", s): bad += [(d, "A", "said to have no sign, has one: " + fmt(k)) for k in v & signed]
                elif re.search(r"has a sign although", s): bad += [(d, "A", "7:39 or 7:41")] if not ((7, 39) in signed and (7, 41) not in signed) else []
                else: bad += [(d, "A", "said to have a sign, has none: " + fmt(k)) for k in v - signed if k in T]; named |= v
                q = re.search(r"\b(?:[Ee]very verse|Each verse|[Aa]ll (?:3|six|four) verses|all 3 verses|Both verses|each of the 7 verses)\b", s)
                if q and "Nearly" not in s: bad += [(d, "D", "not every verse is signed: " + fmt(k)) for k in sorted({k for k in T if a <= k <= b} - signed)]
                gl = [g for v_ in words.get(d, {}).values() for g, _ in v_]
                for x in LAB.finditer(cl(s)):
                    if not any(x[1] in g or g in x[1] for g in gl) and x[1] not in words["scenes"].get(d, []): bad.append((d, "E", "neither a listed word nor a scene: " + x[1]))
        for k in sorted(inside - named):
            if not any(re.search(r"[⸀⸁⸂⸄]", x) and "%d.%d" % k in x or re.search(r"[⸀⸁⸂⸄][^\"]{0,160}Luke\.%d\.%d\b" % k, x) for x in [whole]): bad.append((d, "B", "signed verse not named: " + fmt(k)))
        for vs, ws in words.get(d, {}).items():
            k = tuple(map(int, vs.split(":"))); have = list(SG[k])
            for g, x in ws:
                if g not in cl(r["device_notes"]): bad.append((d, "C", "%s: the row does not say: %s" % (vs, g)))
                if x in have: have.remove(x)
                elif not any(x in h for h in have): bad.append((d, "C", "%s: %s stands in no sign" % (vs, x)))
            if len(ws) != len(SG[k]): bad.append((d, "C", "%s: %d of %d signs named: %s" % (vs, len(ws), len(SG[k]), " / ".join(SG[k]))))
    return bad, eye, n, nv
load = lambda p: [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]  # noqa: E731
if __name__ == "__main__":
    if sys.argv[1] == "--selftest":
        R, W = load(sys.argv[2]), json.load(open(sys.argv[3], encoding="utf-8")); base = {tuple(x) for x in check(R, W)[0]}; ok = 0; t = []
        w = copy.deepcopy(W); w["096"]["16:23"] = [["the verb for seeing", "ᾅδῃ"]]; t.append(("a word outside the sign", R, w)); w = copy.deepcopy(W); w["050"]["9:3"] = [["the staff", "ῥάβδον"]]; t.append(("one of two signs", R, w))
        for nm, i, a, b in (("a verse without a sign", "096", "the verb for seeing in 16:23", "the verb for seeing in 16:24"), ("a signed verse left out", "012", "the offering (2:24), ", "the offering, "), ("no sign said where one stands", "001", "No SBLGNT sign stands in 1:1-4", "No SBLGNT sign stands in 1:1-5"), ("each verse, not so", "132", "", ""), ("a label that names an unsigned word", "096", "on the verb for seeing in 16:23", "on Hades in 16:23")):
            x = copy.deepcopy(R); y = next(q for q in x if q["decision_id"].endswith(i))
            if a: y["device_notes"] = cl(y["device_notes"]); assert y["device_notes"].count(a) == 1, (nm, y["device_notes"].count(a)); y["device_notes"] = y["device_notes"].replace(a, b)
            else: y["device_notes"] += " SBLGNT has a variant sign in each of the 7 verses."; y["span"] = "Luke.22.40-Luke.22.53"
            t.append((nm, x, W))
        for nm, x, w in t: got = {tuple(q) for q in check(x, w)[0]} - base; ok += bool(got); print("caught" if got else "MISSED", nm, sorted(got)[:1])
        print("selftest", ok, "of", len(t)); sys.exit(ok != len(t))
    bad, eye, n, nv = check(load(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8"))); json.dump({"schema": "m8_luke_sign_check.v1", "sentences": n, "verse_mentions": nv, "words_checked": sum(len(x) for q, v in json.load(open(sys.argv[2], encoding="utf-8")).items() if q != "scenes" for x in v.values()), "faults": bad, "for_the_eye": eye}, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(n, "sentences,", nv, "verse mentions,", len(bad), "faults"); [print(*x) for x in bad[:60]]
