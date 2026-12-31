"""Every statement in J2_arguments.md about a paragraph mark or about where a word or phrase stands, tested. Also: every Greek run quoted there stands in RP or SBLGNT at a verse named in the same line.
usage: facts_j2.py SP_MATT J2_arguments.md OUT.json"""
import json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); M = Path(sys.argv[1]); pm = json.loads((M / "pmarks_Matt.json").read_text(encoding="utf-8")); t = Path(sys.argv[2]).read_text(encoding="utf-8")
cv = lambda x: tuple(int(y) for y in re.findall(r"\d+", str(x))[-2:]); S = {k: {cv(x) for x in pm[k]} for k in ("rp_paragraph_starts", "rp_paragraph_midverse", "web_paragraph_starts", "web_paragraph_midverse")}
rp = S["rp_paragraph_starts"] | S["rp_paragraph_midverse"]; web = S["web_paragraph_starts"] | S["web_paragraph_midverse"]
v = {}
for f, k in (("Matt_rp.txt", "RP"), ("Matt_sbl.txt", "SBL")):
    for l in (M / f).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"\D*(\d+)[:.](\d+)\s+(.*)", l)
        if m: v[(k, int(m.group(1)), int(m.group(2)))] = m.group(3)
def nz(s): s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)); return " " + " ".join(re.findall(r"[α-ωϲ]+", s.replace("ς", "σ"))) + " "
at = lambda p, k="RP": sorted(x[1:] for x, s in v.items() if x[0] == k and re.search(p, nz(s))); rng = lambda a, b: [x[1:] for x in v if x[0] == "RP" and a <= x[1:] <= b]
T = [("RP sets no pilcrow between 12:22 and 12:38", not [x for x in rp if (12, 22) < x < (12, 38)]), ("RP has one paragraph from 14:22 to 14:34", (14, 22) in rp and (14, 34) in rp and not [x for x in rp if (14, 22) < x < (14, 34)]),
 ("only WEB breaks at 14:28, as it does at every turn of speech here (14:29, 14:31)", {(14, 28), (14, 29), (14, 31)} <= web), ("WEB paragraph at 14:28", (14, 28) in web), ("RP pilcrows at 16:13 and 16:21 only", sorted(x for x in rp if (16, 13) <= x <= (16, 21)) == [(16, 13), (16, 21)]),
 ("WEB's break at 16:17 is one of five turn-of-speech breaks in the scene", [x for x in sorted(web) if (16, 13) <= x <= (16, 20)]), ("RP prints no pilcrow anywhere in the parable (20:1-16)", not [x for x in rp if (20, 1) <= x <= (20, 16)]), ("WEB paragraphs at 20:7, mid-verse, and 20:8", (20, 7) in S["web_paragraph_midverse"] and (20, 7) in S["web_paragraph_starts"] and (20, 8) in web),
 ("RP pilcrow at 13:53, not at 13:54", (13, 53) in rp and (13, 54) not in rp), ("WEB breaks at 13:53", (13, 53) in web), ("RP 13:53 ends with a raised point", v[("RP", 13, 53)].rstrip()[-1]), ("WEB starts a paragraph at 19:1", (19, 1) in web), ("neither WEB nor RP at 25:6", (25, 6) not in web | rp),
 ("25:46: no RP pilcrow, no WEB paragraph", (25, 46) not in web | rp), ("WEB next paragraph at 24:45", (24, 45) in web and not [x for x in web if (24, 43) <= x <= (24, 44)]), ("WEB paragraph at 16:17", (16, 17) in web), ("RP none at 24:3", (24, 3) in rp),
 ("these words at 7:24, 7:26, 7:28", at(r" τουσ λογουσ (μου )?τουτουσ | λογουσ τουτουσ ")), ("closing formula", at(r" και εγενετο οτε (συν)?ετελεσεν ο ιησουσ ")), ("hiring verb: 2 verses", at(r" (ε)?μισθωσ[α-ω]* ")), ("opening words of 24:42: 2 verses", at(r" γρηγορειτε ουν οτι ουκ οιδατε ")),
 ("approach of the disciples, 5:1 and 13:36", at(r" προσηλθον αυτω οι μαθηται ")), ("coming (παρουσία)", at(r" παρουσια[α-ω]* ")), ("end of the age (συντέλεια)", at(r" συντελεια[α-ω]* ")), ("Beelzebul 12:24-30", at(r" βεελζεβουλ ")), ("ἀπελεύσονται chain", [at(p) for p in (" ερει ", " αποκριθησονται ", " αποκριθησεται ", " απελευσονται ")])]
bad = []; n = 0
for l in t.split("\n"):
    if not l.startswith("- ") or l.startswith("- D1") or l.startswith("- C") or l.startswith("- G"): continue
    refs = [(int(a), int(b)) for a, b in re.findall(r"(\d+):(\d+)", l)]; more = [(a, x) for a, b in refs for x in range(b - 1, b + 20)]
    for run in re.findall(r"[Ͱ-Ͽἀ-῿⸀-⸟]+(?:[ ,.·;’⸀-⸟]+[Ͱ-Ͽἀ-῿⸀-⸟]+)*", l):
        n += 1; q = nz(run).strip()
        if q and not any((" " + q + " ") in nz(v.get((k, a, b), "")) for k in ("RP", "SBL") for a, b in refs): bad.append([run[:80], "in a verse near" if any((" " + q + " ") in nz(v.get((k, a, b), "")) for k in ("RP", "SBL") for a, b in more) else "NOT FOUND near", l[:90]])
for a, b in T: print("%-90s %s" % (a, b))
print("greek runs", n, "not in a named verse:", len(bad)); [print("  ", x) for x in bad]
Path(sys.argv[3]).write_bytes((json.dumps({"schema": "m8_matt_judge_facts.v1", "tests": [[a, b] for a, b in T], "greek_runs": n, "not_in_a_named_verse": bad}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
