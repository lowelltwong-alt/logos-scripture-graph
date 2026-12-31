import json, re
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
words, lem = {}, {}
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    next(f)
    for l in f:
        o = json.loads(l)
        (words if "id" in o else lem)[o.get("id", o.get("key"))] = o
for ref, want in (("11.9", "ἡμέρας τρεῖς ἥμισυ καὶ"), ("10.11", "ἐπὶ λαοῖς"), ("10.9", "πικρανεῖ"), ("11.13", "λοιποὶ"), ("11.3", "μου δώσω"), ("9.20", "μετενόησαν οὐ")):
    for w in ("rp", "sbl"):
        i = 0
        while "%s:Rev.%s:%d" % (w, ref, i) in words:
            o = words["%s:Rev.%s:%d" % (w, ref, i)]
            t = o["token"].strip("⸀⸁⸂⸃,.·")
            if t in want.split():
                print(o["id"], o["token"], o["parse_code"]["value"], o["lexeme_keys"], o.get("contested_keys"), "strongs tier", o["strongs"]["tier"])
            i += 1
t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", lem["G1909"]["lexicon"]["abbott_smith"][0]["text"]))
i = t.find("dat.", 60)
for m in re.finditer(r"dat\., ", t):
    print("DAT", t[m.start():m.start() + 420]); break
print([t[max(0, m.start() - 60):m.end() + 40] for m in re.finditer(r"\bover\b", t)][:5])
for k in ("G2255", "G4087", "G3062", "G0928", "G0091", "G5613"):
    o = lem.get(k)
    if o:
        for lx in ("abbott_smith",):
            for e in o["lexicon"][lx]:
                print(k, o["headwords"]["value"], lx, e["tier"], e["key"], re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", e["text"]))[:230])
    else:
        print(k, "NOT IN EXTRACT")
