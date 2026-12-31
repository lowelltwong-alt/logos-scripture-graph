import json, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
EX = SP + r"\Rev\review\extracts\W6_word_study.v1.jsonl"
want = """11.19:1 11.19:3 11.19:10 12.8:2 12.8:6 12.13:2 12.13:4 12.18:1 13.1:1 13.5:1 13.5:2 13.5:3 13.5:12 13.5:13 13.8:5 13.8:9 13.8:14
13.15:2 13.15:11 13.15:13 13.15:17 13.16:1 13.2:28 13.2:32 13.11:12 12.12:11 12.12:12 13.12:4 13.12:5 13.12:7 13.12:8 13.4:22 13.4:12 13.4:13 13.7:1 13.7:4 12.3:8""".split()
W = {}
lem = {}
asun = []
n_words = 0; pairs_differ = []
allw = {}
for i, l in enumerate(open(EX, encoding="utf-8")):
    if i == 0: continue
    r = json.loads(l)
    if "witness" in r:
        n_words += 1
        allw[r["id"]] = r
    else:
        lem[r["key"]] = r
        if "K_AS_LEMMA_UNNUMBERED" in l:
            asun.append(r["key"])
def pc(r): return (r.get("parse_code") or {}).get("value")
def dec(r):
    d = (r.get("parse_decoded") or {})
    return d.get("summary") or json.dumps(d.get("value"), ensure_ascii=False)
def tw(r):
    t = r.get("twin")
    return json.dumps(t, ensure_ascii=False)[:160]
print("word rows", n_words, "lemma rows", len(lem), "AS unnumbered lemma keys", asun)
for w in want:
    for wit in ("rp", "sbl"):
        r = allw.get("%s:Rev.%s" % (wit, w))
        if r:
            print("%s:%s | %s | %s | %s | tier %s | strongs %s | twin %s" % (wit, w, r["token"], pc(r), dec(r), (r.get("parse_code") or {}).get("tier"), json.dumps((r.get("strongs") or {}).get("value")), tw(r)))
# twin pairs with same skeleton but differing case/gender/number
def cgn(r):
    v = (r.get("parse_decoded") or {}).get("value") or {}
    return tuple(str(v.get(k, "")).lower() for k in ("case", "number", "gender"))
cnt = 0
for wid, r in allw.items():
    if r["witness"] != "rp": continue
    t = r.get("twin")
    tid = None
    if isinstance(t, dict):
        tid = t.get("id") or t.get("value")
        if isinstance(tid, dict): tid = tid.get("id")
    elif isinstance(t, str):
        tid = t
    o = allw.get(tid) if isinstance(tid, str) else None
    if o is not None:
        cnt += 1
        a, b = cgn(r), cgn(o)
        if any(a) and any(b) and a != b:
            pairs_differ.append((wid, tid, pc(r), pc(o)))
print("twin pairs resolved", cnt, "differing case/number/gender", pairs_differ)
for k in ("G1799", "G1404", "G1325", "G4171", "G4170"):
    r = lem.get(k)
    if not r:
        print(k, "no lemma row"); continue
    s = json.dumps(r, ensure_ascii=False)
    bo = r.get("book_occurrences", {})
    print(k, "headwords", json.dumps(r["headwords"].get("value"), ensure_ascii=False), "rp refs ch13:", [x for x in bo.get("rp", {}).get("refs", []) if x.startswith("Rev.13.")], "| 'behalf' in row:", "behalf" in s.lower())
    if k == "G1799":
        lx = r.get("lexicon", {})
        print("  lexicon keys", list(lx.keys()) if isinstance(lx, dict) else type(lx))
        for name, ent in (lx.items() if isinstance(lx, dict) else []):
            es = json.dumps(ent, ensure_ascii=False)
            print("  ", name, "tier/key fields:", [(e.get("tier"), e.get("key"), e.get("src")) for e in (ent if isinstance(ent, list) else [ent]) if isinstance(e, dict)], "|", es[:420])
