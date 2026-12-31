"""For the sign notes of given kinds, find "<verse><sep><words>" in the row's field and report how it sits: found once, not found, or several times; print a sample of contexts.
usage: sign_contexts.py ROWS.jsonl LIST.jsonl KIND[,KIND] SAMPLE OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l}
L = [json.loads(l) for l in Path(sys.argv[2]).read_text(encoding="utf-8").split("\n") if l]; kinds = sys.argv[3].split(","); n = int(sys.argv[4])
def get(r, ptr):
    x = r
    for p in ptr.strip("/").split("/"): x = x[int(p)] if isinstance(x, list) else x[p[:-2]] if p.endswith("[]") else x[p]
    return " || ".join(x) if isinstance(x, list) else x  # a list field ("name[]"): its items, joined only for this search
st, out, seps = collections.Counter(), [], collections.Counter()
for e in L:
    if e["kind"] not in kinds: continue
    t = get(rows[e["row"]], e["field"]); m = list(re.finditer(r"(?<![\d:])%s(?![\d])([^\w«]{0,4})%s" % (re.escape(e["verse"]), re.escape(e["words"])), t))
    k = "once" if len(m) == 1 else "none" if not m else "several"; st[k] += 1
    if m: seps[m[0][1]] += 1
    out.append({**e, "found": k, "context": t[max(0, m[0].start() - 90):m[0].end() + 60] if m else ""})
Path(sys.argv[5]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"entries": len(out), "found": st, "separators": seps.most_common(8)}, ensure_ascii=False))
for x in out[::max(1, len(out) // n)][:n]: print(x["row"][-3:], x["verse"], x["found"], "|", x["context"].replace("\n", " ")[:220])
