# PB W7: re-measure the byte facts the rulings rely on. Output: work\verify.txt (small, fixed sections).
# usage: python -B s06_verify.py <keywords.json>   (keywords.json: {"strategy": [...], "toolkit": [...]})
import json, os, re, sys, unicodedata

WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
pins = json.load(open(os.path.join(WORK, "pins.json"), encoding="utf-8"))
BY = {p["input"].split("/")[-1]: p["path"] for p in pins}
o = []
P = lambda *a: o.append(" ".join(str(x) for x in a))


def J(name):
    return json.load(open(BY[name], encoding="utf-8"))


def T(name):
    return open(BY[name], encoding="utf-8").read()


kw = json.load(open(os.path.join(WORK, sys.argv[1]), encoding="utf-8"))
P("PINNED BASENAMES:", ", ".join(sorted(BY)))

# --- keyword lines of text files
for name, keys in kw.get("lines", {}).items():
    if name not in BY:
        P("## %s: NOT PINNED" % name)
        continue
    P("## LINES of %s" % name)
    for i, line in enumerate(T(name).split("\n"), 1):
        hit = [k for k in keys if k in line]
        if hit:
            P("L%d [%s]: %s" % (i, "|".join(hit), line.strip()[:int(kw.get("cap", 900))]))

# --- fixed measurements
rp_txt = T("Rev_rp.txt")
P("## V5 U+00B6 count in Rev_rp.txt:", rp_txt.count("\u00b6"), "| CR bytes:", open(BY["Rev_rp.txt"], "rb").read().count(b"\r"))
pm = J("pmarks_Rev.json")
starts = pm["rp_paragraph_starts"]
P("## V2 rp_paragraph_starts:", len(starts), "| chapter-first among them:", [s for s in starts if s.endswith(".1")])
for v in kw.get("marks", []):
    P("   mark %s: rp_start=%s sbl_site=%s" % (v, v in starts, json.dumps(pm.get("sbl_variant_sites", {}).get(v))))

words, lemmas = {}, {}
with open(BY["W7_word_study.v1.jsonl"], encoding="utf-8") as f:
    f.readline()
    for line in f:
        r = json.loads(line)
        if "id" in r and "token" in r:
            words[r["id"]] = r
        else:
            lemmas[r["key"]] = r
P("## extract: word rows %d, lemma rows %d" % (len(words), len(lemmas)))


def val(w, k):
    v = w.get(k)
    if isinstance(v, dict):
        return v.get("value"), v.get("tier")
    return v, None


def keys_of(w):
    v = w.get("lexeme_keys")
    if isinstance(v, dict):
        v = v.get("value")
    return v or []


def wshow(wid):
    w = words.get(wid)
    if not w:
        return "%s NOT IN EXTRACT" % wid
    pd = w.get("parse_decoded")
    pdv = pd.get("summary") or pd.get("value") if isinstance(pd, dict) else pd
    tw = w.get("twin")
    twv = tw.get("value") if isinstance(tw, dict) else tw
    return "%s | %s | parse=%s/%s | decoded=%s | lemma=%s/%s | strongs=%s/%s | keys=%s | twin=%s" % (
        wid, w["token"], val(w, "parse_code")[0], val(w, "parse_code")[1],
        json.dumps(pdv, ensure_ascii=False)[:230], val(w, "lemma")[0], val(w, "lemma")[1],
        val(w, "strongs")[0], val(w, "strongs")[1], keys_of(w), twv)


P("## WORD ROWS asked")
for wid in kw.get("words", []):
    P(wshow(wid))

P("## LEXEME KEY SCANS (verse range -> word rows carrying the key)")
for sc in kw.get("scans", []):
    k, a, b = sc["key"], tuple(sc["from"]), tuple(sc["to"])
    hits = []
    for wid, w in words.items():
        m = re.match(r"(rp|sbl):Rev\.(\d+)\.(\d+):(\d+)$", wid)
        cv = (int(m.group(2)), int(m.group(3)))
        if a <= cv <= b and k in keys_of(w):
            hits.append(wid)
    P("   %s in %s..%s: %d %s | lemma row present: %s" % (k, a, b, len(hits), sorted(hits)[:14], k in lemmas))

# --- witness token tests
spec_path = BY.get("rev_lib.py")
import importlib.util
spec = importlib.util.spec_from_file_location("rev_lib", spec_path)
rev_lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rev_lib)
WIT = rev_lib.load_witnesses()


def skel(t):
    d = unicodedata.normalize("NFD", t)
    d = "".join(c for c in d if 0x0370 <= ord(c) <= 0x03FF or 0x1F00 <= ord(c) <= 0x1FFF)
    return d.lower().replace("\u03c2", "\u03c3")


P("## HEAD TESTS (first n tokens equal by skeleton)")
for h in kw.get("heads", []):
    a = [skel(t) for t in WIT[h["wa"]][tuple(h["a"])].split()][:h["n"]]
    b = [skel(t) for t in WIT[h["wb"]][tuple(h["b"])].split()][:h["n"]]
    P("   %s %s vs %s %s first %d: %s" % (h["wa"], h["a"], h["wb"], h["b"], h["n"], a == b))

P("## VERSE LINES asked")
for q in kw.get("verses", []):
    P("   %s %s: %s" % (q["w"], q["v"], WIT[q["w"]].get(tuple(q["v"]))))

P("## JSON PATHS asked")
for q in kw.get("json", []):
    node = J(q["file"])
    try:
        for step in q["path"]:
            node = node[step]
        s = json.dumps(node, ensure_ascii=False)
        P("   %s %s: %s" % (q["file"], q["path"], s[:int(q.get("cap", 700))]))
    except Exception as e:
        top = list(node.keys())[:40] if isinstance(node, dict) else type(node).__name__
        P("   %s %s: MISSING at %r; have %s" % (q["file"], q["path"], e, top))

P("## JSON SEARCH asked (strings containing the needle, with their path)")


def search(node, path, needle, out):
    if isinstance(node, dict):
        for k, v in node.items():
            search(v, path + [k], needle, out)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            search(v, path + [i], needle, out)
    elif isinstance(node, str) and needle in node:
        out.append((path, node))


for q in kw.get("find", []):
    out = []
    search(J(q["file"]), [], q["needle"], out)
    P("   %s ~ %r: %d hit(s)" % (q["file"], q["needle"], len(out)))
    for path, s in out[:int(q.get("max", 4))]:
        P("      %s: %s" % (path, s[:int(q.get("cap", 600))]))

with open(os.path.join(WORK, kw.get("out", "verify.txt")), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(o) + "\n")
print("wrote", kw.get("out", "verify.txt"), "lines", len(o))
