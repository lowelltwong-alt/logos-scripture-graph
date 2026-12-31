import json, re, sys, unicodedata
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/review/r1/texts/"
OUT = "C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_rv/reader_S2/"
def norm(s):
    s = unicodedata.normalize("NFC", s.lower())
    return re.sub(r"[^\w\s]", "", s).split()
verses = {}
for t in ("T05", "T06", "T07", "T08"):
    cur = None
    for line in open(SP + t + ".md", encoding="utf-8"):
        m = re.match(r"## (\d+:\d+)\s*$", line)
        if m:
            cur = m.group(1); verses.setdefault(cur, {})
        elif cur and re.match(r"(RP|SBL): ", line):
            k, v = line.split(": ", 1)
            verses[cur][k] = norm(v)
def has(seq, sub):
    n = len(sub)
    return any(seq[i:i+n] == sub for i in range(len(seq) - n + 1))
bad = 0
for f in sys.argv[1:]:
    d = json.load(open(OUT + f, encoding="utf-8"))
    for r in d["rows"]:
        for c in r["checked"]:
            v = verses.get(c["ref"].replace(".", ":"))
            w = norm(c["words"])
            ok = v and any(has(v[k], w) for k in v)
            if not ok:
                bad += 1
                print(f, r["decision_id"], c["ref"], c["words"])
print("bad", bad)
