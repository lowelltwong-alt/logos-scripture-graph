"""Fill outputs in worker_runs.draft.jsonl for runs with no install row: the landed folder of the lane whose OUT folder the launch receipt names.
A link counts only if a landed file's bytes carry the digest the completion receipt states, or (weaker, said so) the folder has the lane's own name."""
import collections, hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; launch, done = {}, {}
for p in (R / "rev_phase0_attempt_receipts.jsonl", R / "rev_writer_attempt_receipts.jsonl", R / "review/rev_review_attempt_receipts.jsonl"):
    for r in map(json.loads, p.read_text(encoding="utf-8").splitlines()):
        k = r.get("execution_id") or str(r.get("attempt_id")) + "#e1"
        if r.get("record_kind") == "launch" or r.get("launch_message"): launch.setdefault(k, r)
        if r.get("record_kind") == "completion": done[r.get("amends_execution_id") or k] = r
H = collections.defaultdict(list)
for d in ("phase0_landed", "writer_landed", "review/landed", "tools", "review", "lexical", "strategy_candidate", "toolkit_candidate"):
    for f in (R / d).rglob("*") if d != "review" else (R / d).glob("*"):
        if f.is_file() and f.stat().st_size < 30_000_000: H[hashlib.sha256(f.read_bytes()).hexdigest()].append(f.relative_to(SP).as_posix())
W = [json.loads(l) for l in open("worker_runs.draft.jsonl", encoding="utf-8")]; c = collections.Counter(); left = []
for w in W:
    d = done.get(w["run"]); w["completed"] = bool(d)
    if isinstance(w["outputs"], list) and w["outputs"]: c["install row"] += 1; w["outputs_link"] = "the install receipt"; continue
    digs = set(re.findall(r"\b[0-9a-f]{64}\b", json.dumps(d or {}))) - {w["instructions"]["sha256"], w["launch_message"]["sha256"]}
    own = re.search(r"BRIEF_(\w+?)(?:_e\d)?\.md", w["instructions"]["path"]); own = own[1] if own else "?"
    hit = [{"path": sorted(H[x], key=lambda s: ("/%s/" % own not in s, "landed" not in s, len(s)))[0], "sha256": x} for x in sorted(digs) if x in H]
    mine = [h for h in hit if "/%s/" % own in h["path"] or "landed/" not in h["path"] and ".pre_" not in h["path"]]
    if mine and len(mine) < len(hit): w["also_named_in_the_receipt"] = [h for h in hit if h not in mine]; hit = mine
    od = str((launch.get(w["run"]) or {}).get("output_dir") or ""); ln = re.sub(r"^lane_", "", re.split(r"[\\/]", od.rstrip("\\/"))[-1]); g = [q for q in (R / "phase0_landed" / ln, R / "writer_landed" / ln) if ln and q.is_dir()]
    if hit: w["outputs"], w["outputs_link"] = hit, "digests in the completion receipt"; c["digest"] += 1
    elif g: w["outputs"] = [{"path": f.relative_to(SP).as_posix(), "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in sorted(g[0].iterdir()) if f.is_file()]; w["outputs_link"] = "the folder that carries the lane's name; the completion receipt gives no digest"; c["folder"] += 1
    else: w["outputs"], w["outputs_link"] = [], "UNAVAILABLE"; left.append((w["run"], ln, str((d or {}).get("outcome"))[:80])); c["none"] += 1
Path("worker_runs.draft.jsonl").write_text("".join(json.dumps(w, ensure_ascii=False) + "\n" for w in W), encoding="utf-8", newline="\n"); print(dict(c), "not completed", [w["run"] for w in W if not w["completed"]])
for x in left[:30]: print(" ", x)
