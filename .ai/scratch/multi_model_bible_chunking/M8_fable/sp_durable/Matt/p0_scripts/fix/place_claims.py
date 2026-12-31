"""Every sentence of every row that says where or how often something stands, with each Greek run in it searched by dictionary word (Strong's keys of the parsed layer, so
accents, case and grammatical form do not matter), in RP and in SBLGNT. Three searches per run: exact form without accents; the same dictionary words in a row; the same content words
in order with articles, particles and pronouns left out between them.
usage: place_claims.py SP_MATT ROWS OUT.json"""
import collections, json, re, sys, unicodedata
from pathlib import Path
M, rows, out = Path(sys.argv[1]), [json.loads(x) for x in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if x.strip()], sys.argv[3]
def nz(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)); return re.sub(r"[^α-ω]", "", s.replace("ς", "σ"))
SMALL = {"G3588", "G1161", "G2532", "G1063", "G3767", "G5037", "G3303"}
W = {"rp": [], "sbl": []}
for l in (M / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    w = json.loads(l); c, v = map(int, w["ref"].split(".")[1:]); n = nz(w["token"])
    if n: W[w["witness"]].append(((c, v), n, tuple(w["lexeme_keys"] or w["strongs"]["value"] or ())))
form = collections.defaultdict(collections.Counter)
for k in W:
    for v, n, s in W[k]: form[n][s] += 1
def key(n): return form[n].most_common(1)[0][0] if n in form else None
IDX = {}
for k in W:
    ix = collections.defaultdict(list)
    for i, (v, n, s) in enumerate(W[k]):
        for x in s: ix[x].append(i)
    IDX[k] = ix
def eq(a, b): return bool(set(a) & set(b))
def find(k, seq, mode):
    L = W[k]; hit = []
    if mode == "form": starts = [i for i, x in enumerate(L) if x[1] == seq[0]]
    else: starts = sorted({i for x in seq[0] for i in IDX[k][x]})
    for i in starts:
        j = i + 1; ok = True
        for q in seq[1:]:
            if mode == "loose":
                while j < len(L) and not eq(L[j][2], q) and set(L[j][2]) <= SMALL and j - i < 14: j += 1
            if j >= len(L) or (L[j][1] != q if mode == "form" else not eq(L[j][2], q)): ok = False; break
            j += 1
        if ok: hit.append(L[i][0])
    return hit
KW = re.compile(r"\b(only|once|twice|thrice|times|nowhere|never|every|all|first|last|again|elsewhere|both|same|repeat\w*|return\w*|recur\w*|next|stands? (at|in|again)|occur\w*|here alone|alone|three|four|five|six|seven|eight|nine|ten|eleven|twelve|no other|other|also at|back to|already|earlier|later)\b", re.I)
REF = re.compile(r"\b(\d{1,2}):(\d{1,3})(?:-(\d{1,3})(?!:))?((?:,\s?\d{1,3}(?!\d*:))*)")
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f'’ʼ᾽\[\]⸀⸁⸂⸃⸄⸅]+(?:[ ,.;·]+[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f'’ʼ᾽\[\]⸀⸁⸂⸃⸄⸅]+)*")
def refs(s):
    o = {(int(x), int(y)) for x, y in re.findall(r"Matt\.(\d+)\.(\d+)", s)}
    for a, b, c, d in REF.findall(s):
        a, b = int(a), int(b)
        if a > 28: continue
        o |= {(a, x) for x in range(b, int(c or b) + 1)} | {(a, int(x)) for x in re.findall(r"\d+", d)}
    return o
def strs(x, p):
    if isinstance(x, str): yield p, x
    elif isinstance(x, list):
        for i, y in enumerate(x): yield from strs(y, "%s[%d]" % (p, i))
    elif isinstance(x, dict):
        for a, y in x.items(): yield from strs(y, p + "." + a)
f = lambda L: " ".join("%d:%d" % v for v in L)
rec = []
for r in rows:
    for p, t in (z for a, b in r.items() if a not in ("decision_id", "span", "book", "model_id") for z in strs(b, a)):
        for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(\"“‘'])|(?<=\))\.\s+|\n", t):
            if not KW.search(s): continue
            e = {"row": r["decision_id"], "span": r["span"], "field": p, "sentence": s, "refs": f(sorted(refs(s))), "runs": []}
            for g in GR.findall(s):
                T = [nz(x) for x in re.split(r"[\s,.;·]+", g)]; T = [x for x in T if x]
                if not T: continue
                K = [key(x) for x in T]; q = {"greek": g.strip(), "unknown": [t for t, x in zip(T, K) if not x]}
                C = [x for x in K if x and not set(x) <= SMALL] or [x for x in K if x]
                for k in ("rp", "sbl"):
                    q[k] = {"form": f(find(k, T, "form")), "lemma": f(find(k, K, "lemma")) if all(K) else None, "loose": f(find(k, C, "loose")) if C else None}
                e["runs"].append(q)
            e["G"] = {g: {k: f(sorted(W[k][i][0] for i in IDX[k][g])) for k in W} for g in re.findall(r"\bG\d{4}\b", s)}
            rec.append(e)
Path(out).write_bytes((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("sentences", len(rec), "| with Greek", sum(bool(e["runs"]) for e in rec), "| with a Strong's number", sum(bool(e["G"]) for e in rec), "| neither", sum(not e["runs"] and not e["G"] for e in rec), "| rows", len({e["row"] for e in rec}), "| forms", len(form), "| unknown forms", sum(bool(q["unknown"]) for e in rec for q in e["runs"]))
