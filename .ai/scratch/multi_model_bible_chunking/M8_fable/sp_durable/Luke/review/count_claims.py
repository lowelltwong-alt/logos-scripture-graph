"""Every sentence of the rows that says how often something stands, or that it stands only somewhere, with what a search finds: accents, case, breathings and SBLGNT signs removed, and by dictionary word, so that every grammatical form counts; RP and SBLGNT apart.
usage, from SP: count_claims.py ROWS OUT.json"""
import collections, json, re, sys, unicodedata
from pathlib import Path
R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]; bare = lambda s: re.sub(r"[^α-ω ]", "", "".join(c for c in unicodedata.normalize("NFD", str(s).lower().replace("ς", "σ")) if not unicodedata.combining(c)))  # noqa: E731
V = {"rp": collections.defaultdict(list), "sbl": collections.defaultdict(list)}
for l in open("Luke/lexical/luke_words.v1.jsonl", encoding="utf-8"):
    w = json.loads(l); wit = "rp" if w["witness"] == "rp" else "sbl"; V[wit][tuple(map(int, w["ref"].split(".")[1:]))].append(w)
val = lambda x: x.get("value") if isinstance(x, dict) else x  # noqa: E731
def strongs(w):
    s = val(w.get("strongs")); s = s if isinstance(s, list) else [s]; return {re.sub(r"^G0*", "G", str(x)) for x in s if x}
FLAT = {k: [(v, w, bare(w["token"]).strip()) for v in sorted(d) for w in d[v]] for k, d in V.items()}
F2L = {k: collections.defaultdict(set) for k in FLAT}
for k, L in FLAT.items():
    for v, w, b in L: F2L[k][b].add(bare(val(w.get("lemma")) or "").strip() or b)
FORM = {k: [x[2] for x in L] for k, L in FLAT.items()}; LEM = {k: [bare(val(x[1].get("lemma")) or "").strip() or x[2] for x in L] for k, L in FLAT.items()}; REF = {k: ["%d:%d" % x[0] for x in L] for k, L in FLAT.items()}; G = {k: collections.defaultdict(list) for k in FLAT}
for k, L in FLAT.items():
    for v, w, b in L:
        for g in strongs(w): G[k][g].append("%d:%d" % v)
def find(phrase):
    ws = bare(phrase).split(); out = {}
    if not ws: return None
    sets = [set().union(*(F2L[j].get(x, {x}) for j in F2L)) for x in ws]; n = len(ws)
    for k in FLAT:
        F, M, Q = FORM[k], LEM[k], REF[k]; out[k] = {"form": [Q[i] for i in range(len(F) - n + 1) if F[i] == ws[0] and F[i:i + n] == ws], "any_form": [Q[i] for i in range(len(M) - n + 1) if M[i] in sets[0] and all(M[i + j] in sets[j] for j in range(n))]}
    return out
def gnum(g):
    g = re.sub(r"^G0*", "G", g); return {k: G[k].get(g, []) for k in FLAT}
CL = re.compile(r"\b(?:once|twice|thrice|\d+ times?|(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) times|only|nowhere|no other|not again|never|again and again|first time|last time|alone|each time|every time|both times|in all|occurs?|recurs?|a second time|the only|unique|count(?:ed|s)?|found)\b", re.I)
out = []
for r in R:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "boundary_evidence_refs", "unit_type", "literature_type_guess", "frontier_flag_considered", "wj_or_red_letter_considered", "strong_or_hebrew_tags_used"):
        x = r.get(f); x = " ".join(map(str, x)) if isinstance(x, list) else str(x or "")
        for s in re.split(r"(?<=[.;?!])\s+(?=[A-ZΑ-Ω0-9“])", x):
            if not CL.search(s): continue
            gr = [g for g in dict.fromkeys(m.strip(" ,.;·") for m in re.findall(r"[Ͱ-Ͽἀ-῿][Ͱ-Ͽἀ-῿ʼ’'⸀⸂⸃⸄⸅·,;.\[\]⟦⟧ ]*", s)) if bare(g).strip()]; gn = list(dict.fromkeys(re.findall(r"\bG\d{1,5}\b", s)))
            out.append({"id": r["decision_id"][-3:], "span": r["span"].replace("Luke.", ""), "field": f, "s": s, "greek": {g: find(g) for g in gr if len(bare(g).split()) <= 8}, "g": {g: gnum(g) for g in gn}})
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(len(out), "sentences;", sum(bool(o["greek"]) for o in out), "with Greek;", sum(bool(o["g"]) for o in out), "with a word number;", sum(not o["greek"] and not o["g"] for o in out), "with neither"); print(collections.Counter(o["field"] for o in out))
