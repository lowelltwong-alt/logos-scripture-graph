import json, os, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def P(rel): return os.path.join(SP, rel)
spec = importlib.util.spec_from_file_location("rev_lib", P(r"Rev\tools\rev_lib.py"))
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = sys.modules["greek_lib"].skeleton
words = {}; lem = {}
with open(P(r"Rev\review\extracts\W6_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, l in enumerate(f):
        if i == 0: continue
        o = json.loads(l)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
WANT = [("rp","Rev.12.2","τεκεῖν"),("rp","Rev.12.5","ἔτεκεν"),("rp","Rev.12.6","ἔφυγεν"),("rp","Rev.12.5","ἡρπάσθη"),("rp","Rev.12.9","ὄφις"),("rp","Rev.12.14","ὄφεως"),("rp","Rev.12.15","ὄφις"),
 ("rp","Rev.12.12","ὑμᾶς"),("sbl","Rev.12.12","ὑμᾶς"),("rp","Rev.12.12","Οὐαὶ"),("rp","Rev.12.12","οὐρανοὶ"),("sbl","Rev.12.12","οὐρανοὶ"),("rp","Rev.13.10","Ὧδέ"),("rp","Rev.13.18","Ὧδε"),("rp","Rev.12.1","σημεῖον"),("rp","Rev.12.3","σημεῖον"),
 ("rp","Rev.12.7","πόλεμος"),("rp","Rev.13.2","αὐτοῦ"),("sbl","Rev.13.2","αὐτοῦ"),("rp","Rev.13.11","ὅμοια"),("sbl","Rev.13.11","ὅμοια"),("sbl","Rev.12.3","ἰδοὺ"),("rp","Rev.12.3","ἰδού"),("rp","Rev.13.9","ἀκουσάτω"),
 ("rp","Rev.13.2","ἔδωκεν"),("rp","Rev.13.2","δράκων"),("rp","Rev.11.16","προσεκύνησαν"),("rp","Rev.11.17","Εὐχαριστοῦμέν"),("rp","Rev.12.17","ὠργίσθη"),("rp","Rev.13.4","προσεκύνησαν"),("rp","Rev.12.10","λέγουσαν"),("rp","Rev.13.12","πρώτου")]
for wit, ref, tok in WANT:
    for o in words.values():
        if o["witness"] == wit and o["ref"] == ref and skel(o["token"]) == skel(tok):
            pd = o.get("parse_decoded", {})
            print(o["id"], o["token"], o["strongs"].get("value"), o["strongs"].get("tier"), "|", o["parse_code"].get("value"), o["parse_code"].get("tier"), "|", json.dumps(pd.get("value"), ensure_ascii=False), pd.get("tier"), pd.get("src"), "|", o["lemma"].get("value"), o["lemma"].get("tier"), o["lemma"].get("src"), "| twin", (o.get("twin") or {}).get("value"), o.get("contested_keys") or "")
for key in ("G1442", "G5088", "G3708", "G1377", "G5602", "G4592", "G5343", "G0726", "G1699", "G2476", "G3789", "G1325"):
    o = lem.get(key)
    if not o: print("NO LEMMA ROW", key); continue
    lx = o["lexicon"]
    print("LEMMA", key, o["headwords"])
    for name in ("tbesg", "abbott_smith", "lsj"):
        for e in lx.get(name, [])[:2]:
            print("   ", name, {k: (v if not isinstance(v, str) or len(v) < 160 else v[:160] + "...") for k, v in e.items() if not isinstance(v, (list, dict))}, "| nested:", [k for k, v in e.items() if isinstance(v, (list, dict))])
            for k, v in e.items():
                if isinstance(v, dict): print("       ", k, json.dumps(v, ensure_ascii=False)[:260])
