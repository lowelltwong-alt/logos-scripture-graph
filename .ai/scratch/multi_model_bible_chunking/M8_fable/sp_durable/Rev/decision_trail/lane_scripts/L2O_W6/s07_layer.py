import json, re, unicodedata
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W6_word_study.v1.jsonl"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6\work"
words, lem = {}, {}
for i, l in enumerate(open(P, encoding="utf-8")):
    r = json.loads(l)
    if i == 0: continue
    if "id" in r: words[r["id"]] = r
    else: lem[r["key"]] = r
def line(i):
    r = words[i]
    d = r["parse_decoded"]
    dv = d.get("value")
    ds = d.get("summary") or (" ".join(f"{k}={v}" for k, v in dv.items()) if isinstance(dv, dict) else str(dv))
    return f"{i} {r['token']} | {','.join(r['strongs'].get('value') or ['-'])}({r['strongs']['tier'][:3]}) | {r['parse_code']['value']} [{r['parse_code']['tier'][:3]}] | {ds} | lemma {r['lemma'].get('value')} | twin {(r.get('twin') or {}).get('value')}" + (f" | ALT {json.dumps(r['parse_alternatives'], ensure_ascii=False)[:200]}" if r.get("parse_alternatives") else "")
def verse(ref, w="rp"): return [i for i in words if i.startswith(f"{w}:Rev.{ref}:")]
want = {"11.15": "ἕβδομος", "11.17": "Εὐχαριστοῦμέν", "11.19": "ἠνοίγη ναὸς ὤφθη", "12.1": "μέγα ὤφθη γυνὴ", "12.2": "βασανιζομένη τεκεῖν", "12.3": "ὤφθη ἄλλο", "12.4": "δράκων ἕστηκεν ἐνώπιον", "12.5": "ἔτεκεν ἡρπάσθη", "12.6": "ἔφυγεν ἡμέρας", "12.7": "δράκων ἐπολέμησεν", "12.8": "ἴσχυσεν εὑρέθη αὐτῷ", "12.9": "ἐβλήθη ὄφις", "12.10": "ὅτι ἐβλήθη", "12.12": "εὐφραίνεσθε οὐρανοὶ Οὐαὶ γῇ θαλάσσῃ", "12.13": "εἶδεν δράκων ἐβλήθη ἐδίωξεν", "12.14": "καιρόν ὄφεως", "12.15": "ὄφις", "12.17": "ὠργίσθη ἀπῆλθεν", "13.1": "ἐστάθην εἶδον", "13.2": "ἔδωκεν αὐτῷ δράκων", "13.4": "προσεκύνησαν δυνατὸς πολεμῆσαι τίς Τίς", "13.5": "ἐδόθη αὐτῷ πόλεμον ποιῆσαι ἐξουσία μῆνας", "13.6": "ἤνοιξεν", "13.7": "ἐδόθη αὐτῷ πόλεμον", "13.8": "προσκυνήσουσιν ὧν κατοικοῦντες", "13.10": "ὑπομονὴ", "13.12": "ποιεῖ πρώτου θηρίου ἐνώπιον αὐτοῦ ἐποίει", "13.13": "ποιεῖ", "13.14": "πλανᾷ ἐμοὺς ἐδόθη", "13.15": "ἐδόθη αὐτῷ λαλήσῃ εἰκὼν ποιήσῃ", "13.16": "ποιεῖ χαράγματα", "13.18": "ἑξακόσια"}
def norm(s): return unicodedata.normalize("NFC", re.sub(r"[^\w\u0300-\u036f]", "", s))
for ref, toks in want.items():
    for t in toks.split():
        hit = [i for i in verse(ref) if norm(words[i]["token"]) == norm(t)]
        if not hit: print("NOHIT", ref, t)
        for i in hit:
            print(line(i))
            tw = (words[i].get("twin") or {}).get("value")
            if tw and tw in words: print("      ", line(tw))
print("--- SBL-only tokens")
for ref, t in (("11.19", "σεισμὸς"), ("12.8", "αὐτῶν"), ("12.12", "γῆν"), ("12.12", "θάλασσαν"), ("12.18", "ἐστάθη"), ("13.4", "δύναται"), ("13.5", "ἐξουσία"), ("13.8", "οὗ"), ("13.8", "αὐτοῦ"), ("13.18", "ἑξακόσιοι")):
    for i in verse(ref, "sbl"):
        if norm(words[i]["token"]) == norm(t): print(line(i))
print("--- twin pairs, identical form, decoded case/gender/number/person differ")
CODE = {"C": {"nominative": "N", "genitive": "G", "dative": "D", "accusative": "A", "vocative": "V"}}
def feats(r):
    dv = r["parse_decoded"].get("value")
    if not isinstance(dv, dict): return None
    return {k: str(v).lower() for k, v in dv.items() if k in ("case", "gender", "number", "person", "mood")}
n = 0
for i, r in words.items():
    if r["witness"] != "rp": continue
    tw = (r.get("twin") or {}).get("value")
    if not tw or tw not in words: continue
    a, b = feats(r), feats(words[tw])
    if a is None or b is None: print("  no decode", line(i)[:140]); continue
    diff = {k: (a[k], b[k]) for k in set(a) & set(b) if a[k] != b[k]}
    if diff:
        n += 1; print("  ", i, r["token"], words[tw]["token"], r["parse_code"]["value"], words[tw]["parse_code"]["value"], diff)
print("pairs differing", n)
print("AS unnumbered rows:", [(k, r["headwords"].get("value")) for k, r in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in (r["lexicon"].get("abbott_smith") or []))])
print("contested/unresolved words:", [i for i, r in words.items() if r.get("contested_keys")][:20])
print("--- lemma glosses")
for k in ("G1799", "G4578", "G3754", "G2480", "G1377", "G0928", "G5088", "G0726", "G3700", "G3708", "G1699", "G0243", "G1442", "G0455", "G2168", "G0906", "G5480", "G5281", "G3759", "G1404", "G1325", "G2476", "G4170", "G4171"):
    r = lem.get(k)
    if not r: print(k, "NOT IN EXTRACT"); continue
    L = r["lexicon"]
    tb = L.get("tbesg") or []; a = L.get("abbott_smith") or []
    print(k, r["headwords"].get("value"), "| TBESG", [e.get("meaning_plain", "")[:230].replace("\n", " ") for e in tb][:2], "| AS", [(e["key"], e.get("text_plain", "")[:60].replace("\n", " ")) for e in a][:2], "| see_also", r.get("see_also"), "| rp refs in 12-13", [x for x in r["book_occurrences"]["rp"]["refs"] if x.startswith(("Rev.12.", "Rev.13."))])
