"""The step notes the first judges of parts 3, 5, 6, 8, 9 and 10 were not shown (unseen_notes.v1.json), beside the accepted rows, for five Fable runs; per row two files: the accepted text and the unseen notes, then what the first judge decided. Mechanics from mk_settled.py."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; LN = ("L1", "L1F", "L2", "L2O"); sha = lambda b: hashlib.sha256(b).hexdigest(); H = Path(__file__).resolve().parent; sq = lambda s: re.sub(r"\s+", " ", s).strip()
src = (R / "review/makeup_W4/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]
J = lambda p: json.loads((R / p).read_text(encoding="utf-8")); JL = lambda p: [json.loads(x) for x in (R / p).read_text(encoding="utf-8").splitlines()]
NOTES = json.loads((H.parent / "unseen_notes.v1.json").read_text(encoding="utf-8")); items = json.loads((H.parent / "settled_against.v2.json").read_text(encoding="utf-8"))["items"]; aside = lambda x: x["kind"] == "finding" or x["ruling"] == "dismissed"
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
def build(lane, parts):
    D = H / lane; out, order, skipped = [], [], []
    for P in parts:
        rul = {x["finding_id"]: x for x in J("review/landed/ruling_PB_%s.json" % P)["rulings"]}; fnd = {f["id"]: (l, f) for l in LN for f in lens[(l, P)]["findings"]}
        for i in [k for k in land if k.startswith(P + "-")]:
            nt = [x for x in NOTES if x["row_id"] == i]; pts = [x for x in items if i in ids(x)]
            if not nt and not pts: skipped.append(i); continue
            order.append(i); n = i.replace("-", "_"); v = land[i]["span"].replace("Rev.", "").replace(".", ":"); L, need = [], []
            for r in over(i): L += ["", "## THE ACCEPTED ROW %s %s, every field" % (r["decision_id"], r["span"])] + list(show(r)); need += list(leaves(r))
            for l in LN:
                q = [x for x in nt if x["lane"] == l]
                if not q: continue
                L += ["", "## STEP NOTES of %s that the first judge was not shown (%d texts; field names as in the reviewer's file)" % (l, len(q))]; chk = next(z for z in lens[(l, P)]["rows_checked"] if z["row_id"] == i); last = None
                for x in q:
                    m = re.match(r"checks\[(\d+)\]\.(\w+)$", x["field"])
                    if m and m[2] == "result": L.append("- step %s: %s" % (str(chk["checks"][int(m[1])].get("step"))[:160], x["text"]))
                    elif m: continue
                    else: L.append("- %s: %s" % (x["field"], x["text"]))
                    need.append(x["text"])
            out += put(D, n + "_1_row_and_notes", "%s, %s: the accepted text over these verses, and the notes the first judge was not shown" % (i, v), L, need); L, need = [], []
            for f, (l, d) in fnd.items():
                if d["row_id"] == i: u = rul.get(f, {}); y = {"finding": f, "by": l, "kind": d.get("kind"), "field": d.get("field"), "objection": d.get("evidence"), "disposition": u.get("disposition"), "reason": u.get("reason")}; L += [""] + list(show(y)); need += list(leaves(y))
            for x in pts:
                if x["kind"] == "layer_ruling": y = {k: w for k, w in x.items() if k in ("verses", "finding", "what", "ruling", "reason", "finding_id")}; L += ["", "## A point the first judge settled between the two Greek reviewers"] + list(show(y)); need += list(leaves(y))
            out += put(D, n + "_2_first_ruling", "%s, %s: what the first judge decided on this row" % (i, v), L or ["No finding was filed on this row."], need)
    (D / "packets.json").write_text(json.dumps({"made_by": "mk_notes.py", "rows": order, "skipped_all_notes_shown_and_nothing_settled": skipped, "packets": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(lane, len(order), "rows", len(out), "files", sum(x["chars"] for x in out), "characters, largest", max(x["chars"] for x in out), "| skipped", skipped)
for a in (("WBN5", ("W3", "W5")), ("WBN6", ("W6",)), ("WBN8", ("W8",)), ("WBN9", ("W9",)), ("WBN10", ("W10",))): build(*a)
