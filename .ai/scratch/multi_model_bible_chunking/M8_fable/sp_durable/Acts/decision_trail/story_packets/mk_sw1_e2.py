"""Build SW1's follow-up (execution 2), per the coordinating session's ruling C+D of 2026-12-22: entry 008 rewritten from the v2 facts
(still_open and story); and in each entry whose still_open says 'the facts gathered here do not quote it', only that sentence rewritten from
the routed end-review items' own words, supplied byte for byte. Writes into OUTDIR (create-only): SW1_e2_view.md, SW1_e2_ids.json,
BRIEF_SW1_e2.md, launch_message_SW1_e2.txt. Run from sp_durable. usage: mk_sw1_e2.py OUTDIR CHECK_SCRIPT"""
import glob, hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
out, chk = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=False)
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
SPW = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable"
OUT = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\390119292798\\scratchpad\\acts_w\\lane_SW1_e2"
P = "Acts/decision_trail/story_packets/"; S1 = "Acts/decision_trail/stories/SW1/s1.json"; FV2 = "Acts/decision_trail/disputes_facts.v2.json"
PH = "the facts gathered here do not quote it"; STORY_TOO = "M8-Acts-008"
s1 = json.loads(Path(S1).read_text(encoding="utf-8")); fv = {e["decision_id"]: e for e in json.loads(Path(FV2).read_text(encoding="utf-8"))["entries"]}
R = {}
for f in sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x):
    b = Path(f).read_bytes(); fs = sha(b)
    for line in b.decode("utf-8").splitlines():
        if not line.strip(): continue
        it = json.loads(line)
        for d in it.get("decision_ids", []):
            R.setdefault(d, []).append({"item": it["id"], "kind": it.get("kind"), "verse": it.get("verse"), "words": it["what"], "file": "sp_durable/" + f.replace("\\", "/"), "sha256": fs,
                                        "words_taken_from": it.get("source")})
sent, ids = {}, []
for k, v in s1.items():
    for fld in ("reason", "would_change_it", "story"):
        assert PH not in (v.get(fld) or ""), (k, fld)  # the phrase must stand only in still_open
    t = v.get("still_open") or ""
    if PH in t:
        assert t.count(PH) == 1, k; i = t.index(PH); a = t.rfind(". ", 0, i); a = 0 if a < 0 else a + 2; z = t.index(".", i) + 1
        sent[k] = t[a:z]; ids.append(k)
        assert R.get(k), ("no routed item names", k)
ids = sorted(set(ids) | {STORY_TOO})
blocks = []
for k in ids:
    v = s1[k]; items = R.get(k, [])
    if k == STORY_TOO:
        head = "## %s | rewrite still_open and story from the corrected record fields below\n\n" % k
        body = ("Your still_open, as it stands:\n\n> %s\n\nYour story, as it stands:\n\n> %s\n\nThe corrected record fields of this entry (v2; the change is in the confirm reader's position):\n\n```json\n%s\n```\n"
                % (v["still_open"], v["story"], json.dumps({x: fv[k][x] for x in fv[k] if x != "decision_id"}, ensure_ascii=False, indent=1)))
        if k in sent: body += "\nIn the still_open you write, also replace this sentence, as below:\n\n> %s\n" % sent[k]
    else:
        head = "## %s | rewrite only the one sentence named below, in still_open\n\n" % k
        body = "Your still_open, as it stands:\n\n> %s\n\nThe sentence to rewrite, byte for byte as it stands:\n\n> %s\n" % (v["still_open"], sent[k])
    body += "\nThe end-review items that name this entry, their words byte for byte from the routed record:\n\n```json\n%s\n```\n" % json.dumps(items, ensure_ascii=False, indent=1)
    blocks.append(head + body)
