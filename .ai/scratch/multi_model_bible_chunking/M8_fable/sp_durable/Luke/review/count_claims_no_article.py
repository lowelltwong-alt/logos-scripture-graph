"""The Greek phrases that stand in the rows' statements of how often or only where, searched once more with every article left out on both sides, accents and case removed, any grammatical form, RP and SBLGNT apart.
Prints a phrase only if places turn up that the search with articles didn't have. usage, from SP: count_claims_no_article.py COUNT_CLAIMS.json ROWS OUT.json"""
import contextlib, io, json, re, sys
from pathlib import Path
CC, ROWS, OUT = sys.argv[1:4]; src = Path("Luke/review/count_claims.py").read_text(encoding="utf-8"); keep = sys.argv; sys.argv = ["x", ROWS, OUT + ".tmp"]; ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "count_claims", "exec"), ns)
sys.argv = keep; Path(OUT + ".tmp").unlink(); bare, F2L = ns["bare"], ns["F2L"]; ART = {"ο", "η", "το", "οι", "αι", "τα", "του", "της", "των", "τω", "τη", "τοις", "ταις", "τον", "την", "τους", "τας"}
S = {k: [(q, f, l) for q, f, l in zip(ns["REF"][k], ns["FORM"][k], ns["LEM"][k]) if f not in ART] for k in F2L}


def find(p):
    ws = [x for x in bare(p).split() if x not in ART]; sets = [set().union(*(F2L[j].get(x, {x}) for j in F2L)) for x in ws]; n = len(ws)
    return ws, {k: [L[i][0] for i in range(len(L) - n + 1) if n and all(L[i + j][2] in sets[j] for j in range(n))] for k, L in S.items()}


D = json.load(open(CC, encoding="utf-8")); out, seen = [], 0
ph = [(o["id"], o["s"], g) for o in D for g in o["greek"]] + [(i, "(phrase named in the sentence before the count)", g) for i, g in (("040", "τῇ μητρὶ αὐτοῦ"), ("047", "ἐν μιᾷ τῶν ἡμερῶν"), ("125", "τὸ πῶς"), ("044", "κατὰ πόλιν"), ("129", "Σίμων Σίμων"), ("011", "ὅτε ἐπλήσθησαν"), ("100", "Ἰδοὺ ὧδε"), ("059", "τὸ πρόσωπον"), ("140", "σῶσον σεαυτὸν"), ("093", "νεκρὸς ἦν"), ("081", "οὐχί λέγω ὑμῖν"))]
for i, s, g in ph:
    ws, a = find(g); b = ns["find"](g); seen += 1
    if len(ws) < 1 or b is None: continue
    new = {k: sorted(set(a[k]) - set(b[k]["any_form"]), key=lambda t: tuple(map(int, t.split(":")))) for k in a}
    if any(new.values()): out.append({"id": i, "phrase": g, "words_searched": ws, "with_article_any_form": {k: b[k]["any_form"][:25] for k in b}, "new_without_article": new, "sentence": s})
Path(OUT).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(seen, "phrases searched;", len(out), "with places that only the search without articles finds")
cl = lambda s: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|RP|WEB|SBLGNT)\)|\b(?:rp|web|sbl):Luke\.", "", s)  # noqa: E731
for o in out: print(o["id"], o["phrase"][:48], "| new RP", " ".join(o["new_without_article"]["rp"][:14]), "(%d)" % len(o["new_without_article"]["rp"]), "SBL", " ".join(o["new_without_article"]["sbl"][:14]) if o["new_without_article"]["sbl"] != o["new_without_article"]["rp"] else "=", "|", cl(o["sentence"])[:260])
