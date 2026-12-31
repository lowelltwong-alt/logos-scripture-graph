"""save_p0_messages.py [--install]: copy Revelation's Phase 0 launch messages into Rev/launch_messages_phase0/, create-only, with a manifest.
Each file must match a launch_message_sha256 recorded in Rev's Phase 0 receipts, and its brief must be in the project. Guarded in-process."""
import hashlib, json, re, sys
from pathlib import Path
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
SRC = Path(r"C:\Users\lowel\AppData\Roaming\Claude\side-session-notes\local_f077ec81-ff5c-48f2-8473-8241f49e34e1\launch_messages_rescued\Rev")
sha = lambda b: hashlib.sha256(b).hexdigest()
rec = {}
for l in (SP / "Rev/rev_phase0_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines():
    r = json.loads(l)
    if r.get("launch_message_sha256"): rec.setdefault(r["launch_message_sha256"], []).append(r.get("execution_id") or r.get("attempt_id"))
briefs = {}
for p in (SP / "Rev").rglob("BRIEF_*.md"): briefs.setdefault(p.name, []).append(p)
D = "Rev/launch_messages_phase0"; todo = []; bad = []; names = set()
for p in sorted(SRC.glob("*.txt")):
    b = p.read_bytes(); raw = sha(b); lf = b.replace(b"\r\n", b"\n"); cand = [x for x in (b, lf, lf.rstrip(b"\n"), lf.rstrip(b"\n") + b"\n") if sha(x) in rec]
    m = re.search(r"BRIEF: (\S+?)([^\\/\s]+\.md) sha256 (\w{64})", lf.decode("utf-8")); bn, bd = (m.group(2), m.group(3)) if m else (None, None)
    on = [q for q in briefs.get(bn, []) if sha(q.read_bytes()) == bd] or [q for q in briefs.get(bn, []) if sha(q.read_bytes().replace(b"\r\n", b"\n")) == bd]
    if not cand or not bn: bad.append((p.name, bn, "receipt" if not cand else "brief line")); continue
    x = cand[0]; n = "launch_message_%s.txt" % bn[len("BRIEF_"):-3]; assert n not in names, n; names.add(n)
    todo.append(("%s/%s" % (D, n), x, {"path": "%s/%s" % (D, n), "sha256": sha(x), "bytes": len(x), "receipt_executions": rec[sha(x)], "brief": bn, "brief_sha256": bd, "brief_in_project": str(on[0].relative_to(SP)).replace("\\", "/") if on else None, "rescued_as": p.name}))
print("matched to a receipt:", len(todo), "| not matched:", len(bad), bad[:8]); print("brief found with the stated digest:", sum(1 for t in todo if t[2]["brief_in_project"]), "of", len(todo), [t[2]["brief"] for t in todo if not t[2]["brief_in_project"]][:10])
print("Phase 0 receipts with a message digest:", len(rec), "| digests with no file:", sorted(rec[k][0] for k in rec if k not in {t[2]["sha256"] for t in todo})[:12])
if "--install" not in sys.argv: raise SystemExit(0)
assert not bad, bad
man = D + "/MANIFEST.v1.jsonl"; assert not (SP / man).exists(), "manifest exists"
(SP / D).mkdir(parents=True, exist_ok=True); require_clear(man, *[t[0] for t in todo])
for rel, x, _ in todo: assert not (SP / rel).exists(), rel; (SP / rel).write_bytes(x)
(SP / man).write_bytes("".join(json.dumps(t[2], ensure_ascii=False) + "\n" for t in todo).encode("utf-8"))
for rel, _, d in todo: assert sha((SP / rel).read_bytes()) == d["sha256"], rel
print("installed", len(todo), "files and the manifest", sha((SP / man).read_bytes())[:12])
