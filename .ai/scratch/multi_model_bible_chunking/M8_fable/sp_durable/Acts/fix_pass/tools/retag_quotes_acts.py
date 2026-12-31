"""Give every Greek quotation a witness tag the suite's citation_sweep binds to (Acts, 2026-12-22; v2).
Why: citation_sweep binds each Greek run to the NEAREST rp:/sbl: ref in its field, preferring one that follows within 40 characters or one that precedes
in the same sentence (a sentence ends at whitespace after . ! ?). The scripted sign rewrite of 2026-12-21 wrote one tag after a run of quotations, so earlier
quotations bound to the previous verse's tag (25 problems in 19 rows, MEASURED on rows_after_sign_rewrite.jsonl).
Pass 1: «a» and «b» (tag) -> «a» (tag) and «b» (tag); likewise "«a», «b» and «c» (tag)".
Pass 2: a quotation holding a sentence end, followed by its tag, gets the same tag before it as well: «x. y» (tag) -> (tag) «x. y» (tag).
Only tags are added: the script refuses unless, with every rp:/sbl: tag stripped, each row equals its input, and every tag of the input is still there.
Create-only output. usage: retag_quotes_acts.py ROWS.jsonl OUT.jsonl"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
lines = Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"); out = []; n = collections.Counter()
RUN = re.compile(r"((?:«[^»]+»(?:, | and ))+«[^»]+»)( \((?:rp|sbl):Acts\.\d+\.\d+\))")
SENT = re.compile(r"(?<=[.!?])\s+")
ONE = re.compile(r"(?<!\) )(«[^»]+»)( \((?:rp|sbl):Acts\.\d+\.\d+\))")
TAG = re.compile(r" \((?:rp|sbl):Acts\.\d+\.\d+\)")
def p1(m):
    parts = re.findall(r"«[^»]+»|, | and ", m[1])
    if "".join(parts) != m[1]: raise SystemExit("REFUSED: could not split a run of quotations cleanly")
    n["runs"] += 1; n["tags_pass1"] += sum(p.startswith("«") for p in parts) - 1
    return "".join(p + m[2] if p.startswith("«") and i < len(parts) - 1 else p for i, p in enumerate(parts)) + m[2]
def p2(m):
    if not SENT.search(m[1]): return m[0]
    n["tags_pass2"] += 1; return m[2].lstrip() + " " + m[1] + m[2]
def fix(s): return ONE.sub(p2, RUN.sub(p1, s))
def walk(x):
    if isinstance(x, str): return fix(x)
    if isinstance(x, list): return [walk(v) for v in x]
    if isinstance(x, dict): return {k: walk(v) for k, v in x.items()}
    return x
def strs(x):
    if isinstance(x, str): yield x
    elif isinstance(x, list):
        for v in x: yield from strs(v)
    elif isinstance(x, dict):
        for v in x.values(): yield from strs(v)
rows_changed = 0
for l in lines:
    if not l: out.append(l); continue
    r = json.loads(l); m = walk(r)
    if m == r: out.append(l); continue
    rows_changed += 1
    strip = lambda x: json.loads(TAG.sub("", json.dumps(x, ensure_ascii=False)))  # noqa: E731
    if strip(m) != strip(r): sys.exit("REFUSED: %s differs beyond added tags" % r.get("decision_id", "?"))
    old_t = collections.Counter(t for s in strs(r) for t in TAG.findall(s)); new_t = collections.Counter(t for s in strs(m) for t in TAG.findall(s))
    if old_t - new_t: sys.exit("REFUSED: %s lost a tag" % r.get("decision_id", "?"))
    out.append(json.dumps(m, ensure_ascii=False))
with open(sys.argv[2], "xb") as fh: fh.write("\n".join(out).encode("utf-8"))
print(json.dumps({**n, "rows_changed": rows_changed}))
