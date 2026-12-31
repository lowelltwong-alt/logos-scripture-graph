import re, unicodedata
def bare(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)).replace("ς", "σ")
B = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
for name, rx in (("gather verb", r"συναγαγ|συνηγ|συναχθ"), ("abyss", r"αβυσσ"), ("lake", r"λιμν"), ("thousand years", r"χιλια ετη"), ("harlot", r"πορν(?:η|αι|ασ|ων|εια|ευ)"), ("seated", r"καθη(?:μ|ται|σ)|εκαθισ|καθισ"), ("beast in 20:11-15", r"θηριον|θηριου"), ("sharp sword from mouth", r"ρομφαια"), ("birds", r"ορνε")):
    out = {}
    for w in ("rp", "sbl"):
        out[w] = [l.split("\t")[0][4:].replace(".", ":") for l in open(B + "/Rev_%s.txt" % w, encoding="utf-8") if re.search(rx, bare(l))]
    print(name, len(out["rp"]), out["rp"] if len(out["rp"]) < 40 else out["rp"][:40], "| SBLGNT", "same" if out["rp"] == out["sbl"] else [x for x in set(out["rp"]) ^ set(out["sbl"])])
