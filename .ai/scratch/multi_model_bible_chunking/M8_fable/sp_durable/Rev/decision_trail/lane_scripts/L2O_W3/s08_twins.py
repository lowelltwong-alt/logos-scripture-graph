import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
P = SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl"
rows = [json.loads(l) for l in open(P, encoding="utf-8")][1:]
W = {r["id"]: r for r in rows if "id" in r}
L = {r["key"]: r for r in rows if "key" in r}
def pd(r):
    v = r["parse_decoded"]
    return v.get("value") if isinstance(v, dict) else v
import collections
vals = collections.Counter()
for r in W.values():
    d = pd(r)
    if isinstance(d, dict):
        for k in d: vals[(r["witness"], k)] += 1
print(dict(vals))
print("sample verb rp", json.dumps(W["rp:Rev.4.1:2"]["parse_decoded"], ensure_ascii=False), "| sbl", json.dumps(W["sbl:Rev.4.1:2"]["parse_decoded"], ensure_ascii=False))
def low(x): return str(x).lower()
n = 0
strip = lambda t: re.sub("[\u2e00-\u2e03,.;\u00b7]", "", t)
import unicodedata
def base(t): return "".join(c for c in unicodedata.normalize("NFD", strip(t)).lower() if not unicodedata.combining(c)).replace("\u2019", "").replace("\u02bc", "")
print("\nTWIN differences in case/gender/number/person/mood (same or other form)")
for r in W.values():
    if r["witness"] != "rp": continue
    t = r.get("twin", {}).get("value") if isinstance(r.get("twin"), dict) else None
    if not t or t not in W: continue
    a, b = pd(r), pd(W[t])
    if not isinstance(a, dict) or not isinstance(b, dict):
        print("  UNDEC", r["id"], r["token"], a, b); continue
    for k in ("case", "gender", "number", "person", "mood"):
        x, y = a.get(k), b.get(k)
        if x is not None and y is not None and low(x) != low(y):
            print("  ", r["id"], r["token"], "|", t, W[t]["token"], "|", k, x, "vs", y, "| same form:", base(r["token"]) == base(W[t]["token"]), "|", r["parse_code"]["value"], "|", W[t]["parse_code"]["value"])
# tokens used by claims
want = [("rp", "Rev.4.9", None), ("sbl", "Rev.4.9", None), ("rp", "Rev.4.10", None), ("sbl", "Rev.4.10", None)]
print("\nTOKENS of 4:9-4:10, verbs and particles")
for r in W.values():
    if r["ref"] in ("Rev.4.2", "Rev.4.8", "Rev.4.9", "Rev.4.10", "Rev.4.11", "Rev.5.1", "Rev.5.5", "Rev.5.7", "Rev.5.8", "Rev.5.9", "Rev.5.10", "Rev.5.11", "Rev.5.12", "Rev.5.13", "Rev.5.14"):
        d = pd(r); s = json.dumps(d, ensure_ascii=False)
        pos = low(d.get("part_of_speech")) if isinstance(d, dict) else ""
        if "verb" in pos or "adverb" in pos or "conj" in pos and r["token"] not in ("Καὶ", "καὶ") or "pronoun" in pos or "partic" in pos:
            print(r["id"], r["token"], r["parse_code"]["value"], r["parse_code"]["tier"], (r["parse_decoded"].get("summary") or s)[:110], "|", r["parse_decoded"].get("tier"), r["parse_decoded"].get("src"), "| keys", r["lexeme_keys"], "alt", {k: v for k, v in r["parse_decoded"].items() if "alt" in k} or {k: v for k, v in r["parse_code"].items() if "alt" in k})
