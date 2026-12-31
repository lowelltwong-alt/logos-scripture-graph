import json, re, collections
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
SP = B + r"\sp_durable"
rt = lambda p: open(p, "rb").read().decode("utf-8")
g = json.loads(rt(B + r"\greek_substrate\STAGING_RECEIPT.v1.json"))
for s in g["sets"]:
    fs = s.get("files", [])
    print("G", s.get("set"), s.get("folder"), "|", s.get("role"), "|", s.get("witness"), "|", s.get("status"), len(fs), [f.get("name") for f in fs if re.search("rom", str(f.get("name")), re.I)], [f.get("name") for f in fs][:3])
print("top keys", [k for k in g if k != "sets"])
l = json.loads(rt(B + r"\lexical_substrate\STAGING_RECEIPT.v1.json"))
c = collections.OrderedDict()
for f in l["files"]: c.setdefault((f["set"], f["repo"]), []).append(f["path"])
for k, v in c.items(): print("L", k, len(v), [p for p in v if re.search(r"rom|TAGNT|apparat", p, re.I)][:6], v[:3])
print("lex keys", {k: str(v)[:300] for k, v in l.items() if k != "files"})
t = rt(SP + r"\Rom\tools\TOOLKIT.md").split("\n")
for i, x in enumerate(t, 1):
    if (30 <= i <= 80 or 250 <= i <= 270) and x.strip(): print(i, x[:230])
pm = json.loads(rt(SP + r"\Rom\pmarks_Rom.json"))
for k, v in pm.items():
    s = json.dumps(v, ensure_ascii=False)
    if re.search(r"doxolog|empty", k + s, re.I): print("PM", k, s[:700] if len(s) < 1500 else [m.group(0) for m in re.finditer(r".{0,120}doxolog.{0,160}", s)][:3])
# wider: same kind of statement and doxology mentions in the two rows and whole after set
for f, ids in ((r"W5_rows_fixed.v2.jsonl", ["W5-003"]), (r"W9_rows_fixed.jsonl", ["W9-001", "W9-007"])):
    for line in rt(SP + "\\Rom\\review\\byte_fix\\" + f).split("\n"):
        if not line: continue
        r = json.loads(line)
        def walk(o, p=""):
            if isinstance(o, dict):
                for k, v in o.items(): yield from walk(v, p + "/" + k)
            elif isinstance(o, list):
                for n, v in enumerate(o): yield from walk(v, p + "/%d" % n)
            else: yield p, str(o)
        for p, v in walk(r):
            for m in re.finditer(r"[^.;]*(stage|apparatus|doxolog|UNAVAILABLE|travel narr|not read|not given)[^.;]*", v, re.I):
                if r["decision_id"] in ids or re.search(r"stage|apparatus|not given", m.group(0)): print("ROW", r["decision_id"], p, m.group(0).strip()[:260])
