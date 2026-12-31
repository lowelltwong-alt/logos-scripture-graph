"""R279 point 1, the version filed: takes the candidate the reader saw (mk_later.v3.py) and makes two sentences exact, in the reader's own words. Nothing else differs.
The reader (matt_later_answers_LA_a1#e1) found all 14 later answers true and all 14 questions answered, and called this sentence loosely worded in two of them (its items L006 and L012):
'The verses named now stand in ...' "is true of the verses at the changed break but not of every verse the question mentions (25:13; 18:23-19:2)".
usage from SP/Matt: mk_later.v4.py CANDIDATE_V3.jsonl FIX_LIST.json ROWS.jsonl READER_VERDICTS.json OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
CAND, FL, ROWS, VERD, OUT = sys.argv[1:]; OUT = Path(OUT); OLD, NEW = "The verses named now stand in ", "The verses at the changed break now stand in "; TWO = {"R178-RF-q51", "R178-RS-q27"}
raw = open(CAND, encoding="utf-8", newline="").read(); lines = raw.split("\n"); live = open("fable_end_review/routed_items.addendum_3.jsonl", encoding="utf-8", newline="").read().split("\n")
note = json.load(open(VERD, encoding="utf-8")); assert {x["question_id"] for x in note["items"] if x["id"] in ("L006", "L012")} == TWO
assert "is true of the verses at the changed break" in json.dumps(note, ensure_ascii=False), "the reader's words are not there"
rows = hashlib.sha256(open(ROWS, "rb").read()).hexdigest(); F = {x["n"]: x for x in json.load(open(FL, encoding="utf-8"))["items"]}
spans = {re.sub(r"Matt\.(\d+)\.(\d+)", r"\1:\2", json.loads(l)["span"]) for l in open(ROWS, encoding="utf-8") if l.strip()}
def full(s):                                        # 24:36-44 -> 24:36-24:44; 11:1 -> 11:1-11:1
    a, _, b = s.partition("-"); b = b or a; return a + "-" + (b if ":" in b else a.split(":")[0] + ":" + b)
out, side, checked = [], [], 0
for a, l in zip(lines, live):
    b = a
    if a != l:
        d, o = json.loads(a), json.loads(l); t = d["later_answer"]
        assert {k for k in d if d[k] != o.get(k)} == {"status", "later_answer"} and o["status"] == "open" and "later_answer" not in o
        assert rows in t, "rows digest"
        for frm, n in re.findall(r"(batch \d+ item \d+) \(item (\d+) of the joined fix list\)", t):
            assert F[int(n)]["from"] == frm and F[int(n)]["kind"] == "boundary", (d["id"], n); checked += 1
        said = re.findall(r"(?:now stand in|are now) (.+?)\. ", t)[0]
        for s in re.split(r", | and ", said): assert full(s) in spans, (d["id"], s)
        if d["id"] in TWO:
            assert t.count(OLD) == 1; d["later_answer"] = t.replace(OLD, NEW); b = json.dumps(d, ensure_ascii=False); assert b == a.replace(OLD, NEW) and b.count(NEW) == 1
        side.append((d["id"], o["order"], t, d["later_answer"]))
    out.append(b)
assert len(lines) == len(live) and len(side) == 14 and sum(x != y for x, y in zip(out, lines)) == 2 and sum(x != y for x, y in zip(out, live)) == 14
OUT.mkdir(parents=True); (OUT / "routed_items.addendum_3.jsonl").write_text("\n".join(out), encoding="utf-8", newline="\n")
with open(OUT / "later_answers_side_by_side.v4.md", "w", encoding="utf-8", newline="\n") as f:
    f.write("# The 14 later answers: what the reader saw and what is filed\n\nStatus of each line: open -> settled_in_the_fix_pass. The question's words and every other field are unchanged.\n\n")
    for i, o, v3, v4 in side: f.write(f"## {i}\n- the question's own words (unchanged): {o}\n- later answer as the reader saw it: {v3}\n- later answer as filed: {'the same' if v3 == v4 else v4}\n\n")
print("14 lines changed against the live file, 2 against what the reader saw; fix steps looked up:", checked, "; rows", rows[:12])
