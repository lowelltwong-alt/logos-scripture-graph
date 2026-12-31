"""The make-up ruling split in three (its packets are too large for one run's context): PBRW4 keeps 6:1-6:17; here PBRW4B (7:1-8:5) and PBRW2 (2:12-2:17, 3:1-3:6, 3:7-3:13).
Per passage two files, first the row alone and then what the reviewers said, so that the judge saves its own view of the place before anything points at it."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; LN = ("L1", "L1F", "L2", "L2O"); sha = lambda b: hashlib.sha256(b).hexdigest(); H = Path(__file__).resolve().parent
src = (H.parent / "makeup/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]
rows = {P: {r["decision_id"]: r for r in map(json.loads, (R / ("writer_landed/%s/%s_rows.jsonl" % (P, P))).read_text(encoding="utf-8").splitlines())} for P in ("W4", "W2")}
lens = {(l, P): json.loads((R / ("review/landed/lens_%s_%s.json" % (l, P))).read_text(encoding="utf-8")) for P in ("W4", "W2") for l in LN}; brief = (R / "phase0_lanes/BRIEF_PBRW4.md").read_text(encoding="utf-8"); sq = lambda s: re.sub(r"\s+", " ", s).strip()
def block(name, k=0): return re.findall(r"<!-- VERBATIM BEGIN %s.*?END %s -->" % (name, name), brief, re.S)[k]
def put(D, name, head, L, need):
    t = "# %s\n" % head + "\n".join(w for x in L for w in wrap(x)) + "\n"; miss = [x for x in need if sq(x) and sq(x) not in sq(t)]; assert not miss, (name, miss[:1]); assert len(t) < 40000 and max(map(len, t.split("\n"))) <= 1200, (name, len(t))
    D.mkdir(exist_ok=True); (D / name).write_text(t, encoding="utf-8", newline="\n"); return {"file": name, "covers": head, "chars": len(t), "sha256": sha(t.encode("utf-8"))}
def names(x, i): v = [int(z) for z in re.findall(r"\d+", rows[i[:2]][i]["span"])]; s = json.dumps(x, ensure_ascii=False); return i in s or any(int(c) == v[0] and v[1] <= int(n) <= v[3] for c, n in re.findall(r"(?<!\d)(\d+)[:.](\d+)", s))
def packets(D, P, ids):
    out = []
    for i in ids:
        r = rows[P][i]; n = i.replace("-", "_"); v = r["span"].replace("Rev.", "").replace(".", ":"); out.append(put(D, "%s_a_row.md" % n, "%s, %s: THE PASSAGE'S ROW, every field" % (i, v), show(r), leaves(r))); L, need = [], []
        for l in LN:
            f = [x for x in lens[(l, P)]["findings"] if x["row_id"] == i]; need += [t for x in f for t in leaves(x)]; L += ["", "## FINDINGS of %s on this row: %d" % (l, len(f))] + [z for x in f for z in list(show(x)) + [""]]
        for l in LN: c = next(x for x in lens[(l, P)]["rows_checked"] if x["row_id"] == i); need += list(leaves(c)); L += ["", "## STEP NOTES of %s on this row" % l] + list(show(c))
        if P == "W2":
            for l in LN:
                u = [x for k in ("unresolved_uncertainty", "end_review") for x in lens[(l, P)].get(k) or [] if names(x, i)]; need += [t for x in u for t in leaves(x)]
                if u: L += ["", "## %s's OPEN POINTS that name this passage" % l] + list(show(u))
        out.append(put(D, "%s_b_reviews.md" % n, "%s, %s: WHAT THE FOUR REVIEWERS SAID" % (i, v), L, need))
    return out
B = H / "makeup_W4B"; C = H / "makeup_W2"; pb = packets(B, "W4", ["W4-%03d" % k for k in range(7, 12)]); pc = packets(C, "W2", ("W2-003", "W2-006", "W2-007"))
nb = block("SEAM_CONTEXT"); tg = block("TARGETS"); pb.append(put(B, "Z1_neighbour_8_6.md", "The accepted rows that follow part W4 (8:6 and 8:7)", nb.split("\n"), [nb])); pb.append(put(B, "Z2_plan_questions.md", "The plan's questions on this part", tg.split("\n"), [tg]))
o = {l: {k: v for k, v in lens[(l, "W4")].items() if k not in ("findings", "rows_checked")} for l in LN}; pb.append(put(B, "Z3_rest_of_reviews_W4.md", "The rest of the four reviewers' files on part W4", [z for l in LN for z in ["", "## " + l] + list(show(o[l]))], list(leaves(o))))
for D, p in ((B, pb), (C, pc)): (D / "packets.json").write_text(json.dumps({"made_by": "mk_split.py", "packets": p}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(D.name, len(p), "packets", sum(x["chars"] for x in p), "characters, largest", max(x["chars"] for x in p))
# templates
base = (R / "phase0_lanes/BRIEF_PBRW4.template.md").read_text(encoding="utf-8")
def tpl(name, att, share, P, ids, extra_steps):
    b = base
    def sub(a, n, k=1):
        nonlocal b
        assert b.count(a) == k, (name, b.count(a), a[:70]); b = b.replace(a, n)
    def cut(a, z, n):
        nonlocal b
        i = b.index(a); j = b.index(z, i); b = b[:i] + n + b[j:]
    b = b.replace("rev_review_pbr_w4_a1", att).replace("ruling_PBRW4.json", "ruling_%s.json" % name)
    cut("# MAKE-UP BOSS RULING BRIEF", "\n", "# MAKE-UP BOSS RULING BRIEF: Revelation, %s (M8_fable, Revelation review round)" % share)
    cut("The first boss of part W4 (6:1-8:5) ruled", "You authored none of the rows", "The first boss of part %s ruled after its tools had shown it only part of the rows' text, so the campaign's rule applies: a verdict made on a partial read is given again, by a fresh reader. You rule anew on %s, from the writer's landed rows and the four blind reviewers' findings. Other judges take the rest. " % (P, share))
    sub("save both ruling files, and end", "save the ruling file, and end")
    cut("So open each packet WHOLE", "\n", "So open each packet WHOLE with your file-reading tool (each is under 40,000 characters and no line is longer than 1,200), one at a time. A script that prints counts or excerpts is not a read. Scripts are for byte tests, and those run on the row files and the witness files, not on the packets (a packet wraps long lines).\n\n**The order of work, and why.** Nothing may point you to a place before you have judged it yourself. So for each passage, in book order: (1) open its `_a_row` packet; test its boundaries on the bytes; save your own `boundary_rulings` for its start (and, for the last passage, its close) with `\"stage\":\"before the reviews\"`; (2) only then open its `_b_reviews` packet; rule on every finding and on any problem a step note reports; if you now judge a boundary differently, save a second entry for it with `\"stage\":\"after the reviews\"` and say what changed your mind; (3) save, and go to the next passage." + extra_steps)
    cut("- Part W4: `SP", "Read the rows in the packets;", "- `SP\\Rev\\writer_landed\\%s\\%s_rows.jsonl` at `%s`: rows %s. **Rule on every one of them. There is no sampling.** The part's other rows are not yours: give them no finding.\n\n" % (P, P, sha((R / ("writer_landed/%s/%s_rows.jsonl" % (P, P))).read_bytes()), ", ".join("`%s`" % i for i in ids)))
    pf = [block("PART_FACTS", 0), block("PART_FACTS", 1)]; sub(pf[1 if P == "W4" else 0] + "\n\n", "")
    cut("<!-- VERBATIM BEGIN SEAM_CONTEXT", "## The lens deliverables you rule on", "")
    f = {l: [x["id"] for x in lens[(l, P)]["findings"] if x["row_id"] in ids] for l in LN}
    T = ["| lane | model | deliverable | sha256 | findings you rule on |", "|---|---|---|---|---|"] + ["| %s | %s | `SP\\Rev\\review\\landed\\lens_%s_%s.json` | `%s` | %d |" % (l, m, l, P, sha((R / ("review/landed/lens_%s_%s.json" % (l, P))).read_bytes()), len(f[l])) for l, m in zip(LN, ("opus", "fable", "fable", "opus"))]
    cut("| part | lane | model |", "## THE STRATEGY'S BINDING SECTIONS", "\n".join(T) + "\n\n" + "\n".join("- %s: %s" % (l, ", ".join(v) or "none") for l, v in f.items()) + "\n\nThat is %d findings. The `_b_reviews` packets hold each finding whole under its row, and after it the reviewers' own notes on every step they ran on that row: read those too. A note that reports a problem with no finding attached is a point for you to rule on (id prefixed `PBR-`).\n\n" % sum(map(len, f.values())))
    cut("- For EVERY boundary in and around", "\n\n## Save as you go", "- For EVERY boundary at the edges of your rows, the outer edges included, write `boundary_rulings` as the order of work says, with the case for the boundary, the strongest case against it, why one prevails, and what would change it. These are your own rulings from the bytes and the binding strategy, whether or not a reviewer raised the place.")
    sub("After you finish a packet, append its finished records (the rulings, corrections and boundary rulings of that row)", "After each of the two steps of a passage, append its finished records (boundary rulings; then rulings and corrections)")
    sub("one for each packet, one save after each,", "one for each packet, one save after each step,"); cut('"boundary":"<C:V/C:V, e.g.', '","rows"', '"stage":"before the reviews | after the reviews","boundary":"<the last verse before it, a slash, the first verse after it'); cut("Then write a second file of the same shape", "Every finding id appears once", "`\"lane\"` stays `\"PB\"`: the ruling applier knows a boss ruling by that name.\n\n")
    b = b.replace('"part":"W4"', '"part":"%s"' % P)
    if P == "W2": cut("(part W4's file only; in part W2's file give null)", "\n", "always null here: your corrections are a share of part W2's, and the orchestrator joins them. Test each of your corrections on a private copy of the row file instead: `old` must occur exactly once.")
    else: sub("(part W4's file only; in part W2's file give null) for ACCEPT", "the digest the applier prints for YOUR corrections alone on the landed file: for ACCEPT")
    sub("both deliverables (path and sha256);", "`deliverable` (path and sha256);")
    b = b.replace("- Say what would settle the question", "- Be plain in `unresolved_uncertainty` about anything you did not read whole; it is read before your ruling is accepted, and saying so is never held against a run.\n- Say what would settle the question", 1)
    left = [x for x in ("8:6 and 8:7", "e.g. 6:17", "W2rows", "eleven starts", "three W2", "three rows of part W2") if x in b]; assert not left, (name, left); assert b.count("#e1") == 1
    (H / ("BRIEF_%s.template.md" % name)).write_text(b, encoding="utf-8", newline="\n"); print(name, len(b), "characters;", {l: len(v) for l, v in f.items()}, "parts named:", sorted(set(re.findall(r"\bW\d+-\d{3}\b", b)))[:12])
tpl("PBRW4B", "rev_review_pbr_w4b_a1", "part W4 from 7:1 to 8:5", "W4", ["W4-%03d" % k for k in range(7, 12)], " After the last passage's `_a_row` step, open `Z1_neighbour_8_6.md` (the accepted rows that follow your last passage) together with that passage's reviews. When all five passages are saved, open `Z2_plan_questions.md` and give one `target_answers` entry for each question it asks, for your rows; then `Z3_rest_of_reviews_W4.md`, and say whether anything there changes a ruling of yours.")
tpl("PBRW2", "rev_review_pbr_w2_a1", "three passages of part W2 (2:12-2:17, 3:1-3:6, 3:7-3:13)", "W2", ["W2-003", "W2-006", "W2-007"], " Leave `target_answers` empty: the plan's questions are not yours.")
