import sys, re
W = sys.argv[1]
def occ(g):
    for l in open(f"{W}/lem2_{g}.txt", encoding="utf-8"):
        if l.startswith("rp occurrences in Heb"): return re.findall(r"Heb\.(\d+\.\d+)", l)
def key(v): a, b = v.split("."); return int(a), int(b)
def at(g, *vs): o = occ(g); return all(v in o for v in vs)
def only(g, *vs): return sorted(occ(g), key=key) == sorted(vs, key=key)
def zero(g, a, b): return not [v for v in occ(g) if key(a) <= key(v) <= key(b)]
T = {
 "G4413 8:13,9:1": at("G4413","8.13","9.1"), "G2680 9:2,9:6": at("G2680","9.2","9.6"),
 "G1345 twice": only("G1345","9.1","9.10"), "G4633 9:8,9:11": at("G4633","9.8","9.11"),
 "G4893 9:9,9:14,10:2": at("G4893","9.9","9.14","10.2"), "G4561 9:10,9:13": at("G4561","9.10","9.13"),
 "G5048 9:9,10:1,10:14": at("G5048","9.9","10.1","10.14"),
 "G5547 9:11,9:14, next 9:24": at("G5547","9.11","9.14","9.24") and zero("G5547","9.15","9.23"),
 "G1242 zero 9:5-9:14": zero("G1242","9.5","9.14"), "G1242 9:15-17,20": at("G1242","9.15","9.16","9.17","9.20") and zero("G1242","9.18","9.19"),
 "G0129 9:18-22": at("G0129","9.18","9.19","9.20","9.21","9.22"), "G2511 9:22,9:23": at("G2511","9.22","9.23"),
 "G0859 twice": only("G0859","9.22","10.18"), "G5499 twice": only("G5499","9.11","9.24"),
 "G0530": at("G0530","9.26","9.27","9.28","10.2"), "G1763 9:25,10:1,10:3": at("G1763","9.25","10.1","10.3"),
 "G1525 in 9:11-28": [v for v in occ("G1525") if key("9.11") <= key(v) <= key("9.28")],
 "G2307 10:7,9,10": at("G2307","10.7","10.9","10.10"), "G4983 10:5,10": at("G4983","10.5","10.10"),
 "G2178": only("G2178","7.27","9.12","10.10"), "G4376": only("G4376","10.5","10.8","10.10","10.14","10.18"),
 "G1336": only("G1336","7.3","10.1","10.12","10.14")}
for k, v in T.items(): print(k, "->", v)
print([l.strip()[:90] for l in open(f"{W}/lem2_G1336.txt", encoding="utf-8") if l.startswith("NT set A")])
