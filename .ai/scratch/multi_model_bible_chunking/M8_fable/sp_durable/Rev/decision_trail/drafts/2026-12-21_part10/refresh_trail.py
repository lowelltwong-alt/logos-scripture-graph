"""refresh_trail.py: rebuild the scratch draft of Revelation's decision record from the rows as they stand now (accepted, else the writer's).
Order: rows, mirror, hard list (the check with no disputes file), entries, check again with the draft in the mirror. Writes only in scratch."""
import collections, hashlib, json, re, subprocess, sys
from pathlib import Path
S = Path(__file__).resolve().parent; M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"); SP = M8 / "sp_durable"; T = S / "mirror/M8_fable"
rows, src = b"", []
for n in range(1, 11):
    a = SP / ("Rev/review/accepted/W%d_rows.jsonl" % n); w = SP / ("Rev/writer_landed/W%d/W%d_rows.jsonl" % (n, n)); p = a if a.exists() else w; src.append("accepted" if a.exists() else "WRITER'S"); rows += p.read_bytes().rstrip(b"\n") + b"\n"
(S / "rev_now_rows.jsonl").write_bytes(rows); print("rows", rows.count(b"\n"), hashlib.sha256(rows).hexdigest()[:12], collections.Counter(src))
def run(*a):
    r = subprocess.run([sys.executable, "-B", "-X", "utf8", *map(str, a)], cwd=str(S), capture_output=True, text=True, encoding="utf-8"); return r
def check():
    r = run(T / "sp_durable/campaign/decision_index/check_minimum_trail.py", "--m8", T, "--book", "Rev", "--final", T / "sp_durable/Rev/rows_now.jsonl", "--json")
    try: return json.loads(r.stdout)
    except Exception: raise SystemExit("REFUSED: the trail check gave no report\n" + (r.stdout + r.stderr)[-900:])
print(run("mk_mirror.py", M8, S).stdout.strip()); d = T / "sp_durable/Rev/disputes.json"
if d.exists(): raise SystemExit("REFUSED: a disputes.json stands in the project already; this script is for the draft only")
t = check(); hard = {m[1]: m[2] for g in t["gaps"] for m in [re.match(r"(W\d+-\d+): no entry \((.*)\)$", g["gap"], re.S)] if g["code"] == "T3" and m}
if len(hard) != t["hard_decisions"]: raise SystemExit("REFUSED: %d hard decisions but %d read from the gaps" % (t["hard_decisions"], len(hard)))
v = lambda s: [tuple(map(int, x)) for x in re.findall(r"Rev\.(\d+)\.(\d+)", s)]; ROWS = [json.loads(l) for l in rows.decode("utf-8").splitlines()]; order = [r["decision_id"] for r in ROWS]; extra = {}
for p in sorted((SP / "Rev/review/landed").glob("ruling_PB*_W*.json")):          # a boundary the judge ruled on in its own key always gets an entry
    for k in json.loads(p.read_text(encoding="utf-8")):
        m = re.match(r"(?:seam|merge)_decision_(\d+)[_:](\d+)_+(\d+)[_:](\d+)$", k)
        if not m: continue
        y = (int(m[3]), int(m[4])); u = [r["decision_id"] for r in ROWS if v(r["span"])[0] <= y <= v(r["span"])[-1]][0]
        near = {u} | ({order[order.index(u) - 1]} if v(ROWS[order.index(u)]["span"])[0] == y else set())
        if not near & set(hard): extra[u] = "the judge wrote a separate decision on its boundary"; print("added", u, k)
hard.update(extra); hard = {u: hard[u] for u in order if u in hard}
(S / "hard_now.json").write_text(json.dumps(hard, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n"); print("hard", len(hard))
r = run("gen_disputes_rev.py", SP, "rev_now_rows.jsonl", "hard_now.json", "stories.v0.json", "disputes_draft.json", "packets.json"); print((r.stdout + r.stderr)[-700:].strip())
if r.returncode: raise SystemExit("REFUSED: the entry builder failed")
d.write_bytes((S / "disputes_draft.json").read_bytes()); t = check(); c = collections.Counter(g["code"] for g in t["gaps"]); print("gaps with the draft", dict(c), "| quotations checked", t["quotations_checked"])
json.dump(t, open(S / "trail_now.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for g in t["gaps"]:
    if g["code"] in ("T3", "T4", "T6"): print(" ", g["code"], str(g["gap"])[:230])
E = json.loads((S / "disputes_draft.json").read_text(encoding="utf-8"))["entries"]; print("no story:", [e["title"][:60] + " " + str(e["spans"]) for e in E if not e.get("story") or "UNAVAILABLE" in str(e["story"])[:20]])
