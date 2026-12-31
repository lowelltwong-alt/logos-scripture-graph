import json, unicodedata, re
S = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W8\work"
want = [("sbl", "Rev.18.4", "Ἐξέλθατε"), ("sbl", "Rev.18.11", "κλαίουσιν"), ("sbl", "Rev.18.11", "πενθοῦσιν"), ("sbl", "Rev.18.24", "αἷμα"),
        ("rp", "Rev.17.18", "εἶδες"), ("rp", "Rev.17.8", "εἶδες"), ("rp", "Rev.17.15", "εἶδες"), ("rp", "Rev.18.23", "φάνῃ"), ("rp", "Rev.18.23", "ἀκουσθῇ"),
        ("rp", "Rev.18.14", "σοῦ"), ("rp", "Rev.18.14", "εὕρῃς"), ("rp", "Rev.18.20", "οὐρανέ"), ("rp", "Rev.19.3", "εἴρηκεν"), ("sbl", "Rev.19.3", "εἴρηκαν"),
        ("rp", "Rev.19.9", "Γράψον"), ("rp", "Rev.19.10", "σου"), ("rp", "Rev.17.12", "εἶδες"), ("rp", "Rev.17.16", "εἶδες"), ("rp", "Rev.17.7", "εἶπέν"),
        ("rp", "Rev.19.5", "ἐξῆλθεν"), ("rp", "Rev.18.21", "ἦρεν"), ("rp", "Rev.18.24", "εὑρέθη"), ("rp", "Rev.17.14", "νικήσει")]
STRIP = re.compile(r"[\s,.;·:’'\u2E00-\u2E0F]")
def norm(t): return STRIP.sub("", unicodedata.normalize("NFC", t))
words = {}
f = open(S + r"\review\extracts\W8_word_study.v1.jsonl", encoding="utf-8"); f.readline()
for line in f:
    o = json.loads(line)
    if "id" in o: words[o["id"]] = o
res = []
for w, ref, tok in want:
    for o in words.values():
        if o["witness"] == w and o["ref"] == ref and norm(o["token"]) == norm(tok):
            tw = words.get((o.get("twin") or {}).get("value") or "")
            def s(x):
                if not x: return None
                return {"id": x["id"], "token": x["token"], "parse": (x.get("parse_code") or {}).get("value"), "dec": (x.get("parse_decoded") or {}).get("value"),
                        "tier": (x.get("parse_code") or {}).get("tier"), "src": (x.get("parse_code") or {}).get("src"), "dsrc": (x.get("parse_decoded") or {}).get("src"),
                        "lemma": (x.get("lemma") or {}).get("value"), "lsrc": (x.get("lemma") or {}).get("src")}
            res.append({"w": s(o), "twin": s(tw)})
json.dump(res, open(W + r"\lookup2_out.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
for r in res:
    a = r["w"]; b = r["twin"]
    dv = {k: v for k, v in (a["dec"] or {}).items() if k != "part_of_speech"}
    print(a["id"], a["token"], a["parse"], json.dumps(dv, ensure_ascii=False), a["src"], a["dsrc"], a["lemma"], "| TWIN", (b or {}).get("id"), (b or {}).get("parse"))
