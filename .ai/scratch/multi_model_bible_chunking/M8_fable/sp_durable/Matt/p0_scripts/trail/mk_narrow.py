"""Narrow facts for the third writing: drop the text (T) and the readers' and confirm reader's divisions and reviews (S1 S2 F1 F2 C1 C2) from every decision that carries no points; keep N, W, Q, O, J, B, K, S3, F3 and the head lines. usage: mk_narrow.py IN.md OUT.md WORKLIST.json (create-only)"""
import json, re, sys
md = open(sys.argv[1], encoding="utf-8").read(); keep = {o["id"] for o in json.load(open(sys.argv[3], encoding="utf-8"))}; DROP = re.compile(r"^\*\*\[(?:T|S1|S2|F1|F2|C1|C2)\]")
parts = re.split(r"(?m)^(?=## \d{3} \| )", md); out = [parts[0]]; dropped = 0
for b in parts[1:]:
    if b[3:6] in keep: out.append(b); continue
    paras = b.split("\n\n"); k = [p for p in paras if not DROP.match(p.lstrip())]; dropped += len(paras) - len(k); out.append("\n\n".join(k))
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write("".join(out)); print("decisions", len(parts) - 1, "paragraphs dropped", dropped, "bytes", len("".join(out).encode("utf-8")))
