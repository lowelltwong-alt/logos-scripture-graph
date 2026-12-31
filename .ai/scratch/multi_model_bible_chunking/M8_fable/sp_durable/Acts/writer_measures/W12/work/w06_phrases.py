# Phrase sweeps over the skeletons of Acts_rp.txt and Acts_sbl.txt (accents, capitals, signs set aside), every case form.
import sys, json, re
from pathlib import Path
SP = Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable")
OUT = Path("C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_w/lane_W12/work")
sys.path.insert(0, str(SP / "Acts/tools"))
import acts_lib as A
w = A.load_witnesses()
S = lambda t: A.skeleton(t)
# each pattern is a regex over skeleton text; Greek below is a search key only and never enters a row
P = {
 "kingdom_of_god": r"\bβασιλει\w* (?:του )?θεου\b",
 "to_italy": r"\bεισ (?:την )?ιταλιαν\b",
 "to_rome": r"\bεισ (?:την )?ρωμην\b",
 "we_came_to_rome": r"\bεισ (?:την )?ρωμην \w*ηλθ\w+\b|\b\w*ηλθομεν εισ (?:την )?ρωμην\b",
 "days_three": r"\bημερασ τρεισ\b|\bτρεισ ημερασ\b",
 "months_three": r"\bμηνασ τρεισ\b|\bτρεισ μηνασ\b",
 "ote_de": r"\bοτε δε\b",
 "ws_de": r"\bωσ δε\b",
 "egeneto_de": r"\bεγενετο δε\b",
 "de_day_egeneto": r"\bημερα\w* (?:\w+ )?(?:εγεν|γιν|γεν)\w+",
 "ekpesein_verb": r"\bεκπεσ\w+",
 "run_aground_syrtis": r"\bφοβουμενοι τε μη\w*",
 "spoken_these": r"\b(?:και )?ταυτα (?:\w+ )?ειπ\w+",
 "centurion_dat": r"\bεκατονταρχ\w+",
 "souls": r"\bψυχ\w+",
 "ship_alex": r"\bαλεξανδριν\w+",
 "without_food": r"\bασιτ\w+",
 "about_jesus": r"\bπερι του (?:κυριου )?ιησου\b",
 "took_courage": r"\bθαρσ\w+",
 "neesos": r"\bνησ\w+",
 "metadetauta": r"\bμετα (?:δε )?(?:\w+ )?(?:ημερασ|μηνασ)\b",
 "two_years": r"\bδιετι\w+",
 "in_the_hand": r"\bχειρ\w+",
}
out = {}
for k, p in P.items():
    out[k] = {f: ["%d:%d" % v for v in sorted(w[f]) if re.search(p, S(w[f][v]))] for f in ("rp", "sbl")}
    n = {f: sum(len(re.findall(p, S(t))) for t in w[f].values()) for f in ("rp", "sbl")}
    a, b = out[k]["rp"], out[k]["sbl"]
    print(k, n, "RP", " ".join(a) if len(a) < 30 else len(a), "| SBL same" if a == b else "| SBL only %s / RP only %s" % ([x for x in b if x not in a], [x for x in a if x not in b]))
(OUT / "phrases.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
