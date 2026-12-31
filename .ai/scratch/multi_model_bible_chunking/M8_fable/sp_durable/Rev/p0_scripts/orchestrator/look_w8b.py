import json, re, sys
for ln in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(ln)
    if r.get("row_id") != "W8-004" and r.get("id") != "W8-004": continue
    def walk(o, p=""):
        if isinstance(o, dict):
            for k, v in o.items(): yield from walk(v, p + "/" + k)
        elif isinstance(o, list):
            for i, v in enumerate(o): yield from walk(v, p + "/%d" % i)
        elif isinstance(o, str): yield p, o
    for p, s in walk(r):
        for m in re.finditer(r"[^.]*\b(twice|once|doubl|two times|one time)[^.]*\.", s):
            if "18:2" in m.group(0) or "doubl" in m.group(0): print(p, "|", m.group(0).strip()[:420])
