"""Print a fix lane's answers compactly for the orchestrator's landing read: each FIX as its changed span only (old -> new, with 30 characters of context)
and its reason; each SPAN whole; each LEAVE as its reason cut to W characters. Writes the same text whole to OUT.txt (create-only).
usage: show_answers.py ANSWERS.jsonl OUT.txt [WAY ...] [--w 160]"""
import difflib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
args = sys.argv[1:]; W = 160
if "--w" in args: i = args.index("--w"); W = int(args[i + 1]); del args[i:i + 2]
ans, out, ways = [json.loads(l) for l in Path(args[0]).read_text(encoding="utf-8").splitlines() if l.strip()], [], set(args[2:])
def span(o, n):
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False); ops = [x for x in sm.get_opcodes() if x[0] != "equal"]
    if not ops: return "(no change)"
    a0, a1, b0, b1 = ops[0][1], ops[-1][2], ops[0][3], ops[-1][4]
    return "...%s[[%s]] -> [[%s]]%s..." % (o[max(0, a0 - 30):a0], o[a0:a1], n[b0:b1], o[a1:a1 + 30])
for a in ans:
    w = a.get("way")
    if ways and w not in ways: continue
    head = "n%s %s %s %s" % (",".join(map(str, a.get("ns", []))), w, a.get("row", ""), a.get("field", ""))
    if w == "FIX":
        out.append(head + (" follows=%s" % a["follows"] if "follows" in a else "") + (" kind=%s" % a["kind_found"] if "kind_found" in a else ""))
        out.append("   " + span(a.get("old", ""), a.get("new", ""))); out.append("   why: " + a.get("why", "")[:W * 2])
        if a.get("tier_why"): out.append("   tier_why: " + a["tier_why"][:W])
    elif w == "SPAN": out.append(head + " " + json.dumps(a.get("spans"), ensure_ascii=False)); out.append("   why: " + a.get("why", ""))
    else: out.append(head + (" kind=%s" % a["kind_found"] if "kind_found" in a else "") + " | " + a.get("why", "")[:W])
txt = "\n".join(out) + "\n"
with open(args[1], "x", encoding="utf-8", newline="\n") as fh: fh.write(txt)
print(txt, end="")
