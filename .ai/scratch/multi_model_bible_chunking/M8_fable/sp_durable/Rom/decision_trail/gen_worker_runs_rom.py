#!/usr/bin/env python3
"""Every worker run of Romans, from its receipts (decision-trail standard, T8).

One line per run: role, the model as ordered and as measured, and the saved instructions and launch message with their digests. A file
that no longer holds the bytes it had at launch is looked for among its saved earlier versions (`.pre_<digest>`) and in
decision_trail/launch_messages, where the messages of the preparation phase were saved on 2026-12-14 from the session's own folder; if none has them,
the line says so. The landing copies in rom_merged_close_attempt_receipts.jsonl repeat two runs and are not read.
usage (from SP): gen_worker_runs_rom.py --write | --check     WRITE SITE: Rom/decision_trail/worker_runs.v1.jsonl"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]; SP = BK.parent; OUT = BK / "decision_trail/worker_runs.v1.jsonl"; sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def rel(p):
    p = str(p or "").replace("\\", "/"); i = p.find("sp_durable/"); return p[i + 11:] if i >= 0 else p
def saved(path, want):
    r = rel(path); f = SP / r; c = [f] + (sorted(f.parent.glob(f.name + ".pre_*")) if f.parent.is_dir() else [])
    c = [x for x in c if SP in x.parents] + sorted((BK / "decision_trail/launch_messages").glob("*"))
    for x in c:
        if x.is_file() and sha(x) == want: return {"path": x.relative_to(SP).as_posix(), "sha256": want}
    return {"path": None, "sha256": want, "note": "the bytes of the launch are not saved under %s" % r if r else "no file is named in the receipt"}
def build():
    out, gaps = [], []
    for n in ("phase0", "writer", "review"):
        L = [json.loads(l) for l in (BK / ("rom_%s_attempt_receipts.jsonl" % n)).read_text(encoding="utf-8").splitlines() if l.strip()]
        done = {}
        for r in L:
            if r.get("record_kind") == "completion": done.setdefault(r.get("amends_execution_id") or r.get("execution_id") or str(r.get("attempt_id")) + "#e1", r)
        for r in L:
            if r.get("record_kind") != "launch" and not (r.get("execution_id") and r.get("launch_message")): continue
            d = done.get(r["execution_id"]) or {}; w = {"run": r["execution_id"], "phase": {"phase0": "preparation", "writer": "first writing", "review": "review and close"}[n], "lane": r.get("lane"), "role": r.get("role"), "model_ordered": r.get("model"), **({"model_measured": d["model_actual"]} if "claude" in str(d.get("model_actual")) else {"model_note": "as ordered; the model that served the run was not recorded"}), "receipt": "Rom/rom_%s_attempt_receipts.jsonl" % n,
                 "launched_at": r.get("launched_at"), "instructions": saved(r.get("brief"), r.get("brief_sha256")), "launch_message": saved(r.get("launch_message"), r.get("launch_message_sha256")), "completed": bool(d)}
            for k in ("instructions", "launch_message"):
                if not w[k]["path"]: gaps.append((w["run"], k, w[k]["note"][-70:]))
            out.append(w)
    return ("".join(json.dumps(w, ensure_ascii=False) + "\n" for w in out)).encode("utf-8"), out, gaps
b, out, gaps = build(); assert len({w["run"] for w in out}) == len(out)
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "wb") as o: o.write(b)
    print(len(out), "runs; gaps", len(gaps))
else: print(len(out), "runs; gaps", gaps[:12], len(gaps))
