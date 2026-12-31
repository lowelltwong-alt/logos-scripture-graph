import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W3\work"
def load_w(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        line = line.rstrip("\n").rstrip("\r")
        if "\t" in line:
            k, v = line.split("\t", 1)
            d[k] = v
    return d
rp = load_w("Rev_rp.txt"); sbl = load_w("Rev_sbl.txt")
words = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            hdr = json.loads(line); continue
        o = json.loads(line)
        if "id" in o:
            words[o["id"]] = o
        else:
            lem[o["key"]] = o
print("extract verse_range", hdr.get("verse_range"), "words", len(words), "lemmas", len(lem))
def val(x):
    return x.get("value") if isinstance(x, dict) else x
def show(i):
    o = words.get(i)
    if not o:
        print("  ", i, "ABSENT"); return
    pd = o.get("parse_decoded")
    summ = (pd.get("summary") or pd.get("value")) if isinstance(pd, dict) else pd
    pc = o.get("parse_code") or {}
    print("  ", i, "pc=", val(pc), "[%s,%s]" % (pc.get("tier"), pc.get("src")), "dec=", json.dumps(summ, ensure_ascii=False)[:110],
          "[%s,%s]" % ((pd or {}).get("tier"), (pd or {}).get("src")), "keys=", o.get("lexeme_keys"), "twin=", val(o.get("twin")) if o.get("twin") else None)
print("A. verb and pronoun parses")
for i in ["rp:Rev.4.9:1", "rp:Rev.4.9:2", "sbl:Rev.4.9:2", "rp:Rev.4.10:0", "sbl:Rev.4.10:0", "rp:Rev.4.10:12", "sbl:Rev.4.10:12", "rp:Rev.4.10:21", "sbl:Rev.4.10:21",
          "rp:Rev.4.8:19", "rp:Rev.5.1:1", "sbl:Rev.5.1:1", "rp:Rev.5.11:1", "sbl:Rev.5.11:1", "rp:Rev.5.11:3", "rp:Rev.5.8:2", "sbl:Rev.5.8:2",
          "rp:Rev.5.14:10", "rp:Rev.5.14:12", "sbl:Rev.5.14:12", "rp:Rev.5.9:21", "rp:Rev.5.10:2", "sbl:Rev.5.10:2", "rp:Rev.5.10:10", "sbl:Rev.5.10:10",
          "rp:Rev.5.6:15", "sbl:Rev.5.6:15", "rp:Rev.5.6:16", "sbl:Rev.5.6:16", "rp:Rev.5.6:18", "sbl:Rev.5.6:18", "rp:Rev.5.7:3", "rp:Rev.4.2:1", "sbl:Rev.4.2:0"]:
    show(i)
def refs_with(key, wit):
    out = {}
    for i, o in words.items():
        if o["witness"] == wit and key in (o.get("lexeme_keys") or []):
            out.setdefault(o["ref"], []).append(o["index"])
    return out
print("B. G3004 (legein) by verse rp:", {k: v for k, v in refs_with("G3004", "rp").items()})
print("   G3004 sbl 4.9/4.10:", {k: v for k, v in refs_with("G3004", "sbl").items() if k in ("Rev.4.9", "Rev.4.10")})
print("C. G0975 (scroll) rp refs:", sorted(refs_with("G0975", "rp")), " sbl refs:", sorted(refs_with("G0975", "sbl")))
print("   G2226 (creature) rp 4.8/4.9:", {k: v for k, v in refs_with("G2226", "rp").items() if k in ("Rev.4.8", "Rev.4.9")})
print("   words of rp 5.7:", " ".join(words["rp:Rev.5.7:%d" % n]["token"] for n in range(40) if "rp:Rev.5.7:%d" % n in words))
print("   G0721 (lamb) keys present:", "G0721" in lem, " G3752 lemma row:", "G3752" in lem)
if "G3752" in lem:
    lx = lem["G3752"].get("lexicon", {})
    for a in lx.get("abbott_smith", []):
        t = json.dumps(a, ensure_ascii=False)
        m = re.search(r"Re 4:9", t)
        print("   G3752 AS key", a.get("key"), "tier", a.get("tier"), "mentions 'Re 4:9':", bool(m), "has 'whenever':", "whenever" in t)
print("D. 4:1 tails / 4:2 heads")
print("   rp 4.1 tail:", repr(rp["Rev.4.1"][-40:])); print("   sbl 4.1 tail:", repr(sbl["Rev.4.1"][-40:]))
print("   rp 4.2 head:", repr(rp["Rev.4.2"][:28])); print("   sbl 4.2 head:", repr(sbl["Rev.4.2"][:28]))
signs = "".join(chr(c) for c in range(0x2E00, 0x2E06))
print("   sbl 4.1 sign chars:", sum(sbl["Rev.4.1"].count(c) for c in signs), " rp 5.7 has scroll-stem:", "βιβλ" in rp["Rev.5.7"], " sbl 5.7:", "βιβλ" in sbl["Rev.5.7"])
print("   rp 4.9 head:", repr(rp["Rev.4.9"][:30]), " rp 5.8 head:", repr(rp["Rev.5.8"][:28]), " rp 5.11 head:", repr(rp["Rev.5.11"][:26]))
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]; role = csc["family_role"]
fam12 = ["LETTER_OPENING", "VISION", "VISION_META_TAUTA", "DEURO_DEIXO", "SIGN_OPHTHE", "SEAL", "TRUMPET", "BOWL", "EPISTOLARY_FRAME", "KAGO_IOANNES", "LETTER_COMMISSION", "TADE_LEGEI"]
print("E. 12 families: have _PAIRS:", [f for f in fam12 if (f + "_PAIRS") in csc].__len__(), "roles:", sorted(set(role.get(f) for f in fam12)))
hit = {f: [p for p in csc[f + "_PAIRS"] if p[0] == 4 and 2 <= p[1] <= 11] for f in fam12 if (f + "_PAIRS") in csc}
print("   pairs in 4:2-4:11 among the 12:", {f: p for f, p in hit.items() if p})
allf = [k[:-6] for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")]
def at(c, v):
    return sorted(f for f in allf if [c, v] in csc[f + "_PAIRS"])
from collections import Counter
print("   role counts:", dict(Counter(role.values())), " onset_candidate list:", sorted(f for f, r in role.items() if r == "onset_candidate"))
for cv in [(4, 9), (4, 10), (4, 11), (5, 1), (5, 6), (5, 8), (5, 11), (5, 14)]:
    print("   families at %d:%d:" % cv, at(*cv))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
vw = plan["cal_no_onset"].get("verses_web")
print("F. cal_no_onset verses_web n=", len(vw), {x: (x in [str(y) for y in vw] or x in vw) for x in ["4:1", "4:9", "5:1", "5:6", "5:11", "5:14", "Rev.4.9", "Rev.5.11"]}, "sample", vw[:3])
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
print("G. pmarks keys", list(pm.keys()))
rows = [json.loads(l) for l in open(OUT + r"\W3_rows.jsonl", encoding="utf-8").read().splitlines() if l.strip()]
R = {r["decision_id"]: r for r in rows}
dl = [e for e in json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))["departure_list"] if e["ref"] == "Rev.5.10"][0]["disclosure_line"]
print("H. disclosure_line verbatim in W3-003 device_notes:", R["W3-003"]["device_notes"].count(dl))
spans = json.load(open(OUT + r"\spans.json", encoding="utf-8"))
print("I. exact spans (count in field; must be 1)")
bad = 0
for s in spans:
    v = R[s["row_id"]][s["field"]]
    if isinstance(v, list):
        c = sum(1 for x in v if x == s["text"])
    else:
        c = v.count(s["text"])
    if c != 1:
        bad += 1
    print("   ", s["tag"], s["row_id"], s["field"], "count=", c)
print("   bad:", bad)
