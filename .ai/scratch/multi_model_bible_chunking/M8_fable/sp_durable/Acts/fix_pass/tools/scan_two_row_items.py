"""Scan Acts' routed end-review items for K3's pattern (an item about two rows listed under one). Read-only; prints figures and one short line per candidate.
For each item: the rows it names (M8-Acts-NNN, 'row(s) NNN [and NNN]'); the seams its words name (a:b/c:d) that are a boundary between two rows; whether its
verse field is the first or last verse of a row. A seam between rows A|B, or two named rows, makes {A, B}; listed = its decision_ids.
usage (from SP): scan_two_row_items.py ROWS.jsonl"""
import glob, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
def v(s): b, c, n = s.split("."); return (int(c), int(n))
span = {r["decision_id"]: tuple(v(x) for x in r["span"].split("-")) for r in rows}; order = sorted(span, key=lambda k: span[k][0])
seam = {}                                    # (last verse of A, first verse of B) -> (A, B)
for a, b in zip(order, order[1:]): seam[(span[a][1], span[b][0])] = (a, b)
first = {span[k][0]: k for k in order}; last = {span[k][1]: k for k in order}
num = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
cand, n = [], 0
for f in sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x):
    for ln in Path(f).read_text(encoding="utf-8").splitlines():
        if not ln.strip(): continue
        it = json.loads(ln); n += 1; listed = set(it.get("decision_ids", [])); w = it.get("what", "")
        named = set(re.findall(r"M8-Acts-\d{3}", w))
        for m in re.finditer(r"\brows? (\d{3})(?:(?:, | and | or )(\d{3}))*", w): named |= {"M8-Acts-" + x for x in re.findall(r"\d{3}", m.group(0))}
        seams = set()
        for m in re.finditer(r"(\d+:\d+)\s*/\s*(\d+:\d+)", w):
            k = (num(m.group(1)), num(m.group(2)))
            if k in seam: seams |= set(seam[k])
        vv = num(it["verse"]) if re.fullmatch(r"\d+:\d+", str(it.get("verse", ""))) else None
        at = ("first of " + first[vv][-3:] if vv in first else "") + (" last of " + last[vv][-3:] if vv in last else "") if vv else "?"
        implied = (named | seams)
        if implied - listed:
            cand.append("%s | %s | v %s (%s) | listed %s | named %s | seam-rows %s | add %s" % (it["id"], it["kind"][:14], it.get("verse"), at.strip() or "inner", ",".join(sorted(x[-3:] for x in listed)),
                        ",".join(sorted(x[-3:] for x in named)) or "-", ",".join(sorted(x[-3:] for x in seams)) or "-", ",".join(sorted(x[-3:] for x in implied - listed))))
print("items", n, "candidates", len(cand)); print("\n".join(cand))
# --- part 2: items whose verse field is an edge verse of a row, whose words name no seam/row, and which are not listed under the row across that edge
if "--edge" in sys.argv:
    prev = {b: a for a, b in zip(order, order[1:])}; nxt = {a: b for a, b in zip(order, order[1:])}; out = []
    for f in sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x):
        for ln in Path(f).read_text(encoding="utf-8").splitlines():
            if not ln.strip(): continue
            it = json.loads(ln); listed = set(it.get("decision_ids", [])); w = it.get("what", ""); vs = str(it.get("verse", ""))
            if not re.fullmatch(r"\d+:\d+", vs) or re.search(r"\d+:\d+\s*/\s*\d+:\d+|M8-Acts-\d{3}|\brows? \d{3}", w): continue
            vv = num(vs); other = set()
            if vv in first and first[vv] in prev: other.add(prev[first[vv]])
            if vv in last and last[vv] in nxt: other.add(nxt[last[vv]])
            if other - listed: out.append("%s | %s | v %s | listed %s | across %s | %s" % (it["id"], it["kind"][:12], vs, ",".join(x[-3:] for x in sorted(listed)), ",".join(x[-3:] for x in sorted(other - listed)), w[:120]))
    print("edge-verse items not listed across the edge:", len(out)); print("\n".join(out))
