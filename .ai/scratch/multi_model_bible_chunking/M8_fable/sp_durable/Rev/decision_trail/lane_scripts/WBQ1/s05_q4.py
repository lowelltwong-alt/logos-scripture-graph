import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1\work"
def load(fn):
    d = {}
    for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
inv = json.load(open(SP + "\\rev_device_inventory.json", encoding="utf-8"))
pm = json.load(open(SP + "\\pmarks_Rev.json", encoding="utf-8"))
print("inv top:", {k: type(v).__name__ for k, v in inv.items()} if isinstance(inv, dict) else type(inv))
hits = {}
def walk(o, path, fam):
    if isinstance(o, dict):
        f = fam
        for k in ("family", "name", "id", "key"):
            if isinstance(o.get(k), str) and o[k].isupper():
                f = o[k]
        for k, v in o.items():
            walk(v, path + "/" + k, k if (k.isupper() and len(k) > 3) else f)
    elif isinstance(o, list):
        for v in o:
            walk(v, path, fam)
    elif isinstance(o, str):
        for m in re.findall(r"Rev\.\d+\.\d+", o):
            hits.setdefault(fam, set()).add((m, path.split("/")[-1]))
walk(inv, "", None)
def vs(fam, leaf=None):
    s = sorted({m for m, lf in hits.get(fam, ()) if leaf is None or lf == leaf},
               key=lambda x: tuple(int(t) for t in x.split(".")[1:]))
    return " ".join(x.replace("Rev.", "") for x in s)
print("families:", len(hits), "leaf names for THEOPHANY_CATALOGUE:", sorted({lf for _, lf in hits.get("THEOPHANY_CATALOGUE", ())}))
print("THEOPHANY_CATALOGUE:", vs("THEOPHANY_CATALOGUE"))
print("SIGN_OPHTHE:", vs("SIGN_OPHTHE"))
print("families naming 11:19:", sorted(str(f) for f, s in hits.items() if any(m == "Rev.11.19" for m, _ in s)))
print("families naming 15:5:", sorted(str(f) for f, s in hits.items() if any(m == "Rev.15.5" for m, _ in s)))
print("families naming 4:9, 5:11:", sorted(str(f) for f, s in hits.items() if any(m == "Rev.4.9" for m, _ in s)),
      sorted(str(f) for f, s in hits.items() if any(m == "Rev.5.11" for m, _ in s)))
st = pm["rp_paragraph_starts"]
print("pilcrow at:", {v: ("Rev." + v) in st for v in ("11.14", "11.15", "11.19", "12.1", "12.3", "12.7", "8.5", "8.6", "16.17", "16.18", "15.1", "15.2", "15.5")})
print("midverse keys:", sorted(pm["rp_paragraph_midverse"].keys()) if isinstance(pm["rp_paragraph_midverse"], dict) else pm["rp_paragraph_midverse"])
verb = RP["Rev.12.1"].split()[3]
print("verb copied from rp 12:1 word 3:", verb)
for nm, d in (("rp", RP), ("sbl", SBL)):
    print(nm, "verses with that form as a word:", " ".join(k.replace("Rev.", "") for k in d if verb in re.split(r"[\s,.;·]+", d[k])))
place = " ".join(RP["Rev.12.1"].split()[4:7])
print("place phrase copied from rp 12:1 words 4-6:", place, "| in 11:19:", place.rstrip(",") in RP["Rev.11.19"], "12:3:", place.rstrip(",") in RP["Rev.12.3"])
print("rp 11.19:", RP["Rev.11.19"])
print("sbl 11.19:", SBL["Rev.11.19"])
print("rp 8.5 tail:", RP["Rev.8.5"][-75:])
print("rp 16.17:", RP["Rev.16.17"][:60], "... 16.18 head:", RP["Rev.16.18"][:60])
print("rp 15.5:", RP["Rev.15.5"][:40])
stem = RP["Rev.12.13"].split()[4][:4]
for nm, d in (("rp", RP), ("sbl", SBL)):
    print(nm, "ch13 verses with stem", stem, ":", " ".join(k.replace("Rev.", "") for k in d if k.startswith("Rev.13.") and stem in d[k]))
q2 = " ".join(RP["Rev.13.2"].split()[-12:-7]); q4 = " ".join(RP["Rev.13.4"].split()[0:4])
print("q13.2:", q2, "| in rp:", q2 in RP["Rev.13.2"], "in sbl:", q2 in SBL["Rev.13.2"])
print("q13.4:", q4, "| in rp:", q4 in RP["Rev.13.4"], "in sbl:", q4 in SBL["Rev.13.4"])
