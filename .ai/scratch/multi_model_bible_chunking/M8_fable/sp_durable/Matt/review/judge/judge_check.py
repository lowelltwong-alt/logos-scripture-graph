"""Checks and freezes the judge's three files, in order. Step `first`: the judge's own division, made before any argument was read. Step `draft`: its first ruling, made before the rows were read. Step `final`: the ruling.
Each passing step records the file's digest in <step>.frozen.json; a later step refuses if an earlier file changed. The final step writes ruling_checked.json. Reads no transcript and decides nothing.
usage: judge_check.py --out OUT --step first|draft|final"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); HERE = Path(__file__).resolve().parent
NAME = {"first": "FIRST.json", "draft": "DRAFT.json", "final": "RULING.json"}; PASSAGES = "ABCDEFGHIJKL"; CLOSE = ("clear", "close", "very close")
sha = lambda b: hashlib.sha256(b).hexdigest(); cv = lambda v: tuple(map(int, v.split(":")))
def die(m): raise SystemExit("REFUSED: " + m)
def verses(p):
    out, v = {}, None
    for l in p.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"## (\d+:\d+)", l); v = m.group(1) if m else v
        if v and re.match(r"(RP|SBL|WEB): ", l): out.setdefault(v, []).append(l.split(": ", 1)[1])
    return out
def nz(s): return " ".join(re.findall(r"[^\W_]+", "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("ς", "σ")) if not unicodedata.combining(c))))
def load(out, step):
    b = (out / NAME[step]).read_bytes()
    try: return b, json.loads(b.decode("utf-8"))
    except ValueError as e: die("%s is not readable JSON: %s" % (NAME[step], e))
def first(d, V, order):
    if sorted(d.get("passages", {})) != sorted(PASSAGES): die("passages must be exactly %s" % ", ".join(PASSAGES))
    for p, x in d["passages"].items():
        for s in [y.get("seam") for y in x["seams"]] + x["unsure"]:
            m = re.fullmatch(r"(\d+:\d+)/(\d+:\d+)", s or "")
            if not m or m.group(1) not in V or m.group(2) not in V or order.index(m.group(2)) != order.index(m.group(1)) + 1: die("passage %s: %r is not a seam between two neighbouring verses of J1" % (p, s))
        if any(len(y.get("why", "")) < 20 for y in x["seams"]): die("passage %s: every seam needs its reason, `why`" % p)
def ruling(d, V, order, rows, final, STRETCH, FORM):
    P = {x.get("place"): x for x in d.get("places", [])}
    if sorted(P) != sorted(STRETCH) or len(d["places"]) != len(STRETCH): die("places must be exactly %s, each once" % ", ".join(STRETCH))
    if len(d.get("formula_rule", "")) < 40: die("formula_rule: say in full the one rule you applied to Part 1 of J2"); 
    forms, touched, all_ = {}, {}, []
    for p, x in P.items():
        sp = [re.fullmatch(r"Matt\.(\d+)\.(\d+)-Matt\.(\d+)\.(\d+)", s) for s in x.get("division", [])]
        if not sp or None in sp: die("place %s: division is a list like [\"Matt.C.V-Matt.C.V\"]" % p)
        sp = [("%s:%s" % m.group(1, 2), "%s:%s" % m.group(3, 4)) for m in sp]; a, b = STRETCH[p].split("-")
        if any(v not in V for s in sp for v in s): die("place %s: a verse outside J1" % p)
        ix = [(order.index(s), order.index(e)) for s, e in sp]
        if any(s > e for s, e in ix) or any(ix[i][1] + 1 != ix[i + 1][0] for i in range(len(ix) - 1)): die("place %s: the units must follow each other without a gap or an overlap" % p)
        if ix[0][0] > order.index(a) or ix[-1][1] < order.index(b): die("place %s: the units must cover all of %s" % (p, STRETCH[p]))
        all_.append((ix[0][0], ix[-1][1], p))
        if x.get("closeness") not in CLOSE: die("place %s: closeness is one of %s" % (p, ", ".join(CLOSE)))
        for k, n in (("why", 80), ("against", 40), ("would_change", 20), ("own_first", 10)):
            if len(x.get(k, "")) < n: die("place %s: `%s` is missing or too short to use" % (p, k))
        if len(x.get("words", [])) < 2: die("place %s: `words` needs two entries or more" % p)
        for w in x["words"]:
            if len(nz(w.get("words", ""))) < 4 or w.get("ref") not in V or not any((" " + nz(w["words"]) + " ") in " " + nz(t) + " " for t in V[w["ref"]]): die("place %s: %r does not stand in %s in any of the three texts" % (p, w.get("words"), w.get("ref")))
        if p in FORM:
            f, e = FORM[p]; u = next(s for s in sp if order.index(s[0]) <= order.index(f) <= order.index(s[1])); forms[p] = "stays with the speech" if u[0] != f else "a unit of its own" if u[1] == e else "opens what follows"
        if final:
            hit = [r for r in rows if order.index(r[1]) <= ix[-1][1] and order.index(r[2]) >= ix[0][0]]
            if order.index(hit[0][1]) != ix[0][0] or order.index(hit[-1][2]) != ix[-1][1]: die("place %s: your units begin or end inside a row of J3; carry the division to that row's edge, or say what becomes of the rest by giving its units too" % p)
            touched[p] = [r[0] for r in hit]
    all_.sort()
    if any(all_[i][1] >= all_[i + 1][0] for i in range(len(all_) - 1)): die("two places cover the same verse")
    if len(set(forms.values())) > 1 and len(d.get("formula_exceptions", "")) < 40: die("the sentences of Part 1 are not treated alike (%s): give the textual reason in formula_exceptions" % forms)
    for k in ("rows_false", "open_questions"):
        if not isinstance(d.get(k), list): die("%s must be a list; an empty list is a good answer" % k)
    return forms, touched
def run(out, step, here):
    man = json.loads((here / "files.json").read_text(encoding="utf-8")); b = (here / "J1_text.md").read_bytes()
    if sha(b) != man["J1_text.md"]["sha256"]: die("J1_text.md is not at its digest")
    V = verses(here / "J1_text.md"); order = man["verse_order"]; steps = ["first", "draft", "final"]; seen = {}
    for s in steps[:steps.index(step)]:
        fz = out / (s + ".frozen.json")
        if not fz.exists(): die("step %s has not passed yet" % s)
        if json.loads(fz.read_text(encoding="utf-8"))["sha256"] != sha((out / NAME[s]).read_bytes()): die("%s was changed after its step passed" % NAME[s])
        seen[s] = sha((out / NAME[s]).read_bytes())
    b, d = load(out, step)
    if (out / (step + ".frozen.json")).exists() and step != "final": die("step %s has already passed; its file is closed" % step)
    if step == "first":
        first(d, V, order); rep = {"passages": len(d["passages"]), "seams": sum(len(x["seams"]) for x in d["passages"].values()), "unsure": sum(len(x["unsure"]) for x in d["passages"].values())}
    else:
        forms, touched = ruling(d, V, order, [tuple(r) for r in man["rows"]], step == "final", man["stretch"], man["formulas"]); rep = {"places": len(d["places"]), "formulas": forms, "very_close": [x["place"] for x in d["places"] if x["closeness"] == "very close"]}
        if step == "final":
            dr = {x["place"]: x["division"] for x in json.loads((out / "DRAFT.json").read_text(encoding="utf-8"))["places"]}; ch = [x["place"] for x in d["places"] if x["division"] != dr[x["place"]]]
            if any(len(x.get("changed_after_rows", "")) < 40 for x in d["places"] if x["place"] in ch): die("say in changed_after_rows what in the rows changed your ruling at %s" % ", ".join(ch))
            rep.update(changed_after_rows=ch, rows_touched=touched); body = (json.dumps({"schema": "m8_matt_judge_ruling.v1", "files": dict(seen, final=sha(b)), "report": rep, "ruling": d, "limit": "one reader's ruling; form checked, judgment not"}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (out / "ruling_checked.json").write_bytes(body); rep["ruling_checked_sha256"] = sha(body)
    (out / (step + ".frozen.json")).write_bytes((json.dumps({"step": step, "file": NAME[step], "sha256": sha(b)}) + "\n").encode("utf-8")); print(json.dumps({"step": step, "pass": True, **rep}, ensure_ascii=False)); return rep
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); ap.add_argument("--step", choices=list(NAME), required=True); a = ap.parse_args()
    run(Path(a.out), a.step, HERE)
