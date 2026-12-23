"""Print the saved record of one Hebrews decision, one layer at a time, straight from the pinned files. It selects and prints; it judges nothing.
This version reads the final record (rc_view.py read the draft that lane K1 checked).
usage: rc_view2.py text ID | reasons ID | reviewers ID | entry ID | story ID | words | front | search REGEX [FILE...] | list
text: the verses, two before and two after, in RP, SBLGNT and the WEB. reasons: the row's own reasons. reviewers: both blind readers, the requests and both confirm readers on this row,
and every book-level or end-review item of a reader that names the row or its span. entry: the disputes entry without its story. story: the story alone.
words: the words the two editions parse differently, each with the answer on whether the boundary rests on it. front: the parts of DISPUTES_Heb.md that are not made from one entry.
search: every string in every field of every record (rows, RF, RS, C1, C2, requests, disputes, strategy) that matches. Use it before you accept or make any claim that something is absent."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); H = Path(__file__).resolve().parents[1]; T = H / "decision_trail"; J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
F = {"rows": H / "review/Heb_rows.v3.jsonl", "RF": T / "readers/RF/review_RF.json", "RS": T / "readers/RS/review_RS.json", "C1": T / "readers/C1/confirm_C1.json", "C2": T / "readers/C2/confirm_C2.json", "requests": T / "request_origin.v2.json", "disputes": H / "disputes.json", "words": T / "greek_disagreements.v5.json", "strategy": H / "book_strategy_Heb.md"}
def rows(): return {r["decision_id"]: r for r in (json.loads(l) for l in F["rows"].read_text(encoding="utf-8").split("\n") if l)}
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "[%s]" % (v.get("decision_id", i) if isinstance(v, dict) else i))
    elif o is not None: yield p, str(o)
def show(o, p=""):
    for k, s in walk(o, p): print("  %s: %s" % (k.lstrip("."), s))
def verses(f): return [(tuple(map(int, l.split("\t")[0].split(".")[-2:])), l.split("\t", 1)[1]) for l in (H / f).read_text(encoding="utf-8").split("\n") if "\t" in l]
def web():
    c = re.split(r"===== HEBREWS (\d+) =====", (H / "Heb_web_clean.txt").read_text(encoding="utf-8")); out = []
    for i in range(1, len(c), 2):
        v = re.split(r"\[v\]\s+(\d+)\s", c[i + 1])
        out += [((int(c[i]), int(v[j])), re.sub(r"\s+", " ", v[j + 1]).strip()) for j in range(1, len(v), 2)]
    return out
cmd, *a = sys.argv[1:] or ["help"]; R = rows()
if cmd == "list": [print(k, r["span"], r["confidence"]) for k, r in R.items()]; sys.exit()
if cmd == "search":
    rx = re.compile(a[0]); n = 0
    for f in (a[1:] or F):
        src = ([("line %d" % i, l) for i, l in enumerate(F[f].read_text(encoding="utf-8").split("\n"), 1)] if f == "strategy" else walk(list(R.values())) if f == "rows" else walk(J(F[f])))
        for p, s in src:
            for m in list(rx.finditer(s))[:3]: n += 1; print("%s%s | ...%s..." % (f, p if p[0] == "[" else " " + p, s[max(0, m.start() - 90):m.end() + 110].replace("\n", " ")))
    print("MATCHES", n); sys.exit()
if cmd == "words":
    for i, p in enumerate(J(F["words"])["pairs"], 1): print("%d. %s row %s %s%s%s\n   RP %s %s %s | SBLGNT %s %s %s\n   boundary_rests_on_it: %s\n   rests_said_by: %s" % (i, p["verse"], p["row"], p["row_span"], " (first verse)" if p["in_first_verse"] else "", " (last verse)" if p["in_last_verse"] else "", p["rp"]["word"], p["rp"]["code"], p["rp"]["reads"], p["sbl"]["word"], p["sbl"]["code"], p["sbl"]["reads"], p["boundary_rests_on_it"], " | ".join(p["rests_said_by"])))
    sys.exit()
if cmd == "front":
    t = re.split(r"(?m)^(?=## )", (H / "DISPUTES_Heb.md").read_text(encoding="utf-8")); print("".join(x for x in t if not re.match(r"## [2-5]\.", x))); sys.exit()
if cmd not in ("text", "reasons", "reviewers", "entry", "story") or len(a) != 1: raise SystemExit(__doc__)
k = a[0] if a[0].startswith("M8-") else "M8-Heb-" + a[0]; r = R[k]; print("==", k, r["span"], "confidence", r["confidence"])
if cmd == "text":
    s, e = [tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-")]
    for name, vs in (("RP", verses("Heb_rp.txt")), ("SBLGNT", verses("Heb_sbl.txt")), ("WEB", web())):
        ids = [v for v, _ in vs]; i, j = ids.index(s), ids.index(e); print("--", name)
        for n in range(max(0, i - 2), min(len(vs), j + 3)): print(" ", ">" if i <= n <= j else " ", "%d:%d" % vs[n][0], vs[n][1])
elif cmd == "reasons": show({f: r[f] for f in ("boundary_rationale", "strongest_rejected_alternative", "confidence_reason", "boundary_evidence_refs", "device_notes", "lxx_vs_mt", "literature_type_guess", "parent_collection")})
elif cmd == "reviewers":
    s, e = r["span"].split("-")
    for n in ("RF", "RS"):
        d = J(F[n]); print("--", n, d["reviewer_model"]); show(next(x for x in d["rows"] if x["decision_id"] == k))
        for f in ("open_end_rulings", "end_review", "book_level"):
            for i, x in enumerate(d[f]):
                t = json.dumps(x, ensure_ascii=False)
                if any(q in t for q in (k, s, e, s[4:].replace(".", ":") , e[4:].replace(".", ":"))): print("  %s %s[%d]: %s" % (n, f, i, t))
    print("-- requests"); [show(x, "change %s" % x["change"]) for x in J(F["requests"])["changes"] if x["decision_id"] == k]
    for n in ("C1", "C2"):
        d = J(F[n]); print("--", n, d["reviewer_model"])
        for f in ("changes", "rows", "left_behind"): [show(x, f) for x in d[f] if x["decision_id"] == k]
else:
    d = [x for x in J(F["disputes"])["entries"] if x["decision_id"] == k]
    if not d: print("  no entry in the disputes record")
    for x in d: print("  " + x["story"]) if cmd == "story" else show({f: v for f, v in x.items() if f != "story"})
