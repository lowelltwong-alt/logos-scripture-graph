"""v5 (mk_rc_view_v5.py): rows b8, change list and log b1-b8 (v4: b7), every routed_items addendum by glob, the newest greek_disagreements. Print the saved record of one Matthew decision, one layer at a time, straight from the filed files. It selects and prints; it judges nothing.
usage: rc_view.v3.py list | text ID | reasons ID | readers ID | changes ID | endreview ID | entry ID | story ID | words | search REGEX [KEY...]
ID: the final number (M8-Matt-041 or 041). list: every final passage, its confidence, and whether the record holds an entry for it.
text: the verses, two before and two after, in RP, SBLGNT and the WEB. reasons: the final row's own fields.
readers: what both blind readers saved about this passage (under the old numbers it had when they read it, which the crosswalk gives), their questions for the end review that name its verses,
the judge's places that cover it, and the confirm readers' verdicts on it. changes: the change-list items and the fix log on it. endreview: every end-review item that names it.
entry: the disputes entry without its story. story: the story fields, each sentence with the files and places it rests on. words: the words the two editions parse differently.
search: every string in every field of every record that matches (KEYS: rows, reviewed, RS, RF, confirm, judge, fixlist, fixlog, endreview, disputes, strategy, crosswalk). Use it before you accept or make any claim that something is absent.
v3 (the lean viewer, by the orchestrating session's ruling of 2026-12-22): `reasons` leaves out only the bookkeeping fields book, model_id, chunk_index*, review_status, language,
parent_collection, writer_*, non_authorizing*, strong_or_hebrew_tags_used and wj_or*; and a line longer than 1000 characters goes on in lines that begin "    ... ", so that nothing is cut."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(__file__).resolve().parents[2]; T = B / "decision_trail"; R1 = B / "review/r1"; J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
WRAP = 1000
class _Wrap:
    """Every line out whole: a long line goes on in continuation lines."""
    def __init__(s, o): s.o, s.buf = o, ""
    def write(s, x):
        s.buf += x; *done, s.buf = s.buf.split("\n")
        for l in done: s.emit(l)
        return len(x)
    def emit(s, l):
        while len(l) > WRAP: s.o.write(l[:WRAP] + "\n"); l = "    ... " + l[WRAP:]
        s.o.write(l + "\n")
    def flush(s):
        if s.buf: s.emit(s.buf); s.buf = ""
        s.o.flush()
import atexit  # noqa: E402
sys.stdout = _Wrap(sys.stdout); atexit.register(sys.stdout.flush)
BOOKKEEPING = re.compile(r"(book|model_id|chunk_index\w*|review_status|language|parent_collection|writer_\w*|non_authorizing\w*|strong_or_hebrew_tags_used|wj_or\w*)")
F = {"rows": R1 / "rows_fixed.b8.jsonl", "reviewed": R1 / "reviewed_rows.jsonl", "RS": T / "readers/RS/review_RS.json", "RF": T / "readers/RF/review_RF.json", "confirm": R1 / "confirm/joined/confirm.json",
     "judge": T / "judge/RULING.json", "fixlist": R1 / "FIX_LIST.b1-b8.json", "fixlog": R1 / "FIX_LOG.b1-b8.json", "disputes": B / "disputes.json", "strategy": B / "book_strategy_Matt.md", "crosswalk": T / "Matt_number_crosswalk.v2.json",
     "endreview": [B / "fable_end_review" / "routed_items.v1.jsonl"] + sorted((B / "fable_end_review").glob("routed_items.addendum_*.jsonl"), key=lambda p: int(p.name.split("_")[-1].split(".")[0])), "words": max(T.glob("greek_disagreements.v*.json"), key=lambda p: int(p.name.split(".v")[1].split(".")[0]))}  # v4
L = lambda p: [json.loads(l) for l in Path(p).read_text(encoding="utf-8").split("\n") if l.strip()]  # noqa: E731
def load(k):
    if k in ("rows", "reviewed"): return L(F[k])
    if k == "endreview": return [x for p in F[k] for x in L(p)]
    if k == "strategy": return [("line %d" % i, l) for i, l in enumerate(F[k].read_text(encoding="utf-8").split("\n"), 1)]
    return J(F[k])
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "[%s]" % (v.get("decision_id") or v.get("id") or i if isinstance(v, dict) else i))
    elif o is not None: yield p, str(o)
def show(o, p=""):
    for k, s in walk(o, p): print("  %s: %s" % (k.lstrip("."), s))
pt = lambda s: [tuple(map(int, x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", s)]  # noqa: E731
def verses(f): return [(tuple(map(int, l.split("\t")[0].split(".")[-2:])), l.split("\t", 1)[1]) for l in (B / f).read_text(encoding="utf-8").split("\n") if "\t" in l]
def web():
    c = re.split(r"===== MATTHEW (\d+) =====", (B / "Matt_web_clean.txt").read_text(encoding="utf-8")); out = []
    for i in range(1, len(c), 2):
        v = re.split(r"\[v\]\s+(\d+)\s", c[i + 1]); out += [((int(c[i]), int(v[j])), re.sub(r"\s+", " ", v[j + 1]).strip()) for j in range(1, len(v), 2)]
    return out
cmd, *a = sys.argv[1:] or ["help"]; R = {r["decision_id"]: r for r in load("rows")}
if cmd == "list":
    E = {e["decision_id"] for e in load("disputes")["entries"]}; [print(k, r["span"], r["confidence"], "entry" if k in E else "-") for k, r in R.items()]; sys.exit()
if cmd == "search":
    rx = re.compile(a[0]); n = 0
    for k in (a[1:] or [x for x in F if x != "words"]):
        for p, s in (load(k) if k == "strategy" else walk(load(k))):
            for m in list(rx.finditer(s))[:3]: n += 1; print("%s%s | ...%s..." % (k, p if p[:1] == "[" else " " + p, s[max(0, m.start() - 90):m.end() + 110].replace("\n", " ")))
    print("MATCHES", n); sys.exit()
if cmd == "words":
    for i, p in enumerate(load("words")["pairs"], 1): print("%d." % i, json.dumps(p, ensure_ascii=False))
    sys.exit()
if cmd not in ("text", "reasons", "readers", "changes", "endreview", "entry", "story") or len(a) != 1: raise SystemExit(__doc__)
k = a[0] if a[0].startswith("M8-") else "M8-Matt-%03d" % int(a[0]); r = R[k]; s, e = pt(r["span"])[0], pt(r["span"])[-1]; print("==", k, r["span"], "confidence", r["confidence"])
cw = load("crosswalk")["rows"]; old = sorted({x["reviewed_decision_id"] for x in cw if any(f["decision_id"] == k for f in x["final"])})
vs = lambda t: [tuple(map(int, x)) for x in re.findall(r"(?<![\d.])(\d{1,2}):(\d{1,3})(?![\d])", t)] + pt(t)  # noqa: E731
near = lambda t: any(s <= v <= e for v in vs(t))  # noqa: E731
if cmd == "text":
    for name, V in (("RP", verses("Matt_rp.txt")), ("SBLGNT", verses("Matt_sbl.txt")), ("WEB", web())):
        ids = [v for v, _ in V]; miss = [v for v in (s, e) if v not in ids]; ins = [n for n, v in enumerate(ids) if s <= v <= e]
        i, j = (ids.index(s), ids.index(e)) if not miss else (ins[0], ins[-1]); print("--", name)
        if miss: print("  (not in %s: %s)" % (name, ", ".join("%d:%d" % v for v in miss)))
        for n in range(max(0, i - 2), min(len(V), j + 3)): print(" ", ">" if i <= n <= j else " ", "%d:%d" % V[n][0], V[n][1])
elif cmd == "reasons": show({f: v for f, v in r.items() if f != "decision_id" and not BOOKKEEPING.fullmatch(f)})
elif cmd == "readers":
    print("-- the numbers this passage had when the blind readers read it:", ", ".join("%s (%s)" % (o, next(x["reviewed_verses"] for x in cw if x["reviewed_decision_id"] == o)) for o in old))
    for n in ("RS", "RF"):
        d = load(n); print("--", n, d["reviewer_model"])
        for x in d["rows"]:
            if x["decision_id"] in old: show(x, x["decision_id"])
        for f in ("open_end_rulings", "end_review", "own_seams"):
            for i, x in enumerate(d.get(f) or []):
                t = json.dumps(x, ensure_ascii=False)
                if near(t) or any(o in t for o in old + [k]): print("  %s %s[%d]: %s" % (n, f, i, t))
    print("-- the judge"); [show(p, "place %s" % p.get("place")) for p in load("judge")["places"] if near(json.dumps(p.get("division", ""), ensure_ascii=False) + " " + str(p.get("place")))]
    print("-- the confirm readers (joined record)"); d = load("confirm"); [show(x) for x in d["rows"] if x["decision_id"] == k]; [show(x) for x in d.get("items") or [] if k in json.dumps(x)]
elif cmd == "changes":
    for n in ("fixlist", "fixlog"):
        print("--", n); [show(x, "item %s" % x.get("n")) for x in load(n)["items"] if any(o in json.dumps(x) for o in old + [k])]
elif cmd == "endreview": [show(x, x["id"]) for x in load("endreview") if k in x.get("decision_ids", []) or any(o in json.dumps(x) for o in old)]
else:
    en = next((x for x in load("disputes")["entries"] if x["decision_id"] == k), None)
    if not en: print("no entry: this passage is not among the hard decisions"); sys.exit()
    if cmd == "entry": show({f: v for f, v in en.items() if f not in ("story", "sources", "would_change_it", "still_open")})
    else:
        for f in ("story", "would_change_it", "still_open"):
            print("--", f); S = [x for x in re.split(r"(?<=[.?!])\s+", (en[f] if isinstance(en[f], str) else " ".join(en[f])).strip()) if x]
            for i, x in enumerate(S): print("  [%d] %s\n      rests on: %s" % (i + 1, x, " | ".join(en["sources"].get(f, [[]] * len(S))[i]) if i < len(en["sources"].get(f, [])) else "-"))
        print("-- reason (in the ruling)\n ", en["ruling"]["reason"]); print("  rests on:", en["sources"].get("reason"))
