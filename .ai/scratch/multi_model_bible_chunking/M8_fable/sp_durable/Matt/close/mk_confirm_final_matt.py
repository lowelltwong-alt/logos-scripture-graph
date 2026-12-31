"""Joins every confirm reading of Matthew's rows into the one record the lean closer asks for. It judges nothing: every
verdict is copied from the reader's own file, and the script refuses if the files don't tie together.
Step 1: six sittings on batch 5 (joined by p0_scripts/fix/join6.py). Step 2: batch 6 changed one row, read whole by the
record reader K5. Step 3: batch 7 changed ten rows, each new field read by the confirm lane FC, sitting 1. Step 4: batch 8
corrected one of them, read again by FC, sitting 4, and by script. Step 5: sitting 5 read two of the ten fields once more
(093 and 099), because the reader of sitting 1 had been shown their older words. It called 093 false. Step 6: batch 9
corrected 093 (one verse number, ruling R265), read by FC, sitting 6. Step 7: batch 10 added two references beside two
quotations in 150 (ruling R284), read by FC, sitting 7.
usage, from SP: py mk_confirm_final_matt.py OUT.json   (OUT is create-only)"""
import hashlib
import json
import re
import sys
from pathlib import Path

M = Path("Matt")
R1 = M / "review/r1"
RD = M / "decision_trail/readers"
E = []


def j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rows(p):
    return {r["decision_id"]: r for r in map(json.loads, filter(str.strip, Path(p).read_text(encoding="utf-8").split("\n")))}


def need(ok, why):
    if not ok:
        E.append(why)


def ref(p):
    return {"path": Path(p).as_posix(), "sha256": sha(p)}


out = Path(sys.argv[1])
if out.exists():
    sys.exit("REFUSED: OUT exists")
P = {n: R1 / ("rows_fixed.b%d.jsonl" % n) for n in (5, 6, 7, 8, 9, 10)}
B = {n: rows(p) for n, p in P.items()}
one = R1 / "confirm/joined/confirm.json"
C = j(one)
need(C["rows_sha256"] == sha(P[5]), "step 1 is not bound to batch 5")
need(C["verdict"] == "pass" and all(r["verdict"] == "pass" for r in C["rows"]) and all(i["settled"] for i in C["items"]), "step 1 did not pass")
for a, b in ((5, 6), (6, 7), (7, 8), (8, 9), (9, 10)):
    need(list(B[a]) == list(B[b]) and all(B[a][k]["span"] == B[b][k]["span"] and B[a][k]["confidence"] == B[b][k]["confidence"] for k in B[b]),
         "an id, a span or a confidence changed between batch %d and batch %d" % (a, b))


def changed(a, b):
    return {k: sorted(f for f in set(B[a][k]) | set(B[b][k]) if B[a][k].get(f) != B[b][k].get(f)) for k in B[b] if B[a][k] != B[b][k]}


c6, c7, c8, c9, c10 = changed(5, 6), changed(6, 7), changed(7, 8), changed(8, 9), changed(9, 10)
# step 2
k5p = RD / "K5/record_check_K5.json"
K5 = j(k5p)
need(K5["rows_sha256"] == sha(P[6]), "K5 did not read batch 6")
got = {d["decision_id"]: d for d in K5["units_checked"]}
need(len(c6) == 1, "batch 6 changed %d rows" % len(c6))
order = list(B[8])
for k in c6:
    i = order.index(k)
    for n in order[max(0, i - 1):i + 2]:
        need(n in got and got[n]["false"] == 0 and got[n]["statements_checked"] > 0, "K5 did not check row %s, or called a statement of it false" % n)
need(K5["row_statements_false"] == [] and K5["boundary_wrong"] == [], "K5 called a row's sentence or boundary false")
# step 3 and step 4
HEAD = re.compile(r"^### (R\d{3}) \| passage (\d{3}) \| row field (\w+)", re.M)


def shown(folder, sitting):
    where = {}
    for p in sorted((RD / folder).glob("sitting_%d_part_*.md" % sitting)):
        for i, u, f in HEAD.findall(p.read_text(encoding="utf-8")):
            where[i] = ("M8-Matt-" + u, f, p)
    return where


def verdicts(s):
    p = RD / ("FC/s%d/fc_verdicts_FC_s%d.json" % (s, s))
    d = j(p)
    return p, d, {x["id"]: x for x in d["items"] if x["id"].startswith("R")}


