"""Number the joined rows of Acts through the book; no prose is touched. After Luke/p0_scripts/assemble_rows_luke.py.
Changed on every row, and nothing else: decision_id -> M8-Acts-NNN, chunk_index_in_book -> 1..N, review_status -> the lean candidate label.
The writer's own id stays in writer_decision_id. Refused, nothing written: a gap, an overlap, a wrong last verse, a row out of order, CR bytes,
prose that names a part id (those ids are replaced, so the reference would point nowhere), an output that exists with other bytes.
usage: number_rows_acts.py ROWS.jsonl OUT.jsonl  |  --selftest ROWS.jsonl"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
BK = Path(__file__).resolve().parents[1]
if not (BK / "tools/acts_lib.py").is_file(): BK = Path("C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts")
sys.path.insert(0, str(BK / "tools"))
import acts_lib as A  # noqa: E402
STATUS = "lean_v1_candidate (review record: review.json, confirm.json, receipts/Acts_lean_close.json)"
ORDER = sorted(A.WEB_VERSES); IDX = {v: i for i, v in enumerate(ORDER)}
KEEP = ("decision_id", "writer_decision_id", "writer_attempt_id", "writer_part")
def number(b):
    if b"\r" in b: raise ValueError("CR bytes")
    rows = [json.loads(l) for l in b.decode("utf-8").split("\n") if l.strip()]; prev, out = -1, []
    for r in rows:
        s, e = (tuple(map(int, x.split(".")[1:])) for x in (r["span"].split("-") + [r["span"]])[:2])
        if s not in IDX or e not in IDX or IDX[s] != prev + 1 or IDX[e] < IDX[s]: raise ValueError("%s does not follow the row before it" % r["span"])
        prev = IDX[e]
        named = [(k, m) for k, v in r.items() if k not in KEEP for m in re.findall(r"\bW\d\d-\d+\b", json.dumps(v, ensure_ascii=False))]
        if named: raise ValueError("%s names part ids in its prose: %s" % (r["decision_id"], named[:3]))
        out.append(dict(r, decision_id="M8-Acts-%03d" % (len(out) + 1), chunk_index_in_book=len(out) + 1, review_status=STATUS))
    if prev != len(ORDER) - 1: raise ValueError("the rows stop early")
    ch = {k for a, c in zip(rows, out) for k in c if a.get(k) != c[k]}
    if ch - {"decision_id", "chunk_index_in_book", "review_status"}: raise ValueError("other fields changed")
    return out, sorted(ch)
def main():
    if sys.argv[1] == "--selftest":
        b = Path(sys.argv[2]).read_bytes(); L = b.decode("utf-8").split("\n"); ok = lambda x: number(x) and True  # noqa: E731
        r = json.loads(L[4]); r["device_notes"] += " See W01-002."
        bad = {"gap": L[:7] + L[8:], "swapped": [L[1], L[0]] + L[2:], "stops early": L[:-2] + [""], "names a part id": L[:4] + [json.dumps(r, ensure_ascii=False)] + L[5:]}
        res = {"sound": ok(b)}
        for k, v in dict({n: "\n".join(x).encode("utf-8") for n, x in bad.items()}, CR=b.replace(b"\n", b"\r\n")).items():
            try: number(v); res[k] = "FAIL: taken"
            except ValueError as e: res[k] = "refused: " + str(e)[:60]
        print(json.dumps(res, indent=1)); return 0 if res["sound"] and not any("FAIL" in str(v) for v in res.values()) else 1
    out, ch = number(Path(sys.argv[1]).read_bytes()); d = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out).encode("utf-8"); p = Path(sys.argv[2])
    if p.exists() and p.read_bytes() != d: sys.exit("REFUSED: %s exists with other bytes" % p)
    p.write_bytes(d); print(json.dumps({"rows": len(out), "fields_changed": ch, "sha256": hashlib.sha256(d).hexdigest()}))
if __name__ == "__main__": sys.exit(main())
