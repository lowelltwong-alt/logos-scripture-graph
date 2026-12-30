import hashlib, re, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\words"
brief = open(SP + r"\Mark\review\BRIEF_FIX.md", encoding="utf-8").read()
bad = 0; n = 0
for m in re.finditer(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|$", brief, re.M):
    p, d = m.groups()
    path = p.replace("SP", SP, 1) if p.startswith("SP") else W + "\\" + p
    b = open(path, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    n += 1
    if h != d:
        bad += 1
        print("MISMATCH", p, h)
    else:
        print("ok", p, len(b), b.count(b"\r"))
print(n, "checked", bad, "bad")
