import json, re, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"
lines = open(SP + "\\Rev_web_clean.txt", encoding="utf-8-sig").read().split("\n")
print("WEB nonblank sample:", [repr(l[:70]) for l in lines if l.strip()][:3])
for i, l in enumerate(lines):
    for q in ("Fallen, fallen is Babylon the great", "A second said"):
        if q in l:
            print("WEBQ found", repr(q), "line", i, repr(l[:40]))
def find_line(tag):
    for l in lines:
        if re.match(r"^\W*" + re.escape(tag) + r"\b", l):
            return l
    return ""
for tag in ("Rev.18.2", "Rev.19.3", "Rev.18.4", "Rev.18.20", "Rev.19.5", "Rev.19.7", "Rev.19.8"):
    l = find_line(tag)
    print(tag, "marks:", "".join(c for c in l if c in "\u201c\u201d\u2018\u2019\""), "| len", len(l))
seq = []
for v in range(4, 22):
    l = find_line("Rev.18.%d" % v)
    seq.append("18:%d[%s]" % (v, "".join(c for c in l if c in "\u201c\u201d\u2018\u2019\"")))
print("WEB 18 marks:", " ".join(seq))
seq = []
for v in range(1, 11):
    l = find_line("Rev.19.%d" % v)
    seq.append("19:%d[%s]" % (v, "".join(c for c in l if c in "\u201c\u201d\u2018\u2019\"")))
print("WEB 19 marks:", " ".join(seq))
R = json.load(open(W + "\\W8_rows.jsonl.validator_report.json", encoding="utf-8-sig"))
for k in ("web_quotes", "universals", "register", "role_tokens", "placeholders", "refs_mirror"):
    v = R.get(k)
    if isinstance(v, dict):
        print("SUITE", k, "status:", v.get("status"), "| keys:", list(v.keys())[:12])
        for kk, vv in v.items():
            if isinstance(vv, list) and vv and isinstance(vv[0], dict):
                c = collections.Counter((x.get("rule") or x.get("kind") or x.get("check") or x.get("flag") or "?") for x in vv)
                print("   ", kk, len(vv), dict(c.most_common(8)))
                print("    sample:", json.dumps(vv[0], ensure_ascii=False)[:300])
            elif isinstance(vv, (int, str)) and kk not in ("status",):
                print("   ", kk, vv)
