# Phrase sweeps behind the W09 rows, over both Greek witnesses (skeleton form) and the WEB.  Saves p07_sweeps.json.
# Inputs: Acts_rp.txt, Acts_sbl.txt, Acts_web_clean.txt through acts_lib (exact path below); lex_verses.json for moods.
import json, re, sys
sys.path.insert(0, "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/tools")
import acts_lib as L
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_w/lane_W09/work/"
wit = L.load_witnesses(); rp, sbl, web = wit["rp"], wit["sbl"], wit["web"]
sk = {f: {k: " " + " ".join(L.skeleton(t).split()) + " " for k, t in wit[f].items()} for f in ("rp", "sbl")}
def pat(face, verse, i, j):            # the phrase is taken from the witness itself, never typed
    return " ".join(L.skeleton(" ".join(wit[face][verse].split()[i:j + 1])).split())
def hits(p, head=False):
    return {f: ["%d:%d" % k for k in sorted(sk[f]) if (sk[f][k].startswith(" " + p + " ") if head else " " + p + " " in sk[f][k])] for f in sk}
Q = {
 "we_de_head (20:13 w0-1)": (pat("rp", (20, 13), 0, 1), True),
 "kai nyn idou (20:22 w0-2)": (pat("rp", (20, 22), 0, 2), False),
 "ta nyn (20:32 w1-2)": (pat("rp", (20, 32), 1, 2), False),
 "tauta eipon (20:36 w1-2)": (pat("rp", (20, 36), 1, 2), False),
 "meta de head (20:1 w0-1)": (pat("rp", (20, 1), 0, 1), True),
 "meta de tas hemeras (21:15 w0-3)": (pat("rp", (21, 15), 0, 3), False),
 "ta gonata (20:36 w4-5)": (pat("rp", (20, 36), 4, 5), False),
 "eis to ploion (20:38 w17-19)": (pat("rp", (20, 38), 17, 19), False),
 "hemeras hepta (20:6 w22-23)": (pat("rp", (20, 6), 22, 23), False),
 "hos de head (21:1 w0-1)": (pat("rp", (21, 1), 0, 1), True),
 "hos de egeneto (21:1 w0-2)": (pat("rp", (21, 1), 0, 2), False),
 "te de epaurion head (21:8 w0-2)": (pat("rp", (21, 8), 0, 2), True),
 "te de epiouse head (21:18 w0-2)": (pat("rp", (21, 18), 0, 2), True),
 "te echomene (21:26 w6-7)": (pat("rp", (21, 26), 6, 7), False),
 "me anabainein (21:12 w11-12)": (pat("rp", (21, 12), 11, 12), False),
 "genomenon de hemon (21:17 w0-2)": (pat("rp", (21, 17), 0, 2), False),
 "meta dakryon (20:31 w10-11)": (pat("rp", (20, 31), 10, 11), False),
 "to prosopon mou / autou": (pat("rp", (20, 38), 10, 12), False),
 "tote head (21:26 w0)": (pat("rp", (21, 26), 0, 0), True),
 "miletos forms": (pat("rp", (20, 17), 3, 3), False),
 "miletos acc": (pat("rp", (20, 15), 21, 21), False),
}
out = {n: dict(phrase=p, head=h, hits=hits(p, h)) for n, (p, h) in Q.items()}
stem = L.skeleton(rp[(20, 5)].split()[3]).strip()[:2]
WE = {"rp": {}, "sbl": {}}
for f in ("rp", "sbl"):
    for c in (20, 21):
        for k in sorted(sk[f]):
            if k[0] == c:
                ws = [w for w in sk[f][k].split() if w in {L.skeleton(x).strip() for x in (rp[(20, 5)].split()[3], rp[(20, 6)].split()[0], rp[(21, 10)].split()[2], rp[(21, 16)].split()[8].strip(","))}]
                v1 = [w for w in sk[f][k].split() if w.endswith(pat("rp", (20, 6), 21, 21)[-3:]) and w not in ws]
                if ws or v1: WE[f]["%d:%d" % k] = ws + v1
out["we_words"] = WE
json.dump(out, open(W + "p07_sweeps.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
for n, d in out.items():
    if n == "we_words": print("WE rp", " ".join(d["rp"])); print("WE sbl", " ".join(d["sbl"]))
    else: print(n, "| RP", ",".join(d["hits"]["rp"]), "| SBL", ",".join(d["hits"]["sbl"]) if d["hits"]["sbl"] != d["hits"]["rp"] else "same")
db = json.load(open(W + "lex_verses.json", encoding="utf-8"))
print("imperatives in the saved verse data:")
for v, t in db.items():
    for face in re.split(r"^== ", t, flags=re.M)[1:]:
        for ln in face.splitlines():
            m = re.match(r"\[\d+\] (\S+) \| lemma .*?\| strongs (\S+).*?\| (\S.*?) =(.*)", ln)
            if m and re.search(r"[Ii]mperative|mood=I?mperative", ln): print(face[:3], v, m.group(1), m.group(2), m.group(3))
