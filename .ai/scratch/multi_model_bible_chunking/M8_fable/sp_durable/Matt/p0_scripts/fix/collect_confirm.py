"""Collect one confirm sitting for filing: measure shares and order from its record, take its final message from the record, compare the handed-over rows with the packet, and print the put list. Run from SP.
usage: collect.py N RECORD.jsonl OUTDIR PACKET_REL PUTLIST"""
import collections, hashlib, json, subprocess, sys
from pathlib import Path
n, rec, out, pk, pl = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5]); H = Path(__file__).resolve().parent; todo = "%s/todo_C%s.json" % (pk, n); T = json.loads(Path(todo).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
def run(*a): q = subprocess.run([sys.executable, "-B", *map(str, a)], capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL); print((q.stdout + q.stderr)[-1500:].strip(), "| exit", q.returncode); return q.returncode
if not (out / "reading_shares.v1.json").exists(): run(H / "confirm_shares.py", rec, pk, todo, out / "reading_shares.v1.json")
if not (out / "order_of_steps.v1.json").exists(): run("Matt/review/confirm_order.py", rec, pk, todo, "Matt/book_strategy_Matt.md", out / "order_of_steps.v1.json")
L = [json.loads(x) for x in rec.read_text(encoding="utf-8").splitlines() if x.strip()]; msg = [b["text"] for r in L if r.get("type") == "assistant" for b in (r["message"].get("content") or []) if b.get("type") == "text"][-1]; (out / "final_message.txt").write_bytes((msg + "\n").encode("utf-8"))
print("models", collections.Counter(r["message"].get("model") for r in L if r.get("type") == "assistant")); print(msg[:2600])
for p in T["parts"]:
    f = "P%02d_rows.md" % p["part"]
    if (out / f).exists() and sha(out / f) != sha(Path(pk) / f): print("DIFFERS from the packet:", f)
C = json.loads((out / "confirm.json").read_text(encoding="utf-8")); print("confirm.json", {k: (v if not isinstance(v, (list, dict)) else len(v)) for k, v in C.items()}); print("rows asked", sum(len(p["rows"]) for p in T["parts"]), "answered", len(C["rows"]))
fs = sorted(list(out.glob("[EA][0-9][0-9].json")) + list(out.glob("seal_*.json"))) + [out / x for x in ("own_first.json", "confirm.json", "reading_shares.v1.json", "order_of_steps.v1.json", "final_message.txt")]
pl.write_text("".join("%s review/r1/confirm/C%s/%s\n" % (f.as_posix(), n, f.name) for f in fs), encoding="utf-8"); print(len(fs), "files to file")
