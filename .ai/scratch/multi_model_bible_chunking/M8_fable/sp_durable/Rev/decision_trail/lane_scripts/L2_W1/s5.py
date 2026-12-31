import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W1\work"
words = {}; lemmas = {}
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        ob = json.loads(line)
        if n == 0: continue
        if "token" in ob: words[ob["id"]] = ob
        else: lemmas[ob["key"]] = ob
for k in ("G5034", "G2540", "G1063", "G3466", "G3068", "G3089", "G2064", "G3004", "G1563", "G3753", "G3708", "G1125", "G5456"):
    L = lemmas[k]
    for e in L["lexicon"]["tbesg"]:
        print(k, "TBESG", e["key"], e["tier"], e["src"], json.dumps(e["columns"], ensure_ascii=False), "|", e["meaning_plain"][:150].replace("\n", " / "))
def code(w): return w["parse_code"]["value"]
for wid, w in words.items():
    if w["ref"] == "Rev.1.20" and w["index"] in (11, 12, 13, 14, 15, 16) : print("1:20", wid, w["token"], code(w), w["parse_code"]["tier"], w["parse_code"]["src"], "twin", w["twin"]["value"])
w = words["rp:Rev.1.20:1"]; print("MYST rp", json.dumps({k: w[k] for k in ("parse_code", "parse_decoded")}, ensure_ascii=False))
w = words["sbl:Rev.1.20:1"]; print("MYST sbl", json.dumps({k: w[k] for k in ("parse_code", "parse_decoded")}, ensure_ascii=False))
w = words["rp:Rev.1.12:11"]; print("PTC rp decoded", json.dumps(w["parse_decoded"], ensure_ascii=False))
w = words["rp:Rev.1.6:21"]; print("HEB decoded", json.dumps(w["parse_decoded"], ensure_ascii=False)[:300])
def fin(ref, wit="rp"):
    out = []
    for wid, w in words.items():
        if w["ref"] == ref and w["witness"] == wit and code(w).startswith("V-"):
            out.append((wid, w["token"], code(w)))
    return out
for r in ("Rev.1.7", "Rev.1.13", "Rev.1.14", "Rev.1.15", "Rev.1.16", "Rev.1.18", "Rev.1.19", "Rev.1.20"):
    print("VERBS", r, fin(r))
print("1st-person pronouns 1:7:", [(wid, w["token"], code(w)) for wid, w in words.items() if w["ref"] == "Rev.1.7" and w["witness"] == "rp" and re.match(r"P-1|S-1", code(w))])
rows = [json.loads(l) for l in open(OUT + r"\W1_rows.jsonl", encoding="utf-8") if l.strip()]
r2 = rows[1]
for k, v in r2.items():
    s = json.dumps(v, ensure_ascii=False)
    print("W1-002", k, "count rp:Rev.1.5", s.count("rp:Rev.1.5"))
for n, ln in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8"), 1):
    if 141 <= n <= 150: print("S4", n, ln.strip()[:600])
