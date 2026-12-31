"""Was each run given the right version of its passages, and of the rows on either side? Compares every pin of a passage file in a launched brief
with the version that stood at the launch. Standing version = the newest landed fix-up (review/landed/*_fx1) or accepted file (review/accepted/*) that an
install row or an install receipt had put in place before the launch, else the writer's file. usage: neighbour_versions.py OUT.json"""
import json, re, sys, collections
from pathlib import Path
import read_coverage_rom as C
R = C.R; hist = collections.defaultdict(set); PAT = re.compile(r"(writer|landed|accepted)/W(\d)_rows(_fx1)?\.jsonl(\.superseded_[0-9a-f]+)?$")
def add(path, sha, t, src):
    m = PAT.search(str(path).replace("\\", "/"))
    if m and isinstance(sha, str) and re.fullmatch("[0-9a-f]{64}", sha) and t: hist["W" + m[2]].add((t[:19] + "Z", sha, m[1] + (m[3] or ""), src))
for f in sorted(R.glob("*receipts.jsonl")):
    for l in f.read_text(encoding="utf-8").splitlines():
        o = json.loads(l); add(o.get("installed_path") or "", o.get("output_sha256"), o.get("recorded_at"), f.name)
def walk(o, t, src):
    if isinstance(o, dict):
        t = o.get("installed_at") or o.get("applied_at") or o.get("recorded_at") or o.get("accepted_at") or t
        for k in ("path", "file", "target", "installed_path", "accepted_path", "output"): 
            for s in ("after", "sha256", "output_sha256", "accepted_sha256"): add(o.get(k) or "", o.get(s), t, src)
        for k, v in o.items(): add(k, v if isinstance(v, str) else None, t, src); walk(v, t, src)
    elif isinstance(o, list):
        for v in o: walk(v, t, src)
for f in sorted(R.glob("review/accepted/*.json")) + sorted(R.glob("review/*receipt*.json")) + sorted(R.glob("review/byte_fix/*.json")): walk(json.loads(f.read_text(encoding="utf-8")), None, f.name)
import datetime
for p in (R / "review/accepted").glob("W*_rows*.jsonl*"):          # no dated receipt names these: the time is the file's own (INFERRED)
    add(p.as_posix(), C.H(p.read_bytes()), datetime.datetime.fromtimestamp(p.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "file time")
known = {}
for d in ("writer", "review/landed", "review/accepted"):
    for p in (R / d).glob("W*_rows*.jsonl*"):
        if PAT.search(p.as_posix()): known[C.H(p.read_bytes())] = p.relative_to(R).as_posix()
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); out = []; have = {s for v in hist.values() for _, s, _, _ in v}
    print("kept versions with no dated record:", {v: k[:12] for k, v in known.items() if k not in have})
    for k in sorted(hist): print(k, [(t[5:16], s[:8], w) for t, s, w, _ in sorted(hist[k])])
    for o in C.runs():
        b = (C.SP.parent / o["brief"]).read_bytes(); pins, use = C.orders(b.decode("utf-8")); 
        for p, h in pins.items():
            m = PAT.search(p)
            if not m: continue
            V = [x for x in sorted(hist["W" + m[2]]) if x[0] <= o["launched_at"] and x[2] != "writer"]; st = V[-1][1] if V else C.H((R / ("writer/W%s_rows.jsonl" % m[2])).read_bytes())
            kind = "neighbour" if "only the one row" in use.get(p, "") else "judged" if "THE ROWS" in use.get(p, "") else "lookup"
            out.append({"run": o["execution_id"], "launched_at": o["launched_at"], "file": p, "kind": kind, "given": h, "standing": st, "right": h == st})
            if kind == "neighbour":
                pn = int(m[2]); mine = [int(PAT.search(q)[2]) for q in pins if PAT.search(q) and "only the one row" not in use.get(q, "")]; e = -1 if pn < min(mine) else 0; B = {C.H(Path(x).read_bytes()): x for x in map(str, [*R.glob("writer/W*.jsonl"), *R.glob("review/landed/W*.jsonl"), *R.glob("review/accepted/W*")])}
                a, b2 = (C.rows_of(open(B[x], "rb").read())[e] for x in (h, st)); dif = [k for k in a if a[k] != b2.get(k)]; out[-1].update(row=a["decision_id"] + " " + a["span"], standing_row=b2["decision_id"] + " " + b2["span"], fields_that_differ=dif, right=not dif)
    print(collections.Counter((x["kind"], x["right"]) for x in out)); [print("DIFF", x["run"][11:], x["kind"], x["file"][-32:], x["given"][:8], "standing", x["standing"][:8], x.get("row"), "|", x.get("standing_row"), x.get("fields_that_differ")) for x in out if not x["right"] and x["kind"] != "lookup"]
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
