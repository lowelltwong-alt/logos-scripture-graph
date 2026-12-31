"""Briefs and later-sitting messages for the four judge runs, from the templates and the packet manifest. Writes files only; launches nothing.
usage: build_judge2_briefs.py --packets DIR --templates DIR --out DIR [--where FOLDER_THE_JUDGE_READS_FROM]"""
import json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rom"; o = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
sys.path.insert(0, str(R / "phase0_lanes"))
from build_launch import worker_block, M8
PK, TP, OD = map(Path, (o("--packets"), o("--templates"), o("--out"))); WHERE = o("--where", str(R / "review/rejudge/issue4/packets")); SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close"; MODEL = "claude-fable-5-2"
man = [json.loads(l) for l in (PK / "MANIFEST.v1.jsonl").read_text(encoding="utf-8").splitlines()]; fin = [json.loads(l) for l in (R / "rows_v1_final.jsonl").read_text(encoding="utf-8").splitlines()]; tm = lambda n: (TP / n).read_text(encoding="utf-8")
lst = lambda w, s: "\n".join("- `%s\\%s` sha256 `%s`" % (WHERE, m["file"], m["sha256"]) for m in man if m["packet"] == w and m["stage"] == s)
tab = lambda w, s: "| File | sha256 |\n|---|---|\n" + "\n".join("| `SP\\%s\\%s` | `%s` |" % (WHERE.split("sp_durable\\", 1)[1], m["file"], m["sha256"]) for m in man if m["packet"] == w and m["stage"] == s)
gen = (R / "review/BRIEF_CLOSE.template.md").read_text(encoding="utf-8"); e19 = re.search(r"(?ms)^## E-19.*?(?=^## GOV)", gen)[0]; gov = re.search(r"(?ms)^## GOVERNANCE.*?(?=^## The work)", gen)[0]
gov = re.sub(r"No hand tallies\..*?\(OW-19\)\.", "No hand tallies.", gov, flags=re.S)          # no model is named to a judge
def brief(lane, att, body):
    out = "%s\\%s" % (SCR, "rom_judge2_" + lane); head = "LANE-MODEL: %s\n\nThis work is candidate-only, NON-AUTHORIZING research on the structure of a text. This brief is binding. Attempt `%s`, execution `%s#e1`.\n\n%sEFFICIENCY-OUT: %s\n\n" % (MODEL, att, att, worker_block(M8), out); a, b = body.split("\n", 1)
    t = a + "\n\n" + head + b.lstrip("\n").rstrip() + "\n\n" + e19 + gov.rstrip() + "\n"; return t.replace("{{LANE}}", lane).replace("{{OUT}}", out).replace("{{SP}}", str(SP)), out
F = {}
for w in ("W2", "W4", "W5"):
    lane = "J2_" + w; t, out = brief(lane, "rom_judge2_%s_a1" % w.lower(), tm("task_J2.template.md").replace("{{A_FILES}}", tab(w, "A"))); F["BRIEF_%s.md" % lane] = t
    mine = [r for r in fin if r["decision_id"].startswith(w + "-")]; n = {L: len(json.loads((R / ("review/landed/lens_%s_%s.json" % (L, w))).read_text(encoding="utf-8"))["findings"]) for L in ("L1", "L2")}
    fill = lambda s: s.replace("{{OUT}}", out).replace("{{B_FILES}}", lst(w, "B")).replace("{{C_FILES}}", lst(w, "C")).replace("{{PASSAGES}}", "%s-001 to %s, %d of them" % (w, mine[-1]["decision_id"], len(mine))).replace("{{N_FINDINGS}}", "%d by reviewer 1 and %d by reviewer 2" % (n["L1"], n["L2"])).replace("{{RP}}", str(R / "Rom_rp.txt")).replace("{{SBL}}", str(R / "Rom_sbl.txt")).replace("{{LEX}}", ", and for a word's form or use `%s`" % (R / ("review/extracts/lex_%s.jsonl" % w)))
    for k in ("B1_read", "B2_rule", "C"): F["message_%s_%s.md" % (lane, k)] = fill(tm("message_%s.template.md" % k))
    if w == "W2":
        for k in ("D", "E"): F["message_J2_W2_%s.md" % k] = tm("message_part3_%s.template.md" % k).replace("{{OUT}}", out).replace("{{FILES}}", lst("W2", k)).replace("{{LEX}}", str(R / "review/extracts/lex_W3.jsonl"))
t, out = brief("BB2", "rom_judge2_book_a1", tm("task_BB2.template.md").replace("{{B_FILES}}", tab("BB2", "B"))); F["BRIEF_BB2.draft.md"] = t
F["message_BB2_B2_rule.md"] = "The measurement shows that you had every line. Now answer the six questions of your brief and save `%s\\ruling.json`. Save after each question. Then stop and give in at most ten lines: the sha256, what should change, every boundary that should move, and anything you had not read whole.\n" % out
F["message_BB2_C.md"] = tm("message_BB2_C.template.md").replace("{{C_FILES}}", lst("BB2", "C")).replace("{{OUT}}", out)
F["message_BB2_D.md"] = tm("message_C.template.md").replace("Your ruling is saved and stays as it is.", "Both your rulings are saved and stay as they are.").replace("Do not edit `ruling.json`:", "Do not edit `ruling.json` or `word_table.json`:").replace("{{C_FILES}}", lst("BB2", "D")).replace("{{OUT}}", out).replace("on the same stretch, whole", "on the whole book, whole")
bad = {n: re.findall(r"\{\{\w+\}\}", t) for n, t in F.items() if "{{" in t}; assert not bad, bad
for w in ("W2", "W4", "W5"):
    t = re.sub(r"`[^`]*`|(?m:^EFFICIENCY.*$)", "", F["BRIEF_J2_%s.md" % w]); hit = re.findall(r"\b\d+:\d+\b|\bRom\.\d|chapters? \d|\bW\d-\d|\bL[12]-", t); assert not hit, hit; assert re.findall(r"(?i)\b(boundar|disput|finding|reviewer)\w*", t) == [], re.findall(r"(?i)\b(boundar|disput|finding|reviewer)\w*", t)
OD.mkdir(parents=True, exist_ok=True)
for n, t in F.items(): (OD / n).write_bytes(t.encode()); print(n, len(t))
print("first-sitting briefs name no place, no dispute and no finding")
