import json, re, sys, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W2"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
lines = []
def P(*a):
    lines.append(" ".join(str(x) for x in a))
def short(v, n=300):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
words = {}; byverse = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0:
            continue
        o = json.loads(line)
        if "token" in o:
            words[o["id"]] = o
            byverse.setdefault((o["witness"], o["ref"]), []).append(o)
        else:
            lem[o["key"]] = o
def dec(o):
    d = o["parse_decoded"]
    v = d.get("value")
    if isinstance(v, dict):
        return "/".join("%s" % v[k] for k in v), d.get("tier"), d.get("src")
    return str(v), d.get("tier"), d.get("src")
def tok(o):
    st = o["strongs"]
    return "%s|%s|%s|%s|%s[%s,%s]|str=%s(%s)|lk=%s%s|twin=%s%s" % (
        o["id"], o["token"], o["parse_code"]["value"], dec(o)[0], "dec", dec(o)[1], dec(o)[2],
        st.get("value"), st.get("tier"), o.get("lexeme_keys"), ("|contested=%s" % o["contested_keys"]) if "contested_keys" in o else "",
        o["twin"]["value"], "|ALT" if "alternative_parses" in o else "")
def show(ref, sl=None, verbs=False, wits=("rp", "sbl")):
    for w in wits:
        ws = byverse[(w, ref)]
        if sl:
            ws = ws[sl[0]:sl[1]]
        for o in ws:
            if verbs and not o["parse_code"]["value"].startswith("V"):
                continue
            P("  ", tok(o))
P("TOKENS")
show("Rev.2.10", verbs=True)
show("Rev.2.20", (0, 5))
show("Rev.2.23", (-9, None))
show("Rev.2.24", (0, 8))
show("Rev.2.25"); show("Rev.2.26", (0, 8)); show("Rev.2.27"); show("Rev.2.28", (0, 7), wits=("sbl",))
show("Rev.3.4", (0, 4)); show("Rev.3.14", (7, 13)); show("Rev.3.19"); show("Rev.3.20", (0, 9))
show("Rev.2.5", verbs=True, wits=("rp",)); show("Rev.2.16", (0, 2)); show("Rev.3.3", verbs=True, wits=("rp",))
# twin parse disagreements over the part
def cgn(o):
    v = o["parse_decoded"].get("value")
    return {k: str(v[k]).lower() for k in ("case", "number", "gender") if isinstance(v, dict) and k in v}
dis = []
npairs = 0
for o in words.values():
    if o["witness"] != "rp" or not o["twin"]["value"]:
        continue
    t = words.get(o["twin"]["value"])
    if not t:
        continue
    npairs += 1
    if skel(o["token"]).strip() != skel(t["token"]).strip():
        continue
    a, b = cgn(o), cgn(t)
    d = [k for k in a if k in b and a[k] != b[k]]
    if d:
        dis.append((o["id"], t["id"], o["token"], o["parse_code"]["value"], t["parse_code"]["value"], d, a, b))
P("TWIN PAIRS in part", npairs, "same-form pairs with case/number/gender disagreement:", len(dis))
for x in dis:
    P("  DIS", x)
P("words with alternative_parses:", [(o["id"], o["token"], short(o["alternative_parses"], 400)) for o in words.values() if "alternative_parses" in o])
P("contested tokens:", [(o["id"], o["token"], o["contested_keys"]) for o in words.values() if "contested_keys" in o])
def lemshow(key, full=False):
    o = lem.get(key)
    if not o:
        P("LEMMA", key, "NOT IN EXTRACT"); return
    P("LEMMA", key, "headwords", short(o["headwords"], 200))
    for lx, ents in o["lexicon"].items():
        if isinstance(ents, list):
            for e in ents:
                if isinstance(e, dict):
                    meta = {k: v for k, v in e.items() if not isinstance(v, (dict, list)) and len(str(v)) < 80}
                    big = {k: str(v)[:(700 if full else 220)] for k, v in e.items() if k not in meta}
                    P("   ", lx, "META", short(meta, 500), "BODY", short(big, 1000 if full else 420))
                else:
                    P("   ", lx, short(e, 300))
        else:
            P("   ", lx, short(ents, 400))
lemshow("G0891", True)
for kx in ("G5100", "G0281", "G3340", "G3062", "G2400", "G1437"):
    lemshow(kx)
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
P("MIDNOTE", pm["rp_paragraph_midverse_note"])
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
for name, fe in dev["formulae"].items():
    if "meta_tauta" in name or "coming_soon" in name or name.startswith("letter_opening") or "hearing" in name:
        P("FORMULA", name, "gloss:", fe.get("gloss"), "| pattern:", short(fe.get("pattern"), 200), "| rp", fe.get("count_rp"), "sbl", fe.get("count_sbl"), "| verses_sbl", short(fe.get("verses_sbl"), 200))
S = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
for pat in ("four to seven", "three to nine", "up to three", "nine verses", "narrative verb before 4:1", "graded A", "2:23/2:24", "Thyatira"):
    for m in list(re.finditer(pat, S))[:3]:
        P("STRAT[%s]" % pat, S[max(0, m.start() - 260):m.end() + 260].replace("\n", " / "))
with open(OUT + r"\work\layer.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines) + "\n")
print("lines", len(lines), "words", len(words), "lemmas", len(lem), "dis", len(dis))
