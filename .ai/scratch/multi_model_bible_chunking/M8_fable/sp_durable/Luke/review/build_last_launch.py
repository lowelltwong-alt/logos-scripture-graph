"""Build the brief and launch message of the one fresh reader of M8-Luke-018 after the late fix. The fixed blocks come from confirm sitting 3's brief and message, unchanged but for the OUT path. Create-only.
usage, from SP: build_last_launch.py OUT_DIR_WIN [--dry FOLDER]   (--dry: packet, checker and template are read from FOLDER and its packet/, and the two files are written there)"""
import hashlib, json, re, sys
from pathlib import Path
OUT = sys.argv[1]; dry = Path(sys.argv[3]) if len(sys.argv) > 3 else None; RV = Path("Luke/review"); PK = dry / "packet" if dry else RV / "r1/confirm_last"; src = dry or RV; SP = str(Path(".").resolve()); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); T = json.loads((PK / "todo_L1.json").read_text(encoding="utf-8"))  # noqa: E731
if not dry and T["rows_sha256"] != sha("Luke/close/rows_final.v5.jsonl"): sys.exit("REFUSED: the packet was not made from the final rows")
if sha(PK / "L01.md") != T["files"]["L01.md"]: sys.exit("REFUSED: L01.md is not at its packet digest")
old = (RV / "BRIEF_CONFIRM_C3.md").read_text(encoding="utf-8"); o_out = re.search(r"^EFFICIENCY-OUT: (.+)$", old, re.M)[1]
def cut(a, b): i = old.index(a); return old[i:old.index(b, i)].replace(o_out, OUT)
eff = cut("M8-EFFICIENCY-V1", "## E-19"); e19 = cut("## E-19", "**If your context") + "**If your context is compacted:** first re-read this brief whole by its exact path, then your own `A01.json` if you have written it. Nothing else may be used to rebuild.\n\n"
pins = [("Luke/review/r1/confirm_last/L01.md", PK / "L01.md"), ("Luke/review/r1/confirm_last/todo_L1.json", PK / "todo_L1.json"), ("Luke/review/check_last_answers.py", src / "check_last_answers.py"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", Path("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"))]
tab = ["| input | sha256 |", "|---|---|"] + ["| `SP\\%s` | `%s` |" % (r.replace("/", "\\"), sha(p)) for r, p in pins] + ["", "Read `L01.md` whole. The `todo` file is for the checking tool. The contract is the one the efficiency block names; read it whole."]
b = (src / "BRIEF_LAST.template.md").read_text(encoding="utf-8")
for k, v in {"ATTEMPT": "luke_confirm_L1_a1", "EXECUTION": "luke_confirm_L1_a1#e1", "EFFICIENCY": eff.rstrip("\n") + "\n", "E19": e19.rstrip("\n") + "\n", "SP": SP, "OUT": OUT, "PINS": "\n".join(tab)}.items(): b = b.replace("{{%s}}" % k, v)
if "{{" in b: sys.exit("REFUSED: a field is not filled: " + b[b.index("{{"):][:40])
m = (RV / "launch_message_CONFIRM_C3.txt").read_text(encoding="utf-8").replace(o_out, OUT); a = "checking every changed row and its neighbours against the Greek and English text"; bl = re.search(r"^BRIEF: .+$", m, re.M)[0]
c = "and recording a pass or fail for each"
if m.count(a) != 1 or m.count(bl) != 1 or m.count(c) != 1: sys.exit("REFUSED: the model message has another form")
m = m.replace(a, "checking one row, on the genealogy in chapter 3, against the Greek and English text").replace(c, "and recording a pass or fail for it").replace(bl, "BRIEF: %s\\Luke\\review\\BRIEF_CONFIRM_L1.md sha256 %s" % (SP, hashlib.sha256(b.encode("utf-8")).hexdigest()))
if "C3" in m or "C3" in b: sys.exit("REFUSED: a name of sitting C3 is left")
for f, t in (("BRIEF_CONFIRM_L1.md", b), ("launch_message_CONFIRM_L1.txt", m)):
    with open((dry or RV) / f, "xb") as h: h.write(t.encode("utf-8"))
print("brief bytes", len(b.encode("utf-8")), "message bytes", len(m.encode("utf-8")))
