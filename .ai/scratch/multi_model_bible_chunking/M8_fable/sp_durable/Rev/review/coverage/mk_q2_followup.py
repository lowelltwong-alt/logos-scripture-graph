"""mk_q2_followup.py: the follow-up to the judge of Q1 to Q4, in two files. Step 1: the Greek of every place where a voice or a group answers a hymn, both editions, and the judge's own rule; no row edge is shown. Step 2: the rows' edges there, the strategy lines, the part judge's decision on 19:4/19:5, and the wording of the dragon sentences."""
import json, re
from pathlib import Path
H = Path(__file__).resolve().parent; OUT = H.parent / "lane_WBQ1"; R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); st = (R / "book_strategy_Rev.md").read_text(encoding="utf-8").split("\n")
wrap = lambda l: [l[i:i + 1150] for i in range(0, len(l), 1150)] or [""]
T = {w: {} for w in ("rp", "sbl")}
for w in T:
    for l in (R / ("Rev_%s.txt" % w)).open(encoding="utf-8"):
        m = re.match(r"Rev\.(\d+)\.(\d+)\t(.*)", l)
        if m: T[w][(int(m[1]), int(m[2]))] = m[3]
A = json.loads((OUT / "ruling_WBQ1.json").read_text(encoding="utf-8")); rule = next(a for a in A["answers"] if a["question"] == "Q2")["general_rule"]
PASS = [("4:8-4:11", ["4:9"]), ("5:8-5:14", ["5:11", "5:13", "5:14"]), ("7:9-7:14", ["7:11", "7:13"]), ("11:15-11:19", ["11:16"]), ("16:4-16:8", ["16:7"]), ("19:1-19:9", ["19:3", "19:4", "19:5", "19:6"])]
OTHER = [("1:6-1:8", ["1:7"]), ("14:12-14:14", ["14:13"]), ("22:17-22:21", ["22:20"])]
def show(sp):
    (a, b), (c, d) = [tuple(map(int, x.split(":"))) for x in sp.split("-")]; o = []
    for v in range(b, d + 1):
        for w, n in (("rp", "RP"), ("sbl", "SBLGNT")): o += wrap("%s Rev.%d.%d  %s" % (n, a, v, T[w].get((a, v), "(no such verse)")))
    return o + [""]
o = ["# Follow-up on Q2, step 1: the text", "", "Your ruling on Q2 states a general rule. You tested it on eight places. This step asks what the rule says at every place in the book where a voice or a group answers a hymn or an acclamation, taken from the Greek alone.", "", "Your rule, as you wrote it:", ""] + wrap(rule) + ["",
     "For each place named below, write what the rule says there: the answer stays with what it answers, or it opens a row, or the rule does not reach the place. Give the reason from the words of the verse. Say also, once, whether hearing ('and I heard') counts as the seer's own vision formula in your rule, or only seeing; several of the places turn on it.", "",
     "No row edge is shown in this file. You have seen a list of the book's spans earlier in this run; answer from the text and the rule all the same, and say so where you find that the list is steering you.", "", "## Places where an answer follows a hymn or an acclamation", ""]
