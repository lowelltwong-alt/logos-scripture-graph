"""Exact wording for the decision record: which judge was shown what. Every number is measured from the stored runs here, or taken from first_judge_by_passage.v1.json.
Proposed text only: it is installed after the new rulings, with the NEW lines filled from them. usage: build_who_saw_what.py OUT.md OUT.jsonl"""
import json, re, sys
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom"); sys.path.insert(0, str(R / "review/coverage")); sys.path.insert(0, str(R / "review/rejudge"))
import read_coverage_rom as C
from check_packet_read import events
J = lambda p: json.loads((R / p).read_text(encoding="utf-8")); ID = {}
for r in C.runs():
    m = re.fullmatch(r"rom_review_(pbb_a|pbb_b|pb2_w1|pb2_w3|pb2_w9|bb_book)_a1#e1", r["execution_id"])
    if m: ID[m[1]] = r["agent_id"]
seen = {k: "\n".join(t for _, kind, t in events((C.TD / ("agent-%s.jsonl" % a)).read_text(encoding="utf-8", errors="replace")) if kind == "shown") for k, a in ID.items()}
def share(o, k): P = [p for x in C.leaves(o) for p in C.pieces(x)]; return sum(len(p) for p in P if p in seen[k]) / max(1, sum(map(len, P)))
def count(L, k): return sum(share(x, k) >= T for x in L), len(L)
S = {}; tot = [0, 0]; T = .99
for w in range(1, 10):
    a = [J("review/landed/lens_%s_W%d.json" % (L, w)) for L in ("L1", "L2")]; F = a[0]["findings"] + a[1]["findings"]; D = a[0]["unresolved_uncertainty"] + a[1]["unresolved_uncertainty"]
    for k in (["pbb_a"] if w < 6 else ["pbb_b"]) + (["pb2_w%d" % w] if w in (1, 3, 9) else []): S[(w, k)] = (count(F, k), count(D, k))
    if w < 6: x = S[(w, "pbb_a")][0]; tot[0] += x[0]; tot[1] += x[1]
print("first judge, findings of parts 1 to 5 whole:", tot, "(the filed report says 80 of 118)")
fj = J("review/coverage/first_judge_by_passage.v1.json"); cw = {(x["writer_decision_id"].split("-")[0] + "-%03d" % int(x["writer_decision_id"].split("-")[1])): x for x in J("close/row_id_crosswalk.v1.json")["rows"]}
fin = [json.loads(l) for l in (R / "rows_v1_final.jsonl").read_text(encoding="utf-8").splitlines()]; by = {}
for x in fj: by.setdefault(cw[x["row"]]["part_id"] if x["row"] in cw else None, []).append(x)
sp = lambda s: "-".join(x.replace("Rom.", "").replace(".", ":") for x in s.split("-")); out = []; pc = lambda v: "%d%%" % round(100 * v)
import build_judge2_packets as B
fd = [f for L in ("L1", "L2") for f in J("review/landed/lens_%s_W3.json" % L)["findings"]]; none3 = [f["id"] for f in fd if max(share(f, "pbb_a"), share(f, "pb2_w3")) < T]; print("part 3 findings whole for neither judge:", none3); row3 = [cw[f["row_id"]]["part_id"] for f in fd if f["id"] in none3]
for r in fin:
    i = r["decision_id"]; w = int(i[1]); f = lambda k: "%d of %d findings and %d of %d written doubts" % (S[(w, k)][0] + S[(w, k)][1])
    if w in (2, 4, 5):
        x = by[i][0]; t = "The first judge ruled on this passage after seeing %s of its text and %s of the other way to divide it; of the reviews of this part the judge saw %s whole. NEW: a fresh judge was then shown everything (measured), divided the text before seeing any division, and ruled: {{RULING}}." % (pc(x["seen"]), pc(x["rival_seen"]), f("pbb_a")); new = True
    elif w in (1, 3): t = "The first judge saw only part of the passages. A second judge was shown every passage of this part whole, with %s whole, and that ruling stands." % f("pb2_w%d" % w) + (" The first judge had been shown %s whole." % f("pbb_a") if w == 3 else "") + (" %s on this passage whole for neither. NEW: a fresh judge was shown this and ruled: {{FINDING}}." % ("One finding was" if row3.count(i) == 1 else "%d findings were" % row3.count(i)) if i in row3 else ""); new = i in row3
    elif w == 9: t = "The first judge was shown every passage and every finding of this part, but %d of %d of the reviewers' written doubts whole. A second judge was shown the passages again, with %s whole." % (S[(9, "pbb_b")][1] + (f("pb2_w9"),)); new = False
    else: t = "The judge was shown every passage and every finding of this part, but %d of %d of the doubts that the reviewers wrote down whole." % S[(w, "pbb_b")][1]; new = False
    if i in B.DOUBT_ROWS: t += " NEW: the second whole-book judge was shown the doubt that touches this passage and answered: {{DOUBT_ANSWER}}."
    out.append({"decision_id": i, "span": sp(r["span"]), "text": t, "waits_for_new_ruling": new})
M = ["# Who saw what: wording for the decision record of Romans", "", "Proposed 2026-12-21. Nothing here is installed. `{{...}}` is filled from the new rulings; until they stand, the sentence that starts with NEW is left out.", "", "## For the front of the record", "",
 "Romans was read by eighteen reviewers, two for each of nine parts, and every one of them was shown the whole part (99.4% or more, measured from the stored runs). The judges were not. One judge got parts 1 to 5 in a single sitting and was shown between 42% and 67% of the passages' text; for parts 2, 4 and 5 that was the only judge. One judge got parts 6 to 9 and was shown the passages and the findings, but not the doubts the reviewers had written down. The judge of the whole book was shown between 9% and 32% of the rulings it was asked to compare, and 20% to 41% of the passages. All of them said in their own reports that they had not read everything. The session that ran the book installed the rulings and did not pass this on. That was the session's mistake, found on 2026-12-21.",
 "", "NEW: parts 2, 4 and 5 were then judged again, each by a fresh judge that was shown all of it, and the whole book was judged again after them. What changed: {{CHANGES}}. What did not change: {{UNCHANGED}}.", "",
 "All reviewers and judges come from one maker of AI models. Their agreement is therefore weaker evidence than agreement between independent readers would be.", "", "## By part", "", "| part | judge | findings shown whole | written doubts shown whole |", "|---|---|---|---|"]
NAME = {"pbb_a": "first judge of parts 1 to 5", "pbb_b": "judge of parts 6 to 9"}
for (w, k), (a, b) in S.items(): M.append("| %d | %s | %d of %d | %d of %d |" % (w, NAME.get(k, "second judge of part %d" % w), *a, *b))
M += ["", "\"Shown whole\" means at least 99% of its text stood in what the run was shown. It does not prove that it was weighed.", "", "## By passage", ""] + ["- **%s** (%s): %s" % (x["span"], x["decision_id"], x["text"]) for x in out]
Path(sys.argv[1]).write_bytes(("\n".join(M) + "\n").encode()); Path(sys.argv[2]).write_bytes("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out).encode()); print(len(out), "passages"); print("\n".join(M[14:36])); print(out[8]["span"], out[8]["text"]); print(out[-1]["text"])
