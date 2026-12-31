"""Damaged-case test of gen_disputes.v_k16.py's kept files. Run from sp_durable.
usage: adv_vk16.py GENERATOR ROWS_B9 LIST_B1_B9 LOG_B1_B9 STORIES OUTDIR"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
gen, rows, lst, log, stories, out = sys.argv[1:7]; out = Path(out); out.mkdir()
R1 = "Matt/review/r1/"; KEPT = {"--kept-rows": R1 + "rows_fixed.b8.jsonl", "--kept-list": R1 + "FIX_LIST.b1-b8.json", "--kept-log": R1 + "FIX_LOG.b1-b8.json"}
def w(name, text): p = out / name; p.write_bytes(text.encode("utf-8")); return p.as_posix()
def run(name, rows=rows, lst=lst, log=log, kept=KEPT):
    c = [sys.executable, gen, "--rows", rows, "--fix-list", lst, "--fix-log", log, "--stories", stories, "--confirm-dir", R1 + "confirm", "--seen", "Matt/decision_trail/readers/seen_note.v4.json", "--attach", "Matt/decision_trail/entry_attachments.v1.json", "--out", str(out / (name + ".json"))]
    for k, v in kept.items(): c += [k, v]
    p = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace"); t = (p.stdout + p.stderr).strip().splitlines()
    return p.returncode, next((x for x in t if x.startswith("earlier files kept") or "REFUSED" in x), t[-1] if t else "")[:260]
def names(name, d):
    e = next(e for e in json.load(open(out / (name + ".json"), encoding="utf-8"))["entries"] if e["decision_id"] == d)
    s = json.dumps(e["sources"]); return ("b8.jsonl" in s, Path(rows).name in s or "damaged" in s)
raw = Path(rows).read_text(encoding="utf-8"); L = raw.splitlines(keepends=True); i = next(i for i, x in enumerate(L) if '"M8-Matt-106"' in x)
r2 = w("damaged_rows.jsonl", "".join(L[:i] + [L[i].replace("INFERRED", "INFERRED ", 1)] + L[i + 1:])); assert L[i].count("INFERRED")
J = json.loads(Path(lst).read_text(encoding="utf-8")); it = next(x for x in J["items"] if x["n"] == 141); key = next(k for k, v in it.items() if isinstance(v, str) and len(v) > 60); it[key] += " (damaged)"; l2 = w("damaged_list.json", json.dumps(J, ensure_ascii=False, indent=1))
k2 = w("damaged_kept.jsonl", "".join(x for x in Path(KEPT["--kept-rows"]).read_text(encoding="utf-8").splitlines(keepends=True) if '"M8-Matt-019"' not in x))
CASES = {"clean": {}, "other_row_changed": {"rows": r2}, "other_item_changed": {"lst": l2}, "row_missing_in_kept": {"kept": KEPT | {"--kept-rows": k2}}, "only_two_kept": {"kept": {k: v for k, v in KEPT.items() if k != "--kept-log"}}}
with ThreadPoolExecutor(5) as ex: R = dict(zip(CASES, ex.map(lambda n: run(n, **CASES[n]), CASES)))
for n, (c, t) in R.items(): print(n, "| exit", c, "|", t)
print("106 when its row changed: names b8, names new:", names("other_row_changed", "M8-Matt-106"), "| item 141 rows", it.get("rows") or it.get("decision_id"), "field", key)
