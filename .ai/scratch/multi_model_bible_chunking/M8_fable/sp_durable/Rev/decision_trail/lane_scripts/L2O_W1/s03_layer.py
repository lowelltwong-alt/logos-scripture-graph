import json, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
EX = R + r"\review\extracts\W1_word_study.v1.jsonl"
L = open(EX, encoding="utf-8").read().split("\n")
L = [json.loads(l) for l in L if l]
words = {w["id"]: w for w in L[1:] if "id" in w}
lem = {l.get("key") or l.get("lexeme_key"): l for l in L[1:] if "id" not in l}
print(len(words), len(lem), "lemma row keys", list(next(iter(lem.values())).keys()))
l = next(iter(lem.values()))
print(json.dumps(l, ensure_ascii=False)[:1800])
print("SBL word sample", json.dumps(words["sbl:Rev.1.1:0"], ensure_ascii=False))
def pd(w): return {k: v for k, v in (w.get("parse_decoded", {}).get("value") or {}).items()}
def norm(v):
    return {"masc": "masculine", "fem": "feminine", "neut": "neuter"}.get(str(v).lower(), str(v).lower())
# disagreements
n = 0
for w in words.values():
    if w["witness"] != "rp": continue
    t = (w.get("twin") or {}).get("value")
    if not t or t not in words:
        print("NOTWIN", w["id"], w["token"], w["parse_code"]["value"], (w["parse_decoded"] or {}).get("summary")); continue
    s = words[t]; a, b = pd(w), pd(s)
    d = {k: (a.get(k), b.get(k)) for k in ("case", "number", "gender", "person", "mood") if a.get(k) and b.get(k) and norm(a[k]) != norm(b[k])}
    same = unicodedata.normalize("NFC", w["edition_word"]["value"]) == unicodedata.normalize("NFC", str((s.get("edition_word") or {}).get("value")))
    if d: print("DIS", w["id"], w["token"], w["parse_code"]["value"], "|", t, s["token"], s["parse_code"]["value"], d)
    if w.get("parse_alternative") or w.get("alt_parse") : print("ALT", w["id"], w.get("parse_alternative") or w.get("alt_parse"))
for w in words.values():
    if w["witness"] == "sbl" and not (w.get("twin") or {}).get("value"): print("NOTWIN", w["id"], w["token"], w["parse_code"]["value"])
    ex = set(w) - {"id","ref","witness","index","token","aligned","edition_word","strongs","parse_code","parse_decoded","lemma","lexeme_keys","twin"}
    if ex and w["id"].startswith("rp"): print("EXTRA", w["id"], w["token"], {k: w[k] for k in ex} if len(str({k: w[k] for k in ex})) < 400 else ex)
