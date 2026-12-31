"""Step c (T7) analysis: for each word of the parse-disagreement record, the final row whose span holds its verse, whether the verse is the
row's first or last verse (an edge) or inside, and every field of that row (and of the neighbouring row at an edge) that quotes the word (by
its letters, accents and punctuation set aside), names its Strong's number, or cites its word id. Read-only; writes OUT.json and prints one
line per word.
usage: t7_locate.py PARSE_V1.json ROWS.jsonl OUT.json"""
import json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8")
pp, rp, op = sys.argv[1:4]
P = json.load(open(pp, encoding="utf-8")); R = [json.loads(l) for l in open(rp, encoding="utf-8") if l.strip()]
sk = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if c.isalpha()).lower()  # noqa: E731


def span(s):
    m = re.fullmatch(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)", s); a, b, c, d = map(int, m.groups()); return (a, b), (c, d)


def strings(o, path=""):
    if isinstance(o, str): yield path, o
    elif isinstance(o, dict):
        for k, v in o.items(): yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strings(v, f"{path}[{i}]")


def hits(row, words, strongs, wid):
    out = []
    for f, t in strings(row):
        toks = {sk(x) for x in re.findall(r"[^\s«»“”\"'()\[\],.;:·]+", t)}
        why = [w for w in words if sk(w) and sk(w) in toks] + [g for g in strongs if g in t] + ([wid] if wid and wid in t else [])
        if why: out.append({"field": f, "matched": sorted(set(why))})
    return out


res = []
for x in P["entries"]:
    c, v = map(int, x["verse"].split(":")); key = (c, v)
    i = [j for j, r in enumerate(R) if span(r["span"])[0] <= key <= span(r["span"])[1]]
    assert len(i) == 1, (x["verse"], i); r = R[i[0]]; a, b = span(r["span"])
    pos = "first verse" if key == a else ("last verse" if key == b else "inside")
    wid = re.search(r"word id (rp:Acts\.[\d.:]+)", x["rp_source"]); wid = wid.group(1) if wid else None
    words = [x["rp_word"], x["sbl_word"]]
    h = hits(r, words, x.get("strongs", []), wid)
    nb = None
    if pos != "inside":
        n = R[i[0] - 1] if pos == "first verse" and i[0] > 0 else (R[i[0] + 1] if pos == "last verse" and i[0] + 1 < len(R) else None)
        if n: nb = {"decision_id": n["decision_id"], "span": n["span"], "hits": hits(n, words, x.get("strongs", []), wid)}
    res.append({"verse": x["verse"], "decision_id": r["decision_id"], "span": r["span"], "position": pos, "row_hits": h, "neighbour": nb,
                "differs_in": x["differs_in"], "rp_word": x["rp_word"], "sbl_word": x["sbl_word"]})
with open(op, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
for y in res:
    nh = len(y["neighbour"]["hits"]) if y["neighbour"] else "-"
    print(y["verse"], y["decision_id"][-3:], y["span"], y["position"], "| row hits", [(z["field"], z["matched"]) for z in y["row_hits"]], "| neighbour hits", nh, "|", y["rp_word"], list(y["differs_in"]))
