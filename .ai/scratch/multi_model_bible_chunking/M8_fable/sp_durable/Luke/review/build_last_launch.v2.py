"""Build the brief and launch message of one fresh reader of one row after a late fix. The fixed blocks come from confirm sitting 3's brief and message, unchanged but for the OUT path. Create-only.
usage, from SP: build_last_launch.v2.py OUT_DIR_WIN PACKET_NAME TODO_NAME ATTEMPT ROWS ABOUT WHAT_FOR_THE_MESSAGE [--dry FOLDER]   (--dry: packet, checker and template are read from FOLDER and its packet/, and the two files are written there)"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); OUT, PN, TN, AT, ROWS, ABOUT, WHAT = sys.argv[1:8]; dry = Path(sys.argv[9]) if len(sys.argv) > 9 else None; RV = Path("Luke/review"); PK = dry / "packet" if dry else RV / "r1" / PN; src = dry or RV; SP = str(Path(".").resolve()); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); T = json.loads((PK / TN).read_text(encoding="utf-8")); SIT = T["sitting"]; FN = T["parts"][0]["file"]  # noqa: E731
if T["rows_sha256"] != sha(ROWS): sys.exit("REFUSED: the packet was not made from these rows")
if not dry and Path(ROWS).parent.as_posix() != "Luke/close": sys.exit("REFUSED: the rows are not the final rows in Luke/close")
if sha(PK / FN) != T["files"][FN]: sys.exit("REFUSED: %s is not at its packet digest" % FN)
old = (RV / "BRIEF_CONFIRM_C3.md").read_text(encoding="utf-8"); o_out = re.search(r"^EFFICIENCY-OUT: (.+)$", old, re.M)[1]
def cut(a, b): i = old.index(a); return old[i:old.index(b, i)].replace(o_out, OUT)
eff = cut("M8-EFFICIENCY-V1", "## E-19"); e19 = cut("## E-19", "**If your context") + "**If your context is compacted:** first re-read this brief whole by its exact path, then your own `A01.json` if you have written it. Nothing else may be used to rebuild.\n\n"
pins = [("Luke/review/r1/%s/%s" % (PN, FN), PK / FN), ("Luke/review/r1/%s/%s" % (PN, TN), PK / TN), ("Luke/review/check_last_answers.v2.py", src / "check_last_answers.v2.py"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", Path("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"))]
tab = ["| input | sha256 |", "|---|---|"] + ["| `SP\\%s` | `%s` |" % (r.replace("/", "\\"), sha(p)) for r, p in pins] + ["", "Read `%s` whole. The `todo` file is for the checking tool. The contract is the one the efficiency block names; read it whole." % FN]
b = (src / "BRIEF_LAST.v2.template.md").read_text(encoding="utf-8"); V = T["verses_of_the_row"]; X = T["text"].split("-")
for k, v in {"ATTEMPT": AT, "EXECUTION": AT + "#e1", "EFFICIENCY": eff.rstrip("\n") + "\n", "E19": e19.rstrip("\n") + "\n", "SP": SP, "OUT": OUT, "PINS": "\n".join(tab), "ABOUT": ABOUT, "PACKET": PN, "FILE": FN, "TODO": TN, "FROM": X[0], "TO": X[1], "V1": V[0], "V2": V[-1], "ID": T["decision_id"]}.items(): b = b.replace("{{%s}}" % k, v)
if "{{" in b: sys.exit("REFUSED: a field is not filled: " + b[b.index("{{"):][:40])
m = (RV / "launch_message_CONFIRM_C3.txt").read_text(encoding="utf-8").replace(o_out, OUT); a = "checking every changed row and its neighbours against the Greek and English text"; bl = re.search(r"^BRIEF: .+$", m, re.M)[0]; c = "and recording a pass or fail for each"
if m.count(a) != 1 or m.count(bl) != 1 or m.count(c) != 1: sys.exit("REFUSED: the model message has another form")
m = m.replace(a, WHAT).replace(c, "and recording a pass or fail for it").replace(bl, "BRIEF: %s\\Luke\\review\\BRIEF_CONFIRM_%s.md sha256 %s" % (SP, SIT, hashlib.sha256(b.encode("utf-8")).hexdigest()))
if re.search(r"C3(?!\d)", m) or "CONFIRM_C3" in b or "confirm_C3" in b: sys.exit("REFUSED: a name of sitting C3 is left")
for f, t in (("BRIEF_CONFIRM_%s.md" % SIT, b), ("launch_message_CONFIRM_%s.txt" % SIT, m)):
    with open((dry or RV) / f, "xb") as h: h.write(t.encode("utf-8"))
print("brief bytes", len(b.encode("utf-8")), "message bytes", len(m.encode("utf-8")))