w1, w4 = shown("fixconf/packets.v1", 1), shown("fixconf/packets.s4.v1", 4)
w5, w6, w7 = shown("fixconf/packets.s5.v1", 5), shown("FC/s6/packet", 6), shown("FC/s7/packet", 7)
p1, D1, V1 = verdicts(1)
p4, D4, V4 = verdicts(4)
p5, D5, V5 = verdicts(5)
p6, D6, V6 = verdicts(6)
p7, D7, V7 = verdicts(7)
need({(u, f) for u, f, _ in w1.values()} == {(u, f) for u, fs in c7.items() for f in fs}, "sitting 1 was not given exactly the fields batch 7 changed")
need({(u, f) for u, f, _ in w4.values()} == {(u, f) for u, fs in c8.items() for f in fs}, "sitting 4 was not given exactly the fields batch 8 changed")
need(len(w5) == 2 and {v[:2] for v in w5.values()} <= {v[:2] for v in w1.values()}, "sitting 5 was not given two of the fields of sitting 1")
need({(u, f) for u, f, _ in w6.values()} == {(u, f) for u, fs in c9.items() for f in fs}, "sitting 6 was not given exactly the fields batch 9 changed")
need(c10 and {(u, f) for u, f, _ in w7.values()} == {(u, f) for u, fs in c10.items() for f in fs}, "sitting 7 was not given exactly the fields batch 10 changed")
need({(u, f) for u, fs in c10.items() for f in fs} <= {v[:2] for i, v in w1.items() if V1.get(i, {}).get("verdict") == "true"}, "sitting 1 had not called the field of batch 10 true")
need(all(set(w) == set(V) for w, V in ((w1, V1), (w4, V4), (w5, V5), (w6, V6), (w7, V7))), "a row item has no verdict")
for where, n in ((w1, 7), (w4, 8), (w5, 8), (w6, 9), (w7, 10)):
    for i, (u, f, p) in where.items():
        val = B[n][u][f]
        val = val if isinstance(val, str) else "\n".join(x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in val)
        text = p.read_text(encoding="utf-8")
        need(all(line in text for line in val.split("\n") if line.strip()), "%s: the words shown are not the words of batch %d" % (i, n))
marks = RD / "FC/s4/r010_marks_check.v1.json"
MK = j(marks)
need(MK["verdict"] == "PASS" and MK["rows"]["path"].endswith("rows_fixed.b8.jsonl"), "the script check of the marks did not pass on batch 8")
false1 = sorted(i for i, x in V1.items() if x["verdict"] == "false")
again = sorted(i for i in false1 if w1[i][:2] in {v[:2] for v in w4.values()})
left = sorted(set(false1) - set(again))
need(all(x["verdict"] in ("true", "false") for x in V1.values()), "sitting 1 left a row item without true or false")
need(all(x["verdict"] in ("true", "cannot_tell") for x in V4.values()), "sitting 4 called the corrected row false")
need(all(x["verdict"] in ("true", "false") for x in V5.values()), "sitting 5 left a row item without true or false")
false5 = sorted(i for i, x in V5.items() if x["verdict"] == "false")
need({w5[i][:2] for i in false5} == {v[:2] for v in w6.values()}, "what sitting 5 called false and what batch 9 changed are not the same")
need(all(x["verdict"] == "true" for x in V6.values()), "sitting 6 did not call the corrected row true")
need(all(x["verdict"] == "true" for x in V7.values()) and D7["verdict"] == "pass", "sitting 7 did not call the row with its two references true")
only = R1 / "rows_only_this_changed.b10.v1.json"
ONLY = j(only)
need(ONLY["pass"] is True and ONLY["before"]["sha256"] == sha(P[9]) and ONLY["after"]["sha256"] == sha(P[10]), "the script check that batch 10 changed one field did not pass, or is about other rows")
older = [RD / ("FC/s%d/older_words_FC_s%d.json" % (s, s)) for s in (5, 6, 7)]
need(all(j(p)["no_older_words_shown"] is True for p in older), "a reader of sitting 5, 6 or 7 was shown older words")
routed = [json.loads(x) for x in (M / "fable_end_review/routed_items.addendum_5.jsonl").read_text(encoding="utf-8").split("\n") if x.strip()]
item = {i: [r for r in routed if "item %s" % i in r["from"] and r["decision_ids"] == [w1[i][0]]] for i in left}
need(all(len(v) == 1 for v in item.values()), "a false row sentence is neither corrected nor sent to the end review")
by_step = [C["reviewer_model"], K5["reviewer_model"], D1["reviewer_model"], D4["reviewer_model"], D5["reviewer_model"], D6["reviewer_model"], D7["reviewer_model"]]
models = set(by_step)
need(models <= {"claude-sonnet-5-5", "claude-sonnet-5-6"}, "a reader model nobody expected: %s" % sorted(models))
review = j(R1 / "review.json")
need(review["writer_model"] not in models, "the reader and the writer are the same model")
# what the closer itself will ask for
old = {r["span"]: r for r in map(json.loads, filter(str.strip, (R1 / "reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n")))}
F = list(B[10].values())
ch = [i for i, r in enumerate(F) if old.get(r["span"]) != r]
wants = {F[k]["decision_id"] for i in ch for k in (i - 1, i, i + 1) if 0 <= k < len(F)}
ids = [k for k in B[10] if k in set(C["checked_decision_ids"]) | set(c6) | set(c7) | set(c8) | set(c9) | set(c10)]
need(wants <= set(ids), "rows the closer needs and nobody read: %s" % sorted(wants - set(ids)))
if E:
    sys.exit("REFUSED:\n  " + "\n  ".join(E))


