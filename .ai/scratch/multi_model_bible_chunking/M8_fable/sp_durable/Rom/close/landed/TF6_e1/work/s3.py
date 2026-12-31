import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
rt = lambda p: open(p, "rb").read().decode("utf-8")
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "/" + str(i))
    else: yield p, o
for f in (B + r"\greek_substrate\STAGING_RECEIPT.v1.json", B + r"\lexical_substrate\STAGING_RECEIPT.v1.json", SP + r"\Rom\rom_stage_report.json"):
    L = list(walk(json.loads(rt(f))))
    print("#####", f[-45:], len(L), "leaves")
    n = 0
    for p, v in L:
        s = str(v)
        if re.fullmatch(r"[0-9a-f]{40,64}|\d+|True|False|None", s): continue
        if "stage_report" in f and not re.search(r"file|path|text|source|witness|sbl|rp|apparat|app\b|note|doxol|16[.:]2[5-7]", p + s, re.I): continue
        print(p[-70:], "=", s[:260]); n += 1
        if n > 75: print("..cut"); break
for w in ("W5", "W9"):
    t = rt(SP + r"\Rom\writer_lanes\BRIEF_%s.md" % w).split("\n")
    print("#####", w, len(t))
    for i, l in enumerate(t, 1):
        if re.match(r"^\|", l): print(i, l[:150])
        elif re.search(r"apparat|not staged|unstaged|doxolog|FORBIDDEN|16:2[5-7]", l, re.I): print(i, "TXT", l[:330])
t = rt(SP + r"\Rom\tools\TOOLKIT.md").split("\n")
print("##### TOOLKIT")
for i, l in enumerate(t, 1):
    if (30 <= i <= 80 or 250 <= i <= 270) and re.search(r"apparat|staged|sbl|doxolog|Swete|OSHB|lexic", l, re.I): print(i, l[:300])
