import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = os.path.join(SP, "Rev")
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5\work"
def c(o, n=300):
    s = json.dumps(o, ensure_ascii=False, separators=(",", ":"))
    return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
want = {}
def add(w, v, idxs):
    for i in idxs: want["%s:Rev.%s:%d" % (w, v, i)] = None
add("rp", "8.6", [4, 9, 10]); add("sbl", "8.6", [10])
add("rp", "8.7", [3, 4, 13]); add("sbl", "8.7", [13])
add("rp", "9.1", [3, 4]); add("rp", "9.20", [12, 13, 42]); add("sbl", "9.20", [12, 13, 42])
add("rp", "9.16", [5]); add("sbl", "9.16", [5]); add("rp", "9.21", [9]); add("sbl", "9.21", [9])
add("rp", "10.4", [15, 22, 24]); add("rp", "10.9", [14, 16, 19]); add("rp", "10.10", [25]); add("sbl", "10.10", [25])
add("rp", "11.3", [1, 7]); add("sbl", "11.3", [1]); add("rp", "11.5", [2, 6, 19]); add("rp", "11.6", [8, 29, 32, 34]); add("sbl", "11.6", [9, 33])
add("rp", "11.7", [7, 13]); add("sbl", "11.7", [13]); add("rp", "11.9", [14, 15, 16]); add("sbl", "11.9", [16, 17])
add("rp", "11.10", [2]); add("rp", "11.11", [7, 12, 22]); add("sbl", "11.11", [12]); add("rp", "11.12", [1, 12]); add("sbl", "11.12", [1, 12])
add("rp", "11.13", [6]); add("rp", "11.8", [14]); add("sbl", "11.8", [14]); add("rp", "8.12", [27, 28]); add("sbl", "8.12", [31, 32])
add("rp", "11.14", [4, 9, 10]); add("sbl", "11.14", [4, 10])
lem = {"G3340": None, "G2255": None, "G4087": None, "G4972": None}
out = []
p = os.path.join(R, "review", "extracts", "W5_word_study.v1.jsonl")
n = 0; kinds = {}; first_word = None; first_lemma = None
with open(p, encoding="utf-8") as f:
    for line in f:
        n += 1
        if n == 1:
            h = json.loads(line); out.append("HEADER keys: %s" % list(h.keys())); out.append("HEADER: " + c({k: v for k, v in h.items() if not isinstance(v, (list, dict))}, 600)); continue
        head = line[:260]
        m = re.search(r'"((?:rp|sbl):Rev\.\d+\.\d+:\d+)"', head)
        is_word = bool(m) and head.find(m.group(0)) < 60
        kinds["word" if is_word else "other"] = kinds.get("word" if is_word else "other", 0) + 1
        if is_word and first_word is None:
            first_word = json.loads(line); out.append("FIRST WORD ROW keys: %s" % list(first_word.keys())); out.append("FIRST WORD ROW: " + c(first_word, 1500))
        if not is_word and first_lemma is None:
            first_lemma = json.loads(line); out.append("FIRST OTHER ROW keys: %s" % list(first_lemma.keys())); out.append("FIRST OTHER ROW: " + c(first_lemma, 900))
        if is_word and m.group(1) in want and want[m.group(1)] is None:
            want[m.group(1)] = json.loads(line)
        if not is_word:
            for g in lem:
                if lem[g] is None and ('"%s"' % g) in head:
                    o = json.loads(line)
                    if g in [v for v in o.values() if isinstance(v, str)]: lem[g] = o
out.append("lines %d kinds %s" % (n, kinds))
def red(o):
    d = {}
    for k, v in o.items():
        if isinstance(v, (str, int, float, bool)) or v is None: d[k] = v if not isinstance(v, str) or len(v) < 50 else v[:50] + "~"
        elif k in ("twin", "parse_decoded", "parse", "strongs", "lexeme_keys", "contested_keys", "tiers", "tier", "src"): d[k] = v
    return d
for k in want:
    out.append("%s => %s" % (k, "MISSING" if want[k] is None else c(red(want[k]), 520)))
for g, o in lem.items():
    if o is None: out.append("%s LEMMA MISSING" % g); continue
    lx = o.get("lexicon", {})
    out.append("%s keys %s | lexicon keys %s" % (g, list(o.keys()), list(lx.keys()) if isinstance(lx, dict) else type(lx).__name__))
    if isinstance(lx, dict):
        for lk, lv in lx.items():
            out.append("   %s: %s" % (lk, c(lv, 420)))
# extras on pinned files
def wit(name):
    d = {}
    for l in open(os.path.join(R, name), encoding="utf-8"):
        l = l.rstrip("\n")
        if "\t" in l:
            k, t = l.split("\t", 1); d[k] = t
    return d
RP, SBL = wit("Rev_rp.txt"), wit("Rev_sbl.txt")
out.append("== extras")
for v in ["Rev.8.2", "Rev.11.11"]:
    out.append("%s RP==SBL bytes: %s | RP: %s | SBL: %s" % (v, RP[v] == SBL[v], RP[v][:110], SBL[v][:110]))
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
svs = pm["sbl_variant_sites"]
out.append("sbl signs at 8:2 %s 8:5 %s 8:6 %s 8:7 %s 8:8 %s 11:11 %s | web footnote 8:7 %s 8:6 %s" % tuple([c(svs.get("Rev." + x)) for x in ("8.2", "8.5", "8.6", "8.7", "8.8", "11.11")] + [c(pm["web_footnote_verses"].get("Rev.8.7")), c(pm["web_footnote_verses"].get("Rev.8.6"))]))
inv = json.load(open(os.path.join(R, "rev_device_inventory.json"), encoding="utf-8"))
hits = []
for k, v in inv.get("formulae", {}).items():
    s = json.dumps(v, ensure_ascii=False)
    for ref in ("Rev.8.6", "Rev.8.7"):
        if ('"%s"' % ref) in s: hits.append((k, ref, v.get("family") if isinstance(v, dict) else None))
out.append("formulae naming 8:6 / 8:7: %s" % hits)
st = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
for i, l in enumerate(st, 1):
    if "8:2-8:6" in l or ("8:7" in l and "trumpet" in l.lower() and i < 215) or "8:6" in l and i < 215:
        out.append("STRAT L%d: %s" % (i, l[:700]))
web = open(os.path.join(R, "Rev_web_clean.txt"), encoding="utf-8").read()
out.append("WEB whole-file counts: 'they were thrown' %d | 'I heard a loud voice from heaven' %d" % (web.count("they were thrown"), web.count("I heard a loud voice from heaven")))
i = web.find("they were thrown"); out.append("WEB context 8:7: " + web[max(0, i - 160):i + 40].replace("\n", " / "))
rows = [json.loads(l) for l in open(os.path.join(W, "W5_rows_fx1.jsonl"), encoding="utf-8") if l.strip()]
for r in rows[:2]:
    txt = " ".join([r["boundary_rationale"], r["strongest_rejected_alternative"], r["device_notes"]])
    out.append("%s universal words: %s" % (r["decision_id"], sorted(set(re.findall(r"\b(only|every|all|always|never|none|each|alike|whole)\b", txt)))))
open(os.path.join(W, "s5.out.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("written", len(out), "lines", sum(len(x) for x in out), "chars; missing:", [k for k in want if want[k] is None], [g for g in lem if lem[g] is None])
