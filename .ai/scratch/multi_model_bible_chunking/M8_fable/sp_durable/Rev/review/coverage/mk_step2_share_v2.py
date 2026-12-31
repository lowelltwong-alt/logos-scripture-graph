"""Step two of the make-up ruling: the first rulings in reading packets, and the message that names them. Run only after the step-one files are hashed.
mk_step2_share.py PBRW4|PBRW4B|PBRW2 [--message STEP_ONE_FILE]   (one share of the split ruling; packets are named S2_<share>_Q*.md)"""
import hashlib, importlib.util, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; sha = lambda b: hashlib.sha256(b).hexdigest(); LIM = 37500
src = (Path(__file__).resolve().parent.parent / "makeup/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}
exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]
J = lambda p: json.loads((R / p).read_text(encoding="utf-8")); rows = lambda p: {r["decision_id"]: r for r in map(json.loads, (R / p).read_text(encoding="utf-8").splitlines())}
N = sys.argv[1]; PART, IDS, SHARE, ATT = {"PBRW4": ("W4", ["W4-%03d" % k for k in range(1, 7)], "6:1-6:17", "rev_review_pbr_w4_a1"), "PBRW4B": ("W4", ["W4-%03d" % k for k in range(7, 12)], "7:1-8:5", "rev_review_pbr_w4b_a1"),
                                          "PBRW2": ("W2", ["W2-003", "W2-006", "W2-007"], "2:12-2:17, 3:1-3:6 and 3:7-3:13", "rev_review_pbr_w2_a1")}[N]
a = J("review/landed/ruling_PB_%s.json" % PART); F = {f["id"]: f["row_id"] for l in ("L1", "L1F", "L2", "L2O") for f in J("review/landed/lens_%s_%s.json" % (l, PART))["findings"]}
def hit(x):
    ids = [x.get("row_id"), F.get(x.get("finding_id"))] + [F.get(i) for i in x.get("from_findings") or []]; ids = [i for i in ids if i]
    return any(i in IDS for i in ids) if ids else bool(re.search("|".join(IDS), json.dumps(x))) or (N == "PBRW4B" and not re.search(r"W\d+-\d{3}", json.dumps(x)))   # an entry that names no row goes to one share, not to none
b3 = {k: [x for x in a[k] if isinstance(x, dict) and hit(x)] for k in ("rulings", "corrections_in_order", "dismissed", "for_fable_end_review", "layer_rulings", "end_review", "target_answers", "verification", "unresolved_uncertainty") if isinstance(a.get(k), list)}; b3["verdict"] = a["verdict"]
def diff(part, ids=None):
    x, y = rows("writer_landed/%s/%s_rows.jsonl" % (part, part)), rows("review/accepted/%s_rows.jsonl" % part); assert list(x) == list(y) and [x[i]["span"] for i in x] == [y[i]["span"] for i in y]
    for i in ids or x:
        for k in sorted(set(x[i]) | set(y[i])):
            if x[i].get(k) != y[i].get(k): yield {"row_id": i, "verses": x[i]["span"], "field": k, "as accepted now": y[i].get(k)}
units = [("S2_%s_Q1_first_ruling" % N, "The FIRST ruling on part %s: its entries on %s" % (PART, SHARE), b3), ("S2_%s_Q2_accepted" % N, "The rows of %s as ACCEPTED after the first ruling: every field that differs from the landed rows (no span differs)" % SHARE, list(diff(PART, IDS)))]
sq = lambda s: re.sub(r"\s+", " ", s).strip(); P = []
for name, head, o in units:
    cur, n, out = ["# " + head], 0, []
    for line in [w for x in show(o) for w in wrap(x)]:
        if n + len(line) > LIM: out.append(cur); cur, n = ["# %s (continued)" % head], 0
        cur.append(line); n += len(line) + 1
    out.append(cur); P += [("%s%s.md" % (name, "" if len(out) == 1 else "_%d" % (z + 1)), "\n".join(c) + "\n") for z, c in enumerate(out)]
