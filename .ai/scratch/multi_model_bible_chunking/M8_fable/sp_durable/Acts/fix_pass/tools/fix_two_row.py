"""R206 item 5 (coordinating session, 2026-12-22): an end-review item about two rows is listed under both. Rule 1, applied by this script: an item is about two
rows when its own words name them, by id (M8-Acts-NNN), as 'row(s) NNN', or by a seam a:b/c:d that is the boundary between two rows, and those named rows together
with the rows it is listed under are exactly two. Items whose named and listed rows come to three or more are not fixed here: they are reported for a ruling.
Writes a NEW routed file holding, for each such item, its id, kind, verse and words copied by script from its own line, with decision_ids = the rows it lacked
(merge_finish_acts.py appends an item to every entry each routed line names, so a rebuild gives the same result), and a copy of the disputes record whose entries
for those rows carry the item in merge_finish's form {item, words, file, sha256}, appended last (the new file sorts last). Create-only, LF. Prints a JSON report.
usage (from SP): fix_two_row.py ROWS.jsonl DISPUTES_IN.json ROUTED_OUT.jsonl DISPUTES_OUT.json"""
import glob, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
rp, dp, rop, dop = sys.argv[1:5]; NEW = "routed_items.two_row.v1.jsonl"; sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
assert Path(rop).name == NEW and not Path(rop).exists() and not Path(dop).exists(), "outputs must be new, the routed one named " + NEW
rows = [json.loads(l) for l in Path(rp).read_text(encoding="utf-8").splitlines() if l.strip()]
def v(s): _, c, n = s.split("."); return (int(c), int(n))
span = {r["decision_id"]: tuple(v(x) for x in r["span"].split("-")) for r in rows}; order = sorted(span, key=lambda k: span[k][0])
seam = {(span[a][1], span[b][0]): (a, b) for a, b in zip(order, order[1:])}
num = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
db = Path(dp).read_bytes(); D = json.loads(db); E = {e["decision_id"]: e for e in D["entries"]}
lines, adds, referred, no_entry = [], [], [], []
for f in sorted(x for x in glob.glob("Acts/fable_end_review/routed_items*.jsonl") if ".pre_" not in x):
    assert Path(f).name != NEW, "the two-row file is already installed"
    b = Path(f).read_bytes(); h = sha(b)
    for ln in b.decode("utf-8").splitlines():
        if not ln.strip(): continue
        it = json.loads(ln); listed = set(it.get("decision_ids", [])); w = it.get("what", "")
        named = set(re.findall(r"M8-Acts-\d{3}", w))
        for m in re.finditer(r"\brows? (\d{3})(?:(?:, | and | or )(\d{3}))*", w): named |= {"M8-Acts-" + x for x in re.findall(r"\d{3}", m.group(0))}
        for m in re.finditer(r"(\d+:\d+)\s*/\s*(\d+:\d+)", w):
            k = (num(m.group(1)), num(m.group(2)))
            if k in seam: named |= set(seam[k])
        lack = named - listed
        if not lack: continue
        if len(named | listed) != 2: referred.append({"item": it["id"], "listed": sorted(listed), "named": sorted(named)}); continue
        got = sorted(k for k in lack if k in E); no_entry += [{"item": it["id"], "row": k} for k in sorted(lack) if k not in E]
        if not got: continue
        lines.append({"id": it["id"], "book": "Acts", "kind": it["kind"], "decision_ids": got, "verse": it.get("verse"), "what": w,
                      "also_about": {"file": "sp_durable/" + f.replace("\\", "/"), "sha256": h, "listed_there": sorted(listed)},
                      "rule": "R206 item 5: an item about two rows is listed under both (rule 1: its words name the two rows, or the seam between them)",
                      "routed_by": "R206 (the coordinating session, 2026-12-22), applied by Acts/fix_pass/tools/fix_two_row.py"})
        adds += [(k, it["id"], w) for k in got]
rb = "".join(json.dumps(o, ensure_ascii=False) + "\n" for o in lines).encode("utf-8"); rh = sha(rb); rel = "sp_durable/Acts/fable_end_review/" + NEW
for k, i, w in adds:
    assert not any(x.get("item") == i for x in E[k].get("end_review_items", [])), (k, i)
    E[k].setdefault("end_review_items", []).append({"item": i, "words": w, "file": rel, "sha256": rh})
out = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert json.loads(out) == D and b"\r" not in out and b"\r" not in rb
re_in = (json.dumps(json.loads(db), ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert re_in == db, "the disputes record is not in this script's serialisation; nothing written"   # so only the added items differ, byte for byte
Path(rop).write_bytes(rb); Path(dop).write_bytes(out)
print(json.dumps({"routed_lines": len(lines), "adds": len(adds), "rows": sorted({k for k, _, _ in adds}), "referred": referred, "no_entry": no_entry,
                  "routed_sha256": rh, "disputes_in": sha(db), "disputes_out": sha(out), "top_keys": list(D)}, ensure_ascii=False))
