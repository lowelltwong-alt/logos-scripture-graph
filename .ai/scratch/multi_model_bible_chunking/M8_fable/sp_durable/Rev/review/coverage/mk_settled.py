"""Whole-book ruling, first job: the points a judge settled while the reviewers' step notes were not all shown to it (settled_against.v2.json, parts 3, 5, 6, 8, 9, 10). Three Fable runs:
WBA the objections set aside (13 rows, all four reviewers' notes); WBB1, WBB2 the points settled between L2 and L2O (their notes). Per row three files: the row and the question, the notes, then what the first judge said."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; LN = ("L1", "L1F", "L2", "L2O"); sha = lambda b: hashlib.sha256(b).hexdigest(); H = Path(__file__).resolve().parent; sq = lambda s: re.sub(r"\s+", " ", s).strip()
src = (R / "review/makeup_W4/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]
J = lambda p: json.loads((R / p).read_text(encoding="utf-8")); JL = lambda p: [json.loads(x) for x in (R / p).read_text(encoding="utf-8").splitlines()]
items = json.loads((H.parent / "settled_against.v2.json").read_text(encoding="utf-8"))["items"]; aside = lambda x: x["kind"] == "finding" or x["ruling"] == "dismissed"
land = {}; acc = {}; lens = {}
for P in ("W3", "W5", "W6", "W8", "W9", "W10"):
    land.update({r["decision_id"]: r for r in JL("writer_landed/%s/%s_rows.jsonl" % (P, P))}); acc[P] = JL("review/accepted/%s_rows.jsonl" % P)
    for l in LN: lens[(l, P)] = J("review/landed/lens_%s_%s.json" % (l, P))
def vv(s): a = [int(z) for z in re.findall(r"\d+", s)]; return (a[0], a[1]), (a[2], a[3])
def over(i):
    a, b = vv(land[i]["span"]); return [r for r in acc[i.split("-")[0]] if not (vv(r["span"])[1] < a or vv(r["span"])[0] > b)]
def put(D, name, head, L, need):
    """One packet; cut into numbered files at a line break when it is over 38,000 characters."""
    W = [w for x in L for w in wrap(x)]; F, cur = [], []
    for w in W:
        if cur and sum(len(z) + 1 for z in cur) + len(w) > 37800: F.append(cur); cur = []
        cur.append(w)
    F.append(cur); t = "\n".join("\n".join(f) for f in F); miss = [x for x in need if sq(x) and sq(x) not in sq(t)]; assert not miss, (name, miss[:1]); D.mkdir(exist_ok=True); out = []
    for k, f in enumerate(F):
        n = name + ("" if len(F) == 1 else "_%d" % (k + 1)) + ".md"; b = "# %s%s\n" % (head, "" if len(F) == 1 else " (file %d of %d)" % (k + 1, len(F))) + "\n".join(f) + "\n"; assert max(map(len, b.split("\n"))) <= 1200, n
        (D / n).write_text(b, encoding="utf-8", newline="\n"); out.append({"file": n, "covers": head, "chars": len(b), "sha256": sha(b.encode("utf-8"))})
    return out
def ids(x): return re.findall(r"W\d+-\d{3}", x["row_id"])
def build(folder, pts, lanes, askfirst):
    D = H / folder; out = []; order = [i for i in land if any(i in ids(x) for x in pts)]; seen = {}
    for i in order:
        P = i.split("-")[0]; n = i.replace("-", "_"); v = land[i]["span"].replace("Rev.", "").replace(".", ":"); mine = [x for x in pts if i in ids(x)]; L, need = list(show(land[i])), list(leaves(land[i]))
        if askfirst:
            for x in mine:
                fs = [f for f in lens[(x["lane"], P)]["findings"] if f["id"] == x["finding_id"]] if x["kind"] == "finding" else []; q = fs or [{"claim_settled": x["finding"], "note": "a point settled between the two Greek reviewers; no finding was filed on it"}]
                for f in q: L += ["", "## THE OBJECTION OR POINT to rule on (%s)" % (x["finding_id"] or "no finding id")] + list(show(f)); need += list(leaves(f))
        else:
            for l in lanes:
                f = [z for z in lens[(l, P)]["findings"] if z["row_id"] == i]; need += [t for z in f for t in leaves(z)]; L += ["", "## FINDINGS of %s on this row: %d" % (l, len(f))] + [z for q in f for z in list(show(q)) + [""]]
        out += put(D, n + "_1_row", "%s, %s: the row as its writer landed it, and %s" % (i, v, "the question" if askfirst else "the two Greek reviewers' findings on it"), L, need); L, need = [], []
        for l in lanes: c = next(z for z in lens[(l, P)]["rows_checked"] if z["row_id"] == i); need += list(leaves(c)); L += ["", "## STEP NOTES of %s on this row" % l] + list(show(c))
        out += put(D, n + "_2_notes", "%s, %s: the reviewers' step notes" % (i, v), L, need); L, need = [], []
        for x in mine:
            y = {k: w for k, w in x.items() if k not in ("step_notes", "lane")}; key = json.dumps(y, sort_keys=True, ensure_ascii=False)
            if key in seen: L += ["", "## A POINT that also names %s: see that row's third packet (%s)" % (seen[key], (x.get("finding") if isinstance(x.get("finding"), str) else str(x["finding_id"]))[:160])]; continue
            seen[key] = i; L += ["", "## WHAT THE FIRST JUDGE SETTLED"] + list(show(y)); need += list(leaves(y))
        for r in over(i):
            if r["span"] == land[i]["span"]: ch = {k: {"landed": land[i].get(k), "accepted": w} for k, w in r.items() if w != land[i].get(k) and k not in ("decision_id", "writer_attempt_id")}; L += ["", "## THE ACCEPTED ROW %s: the fields that differ from the landed row (%d)" % (r["decision_id"], len(ch))] + list(show(ch)); need += list(leaves(ch))
            else: L += ["", "## AN ACCEPTED ROW over these verses, %s %s (the fix-up moved the edges): every field" % (r["decision_id"], r["span"])] + list(show(r)); need += list(leaves(r))
        out += put(D, n + "_3_first_ruling", "%s, %s: what the first judge settled, and the row as accepted" % (i, v), L, need)
    (D / "packets.json").write_text(json.dumps({"made_by": "mk_settled.py", "rows": order, "points": len(pts), "packets": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(folder, len(order), "rows", len(pts), "points", len(out), "files", sum(x["chars"] for x in out), "characters"); return order
O = {"WBA": build("WBA", [x for x in items if aside(x)], LN, True), "WBB1": build("WBB1", [x for x in items if not aside(x) and x["part"] in ("W3", "W5", "W6")], ("L2", "L2O"), False), "WBB2": build("WBB2", [x for x in items if not aside(x) and x["part"] in ("W8", "W9", "W10")], ("L2", "L2O"), False)}
print({k: " ".join(v) for k, v in O.items()}); (H / "shares.json").write_text(json.dumps(O) + "\n", encoding="utf-8", newline="\n")
got = sum(len([x for x in items if any(i in O[k] for i in ids(x)) and (aside(x) == (k == "WBA"))]) for k in ("WBA",)) ; print("points placed:", sum(1 for x in items if ids(x)), "of", len(items), "| without a row:", [(x["part"], x["row_id"]) for x in items if not ids(x)])
