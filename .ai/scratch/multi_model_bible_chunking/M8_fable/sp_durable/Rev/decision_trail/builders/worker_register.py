"""worker_register.py [--install]  (2026-12-22: a run whose completion row lists its filed outputs as a path-to-digest map (under "outputs" as the record readers' rows do, or "outputs_sha256" as the later rulings' rows do), takes them from there when no install rows exist; only paths filed in the project, under Rev/, count, never a path in the run's own scratch folder): one line per Revelation worker run, generated from the three receipt files, the saved launch
messages and the run transcripts' usage fields (no transcript text is read). UNAVAILABLE where nothing is recorded."""
import hashlib, json, re, sys
from collections import Counter
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"
TD = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\9c1714af-600f-4fcc-bdef-ab98f3be8902\subagents")
sha = lambda b: hashlib.sha256(b).hexdigest(); U = "UNAVAILABLE"
msgs = {}
for p in list((R / "review").glob("launch_message_*.txt")) + list((R / "writer_lanes").glob("launch_message_*.txt")) + list((R / "launch_messages_phase0").glob("launch_message_*.txt")): msgs[sha(p.read_bytes())] = str(p.relative_to(SP)).replace("\\", "/")
briefs = {}
for p in R.rglob("BRIEF_*.md"): briefs[(p.name, sha(p.read_bytes()))] = str(p.relative_to(SP)).replace("\\", "/")
files = {p.name: p for p in TD.iterdir() if p.suffix == ".jsonl"}
def usage(aid):
    f = [p for n, p in files.items() if aid and aid in n]
    if not f: return None
    seen, models, ts = {}, Counter(), []
    for ln in f[0].open(encoding="utf-8"):
        try: o = json.loads(ln)
        except Exception: continue
        m = o.get("message") or {}; ts += [o["timestamp"]] if o.get("timestamp") else []
        if m.get("usage") and m.get("id"): seen[m["id"]] = m["usage"]; models[m.get("model")] += 1
    return {"requests": len(seen), "output_tokens": sum(u.get("output_tokens", 0) for u in seen.values()), "first": min(ts) if ts else None, "last": max(ts) if ts else None, "models": sorted(k for k in models if k and k != "<synthetic>")}
ex, inst = {}, {}
for stage, f in (("phase0", "rev_phase0_attempt_receipts.jsonl"), ("writer", "rev_writer_attempt_receipts.jsonl"), ("review", "review/rev_review_attempt_receipts.jsonl")):
    for l in (R / f).read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        if r.get("installs_execution_id"): inst.setdefault(r["installs_execution_id"], []).append({"path": r.get("installed_path"), "sha256": r.get("output_sha256")}); continue
        if r.get("record_kind") == "launch_correction":  # a corrected field of an earlier launch row, never a run of its own
            assert r["corrects_execution_id"] in ex; ex[r["corrects_execution_id"]].update({k: c["true"] for k, c in r["corrections"].items()}); continue
        e = ex.setdefault(r.get("execution_id") or r.get("amends_execution_id"), {"stage": stage}); e.update({k: v for k, v in r.items() if v not in (None, "", [])})
out = []
for k, e in ex.items():
    a = re.search(r"a[0-9a-f]{16}", str(e.get("agent_id") or e.get("agent") or "")); u = usage(a.group(0)) if a else None
    b = Path(str(e.get("brief") or "").replace("\\", "/")).name
    out.append({"run": k, "stage": e["stage"], "lane": e.get("lane", U), "role": e.get("role", U), "agent_id": a.group(0) if a else U, "model_ordered": e.get("model_ordered") or e.get("model") or U, "model_measured": (u or {}).get("models") or U, "effort_recorded": e.get("effort", U), "launched_at": e.get("launched_at", U),
        "instructions": briefs.get((b, e.get("brief_sha256")), U), "instructions_sha256": e.get("brief_sha256", U), "launch_message": msgs.get(e.get("launch_message_sha256"), U), "launch_message_sha256": e.get("launch_message_sha256", U), "installed_outputs": inst.get(k) or [{"path": q, "sha256": h} for q, h in sorted(next((v for v in (e.get("outputs"), e.get("outputs_sha256")) if isinstance(v, dict)), {}).items()) if q.startswith("Rev/") and (SP / q).is_file()] or U, "output_tokens_measured": (u or {}).get("output_tokens", U), "requests_measured": (u or {}).get("requests", U), "first_event": (u or {}).get("first", U), "last_event": (u or {}).get("last", U), "transcript": "on this computer only" if u else U})
blob = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out).encode("utf-8")
print("runs", len(out), Counter(o["stage"] for o in out)); print("UNAVAILABLE counts:", {k: sum(1 for o in out if o[k] == U) for k in out[0] if any(o[k] == U for o in out)})
print("effort recorded:", Counter(str(o["effort_recorded"])[:60] for o in out))
for o in out:
    if o["model_measured"] != U and "fable" in str(o["model_measured"]) and o["stage"] == "review": print(o["lane"], str(o["launched_at"])[:16], "out_k", o["output_tokens_measured"] // 1000, "req", o["requests_measured"], o["model_measured"], str(o["effort_recorded"])[:20])
(Path(__file__).parent / "worker_register.v1.jsonl").write_bytes(blob); print("sha", sha(blob)[:12])
if "--install" in sys.argv:
    from pre_guard import require_clear
    rel = "Rev/worker_register.v1.jsonl"; require_clear(rel); (SP / rel).write_bytes(blob); print("installed", rel, sha((SP / rel).read_bytes())[:12])
