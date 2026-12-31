"""Make the joined part files and the record that lets a script replay the joins. usage: make_join_record.py SP OUTDIR"""
import hashlib, json, sys; from pathlib import Path
SP, OUT, J = Path(sys.argv[1]), Path(sys.argv[2]), Path(__file__).parent; s = lambda b: hashlib.sha256(b).hexdigest(); D = "Rom/review/owner_joins/"
comp = json.loads((SP / "Rom/review/reviewed_book_composition.v1.json").read_bytes()); new = {r["decision_id"]: r for r in map(json.loads, (J / "joined_rows.v2.jsonl").read_text(encoding="utf-8").splitlines())}
W = json.loads((J / "new_wording_check.v1.json").read_bytes()); assert W["clean"] and W["draft_sha256"] == s((J / "joined_rows.v2.jsonl").read_bytes())
OUT.mkdir(parents=True, exist_ok=True); parts, allb = {}, b""
for p, e in comp["parts"].items():
    b = (SP / e["path"]).read_bytes(); assert s(b) == e["sha256"]
    if p in ("W5", "W6"):
        gone, name = {"W5": ("W5-010", "W5_rows_joined.v4.jsonl"), "W6": ("W6-010", "W6_rows_joined.v3.jsonl")}[p]; out, repl, rem, k = [], [], None, 0
        for l in b.decode("utf-8").split("\n")[:-1]:
            r = json.loads(l); i = r["decision_id"]
            if i == gone: rem = r; continue
            if i in new:
                n = {f: (r[f] if f in ("chunk_index_in_book", "review_status") else new[i][f]) for f in r}; repl.append({"row_id": i, "fields_changed": [f for f in r if r[f] != n[f]], "before": r, "after": n}); r = n
            k += 1; assert r["chunk_index_in_book"] in (k, k + 1); r["chunk_index_in_book"] = k; out.append(json.dumps(r, ensure_ascii=False))
        x = ("\n".join(out) + "\n").encode("utf-8"); (OUT / name).write_bytes(x); assert rem and repl
        parts[p] = {"before": {k2: e[k2] for k2 in ("path", "sha256", "rows")}, "after": {"path": D + name, "sha256": s(x), "rows": len(out)}, "rows_replaced": repl, "row_removed": rem, "then": "the rows are numbered again from 1 inside the part (chunk_index_in_book)"}
        b = x
    allb += b
o = {"schema": "rom_owner_joins.v1", "book": "Rom", "date": "2026-12-22", "decided_by": "Lowell", "decision_record": "Rom/decision_trail/owner_decisions.v1.json", "decision_record_sha256": s((J / "owner_decisions.v1.json").read_bytes()),
     "ruled_by_the_boss": False, "wording_by": "the orchestrator (Claude, Romans session)", "wording_check": {"path": D + "new_wording_check.v1.json", "sha256": s((J / "new_wording_check.v1.json").read_bytes())},
     "second_reader": "not yet checked by a second reader when installed; R204 orders two record readers, blind to each other", "joined_sha256_before": comp["joined_sha256"], "joined_sha256_after": s(allb), "parts": parts,
     "ids": "W5-009 and W6-009 keep their ids; W5-010 and W6-010 are retired and never used again; no other row id changes. Delivered ids (M8-Rom-NNN) go by place, so they shift after each join."}
(OUT / "owner_joins.v1.json").write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode()); print({p: (v["after"], [(r["row_id"], r["fields_changed"]) for r in v["rows_replaced"]]) for p, v in parts.items()}, o["joined_sha256_after"][:12])
