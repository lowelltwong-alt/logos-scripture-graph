import json
SPR = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
di = json.load(open(SPR + r"\rev_device_inventory.json", encoding="utf-8"))
csc = di["citation_sweep_constants"]

def flat(x):
    if isinstance(x, (list, tuple)):
        if len(x) == 2 and all(isinstance(y, int) for y in x):
            yield tuple(x)
        else:
            for y in x:
                yield from flat(y)
    elif isinstance(x, str):
        s = x.replace("Rev.", "").replace(":", ".")
        p = s.split(".")
        if len(p) >= 2 and p[0].isdigit() and p[1].isdigit():
            yield (int(p[0]), int(p[1]))

def inr(cv):
    return cv[0] == 1 or cv == (2, 1)

print("CSC keys sample types:", {k: type(v).__name__ for k, v in list(csc.items())[:3]})
for k, v in csc.items():
    pts = list(flat(v))
    h = sorted(set(p for p in pts if inr(p)))
    if h:
        print(k, "->", ["%d:%d" % p for p in h], "| total", len(set(pts)))
for k in ("ALPHA_OMEGA_PAIRS", "PANTOKRATOR_TITLE_PAIRS", "DIVINE_TITLE_HO_ON_PAIRS", "KAGO_IOANNES_PAIRS", "BEATITUDE_PAIRS"):
    if k in csc:
        print("FULL", k, sorted(set("%d:%d" % p for p in flat(csc[k]))))
print("alpha_omega verses_rp:", di["formulae"]["alpha_omega"]["verses_rp"])
print("ego_ioannes verses_rp:", di["formulae"]["ego_ioannes"]["verses_rp"])
# any 'onset_candidate' / 'closing_candidate' labels in the file
s = json.dumps(di, ensure_ascii=False)
import re
for lab in ("onset_candidate", "closing_candidate", "evidence"):
    print(lab, "occurrences:", s.count(lab))
for m in re.finditer(r"[^\"]{0,120}[Bb]eatitude[^\"]{0,160}", s):
    t = m.group(0)
    if "onset" in t or "clos" in t:
        print("BEAT:", t)
print("how_these_are_used:")
for line in di["how_these_are_used"]:
    print(" -", line[:260])
