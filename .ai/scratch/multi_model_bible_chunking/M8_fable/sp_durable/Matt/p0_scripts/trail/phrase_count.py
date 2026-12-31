import json, re, sys
pat = re.compile(sys.argv[1]); n = 0; ids = set()
for f in sys.argv[2:]:
    for k, v in json.load(open(f, encoding="utf-8")).items():
        for fl in ("reason", "story", "would_change_it", "still_open"):
            c = len(pat.findall(v[fl])); n += c; ids |= {k[-3:]} if c else set()
print(n, "sentences in", len(ids), "decisions")