for sp, pl in PASS: o += ["### %s: what does the rule say at %s?" % (sp, ", ".join(pl)), ""] + show(sp)
o += ["## Answers that follow something other than a hymn", "", "Say whether the rule reaches these at all.", ""]
for sp, pl in OTHER: o += ["### %s: %s" % (sp, ", ".join(pl)), ""] + show(sp)
(OUT / "followup_1_text.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
P = json.loads((R / "review/landed/ruling_PB_W8.json").read_text(encoding="utf-8"))
def pick(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k in ("seam", "boundary") and str(v) == "19:4/19:5": return x
            if "19_4_19_5" in k: return v
            y = pick(v)
            if y: return y
    if isinstance(x, list):
        for v in x:
            y = pick(v)
            if y: return y
B = [json.loads(l) for l in (H / "draft_book.jsonl").open(encoding="utf-8")]
def key(s): return tuple(map(int, s.replace("Rev.", "").split(".")))
def row(v):
    v = tuple(map(int, v.split(":")))
    for r in B:
        a, b = [key(x) for x in r["span"].split("-")]
        if a <= v <= b: return r
o = ["# Follow-up on Q2, step 2: the rows, the strategy and an earlier decision", "", "Open this only after your answers to step 1 are saved.", "", "## Where the draft rows divide at those places", ""]
for sp, pl in PASS + OTHER:
    for p in pl: r = row(p); a = r["span"].split("-")[0].replace("Rev.", "").replace(".", ":"); o.append("- %s stands in the row %s (%s confidence, type %s)%s." % (p, r["span"].replace("Rev.", "").replace(".", ":"), r["confidence"], r["unit_type"], "; it is the first verse of that row" if a == p else ""))
o += ["", "## Strategy lines that speak to it", ""]
for n in (46, 87, 217, 255): o += ["Line %d:" % n, ""] + wrap(st[n - 1]) + [""]
o += ["Section 8 rule 6 is in your brief; lines 93 and 229 were in your packets.", "", "## 19:1-19:8 in the draft", ""]
for r in B:
    if r["span"] in ("Rev.19.1-Rev.19.4", "Rev.19.5-Rev.19.8"):
        o += ["### %s, confidence %s" % (r["span"], r["confidence"]), ""]
        for f in ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "device_notes"): o += ["**%s**" % f] + [y for x in ([r[f]] if isinstance(r[f], str) else r[f]) for y in wrap(str(x))] + [""]
F = next(f for f in json.loads((R / "review/landed/lens_L1_W8.json").read_text(encoding="utf-8"))["findings"] if (f.get("id") or f.get("finding_id")) == "L1-W8-012"); D = next(x for x in P["rulings"] if x["finding_id"] == "L1-W8-012")
o += ["## 19:4/19:5: what a reviewer objected, and what the judge of part 8 answered and decided", "", "The reviewer's finding:", ""] + wrap(json.dumps(F, ensure_ascii=False)) + ["", "The judge's answer to it:", ""] + wrap(json.dumps(D, ensure_ascii=False)) + ["", "The judge's decision on the seam:", ""] + wrap(json.dumps(pick(P), ensure_ascii=False)) + ["", "## What to decide", "",
      "Compare your answers of step 1 with the rows, place by place. Where they agree, say so. Where they differ, one of two things follows: the rule changes, or the place is a named exception with its reason from the text. If you judge that a row boundary is wrong, put it in `boundary_changes`; nothing is applied from there without the campaign's coordinator. No outcome is preferred.",
      "", "If the wording of the rule changes in any way, test 4:8/4:9 and 5:10/5:11 again against the new wording and write down what it says there.", "", "## The two sentences you added at 12:17/13:1", "",
      "Your corrections say, in the row 13:1-13:4, that the dragon 'is named again inside this row, at 13:2 ... and at 13:4', and in the row 12:13-12:17 that 'the dragon is named again after the seam, at 13:2 ... and at 13:4'. In both editions the word for dragon stands at 12:3, 12:4, 12:7 (twice), 12:9, 12:13, 12:16, 12:17, 13:2, 13:4, 13:11 (of the second beast, who speaks like a dragon), 16:13 and 20:2. Say of each sentence whether a reader could take it as a full list. Where one could, word it so that it cannot be, and give the final `old` and `new` for both corrections. Test them again on a private copy, as before.", ""]
(OUT / "followup_2_rows.md").write_text("\n".join(o), encoding="utf-8", newline="\n")
for f in ("followup_1_text.md", "followup_2_rows.md"): t = (OUT / f).read_text(encoding="utf-8"); print(f, len(t), "longest line", max(map(len, t.split("\n"))), "verse lines", len(re.findall(r"^(?:RP|SBLGNT) Rev", t, re.M)))
