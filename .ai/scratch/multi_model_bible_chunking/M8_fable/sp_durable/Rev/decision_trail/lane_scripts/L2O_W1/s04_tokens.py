import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
L = [json.loads(l) for l in open(R + r"\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8").read().split("\n") if l]
W = {w["id"]: w for w in L[1:] if "id" in w}
LM = {l["key"]: l for l in L[1:] if "id" not in l}
def line(v, wit="rp"):
    return " ".join(f"{w['index']}:{w['token']}[{w['parse_code']['value'].replace('----','')}]" for w in W.values() if w["ref"] == v and w["witness"] == wit)
for v in (1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20):
    print("rp", v, line(f"Rev.1.{v}"))
fin = [(w["id"], w["token"], w["parse_code"]["value"]) for w in W.values() if w["witness"] == "rp" and re.match(r"V-\S*[ISMO]-\d[SP]$", w["parse_code"]["value"]) and 12 <= int(w["ref"].split(".")[2]) <= 17]
print("FINITE 1:12-1:17 rp", fin)
finb = [(w["id"], w["token"], w["parse_code"]["value"]) for w in W.values() if w["witness"] == "sbl" and w["parse_code"]["value"].startswith("V-") and re.search(r" [123]", w["parse_code"]["value"]) and 12 <= int(w["ref"].split(".")[2]) <= 17]
print("FINITE sbl", finb)
for i in ("rp:Rev.1.20:1", "sbl:Rev.1.20:1", "rp:Rev.1.8:0", "sbl:Rev.1.8:0", "rp:Rev.1.8:8", "sbl:Rev.1.8:8", "rp:Rev.1.16:22", "sbl:Rev.1.16:22"):
    if i in W: print(i, W[i]["token"], W[i]["parse_code"]["value"], W[i]["parse_decoded"], W[i].get("lexeme_keys"))
D = json.load(open(R + r"\rev_device_inventory.json", encoding="utf-8"))
for k, v in D["formulae"].items():
    t = json.dumps(v, ensure_ascii=False)
    if v.get("family") in ("epistolary_frame",) or k in ("alpha_omega", "ego_eimi", "ho_on") or "1.8" in t and v.get("family") != "rom_control" and "Rev.1.8" in t:
        print("F", k, v.get("family"), v.get("pattern") or v.get("regex"), [q for q in re.findall(r'"Rev\.1\.[48]"[^}]{0,120}', t)][:2])
print("legei kyrios in inventory:", "λέγει κύριος" in json.dumps(D, ensure_ascii=False), [k for k in D["formulae"] if "lege" in k])
