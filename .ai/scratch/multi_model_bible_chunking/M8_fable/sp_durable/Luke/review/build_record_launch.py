"""Build the brief and the launch message of one reader of Luke's decision record (T10; a fresh Sonnet reader). The fixed blocks come from confirm sitting 3's brief and message, unchanged but for the OUT path. Create-only.
usage, from SP: build_record_launch.py K1 OUT_DIR_WIN WORDS_DIR_WIN [--dry FOLDER]   (--dry: template and checker are read from FOLDER and the two files are written there)"""
import hashlib, importlib.util, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); K, OUT, WORDS = sys.argv[1:4]; dry = Path(sys.argv[5]) if len(sys.argv) > 5 else None; RV = Path("Luke/review"); VER = {"K4": ("record_packet_v2", "v2", "v5"), "K5": ("record_packet_v2", "v2", "v5"), "K6": ("record_packet_v3", "v3", "v6")}.get(K, ("record_packet", "v1", "v5")); PK = "Luke/review/r1/" + VER[0]; src = dry or RV; SP = str(Path(".").resolve()); MODEL = "claude-sonnet-5-5"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); win = lambda r: "SP\\" + r.replace("/", "\\"); todo = PK + "/todo_%s.json" % K; T = json.loads(Path(todo).read_text(encoding="utf-8")); FINAL = "Luke/close/rows_final.%s.jsonl" % VER[2]  # noqa: E731
for f, h in (("Luke/decision_trail/disputes.as_read.%s.json" % VER[1], T["disputes_sha256"]), ("Luke/decision_trail/greek_disagreements.%s.json" % ("v3" if VER[2] == "v6" else "v2"), T["greek_sha256"]), (FINAL, T["rows_sha256"])):
    if sha(f) != h: sys.exit("REFUSED: the packet was not made from %s as it stands" % f)
for f, h in T["files"].items():
    if sha(PK + "/" + f) != h: sys.exit("REFUSED: %s is not at its packet digest" % f)
