import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = {}
with open(os.path.join(SP, r"Rev\review\extracts\W9_word_study.v1.jsonl"), encoding="utf-8") as f:
    for i, L in enumerate(f):
        r = json.loads(L)
        if "witness" in r and "ref" in r:
            W.setdefault((r["witness"], r["ref"]), []).append(r)
def pc(r):
    p = r.get("parse_code")
    return p if isinstance(p, str) else (p or {}).get("value", "")
def show(wit, ref, pred=None, lo=None, hi=None):
    out = []
    for r in W.get((wit, ref), []):
        if lo is not None and not (lo <= r["index"] <= hi): continue
        if pred and not pred(r): continue
        tw = r.get("twin")
        tw = tw if isinstance(tw, str) else (tw.get("id") if isinstance(tw, dict) else tw)
        out.append("%s %s [%s] twin=%s" % (r["id"], r["token"], pc(r), tw))
    print("  " + "\n  ".join(out) if out else "  (none)")
isverb = lambda r: (pc(r) or "").startswith("V")
r0 = W[("rp", "Rev.19.15")][12]
print("sample row:", json.dumps({k: r0[k] for k in ("id", "token", "parse_code", "parse_decoded", "twin", "strongs")}, ensure_ascii=False)[:900])
s0 = W[("sbl", "Rev.19.15")][11]
print("sample sbl:", json.dumps({k: s0[k] for k in ("id", "token", "parse_code", "parse_decoded", "twin", "strongs")}, ensure_ascii=False)[:900])
for ref in ("Rev.19.11", "Rev.19.12", "Rev.19.13", "Rev.19.14", "Rev.19.15", "Rev.19.16"):
    print("VERBS rp", ref); show("rp", ref, isverb)
print("VERBS sbl 19.13/19.15"); show("sbl", "Rev.19.13", isverb); show("sbl", "Rev.19.15", isverb)
for ref in ("Rev.20.4", "Rev.20.5", "Rev.20.6", "Rev.20.7", "Rev.20.8", "Rev.20.9"):
    print("VERBS rp", ref); show("rp", ref, isverb)
print("VERBS sbl 20.6-20.8"); show("sbl", "Rev.20.6", isverb); show("sbl", "Rev.20.7", isverb); show("sbl", "Rev.20.8", isverb)
for wit in ("rp", "sbl"):
    print("HEAD", wit, "19.17"); show(wit, "Rev.19.17", None, 0, 4)
    print("HEAD", wit, "20.1"); show(wit, "Rev.20.1", None, 0, 3)
    print("VERBS", wit, "21.5"); show(wit, "Rev.21.5", isverb)
    print("VERBS+pron", wit, "21.6 0-18"); show(wit, "Rev.21.6", lambda r: isverb(r) or r["token"].lower().startswith("ἐγ") or r["token"].startswith("Ἐγ"))
    print("VERBS", wit, "21.7"); show(wit, "Rev.21.7", isverb)
    print("20.13 idx 20-28", wit); show(wit, "Rev.20.13", None, 20, 28)
    print("21.3 idx 4-7", wit); show(wit, "Rev.21.3", None, 4, 7)
# WEB format
web = open(os.path.join(SP, r"Rev\Rev_web_clean.txt"), encoding="utf-8").read().split("\n")
ne = [L for L in web if L.strip()]
print("WEB lines", len(web), "nonempty", len(ne), "first:", repr(ne[0][:100]))
print("WEB second:", repr(ne[1][:60]))
chap = None
for L in ne:
    m0 = re.match(r"===== REVELATION (\d+)", L)
    if m0: chap = m0.group(1); continue
    if (chap, L.split()[0].strip(".:")) in (("21","3"),("20","13"),("21","7")): print("WEBV", chap, L[:200])
for L in []:
    if re.search(r"(^|\D)(21[.:]3|20[.:]13|21[.:]7|21[.:]5)(\D)", L[:14]): print("WEB:", L[:230])