view = ("# SW1 follow-up (execution 2): %d entries of Acts share 1\n\n" % len(ids) + "\n".join(blocks)).encode("utf-8")
spec = json.dumps({"ids": ids, "story_too": STORY_TOO, "sentences": sent}, ensure_ascii=False, indent=1).encode("utf-8") + b"\n"
(out / "SW1_e2_view.md").write_bytes(view); (out / "SW1_e2_ids.json").write_bytes(spec)
pins = [(P + "SW1_e2_view.md", sha(view), "READ whole, FIRST; the entries to rewrite and the words to use"),
        (P + "SW1_e2_ids.json", sha(spec), "READ by the checker; the follow-up ids and the exact sentences"),
        (P + "check_sw1_e2.py", sha(chk.read_bytes()), "RUN on your deliverable before you finish; the self-check"),
        (S1, sha(Path(S1).read_bytes()), "READ by the checker; your share-1 entries as landed"),
        (P + "check_stories_acts.py", None, "RUN by check_sw1_e2.py on the merged share"), (P + "SHARE_1_ids.json", None, "READ by the checker"),
        ("Acts/writer_lanes/run_py.sh", None, "RUN; the one way to run a script file"),
        ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", None, "READ whole; the continuation contract the efficiency block names"),
        ("../ERROR_PATTERN_LEDGER.v1.md", None, "READ lines 4165-4224 only; OW-48, the owner's grant for this book")]
rows, uses = [], []
for rel, h, use in pins:
    h = h or sha(Path(rel).read_bytes()); w = "SP\\" + rel.replace("/", "\\")
    rows.append("| `%s` | `%s` |" % (w, h)); uses.append("- `%s`: %s." % (w, use))
