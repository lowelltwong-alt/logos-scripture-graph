"""R55 (M8 parent, 2026-12-21): check every statement of the rows that the two Greek editions differ or agree.
Each verse named is compared word by word (accents, capitals and signs ignored). Greek quoted with (RP) or (SBLGNT) must stand in that edition, at the verse given if one is given, and
in the other edition when the statement says both have it. "agree" statements on verses with the same words, or differing in spelling only, hold by rule; the rest is printed with the differences, for reading.
usage: check_edition_claims.py LUKE_DIR OUT.json [--print]"""
import collections, difflib, json, re, sys, unicodedata
from pathlib import Path
L = Path(sys.argv[1]); key = lambda t: "".join(c for c in unicodedata.normalize("NFD", t).lower().replace("ς", "σ") if "\u0370" <= c <= "\u03ff" and not unicodedata.combining(c))
T = {"rp": {}, "sbl": {}}; X = {"rp": {}, "sbl": {}}
for l in open(L / "lexical/luke_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l); v = tuple(map(int, r["ref"].split(".")[1:])); T[r["witness"]].setdefault(v, []).append((r["token"], key(r["token"]), tuple(r.get("lexeme_keys") or [])))
def diff(v):
    a, b = T["rp"].get(v, []), T["sbl"].get(v, []); ka, kb = [x[1] for x in a], [x[1] for x in b]
    if ka == kb: return "same", ""
    o = [("".join(t + " " for t, _, _ in a[i:j]).strip(), "".join(t + " " for t, _, _ in b[p:q]).strip(), [x[2] for x in a[i:j]], [x[2] for x in b[p:q]]) for op, i, j, p, q in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes() if op != "equal"]
    kind = "spelling" if len(a) == len(b) and all(x[2] == x[3] and x[2] and all(x[2]) for x in o) else "order" if collections.Counter(ka) == collections.Counter(kb) else "words"
    return kind, "; ".join("RP %s | SBL %s" % (x[0] or "-", x[1] or "-") for x in o)
CLAIM = r"both (?:editions|texts|Greek|witnesses)|either (?:edition|witness)|RP (?:and|as in) SBLGNT|SBLGNT (?:alike|agree)|editions (?:differ|agree|part|have|print|read)|in both|same words|word for word|not (?:in|in the) SBLGNT|SBLGNT (?:has no|lacks|omits|does not|alone|only|reads|leaves|puts|orders|spells|moves|gives|adds|stops|begins|passes)|RP (?:has|reads|adds|lacks|omits|leaves|puts|orders|alone|only|is longer|names|gives)|RP(?:'s)? (?:only|alone)|SBLGNT|signs?\b.*variant"
REF = re.compile(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?:-(\d{1,3}))?(?![\d:])")
SAME = r"both (?:editions|texts|Greek|witnesses)|either (?:edition|witness)|alike|agree|in both|same words|do not differ|no difference|the same"; DIF = r"differ|part here|RP only|RP alone|SBLGNT alone|SBLGNT only|not in SBLGNT|where SBLGNT|SBLGNT (?:has no|lacks|omits|does not|alone|only|reads|leaves|puts|orders|spells|moves|adds|stops|begins|passes)|RP (?:adds|lacks|omits|alone|only|is longer)|but not|longer|shorter|instead|while"
out = []
for r in (json.loads(l) for l in (L / "close/rows_final.v1.jsonl").read_text(encoding="utf-8").split("\n") if l):
    for f, x in r.items():
        if f.startswith("writer") or f in ("decision_id", "span", "boundary_evidence_refs"): continue
        for s in ([str(y) for y in x] if isinstance(x, list) else re.split(r"(?<=[.)])\s+(?=[A-Z\d“])", x) if isinstance(x, str) else []):
            if not re.search(CLAIM, s): continue
            vs = []
            for m in REF.finditer(s): vs += [(int(m[1]), k) for k in range(int(m[2]), int(m[3] or m[2]) + 1)]
            vs = [v for v in dict.fromkeys(vs) if v in T["rp"] or v in T["sbl"]]; d = {"%d:%d" % v: diff(v) for v in vs[:9]}; bad = []
            for g, w, ref in re.findall(r"((?:[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f’᾽,·;⸀⸁⸂⸃⸄⸅]+[ .]?)+)\s?\((RP|SBLGNT)\)[ ,]*(?:at )?(?:\[?(?:rp|sbl):Luke\.(\d+\.\d+)\]?)?", s):
                ks = [key(t) for t in g.split() if key(t)]; W = T["rp" if w == "RP" else "sbl"]; at = [tuple(map(int, ref.split(".")))] if ref else vs or list(W)
                if ks and not any(k[i:i + len(ks)] == ks for v in at for k in [[t[1] for t in W.get(v, [])]] for i in range(len(k))): bad.append((g.strip(), w, ref))
            same, dif = bool(re.search(SAME, s)), bool(re.search(DIF, s)); kinds = {k for k, _ in d.values()}
            mark = bool(re.search(r"\bsigns?\b|signed|marks? variants?|variant sites?", s)) and not dif and not same
            verdict = "read"
            if bad: verdict = "read: a quotation does not stand there"
            elif mark: verdict = "marks: checked by check_mark_claims.py"
            elif same and not dif and d and kinds <= {"same", "spelling"}: verdict = "holds: the verses named have the same words in both"
            elif not same and not dif and not re.search(CLAIM.replace("|SBLGNT|", "|"), s): verdict = "names SBLGNT without comparing"
            out.append({"id": r["decision_id"], "field": f, "says": s, "verdict": verdict, "verses": d, "not_found": bad})
print(len(out), dict(collections.Counter(e["verdict"].split(":")[0] for e in out)), "quotations not found:", sum(len(e["not_found"]) for e in out))
if "--print" in sys.argv:
    for e in out:
        if e["verdict"].startswith("read"):
            t = re.sub(r"\s?\[?(?:rp|sbl|web):Luke\.(\d+)\.(\d+)\]?,?", "", re.sub(r"\((?:EXTRACTED|INFERRED|MEASURED|REPORTED)\)", "", e["says"])); print("%s %s| %s" % (e["id"][-3:], e["field"][:5], t[:300]))
            if e["not_found"]: print("   NOT FOUND", e["not_found"])
            for v, (k, w) in e["verses"].items(): print("    %s %s %s" % (v, k, w[:170])) if k != "same" else None
            if e["verses"] and all(k == "same" for k, _ in e["verses"].values()): print("    all same:", " ".join(e["verses"]))
Path(sys.argv[2]).write_bytes((json.dumps({"schema": "luke_edition_claims.v1", "statements": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
