"""Build the brief and launch message of one sitting of the reader after the second fix round. The fixed blocks come from confirm sitting 3's brief and message, unchanged but for the OUT path.
Create-only. usage, from SP: build_sign_launch.py SITTING OUT_DIR_WIN [--dry FOLDER]   (--dry: packet, checker and template are read from FOLDER and its packet/, and the two files are written there)"""
import hashlib, json, re, sys
from pathlib import Path
K, OUT = int(sys.argv[1]), sys.argv[2]; dry = Path(sys.argv[4]) if len(sys.argv) > 4 else None; RV = Path("Luke/review"); PK = dry / "packet" if dry else RV / "r1/confirm_signs"; src = dry or RV
SP = str(Path(".").resolve()); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); T = json.loads((PK / ("todo_S%d.json" % K)).read_text(encoding="utf-8")); N = len(json.loads((PK / "todo_signs.json").read_text(encoding="utf-8"))["parts"])  # noqa: E731
final = RV.parent / "close/rows_final.v4.jsonl"
if not dry and T["rows_sha256"] != sha(final): sys.exit("REFUSED: the packet was not made from the final rows")
for f, h in T["files"].items():
    if sha(PK / f) != h: sys.exit("REFUSED: %s is not at its packet digest" % f)
old = (RV / "BRIEF_CONFIRM_C3.md").read_text(encoding="utf-8"); o_out = re.search(r"^EFFICIENCY-OUT: (.+)$", old, re.M)[1]
def cut(a, b): i = old.index(a); return old[i:old.index(b, i)].replace(o_out, OUT)
eff = cut("M8-EFFICIENCY-V1", "## E-19"); e19 = cut("## E-19", "**If your context"); P = T["parts"]; ids = [k for p in P for k in p["rows"]]
e19 += "**If your context is compacted:** first re-read this brief whole by its exact path, then your own `A` files, then go on with the first part that lacks one. Nothing else may be used to rebuild.\n\n"
pins = [("Luke/review/r1/confirm_signs/" + f, PK / f) for f in T["files"]] + [("Luke/review/r1/confirm_signs/todo_S%d.json" % K, PK / ("todo_S%d.json" % K)), ("Luke/review/check_sign_answers.py", src / "check_sign_answers.py"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", Path("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"))]
use = {"todo": "for the checking tool", "check_s": "RUN as named below", "REVIEW": "READ whole"}; tab = ["| input | sha256 |", "|---|---|"] + ["| `SP\\%s` | `%s` |" % (r.replace("/", "\\"), sha(p)) for r, p in pins] + ["", "Read each `S` file whole, in order. The `todo` file is for the checking tool. The contract is the one the efficiency block names; read it whole."]
att = "luke_confirm_S%d_a1" % K; fill = {"ATTEMPT": att, "EXECUTION": att + "#e1", "N_ALL": N, "K": K, "FIRST": "%02d" % P[0]["part"], "LAST": "%02d" % P[-1]["part"], "N_CHANGED": sum(k in T["changed"] for k in ids), "N_NEAR": sum(k in T["neighbours"] for k in ids), "EFFICIENCY": eff.rstrip("\n") + "\n", "E19": e19.rstrip("\n") + "\n", "SP": SP, "OUT": OUT, "PINS": "\n".join(tab), "CALLS": 5 * len(P) + 6}
b = (src / "BRIEF_SIGNS.template.md").read_text(encoding="utf-8")
for k, v in fill.items(): b = b.replace("{{%s}}" % k, str(v))
if "{{" in b: sys.exit("REFUSED: a field is not filled: " + b[b.index("{{"):][:40])
m = (RV / "launch_message_CONFIRM_C3.txt").read_text(encoding="utf-8").replace(o_out, OUT); bp = "%s\\Luke\\review\\BRIEF_CONFIRM_S%d.md" % (SP, K); a = "checking every changed row and its neighbours against the Greek and English text"; bl = re.search(r"^BRIEF: .+$", m, re.M)[0]
if m.count(a) != 1 or m.count(bl) != 1: sys.exit("REFUSED: the model message has another form")
m = m.replace(a, "checking the rows whose sentence on the edition's variant signs was corrected, and their neighbours, against the Greek text").replace(bl, "BRIEF: %s sha256 %s" % (bp, hashlib.sha256(b.encode("utf-8")).hexdigest()))
if "C3" in m or "C3" in b: sys.exit("REFUSED: a name of sitting C3 is left")
for f, t in (("BRIEF_CONFIRM_S%d.md" % K, b), ("launch_message_CONFIRM_S%d.txt" % K, m)):
    with open((dry or RV) / f, "xb") as h: h.write(t.encode("utf-8"))
print("sitting", K, "parts", fill["FIRST"], fill["LAST"], "| changed", fill["N_CHANGED"], "neighbours", fill["N_NEAR"], "| brief bytes", len(b.encode("utf-8")))
