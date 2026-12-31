"""Words that Revelation's two parsed Greek editions parse differently. Adapted from Rom/decision_trail/gen_parse_pairs_rom.py; the word-to-word link comes from each part's own extract (twin).
usage: parse_pairs_rev.py ROWS OUT"""
import collections, hashlib, json, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); K = ("case", "gender", "number", "mood", "tense", "voice", "person")
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; v = lambda s: tuple(int(x) for x in s.split(".")[-2:]); L = {}; srcs = []
for i in range(1, 11):
    p = SP / ("Rev/review/extracts/W%d_word_study.v1.jsonl" % i); srcs.append([p.name, hashlib.sha256(p.read_bytes()).hexdigest()])
    with p.open(encoding="utf-8") as f:
        for l in f:
            if '"parse_decoded"' in l and '"twin"' in l:
                r = json.loads(l)
                if r.get("id") and r.get("witness"): L[r["id"]] = r
def norm(k, r):
    x = ((r.get("parse_decoded") or {}).get("value") or {}); y = x.get(k)
    if k == "mood" and not y: y = x.get("form")
    if not y: return None
    y = str(y).lower().replace("2nd ", "") if k != "person" else str(y).lower()[:1]
    if k == "voice": return {"middle deponent": {"middle"}, "passive deponent": {"passive"}, "middle or passive deponent": {"middle", "passive"}, "middle or passive": {"middle", "passive"}}.get(y, {y})
    return {y}
out, left = [], collections.Counter()
for r in L.values():
    if r["witness"] != "rp": continue
    t = r["twin"].get("value") if isinstance(r["twin"], dict) else r["twin"]
    if not t or t not in L: left["RP words with no joined word in SBLGNT"] += 1; continue
    s = L[t]; d = []
    for k in K:
        a, b = norm(k, r), norm(k, s)
        if a and b and not a & b: d.append(k)
        elif (a is None) != (b is None): left["a value that only one source gives: " + k] += 1
    if not d: continue
    u = [x for x in rows if v(x["span"].split("-")[0]) <= v(r["ref"]) <= v(x["span"].split("-")[1])][0]; a, b = (v(x) for x in u["span"].split("-"))
    f = lambda x: {"word": x["token"], "code": x["parse_code"]["value"], "parse": ", ".join("%s: %s" % (k, x["parse_decoded"]["value"].get(k) or x["parse_decoded"]["value"].get("form") or "not given") for k in d), "source": {"rp": "the Byzantine edition's own parsing", "sbl": "MorphGNT's parsing of SBLGNT"}[x["witness"]]}
    out.append({"verse": r["ref"], "id": r["id"], "differs_in": d, "rp": f(r), "sblgnt": f(s), "passage": u["span"], "decision_id": u["decision_id"], "verse_stands": "first" if v(r["ref"]) == a else "last" if v(r["ref"]) == b else "inside"})
json.dump({"pairs": out, "left_out": dict(left), "sources": srcs}, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("words", len(L), "pairs", len(out), dict(left)); print(collections.Counter(x["verse_stands"] for x in out), collections.Counter(tuple(x["differs_in"]) for x in out))
for x in out:
    if x["verse_stands"] != "inside" : print(x["verse"], x["decision_id"], x["verse_stands"], x["rp"]["word"], x["rp"]["parse"], "|", x["sblgnt"]["word"], x["sblgnt"]["parse"])
