"""W1 measurement (lane heb_writer_W1_a1#e1): stem sweeps on the RP and SBLGNT skeleton over 1:1-3:3, and a word-indexed
listing of RP (and SBLGNT where needed) for splicing. Reads pinned witnesses through heb_lib; writes only into this dir."""
import json, sys, re
from pathlib import Path
sys.dont_write_bytecode = True
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
OUT = Path(__file__).resolve().parent
import importlib.util
spec = importlib.util.spec_from_file_location("heb_lib", SPH / "tools" / "heb_lib.py")
hl = importlib.util.module_from_spec(spec); sys.modules["heb_lib"] = hl; spec.loader.exec_module(hl)
W = hl.load_witnesses()
VS = [(1, v) for v in range(1, 15)] + [(2, v) for v in range(1, 19)] + [(3, v) for v in range(1, 4)]

STEMS = {  # skeleton prefixes (accentless, lower-case, final sigma folded)
    "angel aggel-": ["αγγελ"],
    "inherit kleronom-": ["κληρονομ", "κεκληρονομ"],
    "speak lal-": ["λαλ", "ελαλ"],
    "salvation soteri-": ["σωτηρι"],
    "subject hypotass-/hypetax-": ["υποτασ", "υποταξ", "υπεταξ", "ανυποτακτ", "υποτεταγ"],
    "glory dox-": ["δοξ"],
    "suffer path-/pepon-": ["παθ", "πεπονθ"],
    "brother adelph-": ["αδελφ"],
    "children paidi-": ["παιδι"],
    "death thanat-": ["θανατ"],
    "high priest archiere-": ["αρχιερε"],
    "faithful pist-": ["πιστ"],
    "tempt peira-/peiras-": ["πειρα"],
    "son hui-": ["υιο", "υιω", "υιον", "υιοι", "υιου"],
    "world oikoumen-": ["οικουμεν"],
    "see horo-/blep-": ["ορωμεν", "βλεπομεν"],
    "help boeth-/epilamban-": ["βοηθ", "επιλαμβαν"],
    "right hand dexi-": ["δεξι"],
    "again palin": ["παλιν"],
    "heard akou-": ["ακου", "ακουσθ"],
    "word logos": ["λογος", "λογου", "λογον"],
    "sanctify hagiaz-": ["αγιαζ"],
    "spirits pneumat-": ["πνευματ"],
    "minister leitourg-": ["λειτουργ"],
    "worship proskyn-": ["προσκυν"],
    "throne/sceptre": ["θρονο", "ραβδο"],
    "lower elatto-": ["ηλαττ", "ελαττ"],
    "crowned stephano-": ["εστεφαν"],
    "better kreitt-": ["κρειττ"],
}
def sk_words(t):
    return hl.skeleton(t).split()
meas = {}
for name, pres in STEMS.items():
    for wit in ("rp", "sbl"):
        hits = []
        for k in VS:
            ws = sk_words(W[wit][k])
            n = sum(1 for w in ws if any(w.startswith(p) for p in pres))
            if n:
                hits.append("%d:%d" % k + ("x%d" % n if n > 1 else ""))
        meas.setdefault(name, {})[wit] = hits
# opening words "ou gar" at 2:5 and 2:16; "kai palin" sites
op = {}
for k in VS:
    op["%d:%d" % k] = " ".join(sk_words(W["rp"][k])[:3])
# question marks (U+003B) per verse in RP, as edition punctuation, recorded only
qm = {"%d:%d" % k: W["rp"][k].count(";") for k in VS if ";" in W["rp"][k]}
(OUT / "s_measure_w1.json").write_text(json.dumps({"producer": "s_measure_w1.py (heb_writer_W1_a1#e1)", "range": "1:1-3:3",
    "method": "heb_lib.skeleton word tokens; a word counts when it starts with a listed skeleton prefix",
    "stems": meas, "rp_first_three_skeleton_words": op, "rp_greek_question_marks": qm}, ensure_ascii=False, indent=1),
    encoding="utf-8", newline="\n")
# word-indexed listing
lines = []
for k in VS[:33]:
    lines.append("RP %d:%d  " % k + " ".join("%d=%s" % (i, w) for i, w in enumerate(W["rp"][k].split(" "))))
for k in [(1, 1), (1, 2), (1, 3), (1, 8), (1, 12), (2, 1), (2, 7), (2, 8), (2, 9), (2, 14)]:
    lines.append("SBL %d:%d  " % k + " ".join("%d=%s" % (i, w) for i, w in enumerate(W["sbl"][k].split(" "))))
(OUT / "s_words.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("ok")
