import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
want = ["rp:Rev.21.3:17", "rp:Rev.21.3:29", "rp:Rev.21.5:1", "rp:Rev.21.5:9", "rp:Rev.21.5:10", "rp:Rev.21.5:12", "rp:Rev.21.6:1", "rp:Rev.21.6:3", "sbl:Rev.21.6:3", "sbl:Rev.21.6:4", "rp:Rev.21.6:17", "rp:Rev.21.7:2", "sbl:Rev.21.7:2", "rp:Rev.21.3:8", "sbl:Rev.21.3:8", "rp:Rev.21.5:7", "sbl:Rev.21.5:7"]
got = {}
with open(R + "review\\extracts\\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i and '"id"' in line[:8]:
            o = json.loads(line)
            if o["id"] in want:
                got[o["id"]] = "%s[%s]" % (o["parse_code"]["value"], o["parse_code"]["tier"])
print("PARSE", " | ".join("%s=%s" % (w.split("Rev.")[1] if w.startswith("rp") else "s" + w.split("Rev.")[1], got.get(w, "ABSENT")) for w in want))
n = 0
web = {}
for line in open(R + "Rev_web_clean.txt", encoding="utf-8"):
    n += 1
    if n <= 2:
        print("WEBFMT", ascii(line[:40]))
    m = re.match(r"\s*(?:Rev\.|Revelation )?(\d+)[.:](\d+)[\t ]", line)
    if m:
        web[(int(m.group(1)), int(m.group(2)))] = line
print("web lines", n, "parsed", len(web))
if (21, 3) in web:
    print("WEB 21:3 heaven", "heaven" in web[(21, 3)], "throne", "throne" in web[(21, 3)])
    print("WEB 21:7", "I will give him these things" in web[(21, 7)], "WEB 20:13", "each one according to his works" in web[(20, 13)])