n12 = len([k for k in ids if k != STORY_TOO or k in sent])
brief = """# STORY WRITER FOLLOW-UP BRIEF: SW1 execution 2, %d entries of Acts share 1 (M8_fable, m8-mesh-r3)

LANE-MODEL: claude-opus-5-5

You are the story writer of share 1 of the M8_fable Acts cycle; this is a follow-up to your own work. The work is candidate-only,
NON-AUTHORIZING research. This brief is binding. Lane `SW1`, attempt `acts_story_SW1_a1`, execution `acts_story_SW1_a1#e2`. You run on
claude-opus-5-5. You never change a row, a boundary or a record.

M8-EFFICIENCY-V1
EFFICIENCY-CONTRACT: C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable\\campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md sha256 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Save each complete bounded review unit and exact next cursor in your authorized OUT; partial output is not acceptance. Preserve the unchanged legacy final deliverable contract.
EFFICIENCY-OUT: %s

## E-19: the two binding lines

**AFFIRMATIVE NO-CHECK LINE:** your OUT directory `%s` already exists, and so does `%s\\work\\`. Write your deliverable directly to
`%s\\s1_e2.json`. **Never run any existence check, listing, glob or recursive search against it or any other directory.** A shell
wildcard is a glob.

**EXACT-PATH LAW:** every path you may read is named in this brief. Open each by that exact path. No directory listing, no glob, no
recursive search. State in your final message that you ran no listing and no glob. **Never open any session or agent transcript,
`.output` file or compaction summary path, including your own.**

## GOVERNANCE

- SP is `%s`. It is read-only for you. Write nothing under SP. Every file you write goes under `%s`.
- Never run git, never write a receipt, never touch any registry. Start no agent of your own.
- Python only through `bash SP\\Acts\\writer_lanes\\run_py.sh FILE.py args`: script files only, never `python -c`, never inline or heredoc Python.
- Don't state what a church, tradition or school teaches. Add no fact that is not in the view. Copy every quotation from the view byte for byte.

## WHY THIS FOLLOW-UP

Two corrections, ruled by the coordinating session:

1. **Entry M8-Acts-008.** The facts you were given left out that the confirm reader's objection on the note at 2:14 was settled: the
   orchestrator corrected the wording and a follow-up sitting of the confirm reader, not told the reasons, accepted the correction. The
   fault was the orchestrator's, not yours. The view gives the corrected record fields. Rewrite 008's **still_open** and **story** from them.
   The story rules are as before: 4 to 8 sentences in plain words, no unit ids, no lane names, no tier words; name the readers as "the Fable
   reader", "the Sonnet reader" and "the confirm reader".
2. **The entries whose still_open says "%s".** That phrase is about the packet you were given, not about the passage, and it cannot stand
   in a final record. For each, the view gives the end-review items that name the entry, with their words byte for byte. Rewrite **only
   that one sentence** of still_open so that it says, in plain words, what the end-review question asks, drawn only from those words (you
   may quote them; copy any quotation byte for byte). Every other character of still_open stays exactly as it is.

## READING

Read `SP\\%s` whole, with your file-reading tool, page by page from its first line to its last, and this brief whole. No filtering,
cutting, piping or wrapper scripts over the given files. Your reading is measured from your own tool calls; under 99%% the lane is refused.

## DELIVERABLE AND SELF-CHECK

`%s\\s1_e2.json`, UTF-8 with LF line ends, one JSON object mapping each follow-up decision id (the list is in `SP\\%s`) to only its
rewritten fields: `{"M8-Acts-008": {"still_open": "...", "story": "...", "by": "claude-opus-5-5", "date": "2026-12-22"},
"M8-Acts-001": {"still_open": "...", "by": "claude-opus-5-5", "date": "2026-12-22"}}`. Only 008 may carry a story.

Before you finish, run `bash SP\\Acts\\writer_lanes\\run_py.sh SP\\%s %s\\s1_e2.json %s` and fix every FAULT it names until it prints
faults 0. Report its last line in your final message.

Budget: about 15 tool calls. A claimed tool run that did not happen is the worst thing you can put in a record.

## FINAL MESSAGE (JSON only)

```
{"attempt_id":"acts_story_SW1_a1","execution_id":"acts_story_SW1_a1#e2","read_whole":["..."],"entries":%d,"check_last_line":"...",
 "unresolved":[{"what":"...","why_it_matters":"..."}],"slips":["..."],
 "e19_selfreport":"ran no listing, no glob, no recursive search; read only the exact paths named",
 "deliverable_sha256":"<sha256 of the deliverable bytes>","tool_calls_used":0,
 "limit":"accountable work summary; not chain of thought and not independent proof"}
```

## PINNED INPUTS

Verify each digest before you start. A mismatch is a hard stop.

| File | sha256 |
|---|---|
%s

How each pinned file is used:

%s
""" % (len(ids), OUT, OUT, OUT, OUT, SPW, OUT, PH, (P + "SW1_e2_view.md").replace("/", "\\"), OUT, (P + "SW1_e2_ids.json").replace("/", "\\"),
       (P + "check_sw1_e2.py").replace("/", "\\"), OUT, SPW, len(ids), "\n".join(rows), "\n".join(uses))
bb = brief.encode("utf-8"); (out / "BRIEF_SW1_e2.md").write_bytes(bb)
m = Path(P + "launch_message_SW1.txt").read_text(encoding="utf-8")
old_b = [x for x in m.split("\n") if x.startswith("BRIEF: ")]; old_o = [x for x in m.split("\n") if x.startswith("EFFICIENCY-OUT: ")]
assert len(old_b) == 1 and len(old_o) == 1
new_b = "BRIEF: %s\\Acts\\decision_trail\\story_packets\\BRIEF_SW1_e2.md sha256 %s" % (SPW, sha(bb))
m2 = m.replace(old_b[0], new_b).replace(old_o[0], "EFFICIENCY-OUT: " + OUT)
assert m2.count(new_b) == 1 and m2.count("EFFICIENCY-OUT: " + OUT) == 1
(out / "launch_message_SW1_e2.txt").write_bytes(m2.encode("utf-8"))
print(json.dumps({"ids": ids, "sentences": len(sent), "view_sha": sha(view)[:12], "ids_sha": sha(spec)[:12], "brief_sha": sha(bb)[:12], "message_sha": sha(m2.encode("utf-8"))[:12],
                  "routed_per_id": {k[-3:]: len(R.get(k, [])) for k in ids}, "view_chars": len(view.decode("utf-8"))}))
