"""Damaged-case test of gen_disputes.v_k17.py: which file a passage names among several earlier sets, and the end-review options. Run from sp_durable.
usage: adv_vk17.py GENERATOR OUTDIR   (OUTDIR is made new)"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
gen, out = sys.argv[1], Path(sys.argv[2]); out.mkdir()
R1 = "Matt/review/r1/"; S3 = lambda n: {"rows": R1 + "rows_fixed.b%d.jsonl" % n, "list": R1 + "FIX_LIST.b1-b%d.json" % n, "log": R1 + "FIX_LOG.b1-b%d.json" % n}
NOW, K8, K9 = S3(10), S3(8), S3(9)
OLD3 = "routed_items.addendum_3.jsonl=Matt/decision_trail/checks/r275/questions_before_r279.8f92375af65c.jsonl"; NO9 = "routed_items.addendum_9.jsonl"
def w(name, text): p = out / name; p.write_bytes(text.encode("utf-8")); return p.as_posix()
def run(name, now=NOW, kept=(K8, K9), files=(OLD3,), without=(NO9,), drop=None):
    c = [sys.executable, "-B", gen, "--rows", now["rows"], "--fix-list", now["list"], "--fix-log", now["log"], "--stories", "Matt/decision_trail/stories/third_writing", "--confirm-dir", R1 + "confirm", "--seen", "Matt/decision_trail/readers/seen_note.v4.json", "--attach", "Matt/decision_trail/entry_attachments.v1.json", "--out", (out / (name + ".json")).as_posix()]
    for i, k in enumerate(kept):
        for a, b in (("--kept-rows", "rows"), ("--kept-list", "list"), ("--kept-log", "log")):
            if not (drop == b and i == len(kept) - 1): c += [a, k[b]]
    for f in files: c += ["--end-review-file", f]
    for f in without: c += ["--end-review-without", f]
    p = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace"); t = (p.stdout + p.stderr).strip().splitlines()
    return p.returncode, next((x for x in t if x.startswith("oldest earlier") or "REFUSED" in x), t[-1] if t else "")[:330]
def names(name, d):
    s = json.dumps(next(e for e in json.load(open(out / (name + ".json"), encoding="utf-8"))["entries"] if e["decision_id"] == d)["sources"])
    return [x for x in ("rows_fixed.b8.jsonl", "rows_fixed.b9.jsonl", "rows_fixed.b10.jsonl", "damaged_rows.jsonl", "FIX_LIST.b1-b8.json", "FIX_LIST.b1-b9.json", "FIX_LIST.b1-b10.json", "damaged_list.json") if x in s]
L = Path(NOW["rows"]).read_text(encoding="utf-8").splitlines(keepends=True); i = next(i for i, x in enumerate(L) if '"M8-Matt-106"' in x); assert L[i].count("INFERRED")
r2 = w("damaged_rows.jsonl", "".join(L[:i] + [L[i].replace("INFERRED", "INFERRED ", 1)] + L[i + 1:]))
J = json.loads(Path(NOW["list"]).read_text(encoding="utf-8")); cited = {e["decision_id"]: e for e in json.load(open("Matt/disputes.json", encoding="utf-8"))["entries"] if "FIX_LIST.b1-b8.json" in json.dumps(e["sources"])}; d0 = sorted(cited)[0]; n0 = cited[d0]["before_after"]["fix_list_items"][0]["n"]  # a passage whose sources do name the change list
it = next(x for x in J["items"] if x["n"] == n0); key = next(k for k, v in it.items() if isinstance(v, str) and len(v) > 60); it[key] += " (damaged)"; l2 = w("damaged_list.json", json.dumps(J, ensure_ascii=False, indent=1) + "\n")
k2 = w("kept_b8_without_019.jsonl", "".join(x for x in Path(K8["rows"]).read_text(encoding="utf-8").splitlines(keepends=True) if '"M8-Matt-019"' not in x))
CASES = {"clean": {}, "row_106_changed": {"now": NOW | {"rows": r2}}, "one_item_changed": {"now": NOW | {"list": l2}}, "row_019_missing_in_b8": {"kept": (K8 | {"rows": k2}, K9)}, "newest_set_first": {"kept": (K9, K8)}, "b8_alone": {"kept": (K8,)}, "one_log_too_few": {"drop": "log"},
 "end_review_name_unknown": {"files": ("routed_items.addendum_33.jsonl=" + OLD3.split("=")[1],)}, "left_out_name_unknown": {"without": ("routed_items.addendum_99.jsonl",)}, "end_review_as_it_is_now": {"files": (), "without": ()}}
with ThreadPoolExecutor(4) as ex: R = dict(zip(CASES, ex.map(lambda n: run(n, **CASES[n]), CASES)))
bad = []
def want(name, ok, said): bad.extend([] if ok else [name]); print(name, "|", "as expected" if ok else "NOT AS EXPECTED", "|", said)
ok0 = R["clean"][0] == 0; full = (out / "clean.json").read_bytes() if ok0 else b""
want("clean", ok0 and names("clean", "M8-Matt-093") == ["rows_fixed.b9.jsonl"] and names("clean", "M8-Matt-150") == ["rows_fixed.b10.jsonl"] and names("clean", d0)[-1] == "FIX_LIST.b1-b8.json" and "rows_fixed.b8.jsonl" in names("clean", "M8-Matt-019"), R["clean"][1])
want("row_106_changed", "damaged_rows.jsonl" in names("row_106_changed", "M8-Matt-106") and "rows_fixed.b8.jsonl" not in names("row_106_changed", "M8-Matt-106"), names("row_106_changed", "M8-Matt-106"))
want("one_item_changed", "damaged_list.json" in names("one_item_changed", d0) and "FIX_LIST.b1-b8.json" not in names("one_item_changed", d0), (d0, "item %d" % n0, names("one_item_changed", d0)))
want("row_019_missing_in_b8", "rows_fixed.b9.jsonl" in names("row_019_missing_in_b8", "M8-Matt-019") and "rows_fixed.b8.jsonl" not in names("row_019_missing_in_b8", "M8-Matt-019"), names("row_019_missing_in_b8", "M8-Matt-019"))
want("newest_set_first", "rows_fixed.b9.jsonl" in names("newest_set_first", "M8-Matt-019"), names("newest_set_first", "M8-Matt-019"))
want("b8_alone", "rows_fixed.b10.jsonl" in names("b8_alone", "M8-Matt-093"), names("b8_alone", "M8-Matt-093"))
for n in ("one_log_too_few", "end_review_name_unknown", "left_out_name_unknown"): want(n, R[n][0] != 0 and "REFUSED" in R[n][1] and not (out / (n + ".json")).exists(), R[n][1])
want("end_review_as_it_is_now", R["end_review_as_it_is_now"][0] == 0 and (out / "end_review_as_it_is_now.json").read_bytes() != full, "written, and not the same record")
print("cases", len(CASES), "not as expected", bad); sys.exit(1 if bad else 0)
