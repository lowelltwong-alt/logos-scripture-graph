"""The last batch: the common corrections, the two seams if --seams, and the corrections the confirm readers asked for if --more FILE.py (a list M of the same form).
usage: b4.py ROWS OUTDIR [--seams] [--more FILE.py] [--only 008,066,... | --but 008,066,...] [--batch N]   (--only: the settled rows, batch 4; --but: the rest, batch 5, on the rows that batch 4 left)"""
import copy, hashlib, json, runpy, sys
from pathlib import Path
sys.dont_write_bytecode = True; H = Path(__file__).resolve().parent; src, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True)
C = runpy.run_path(str(H / "b4_common.py"))["C"]; seams = "--seams" in sys.argv; Yd = runpy.run_path(str(H / "b4_yes.py")); Nd = runpy.run_path(str(H / "b4_no.py")); more = runpy.run_path(sys.argv[sys.argv.index("--more") + 1]) if "--more" in sys.argv else {"M": [], "WHY": {}}
rows = [json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]; R = {r["decision_id"][-3:]: r for r in rows}; before = copy.deepcopy(R); F = {"refs": "boundary_evidence_refs", "signals": "observed_substrate_signals", "tags": "strong_or_hebrew_tags_used"}
arg = lambda n: set(sys.argv[sys.argv.index(n) + 1].split(",")) if n in sys.argv else None  # noqa: E731
only, but = arg("--only"), arg("--but") or set(); use = lambda k: (only is None or k in only) and k not in but  # noqa: E731
assert not (only and seams)
for k, f, a, b in [x for x in (Yd["Y"] if seams else Nd["N"]) + C + more["M"] if use(x[0])]:
    r, f = R[k], F.get(f, f); v = r[f]
    if f == F["tags"]: assert all(x in v for x in a), (k, f, a); r[f] = [x for x in v if x not in a] + [x for x in b if x not in v]
    elif isinstance(v, list): at = [i for i, x in enumerate(v) if x == a]; assert len(at) == 1, (k, f, a[:60]); r[f] = v[:at[0]] + ([b] if b else []) + v[at[0] + 1:]
    elif a is None: r[f] = b
    else: assert v.count(a) == 1, (k, f, a[:70], v.count(a)); r[f] = v.replace(a, b)
if seams:
    n = copy.deepcopy(before["121"]); n.update(Yd["N210"]); n["decision_id"] = "M8-Matt-210"; n["continuation"] = False; tail = " Greek witnesses: Robinson" + before["121"]["device_notes"].split(" Greek witnesses: Robinson")[1]; n["device_notes"] += tail; rows.insert(rows.index(R["121"]) + 1, n); R["210"] = n
for i, r in enumerate(rows, 1): r["chunk_index_in_book"] = i
ID = lambda k: "M8-Matt-" + k; ch = {k: sorted(f for f in r if f != "chunk_index_in_book" and before.get(k, {}).get(f) != r[f]) for k, r in R.items()}; ch = {k: v for k, v in ch.items() if v}; items, log = [], []  # noqa: E731
W = {"149": ("grade and rival", "The grade is medium and the only rival named is a break at 23:10/23:11, while the row before calls the seam 23:7/23:8 uncertain and names one row, 23:1-12, as the strongest rival.", "Grade medium_low, and the rival 23:1-12 with why it lost."), "122": ("R40 and claims", "The row says that church traditions are divided and names no saved source; and it says that the testing participle appears at 16:1 and 19:3, but the singular stands at 4:3 and 22:35 too.", "Say what is disputed at 19:9 and that no source is saved; and say that the participle stands in the plural at 16:1 and 19:3."), "089": ("R40", "The row tells which churches read the brothers and sisters of 13:55-56 in which way, with no saved source.", "Keep the question and the readings, without saying who holds them."), "120": ("stale", "The rival is counted with the travel close of 19:1-2, which no longer stands in the row after it.", "Count the merged unit without 19:1-2.")}
if not seams: W.update(Nd["WHY"])
W.update(more["WHY"])
def add(ks, kind, finding, wrong, stand, new=None, source="orchestrator"):
    n = len(items) + 1; it = {"n": n, "rows": [ID(k) for k in ks], "kind": kind, "finding": finding, "fields": sorted({f for k in ks for f in ch.get(k, [])}), "wrong": wrong, "evidence": "See the verses named.", "should_stand": stand, "source": source}
    if new: it["new_rows"] = new
    items.append(it); log.append({"n": n, "status": "done", "rows": {ID(k): ch[k] for k in dict.fromkeys(list(ks) + [x["decision_id"][-3:] for x in new or []]) if k in ch}, "note": ""})
if seams:
    add(["088", "089"], "boundary", "division", "Row 088 ends with 13:53, the narrator's sentence that the parables are finished, and row 089 begins at 13:54.", "The seam stands before 13:53, where the voice changes to the narrator; the sentence there is only a departure, and the arrival of 13:54 completes it. So 13:51-52 and 13:53-58.", [{"decision_id": ID("088"), "span": "Matt.13.51-Matt.13.52"}, {"decision_id": ID("089"), "span": "Matt.13.53-Matt.13.58"}])
    add(["121"], "boundary", "division", "Row 121 holds the parable of 18:23-35 and the narrator's notice of 19:1-2.", "The voice changes at 19:1, and 19:1-2 is a finished summary. So 18:23-35 and 19:1-2.", [{"decision_id": ID("121"), "span": "Matt.18.23-Matt.18.35"}, {"decision_id": ID("210"), "span": "Matt.19.1-Matt.19.2"}])
for k in sorted(ch, key=lambda k: R[k]["chunk_index_in_book"]):
    if seams and k in ("088", "121", "210") and k not in more["WHY"]: continue
    if k in W: add([k], "fact", *W[k])
    else: sys.exit("REFUSED: no reason given for the change to %s" % k)
sh = lambda b: hashlib.sha256(b).hexdigest(); w = lambda n, t: (O / n).write_bytes(t.encode("utf-8")); w("rows_fixed.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))  # noqa: E731
w("FIX_LIST.json", json.dumps({"schema": "m8_fix_list.v1", "book": "Matt", "batch": int(*(arg("--batch") or {4})), "sources": ["the confirm readers' notes" if only else "the held places"], "rows_sha256": sh(src.read_bytes()), "items": items}, ensure_ascii=False, indent=1) + "\n"); w("FIX_LOG.json", json.dumps({"items": log}, ensure_ascii=False, indent=1) + "\n"); print(len(rows), "rows;", {k: v for k, v in ch.items()})
