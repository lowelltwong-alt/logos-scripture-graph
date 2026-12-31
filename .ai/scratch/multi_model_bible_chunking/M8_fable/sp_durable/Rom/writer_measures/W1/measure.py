import sys, json, re
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom")
sys.path.insert(0, str(BK/"tools"))
import rom_lib as R
w = R.load_witnesses(); rp = w["rp"]
order = [(1,v) for v in range(1,33)] + [(2,v) for v in range(1,18)]
out = {}
def hits(pred):
    return ["%d:%d"%x for x in order if any(pred(t) for t in R.skeleton(rp[x]).split())]
out["second_sing_pronoun_tokens"] = {"%d:%d"%x: [t for t in R.skeleton(rp[x]).split() if t in ("συ","σε","σου","σοι","σεαυτον","σεαυτω","σεαυτου")] for x in order}
out["second_sing_pronoun_tokens"] = {k:v for k,v in out["second_sing_pronoun_tokens"].items() if v}
out["nom_stem"] = hits(lambda t: t.startswith("νομ") or t.startswith("ανομ"))
out["paredoken"] = hits(lambda t: t == "παρεδωκεν")
out["apokalyptetai"] = hits(lambda t: t == "αποκαλυπτεται")
out["euangel_stem"] = hits(lambda t: t.startswith("ευαγγελ"))
out["anapologet_stem"] = hits(lambda t: t.startswith("αναπολογητ"))
out["allaxan_stem"] = hits(lambda t: t.endswith("ηλλαξαν"))
out["ioudai_stem"] = hits(lambda t: t.startswith("ιουδαι"))
out["hellen_stem"] = hits(lambda t: t.startswith("ελλην"))
out["krin_stem"] = hits(lambda t: t.startswith("κριν") or t.startswith("κρινε") or t.startswith("κρι") and t[:4] in ("κριμ","κρισ","κριν"))
out["orge_stem"] = hits(lambda t: t.startswith("οργ"))
out["hemera"] = hits(lambda t: t.startswith("ημερ"))
out["first_person_sing"] = {"%d:%d"%x: [t for t in R.skeleton(rp[x]).split() if t in ("μου","μοι","με","εγω","εμου","εμοι","εμε")] for x in order}
out["first_person_sing"] = {k:v for k,v in out["first_person_sing"].items() if v}
out["dikaio_stem"] = hits(lambda t: t.startswith("δικαι"))
out["pist_stem"] = hits(lambda t: t.startswith("πιστ"))
out["question_mark_rp"] = ["%d:%d"%x for x in order if ";" in rp[x] or "\u037e" in rp[x]]
print(json.dumps(out, ensure_ascii=False, indent=0))
