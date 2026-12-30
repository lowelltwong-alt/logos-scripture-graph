"""One line per worker run (each execution by itself) of Mark: role, model ordered, model measured in the transcript, instructions, launch message, outputs.
usage: runs.py SP TRANSCRIPT_DIR OUT RECEIPTS..."""
import collections, hashlib, json, sys
from pathlib import Path
SP, T, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); h = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
disk = {}
for p in (SP / "Mark").rglob("*"):
    if p.is_file() and p.stat().st_size < 400_000 and p.suffix in (".md", ".txt") or ".pre_" in p.name: disk.setdefault(h(p.read_bytes()), []).append(p.relative_to(SP).as_posix())
runs = collections.OrderedDict()
for f in sys.argv[4:]:
    for i, x in enumerate(open(f, encoding="utf-8"), 1):
        if not x.strip(): continue
        r = json.loads(x); e = runs.setdefault(r.get("execution_id") if r["record_kind"] == "launch" and r.get("execution_id") else r.get("amends_execution_id") or r["attempt_id"], {"receipts": []}); e["receipts"].append("%s:%d" % (Path(f).name, i)); (e.setdefault("L", r) if r["record_kind"] == "launch" else e.setdefault("C", r) if r["record_kind"] == "completion" else e.setdefault("A", []).append(r))
res = []; bad = []
for k, e in runs.items():
    L, C = e["L"], e.get("C", {}); p = next(iter(T.rglob("agent-%s.jsonl" % L["agent_id"]))); c = collections.Counter()
    for x in p.open(encoding="utf-8"):
        if '"model"' in x:
            m = json.loads(x).get("message")
            if isinstance(m, dict) and m.get("model"): c[m["model"]] += 1
    b, m = disk.get(L["brief_sha256"], []), disk.get(L["launch_message_sha256"], [])
    if not b or not m or list(c) != [L["model"]]: bad.append((k, len(b), len(m), dict(c)))
    res.append({"run": k, "role": {"READER_F": "blind full-read reader, Fable lane, first run: stopped, not used", "READER_F_e2": "blind full-read reader, Fable lane", "READER_S": "blind full-read reader, Sonnet lane", "FIX": "makes the corrections the review asked for, in one pass", "CONFIRM": "confirm reader: fresh lane that checks the corrected rows", "CONFIRM_C1": "confirm reader: fresh lane that checks the corrected rows, parts 1 to 7", "CONFIRM_C2": "confirm reader: fresh lane that checks the corrected rows, parts 8 to 14", "RECORD_K1": "fresh reader of the saved record of the decisions, parts 1 to 5: grades every reason and checks every entry and story", "RECORD_K2": "fresh reader of the saved record of the decisions, parts 6 to 10, the Greek words, the passages not listed and the opening of the page", "RECORD_K3": "fresh reader of the corrected record of the decisions, parts 11 to 14: only the entries that changed after K1 and K2", "RECORD_K4": "fresh reader of the corrected record of the decisions, parts 15 to 17, and the three corrections that belong to no entry", "FIND_F1": "find test, first run: a newcomer who is given only the index, its README and the lookup script looks for the hardest decision; four steps, not passed", "BLIND_B1": "blind reader of the whole book: divides it from bare text, with no chapters, capitals or marks, and sees no plan and no rows", "FIND_F2": "find test: a newcomer who is given only the index looks for the hardest decision", "RULING": "judge of the two boundary disputes, first run: stopped, ruling not used", "RULING_e2": "judge of the two boundary disputes (not the confirm pass; same model as one of the two readers)"}.get(L.get("lane")) or L.get("role") or L.get("grader_role") or C.get("grader_role"), "lane": L.get("lane"), "launched_at": L.get("launched_at"), "result": str(C.get("outcome", "UNAVAILABLE")).split(" - ")[0].split(":")[0][:60], "model_ordered": L["model"], "model_measured": sorted(c), "model_evidence": "MEASURED %s: the model named in all %d reply records of the worker's own transcript" % (__import__("datetime").datetime.now(__import__("datetime").timezone.utc).date(), sum(c.values())),
                "instructions": {"path": (b or ["MISSING"])[0], "sha256": L["brief_sha256"]}, "launch_message": {"path": (m or ["MISSING"])[0], "sha256": L["launch_message_sha256"]}, "receipts": e["receipts"]})
out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in res), encoding="utf-8", newline="\n"); print(len(res), "runs; problems:", bad); print(collections.Counter((str(r["role"])[:40], r["model_measured"][0], r["result"][:30]) for r in res)); print(json.dumps(res[-2], ensure_ascii=False)[:900])
