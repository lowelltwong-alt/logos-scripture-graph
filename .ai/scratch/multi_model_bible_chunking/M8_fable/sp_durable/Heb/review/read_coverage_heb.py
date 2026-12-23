"""How much of the Hebrews rows and verses a reader lane really had in front of it, measured from the harness record of the lane, never from what the lane says.
Adapted from Matt/review/read_coverage.py. Hebrews' readers had no packets: each printed the rows and verses with its own scripts. So the SOURCE is cut into pieces of 80 characters
(every string of every field of every row; every verse of each of the three texts), and a piece counts as seen if it stands in a tool result the lane got back. The lane's own words, the
commands it typed and the harness's full copy of a cut result (toolUseResult) do not count. It shows what was displayed, never whether it was weighed.
Values under 20 characters (a confidence word, a flag, a tag) can't be proven by a text match; they are left out of the shares and counted apart. A piece that stands in more than one row
proves less; the number of such pieces is given.
usage: read_coverage_heb.py RECORD.jsonl HEB_FOLDER ROWS.jsonl [--only IDS.json] [--changes CHANGES.json] [--extra NAME=FILE.json] [--need 0.99] [--cut N] [--out OUT.json]
  --only: a reader's own record; its rows[].decision_id are the rows measured.  --cut N: keep only the first half of tool result N (a planted failure).
       read_coverage_heb.py --selftest"""
import argparse, collections, difflib, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")


def norm(s):
    s = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m.group(1), 16)), s).replace('\\"', '"').replace("\\n", " ")
    s = re.sub("[\u2e00-\u2e0d\u00b6]", "", unicodedata.normalize("NFC", s)).replace("\u02bc", "\u2019")  # critical signs and pilcrows are not text
    return re.sub(r"\s+", " ", s).strip()


def results(rec):
    out = []
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict)); out.append(re.sub(r"(?m)^ *\d+[\t\u2192]", "", t))
    return out


def pieces(s, n=80):
    s = norm(s)
    if len(s) < 20: return []
    p = [s[i:i + n] for i in range(0, len(s), n)]
    if len(p) > 1 and len(p[-1]) < 20: p[-2:] = [p[-2] + p[-1]]
    return p


def strings(o):
    if isinstance(o, str): return [o]
    if isinstance(o, dict): return [x for v in o.values() for x in strings(v)]
    if isinstance(o, (list, tuple)): return [x for v in o for x in strings(v)]
    return []


def measure(items, seen):
    """items: (unit, part, text). Shares by unit, by part and by (unit, part), and the pieces not seen."""
    T = collections.defaultdict(lambda: [0, 0]); un = []
    for u, p, s in items:
        for x in pieces(s):
            ok = x in seen
            for k in (("all",), ("unit", u), ("part", p), ("both", u, p)): T[k][0] += len(x); T[k][1] += len(x) * ok
            if not ok: un.append((u, p, x))
    return T, un


def verses(H):
    out = []
    for ed, f in (("RP Greek", "Heb_rp.txt"), ("SBLGNT Greek", "Heb_sbl.txt")):
        for l in (H / f).read_text(encoding="utf-8").split("\n"):
            m = re.match(r"(Heb\.\d+\.\d+)\t(.+)", l)
            if m: out.append((m.group(1), ed, m.group(2)))
    ch = v = None
    for l in (H / "Heb_web_clean.txt").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"=+ HEBREWS (\d+)", l); n = re.match(r"\s*\[v\] (\d+) (.*)", l)
        if m: ch, v = m.group(1), None; continue
        if n: v, l = n.group(1), n.group(2)
        l = re.sub(r"^\s*(\|\w+|\u00b6)\s*", "", l)
        if ch and v and l.strip(): out.append(("Heb.%s.%s" % (ch, v), "WEB English", l))
    return out


def plain(w): return re.sub(r"[^\u03b1-\u03c9]", "", "".join(c for c in unicodedata.normalize("NFD", w.lower()) if not unicodedata.combining(c))).replace("\u03c2", "\u03c3")