allt = sq(" ".join(t.split("\n", 1)[1] for _, t in P)); need = [sq(t) for _, _, o in units for t in leaves(o) if sq(t)]; bad = [t for t in need if t not in allt and t[:200] not in allt]; assert not bad, bad[:2]
for n, t in P: Path(n).write_text(t, encoding="utf-8", newline="\n")
print(len(need), "texts, none missing;", {n: len(t) for n, t in P}); print("entries:", {k: len(v) for k, v in b3.items() if isinstance(v, list)})
if "--message" in sys.argv:
    one = [Path(x) for x in sys.argv[sys.argv.index("--message") + 1:]]; D = "SP\\Rev\\review\\coverage\\"; L = lambda rel: "- `SP\\%s` sha256 `%s`" % (rel.replace("/", "\\"), sha((SP / rel).read_bytes()))
    m = """STEP TWO of the make-up ruling (attempt ATT, the same execution). Your step-one file was hashed before this message was written, and it stays as it is:
%s

The orchestrator measured your reading of the packets from the tool record; it is enough. Now compare your ruling with the first one. The first ruling on your passages (SHARE), and what was accepted on it, stand in these packets. Open each WHOLE with your file-reading tool, as before (this reading is measured too); verify each digest first:
%s
For byte tests only, by script: 
%s

For your passages, SHARE, compare: the decision on every boundary, every finding's disposition, every correction (what the row says now in the accepted rows against what your own correction would make it say), and every point sent to the end review. Then write `%s\\comparison_NAME.json`, JSON only, LF line endings:

{"attempt_id":"ATT","step":2,"step_one_files":[{"path":"...","sha256":"..."}],
 "same":[{"subject":"<finding id or boundary C:V/C:V>","verses":"<C:V-C:V>"}],
 "differences":[{"subject":"<finding id, boundary C:V/C:V, or new point>","part":"W4 | W2","verses":"<C:V-C:V>","kind":"boundary | disposition | correction | added | missed | end_review","first_ruling":"<what it decided, in words>","fresh_ruling":"<what yours decided>","cause":"partial read | old neighbour row | judgement | wording only","which_stands":"first | fresh | merged","why":"<the reason, naming the bytes and the verses; it must stand alone>","would_change_it":"..."}],
 "boundary_changes":[{"boundary":"<C:V/C:V>","from":"...","to":"...","why":"..."}],
 "corrections_on_accepted":[{"n":1,"part":"W4 | W2","row_id":"<id>","field":"<field>","old":"<exact text in the ACCEPTED row, occurring once, or the whole value>","new":"...","from":["<finding ids or subjects>"],"reason":"..."}],
 "verdict_on_the_first_ruling":"stands | stands_with_changes | replaced","summary":"<4 to 8 plain sentences>",
 "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],"e19_selfreport":"...","limit":"one BOSS comparison; candidate-only, non-authorizing research"}

Rules. Explain EVERY difference, the small ones too; a difference of wording that changes no fact may be one short sentence. Neither ruling is right because it came first or because it is yours: decide on the bytes and the binding strategy. Where your step-one ruling was wrong, say so. A boundary change goes in `boundary_changes` and in no correction: the orchestrator stops and takes it to the campaign's coordinator. `corrections_on_accepted` holds only what the accepted rows still need; it may be empty. A row must not state what a church, teacher or tradition holds. Every Greek string is copied by script and checked against its witness file. Everything else in the brief still binds: OUT only, no listing, no glob. Save as you go in `work\\step2_items.jsonl`. Finish with a message of at most 20 lines: the file and its sha256, counts of same and different, any boundary change, the number of corrections, the verdict, and what remains uncertain.
""" % ("\n".join("- `%s` sha256 `%s`" % (p, sha(p.read_bytes())) for p in one), "\n".join("- `%s%s` sha256 `%s`" % (D, n, sha(t.encode())) for n, t in P),
       "\n".join(L(x) for x in ("Rev/review/landed/ruling_PB_%s.json" % PART, "Rev/review/accepted/%s_rows.jsonl" % PART)), one[0].parent)
    m = m.replace("SHARE", SHARE).replace("ATT", ATT).replace("comparison_NAME", "comparison_" + N)
    if N == "PBRW4":
        q = R / "review/coverage/S2_PBRW4_Q3_whole_part_notes.md"; m = m.replace("\nFor byte tests only, by script:", "\n- `SP\\Rev\\review\\coverage\\S2_PBRW4_Q3_whole_part_notes.md` sha256 `%s` (the reviewers' whole-part notes that name your verses; you asked for none and had none in step one: say in `summary` whether anything there changes a ruling of yours)\n\nFor byte tests only, by script:" % sha(q.read_bytes()), 1); assert "Q3_whole_part" in m
    Path("message_step2_%s.txt" % N).write_text(m, encoding="utf-8", newline="\n"); print("message", len(m), sha(m.encode())[:12])