def step_items(where, V):
    return [{"id": i, "decision_id": where[i][0], "field": where[i][1], "verdict": V[i]["verdict"], "words": V[i].get("words", ""), "why": V[i]["why"]} for i in sorted(V)]


note = ("Seven steps, every one by a reader of another model than the writer's. "
        "Step 1, six sittings on batch 5: %d rows read whole with their text; %d rows of which only the place or a neighbour had changed, read as a table; %d of %d asked changes settled; all passed. "
        "Step 2: batch 6 changed one row (%s, %s); one fresh reader, asked for by the coordinating session, checked that row and both its neighbours against the two Greek editions and the English text: %d statements, none false; the paragraph marks of the RP edition were not among its papers. It went on to read part of the decision record, and that second task was not read in full. "
        "Step 3: batch 7 changed one field in each of %d rows; one fresh reader read every changed field beside the text: %d true, %d false. "
        "Step 4: of the false ones, %s was corrected in batch 8 and read again by a fresh sitting, which found every part it could check true and could not see the paragraph marks; those were checked by script and hold. "
        "The other, %s, still stands in the final row: it was found after the last fix round allowed, and by ruling it went to the end review (item %s). Its false part is one clause about 13:43 in the reasons against the rival; it moves no edge. "
        "Step 5: the reader of step 3 had been shown the older words of two of its ten fields, so one more fresh reader read those two again without them: %s true, %s false. Step 3 had passed the second one, and wrongly: it said a sea crossing ran to 14:33, where the text ends it at 14:34. "
        "Step 6: batch 9 corrected that one number, and another fresh reader, not told that anything had changed, found the corrected words true; it was not given 14:16 to 14:20 and did not check them. No edge rests on the number. "
        "Step 7: batch 10 changed one field, %s: it put the reference beside two quoted Greek words, because the validator suite asks for one and found none, and no word changed. The reader of step 3 had called that field true before the references were there. Another fresh reader, who saw only the field as it now stands beside the text, called it true. "
        "No id, span or confidence changed after step 1. Pass here covers the edges and the changes asked for; it does not cover that one clause."
        % (len(C["rows"]), len(C["checked_decision_ids"]) - len(C["rows"]), sum(i["settled"] for i in C["items"]), len(C["items"]),
           next(iter(c6)), ", ".join(next(iter(c6.values()))), sum(x["statements_checked"] for x in K5["units_checked"]), len(c7), sum(x["verdict"] == "true" for x in V1.values()), len(false1),
           ", ".join("%s %s" % w1[i][:2] for i in again), ", ".join("%s %s" % w1[i][:2] for i in left), ", ".join(item[i][0]["id"] for i in left),
           ", ".join("%s %s" % w5[i][:2] for i in sorted(w5) if i not in false5), ", ".join("%s %s" % w5[i][:2] for i in false5), ", ".join("%s %s" % v[:2] for v in w7.values())))
o = dict(C)
o.update({"rows_sha256": sha(P[10]), "checked_decision_ids": ids, "verdict": "pass", "note": note, "assembled_by": "mk_confirm_final_matt.py",
          "step_1": {"rows_sha256": sha(P[5]), "record": ref(one), "assembled_by": C["assembled_by"]},
          "step_2": {"rows_sha256": sha(P[6]), "record": ref(k5p), "changed": c6, "rows_checked": K5["units_checked"]},
          "step_3": {"rows_sha256": sha(P[7]), "record": ref(p1), "sitting_verdict": D1["verdict"], "items": step_items(w1, V1)},
          "step_4": {"rows_sha256": sha(P[8]), "record": ref(p4), "sitting_verdict": D4["verdict"], "script_check": ref(marks), "items": step_items(w4, V4)},
          "step_5": {"rows_sha256": sha(P[8]), "record": ref(p5), "sitting_verdict": D5["verdict"], "no_older_words": ref(older[0]), "items": step_items(w5, V5)},
          "step_6": {"rows_sha256": sha(P[9]), "record": ref(p6), "sitting_verdict": D6["verdict"], "no_older_words": ref(older[1]), "items": step_items(w6, V6)},
          "step_7": {"rows_sha256": sha(P[10]), "record": ref(p7), "sitting_verdict": D7["verdict"], "no_older_words": ref(older[2]), "script_check": ref(only), "items": step_items(w7, V7)},
          "reader_model_of_each_step": by_step,
          "failed_then_corrected_and_read_again": [w1[i][0] for i in again] + [w5[i][0] for i in false5],
          "false_and_left_for_the_end_review": [{"decision_id": w1[i][0], "field": w1[i][1], "words": V1[i]["words"], "end_review_item": item[i][0]["id"]} for i in left]})
out.write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print("rows", len(F), "| checked", len(ids), "| wanted by the closer", len(wants), "| sha256", sha(out)[:12])
print(note)