def stream(t): return " " + " ".join(w for w in (plain(x) for x in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+", t)) if w) + " "


def sites(vs):
    """The places where the letters of SBLGNT differ from RP's (accents, punctuation and signs aside). Changes with at most two unchanged words between them are one place, so a change of order is one place. Words that only stand
    in another verse because the two editions divide the verses differently are left out."""
    V = {e: {u: [w for w in (plain(x) for x in norm(t).split()) if w] for u, x, t in vs if x == e} for e in ("RP Greek", "SBLGNT Greek")}; out = []
    for u, b in V["SBLGNT Greek"].items():
        a = V["RP Greek"].get(u, []); h = []
        for op, i, j, k, l in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == "equal": continue
            if h and i - h[-1][1] <= 2: h[-1][1], h[-1][3] = j, l
            else: h.append([i, j, k, l])
        for i, j, k, l in h:
            if "".join(a[i:j]) != "".join(b[k:l]): out.append({"verse": u, "rp": a[i:j], "sblgnt": b[k:l], "before": b[max(0, k - 1):k], "after": b[l:l + 1]})
    return [d for d in out if not any(d is not e and (d["rp"] == e["sblgnt"] and not d["sblgnt"] or d["sblgnt"] == e["rp"] and not d["rp"]) and len(d["rp"] + d["sblgnt"]) > 3 for e in out)]


def differences(vs, res):
    """Was each place shown? Three ways count: (1) the SBLGNT words with the word before or after; (2) the SBLGNT words alone within 300 characters of the verse's number; (3) the words RP has more, within 300 characters of the
    verse's number and of the name SBL (a row that says in words what SBLGNT leaves out). RP's running text alone never counts."""
    N = [norm(t) for t in res]; st = "|".join(stream(t) for t in N); W = {}; out = []
    for d in sites(vs):
        c, v = d["verse"].split(".")[1:]; w = W.get(d["verse"])
        if w is None: w = W[d["verse"]] = [t[max(0, m.start() - 300):m.end() + 300] for t in N for m in re.finditer(r"(?<![\d:.])%s[.:]%s(?!\d)" % (c, v), t)]
        x = " ".join(d["sblgnt"]); y = " ".join(d["rp"]); near = [stream(t) for t in w]; f = lambda q: " " + " ".join(q) + " " in st
        how = 1 if (d["sblgnt"] and (d["before"] and f(d["before"] + d["sblgnt"]) or d["after"] and f(d["sblgnt"] + d["after"]))) or (not d["sblgnt"] and d["before"] and d["after"] and f(d["before"] + d["after"])) else 2 if x and len(x) > 2 and any(" " + x + " " in t for t in near) else 3 if y and any(" " + y + " " in stream(t) and "SBL" in t for t in w) else 0
        out.append((d["verse"], y or "-", x or "-", how))
    return out


def rowitems(rows): return [(r["decision_id"], k, s) for r in rows for k, v in r.items() for s in strings(v)]


def selftest():
    rows = [{"decision_id": "M8-Heb-%03d" % i, "a": "row %d alpha beta gamma delta " % i * 12, "b": "row %d words for the second field " % i * 12} for i in (1, 2)]; full = json.dumps(rows, ensure_ascii=False); it = rowitems(rows)
    msg = lambda b, **x: json.dumps(dict({"message": {"content": [b]}}, **x)); res = lambda s: {"type": "tool_result", "content": [{"type": "text", "text": s}]}; sh = lambda rec: (lambda t: t[1] / t[0])(measure(it, norm("\n".join(results(rec))))[0][("all",)])
    num = "\n".join("%6d\t%s" % (i, l) for i, l in enumerate("\n".join(s for _, _, s in it).split("\n"), 1)); esc = json.dumps(json.dumps(rows))
    T = {"whole": sh(msg(res(full))) == 1, "with line numbers": sh(msg(res(num))) == 1, "escaped": sh(msg(res(esc))) == 1, "cut in half": .3 < sh(msg(res(full[:len(full) // 2]))) < .7, "said, not shown": sh(msg({"type": "text", "text": full})) == 0,
         "typed in a command": sh(msg({"type": "tool_use", "id": "x", "name": "Bash", "input": {"command": full}})) == 0, "only in the harness's full copy": sh(msg(res("saved to a file"), toolUseResult={"stdout": full})) == 0}
    un = measure(it, norm(full[:len(full) // 2]))[1]; T["names the row not seen"] = {u for u, _, _ in un} == {"M8-Heb-002"} or "M8-Heb-002" in {u for u, _, _ in un}
    v = [("Heb.1.1", "RP Greek", "\u03c3\u03b1\u03c1\u03ba\u1f78\u03c2 \u03ba\u03b1\u1f76 \u03b1\u1f35\u03bc\u03b1\u03c4\u03bf\u03c2, \u03bb\u03cc\u03b3\u03bf\u03c2"), ("Heb.1.1", "SBLGNT Greek", "\u2e02\u03b1\u1f35\u03bc\u03b1\u03c4\u03bf\u03c2 \u03ba\u03b1\u1f76 \u03c3\u03b1\u03c1\u03ba\u03cc\u03c2\u2e03, \u03bb\u03cc\u03b3\u03bf\u03c2")]; g = lambda t: [x[3] > 0 for x in differences(v, [t])]
    T["a quotation without its comma shows the difference"] = all(g("At 1:1 SBLGNT reads \u2e02\u03b1\u1f35\u03bc\u03b1\u03c4\u03bf\u03c2 \u03ba\u03b1\u1f76 \u03c3\u03b1\u03c1\u03ba\u03cc\u03c2\u2e03 (sbl)")); T["the first edition's wording does not"] = not any(g(v[0][2])); T["the same words beside another verse do not"] = not any(g("At 12:14 SBLGNT reads \u03b1\u1f35\u03bc\u03b1\u03c4\u03bf\u03c2 \u03ba\u03b1\u1f76 \u03c3\u03b1\u03c1\u03ba\u03cc\u03c2")); T["one place, not three"] = len(sites(v)) == 1; T["halves in two results do not"] = not any(x[3] for x in differences(v, ["\u03b1\u1f35\u03bc\u03b1\u03c4\u03bf\u03c2", "\u03ba\u03b1\u1f76 \u03c3\u03b1\u03c1\u03ba\u03cc\u03c2"]))
    o = [("Heb.2.7", "RP Greek", "\u03ad\u03b3\u03c9 \u03bb\u03ad\u03b3\u03b5\u03b9 \u03ba\u03cd\u03c1\u03b9\u03bf\u03c2 \u03c4\u03ad\u03bb\u03bf\u03c2"), ("Heb.2.7", "SBLGNT Greek", "\u03ad\u03b3\u03c9 \u03c4\u03ad\u03bb\u03bf\u03c2")]; h = lambda t: differences(o, [t])[0][3]
    T["a row that says what is left out"] = h("At 2:7 SBLGNT leaves out \u03bb\u03ad\u03b3\u03b5\u03b9 \u03ba\u03cd\u03c1\u03b9\u03bf\u03c2") == 3 and h("2:7 " + o[0][2]) == 0 and h("SBLGNT leaves out \u03bb\u03ad\u03b3\u03b5\u03b9 \u03ba\u03cd\u03c1\u03b9\u03bf\u03c2 at 12:7") == 0
    print("selftest", "PASS" if all(T.values()) else "FAIL", T); return 0 if all(T.values()) else 1


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("record"); ap.add_argument("heb"); ap.add_argument("rows"); ap.add_argument("--only"); ap.add_argument("--changes"); ap.add_argument("--need", type=float, default=.99); ap.add_argument("--cut", type=int); ap.add_argument("--out"); a = ap.parse_args()
    res = results(Path(a.record).read_bytes().decode("utf-8"))
    if a.cut: res[a.cut - 1] = res[a.cut - 1][:len(res[a.cut - 1]) // 2]
    seen = norm("\n".join(res)); rows = [json.loads(l) for l in Path(a.rows).read_text(encoding="utf-8").split("\n") if l.strip()]
    if a.only: ids = {x["decision_id"] for x in json.loads(Path(a.only).read_text(encoding="utf-8"))["rows"]}; rows = [r for r in rows if r["decision_id"] in ids]
    it = rowitems(rows); cnt = collections.Counter(x for _, _, s in it for x in set(pieces(s))); vs = verses(Path(a.heb)); order = [u for u, e, _ in vs if e == "RP Greek"]
    if a.only:
        keep = set()
        for x in rows: m = x["span"].split("-"); keep |= set(order[order.index(m[0]):order.index(m[-1]) + 1])
        vs = [x for x in vs if x[0] in keep]
    rep = {"record": Path(a.record).name, "tool_results": len(res), "cut": a.cut, "rows_file": Path(a.rows).name, "rows_measured": len(rows), "need": a.need, "pieces_that_stand_in_more_than_one_place": sum(c > 1 for c in cnt.values()), "pieces": len(cnt)}
    f = lambda t: round(t[1] / t[0], 4) if t[0] else None
    sets = [("rows", it), ("verses", vs)] + ([("changes", [(str(c.get("decision_id")), k, s) for c in (lambda d: d if isinstance(d, list) else d.get("changes") or next(v for v in d.values() if isinstance(v, list)))(json.loads(Path(a.changes).read_text(encoding="utf-8"))) for k, v in c.items() for s in strings(v)])] if a.changes else [])
    bad = False
    for n, items in sets:
        T, un = measure(items, seen); rep[n] = {"share": f(T[("all",)]), "chars": T[("all",)][0], "by_part": {k[1]: {"share": f(v), "chars": v[0]} for k, v in T.items() if k[0] == "part"}, "by_unit": {k[1]: f(v) for k, v in T.items() if k[0] == "unit"},
            "units_with_something_unseen": {u: sorted({p for x, p, _ in un if x == u}) for u in dict.fromkeys(x for x, _, _ in un)}, "unseen_by_unit_and_part": {"%s | %s" % (k[1], k[2]): {"share": f(v), "unseen_chars": v[0] - v[1]} for k, v in T.items() if k[0] == "both" and v[1] < v[0]}, "unseen_pieces": [list(x) for x in un]}
        bad |= (rep[n]["share"] or 0) < a.need; print("%s: %.1f%% of %d chars" % (n, 100 * (rep[n]["share"] or 0), rep[n]["chars"]), "| under 99%:", {k: "%.1f%%" % (100 * v["share"]) for k, v in rep[n]["by_part"].items() if v["share"] < a.need})
    D = differences(vs, res); rep["where_sblgnt_differs_from_rp"] = {"places": len(D), "shown": sum(x[3] > 0 for x in D), "how": {k: sum(x[3] == i for x in D) for i, k in enumerate(("not shown", "its words with a neighbour", "its words beside the verse number", "said in words that SBLGNT leaves them out"))}, "not_shown": [{"verse": u, "rp": x, "sblgnt": y} for u, x, y, ok in D if not ok]}; print("places where SBLGNT differs from RP: %d, its wording shown at %d" % (len(D), sum(x[3] > 0 for x in D)))
    if a.out: Path(a.out).write_bytes((json.dumps(rep, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    return 1 if bad else 0


if __name__ == "__main__": sys.exit(selftest() if "--selftest" in sys.argv else main())