old = (RV / "BRIEF_CONFIRM_C3.md").read_text(encoding="utf-8"); o_out = re.search(r"^EFFICIENCY-OUT: (.+)$", old, re.M)[1]; i = old.index("M8-EFFICIENCY-V1"); eff = old[i:old.index("## E-19", i)].replace(o_out, OUT).rstrip("\n") + "\n\n"
SHARE_K6 = "In the reasons files each passage's own notes stand under its reasons: a doubt, a disclosure or what would change the decision may stand there, and it counts as said by the writer. Each entry also has a line \"Limit on the first marks\": what a reader had been shown before it marked its own divisions. Check it against `Q_marks.md`; file a finding on it under `listed_because`, and begin that finding with the words \"Limit on the first marks\". In the records files the first confirm readers' reasons stand under the first marks. The five readers before you read earlier versions of the record. One of them read most of your passages, and the record and one row were corrected after what the five found. You read the final version. You are not told here what they found, so that you judge for yourself. Where an entry itself tells of a correction, check that like any other statement.\n\n"
p1, p2 = T["parts"][0]["part"], T["parts"][-1]["part"]; n_dec = len(T["ids"]) - len(T["sample"]); n_rows = len([x for x in Path(FINAL).read_text(encoding="utf-8").split("\n") if x.strip()])
use = {"Q_marks.md": "READ whole, after the plan: every first mark in the book", "Q_sources.md": "READ whole, after Q_marks.md: the packets, the first lists and when they were saved", "Q_last.md": "READ whole, after part %02d: the passages not listed, the Greek words and the opening of the page" % p2}
pins = [(PK + "/" + f, use.get(f) or "READ whole, part %d, %s" % (int(f[1:3]), "first: the verses and the reasons" if "reasons" in f else "second: the records, the entries and the stories")) for f in T["files"]]
pins += [(todo, "for assemble_record_check.py: the passages to answer"), ("Luke/review/assemble_record_check.py", "RUN as named under FINISH: it checks your files and writes your report"), ("Luke/book_strategy_Luke.md", "READ lines 91-118 and 187-382 (sections 3 and 5 to 7): the plan's rules"), ("Luke/review/word_lookup.py", "RUN as named below: the word lookup"),
         ("Luke/Luke_rp.txt", "the whole book in RP, one verse a line, for searches: `Luke.5.12`, a tab, the text"), ("Luke/Luke_sbl.txt", "the whole book in SBLGNT, laid out the same way"), ("Luke/Luke_web_clean.txt", "the whole book in the WEB, in paragraphs: a verse begins with its number in square brackets"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole: the contract the efficiency block names")]
at = lambda r: (dry / Path(r).name) if dry and r == "Luke/review/assemble_record_check.py" else Path(r)  # noqa: E731
j = old.index("The word extracts, outside SP."); tab = ["| input | sha256 |", "|---|---|"] + ["| `%s` | `%s` |" % (win(r), sha(at(r))) for r, u in pins] + ["", "What each is for:", ""] + ["- `%s`: %s." % (win(r), u) for r, u in pins] + ["", old[j:old.index("## THE CHECK", j)].rstrip("\n")]
for f, h in re.findall(r"^\| `(\S+?\.jsonl?)` \| `([0-9a-f]{64})` \|$", old[j:old.index("## THE CHECK", j)], re.M):
    if sha(Path(WORDS) / f) != h: sys.exit("REFUSED: %s is not at its digest" % f)
share = "**Your share.** The record is read by %d fresh readers. You are %s, with parts %02d to %02d: %d hard decisions%s. Do not open any other part.\n\n" % (T["readers"], K, p1, p2, n_dec, " and %d other passage%s" % (len(T["sample"]), "" if len(T["sample"]) == 1 else "s") if T["sample"] else "")
if K in ("K4", "K5"): share += "Your packet is fuller than the one the first three readers had. In the reasons files each passage's own notes stand under its reasons: a doubt, a disclosure or what would change the decision may stand there, and it counts as said by the writer. Each entry also has a line \"Limit on the first marks\": what a reader had been shown before it marked its own divisions. Check it against `Q_marks.md`; file a finding on it under `listed_because`, and begin that finding with the words \"Limit on the first marks\". In the records files the first confirm readers' reasons stand under the first marks. The first three readers read an earlier version of the record, and it was corrected after what they found. You read the corrected version.%s\n\n" % (" Part %02d is one passage that was missing from the list until then, and `Q_last.md` shows five entries of other parts whose line on what was sent on was corrected." % p2 if T["last_part"] else "")
if K == "K6": share += SHARE_K6
if T["last_part"]: share += "After the last part comes `Q_last.md`, with one file more to write, `L.json`.\n\n"
step = "" if not T["last_part"] else """
**After the last part: the list, the words and the page.** Read `Q_last.md` whole.
1. Its first section shows the %d passages that are not on the list of hard decisions, with the rule. Does any of them meet the rule? It goes into `missing_from_list`.
2. Its second section shows %d words that RP and SBLGNT parse differently, each with an answer on whether the boundary rests on it. Look at the verse. Is the answer right, and is its reason true of this passage?
3. Its third section is the opening of the page that a visitor reads first. Check its counts and statements against `Q_marks.md`, `Q_sources.md` and the records you have read. Breaks drawn, unsure and not marked must add up. What is wrong goes into `page_faults`. The counts over all the listed passages also cover the other readers' parts: say in `not_checked` what you could not check.
%s""" % (len(T["not_listed"]), T["words"], "4. Its fourth section shows %d entries from other parts whose line on what was sent on was wrong and has been corrected, with every question the blind readers filed at or near that passage. Is the new line true, and is a question left out that names the passage? The answers go into `others`, numbered 1 to %d.\n" % (T["others"], T["others"]) if T.get("others") else "")
lastf = "" if not T["last_part"] else """
And one more, `{{OUT}}\\L.json`:

```
{"reviewer_model": "{{MODEL}}", "words": [{"n": 1, "verdict": "true", "why": "<what shows it; for false, which part is wrong and what should stand>"}],
 "missing_from_list": [{"decision_id": "...", "why": "<which part of the rule it meets>", "record": "<whose words>"}],
 "page_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}]%s}
```
""" % (",\n \"others\": [{\"n\": 1, \"verdict\": \"true\", \"why\": \"<what shows it; for false, what should stand>\"}]" if T.get("others") else "")
att = "luke_record_%s_a1" % K; b = (src / "BRIEF_RECORD.template.md").read_text(encoding="utf-8")
fill = {"SHARE": share, "EFFICIENCY": eff, "LAST_STEP": step, "LAST_FILE": lastf, "N_PARTS": str(len(T["parts"])), "FIRST_N": str(p1), "FIRST": "%02d" % p1, "LAST": "%02d" % p2, "SAMPLE": ", ".join("`%s`" % k for k in T["sample"]) or "none in your parts", "TODO": str(Path(todo).resolve()), "PACKET": str(Path(PK).resolve()), "CALLS": "70", "PINS": "\n".join(tab),
        "N_ROWS": str(n_rows), "ATTEMPT": att, "EXECUTION": att + "#e1", "LANE": K, "WORDS": WORDS, "SP": SP, "OUT": OUT, "MODEL": MODEL}
for k, v in fill.items(): b = b.replace("{{%s}}" % k, v)
if "{{" in b: sys.exit("REFUSED: a field is not filled: " + b[b.index("{{"):][:40])
m = (RV / "launch_message_CONFIRM_C3.txt").read_text(encoding="utf-8").replace(o_out, OUT); bl = re.search(r"^BRIEF: .+$", m, re.M)[0]
spec = importlib.util.spec_from_file_location("lcl", Path("Luke/tools/launch_check_lean.py").resolve()); lcl = importlib.util.module_from_spec(spec); spec.loader.exec_module(lcl)     # the role record_check, ruling R10
lane = lcl.load().lane_sentence("Luke", "confirm", MODEL)
for x, y in (("checking every changed row and its neighbours against the Greek and English text and recording a pass or fail for each", "checking the saved record of why each hard passage of the book was divided as it was, against the text and against what each reader wrote"), (bl, "BRIEF: %s\\Luke\\review\\BRIEF_RECORD_%s.md sha256 %s" % (SP, K, hashlib.sha256(b.encode("utf-8")).hexdigest())), (lane, lcl.load().lane_sentence("Luke", "record_check", MODEL))):
    if m.count(x) != 1: sys.exit("REFUSED: the model message has another form: " + x[:50])
    m = m.replace(x, y)
if "C3" in m or "confirm_C3" in b or "CONFIRM_C3" in b: sys.exit("REFUSED: a name of sitting C3 is left")
for f, t in (("BRIEF_RECORD_%s.md" % K, b), ("launch_message_RECORD_%s.txt" % K, m)):
    with open((dry or RV) / f, "xb") as h: h.write(t.encode("utf-8"))
print(K, "brief bytes", len(b.encode("utf-8")), "message bytes", len(m.encode("utf-8")))
