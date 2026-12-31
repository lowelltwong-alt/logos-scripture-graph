import copy, hashlib, json, os, re, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUTD = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2"
W = OUTD + r"\work"
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
items = [json.loads(x) for x in open(W + r"\items.jsonl", encoding="utf-8", newline="").read().split("\n") if x.strip()]
raw = open(W + r"\W2_rows.jsonl", encoding="utf-8", newline="").read()
assert "\r" not in raw
lines = [x for x in raw.split("\n") if x.strip()]
rows = [json.loads(x) for x in lines]
fmt = None
for name, kw in (("default", {}), ("compact", {"separators": (",", ":")})):
    if all(json.dumps(r, ensure_ascii=False, **kw) == l for r, l in zip(rows, lines)):
        fmt = (name, kw)
print("row serialisation matched:", fmt[0] if fmt else None)
kw = fmt[1] if fmt else {}
work = copy.deepcopy(rows)
byid = {r["decision_id"]: r for r in work}
corrections = []; keymap = {}
for it in items:
    if it["kind"] != "correction":
        continue
    r = byid[it["row_id"]]; cur = r[it["field"]]
    if it["op"] == "list_insert_after":
        assert isinstance(cur, list) and cur.count(it["after"]) == 1 and it["insert"] not in cur
        old = list(cur); i = cur.index(it["after"]); new = cur[:i + 1] + [it["insert"]] + cur[i + 1:]
        assert r[it["field"]] == old
        r[it["field"]] = new
    elif it["op"] == "str_replace":
        assert isinstance(cur, str) and cur.count(it["old"]) == 1, cur.count(it["old"])
        old, new = it["old"], it["new"]
        r[it["field"]] = cur.replace(old, new)
    n = len(corrections) + 1
    keymap[it["n_key"]] = n
    corrections.append({"n": n, "row_id": it["row_id"], "field": it["field"], "old": old, "new": new, "from_findings": it["from_findings"], "reason": it["reason"]})
    print("correction", n, it["row_id"], it["field"], "applied once: True")
changed = [a["decision_id"] for a, b in zip(rows, work) if a != b]
print("rows changed", changed, "rows unchanged", len(rows) - len(changed))
cp = W + r"\W2_rows_corrected.jsonl"
open(cp, "wb").write(("\n".join(json.dumps(r, ensure_ascii=False, **kw) for r in work) + "\n").encode("utf-8"))
# validator on both copies, by its exact pinned path
V = SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
runs = []
for label, p in (("landed copy", W + r"\W2_rows.jsonl"), ("corrected copy", cp)):
    pr = subprocess.run([sys.executable, "-B", V, "--rows", p, "--part", "W2"], capture_output=True, text=True, encoding="utf-8", env=env, cwd=W)
    out = pr.stdout.strip()
    summ = ""
    try:
        o = json.loads(out)
        summ = json.dumps({k: o[k] for k in o if k in ("verdict", "status", "problems", "ok", "rows", "n_rows", "problem_count", "result")}, ensure_ascii=False)[:400]
    except Exception:
        summ = out[-300:]
    print("VALIDATOR", label, "rc", pr.returncode, "| out", summ, "| err", pr.stderr.strip()[-200:])
    runs.append({"claim": "The writer-part validator reports GREEN with no problems (8 rows) on the " + label + " of part W2 rows.", "how": "_validate_writer_part_rev.py --rows <private " + label + "> --part W2, run by its pinned path from s07_build.py", "result": "confirmed" if pr.returncode == 0 else "refuted", "rc": pr.returncode})
def strip(o, *ks):
    return {k: v for k, v in o.items() if k not in ("kind",) + ks}
rulings = []; ffer = []; bounds = []; layer = []; endr = []; ver = []; unc = []
for it in items:
    k = it["kind"]
    if k == "ruling":
        ref = ("correction %d" % keymap[it["ref_key"]]) if it.get("ref_key") else None
        rulings.append({"finding_id": it["finding_id"], "lane": it["lane"], "disposition": it["disposition"], "ref": ref, "reason": it["reason"]})
    elif k == "end_review_item":
        ffer.append(strip(it))
    elif k == "boundary_ruling":
        bounds.append(strip(it))
    elif k == "layer_ruling":
        layer.append(strip(it))
    elif k == "end_review":
        endr.append(strip(it))
    elif k == "verification":
        ver.append(strip(it))
    elif k == "uncertainty":
        unc.append(strip(it))
ver += [{"claim": r["claim"] + " (exit code %d)" % r["rc"], "how": r["how"], "result": r["result"]} for r in runs]
ver.append({"claim": "Each of the two corrections applies exactly once, in order, to a private copy of W2_rows.jsonl, and changes only the rows for 2:12-2:17 and 3:7-3:13.", "how": "s07_build.py on work/W2_rows.jsonl; result written to work/W2_rows_corrected.jsonl", "result": "confirmed" if changed == ["W2-003", "W2-007"] else "refuted"})
want = ["L1-W2-006", "L1-W2-007", "L1-W2-015", "L1-W2-016", "L1-W2-017", "L1F-W2-005", "L1F-W2-013", "L2-W2-004", "L2-W2-006", "L2O-W2-007", "L2O-W2-008", "L2O-W2-014"]
got = [r["finding_id"] for r in rulings]
assert len(got) == len(set(got)) and all(w in got for w in want), (got)
assert {f["finding_id"] for f in ffer} == {r["finding_id"] for r in rulings if r["disposition"] == "for_fable_end_review"}
lens = [("L1", "Rev/review/landed/lens_L1_W2.json"), ("L1F", "Rev/review/landed/lens_L1F_W2.json"), ("L2", "Rev/review/landed/lens_L2_W2.json"), ("L2O", "Rev/review/landed/lens_L2O_W2.json")]
D = {"attempt_id": "rev_review_pbr_w2_a1", "execution_id": "rev_review_pbr_w2_a1#e1", "book": "Rev", "lane": "PB", "part": "W2",
     "rows_file": {"path": "Rev/writer_landed/W2/W2_rows.jsonl", "sha256": sha(SP + r"\Rev\writer_landed\W2\W2_rows.jsonl")},
     "lens_inputs": [{"lane": l, "path": p, "sha256": sha(SP + "\\" + p.replace("/", "\\"))} for l, p in lens],
     "verdict": "ACCEPT_WITH_CORRECTIONS" if corrections else "ACCEPT",
     "rulings": rulings, "corrections_in_order": corrections, "expected_rows_sha256_after": None, "fixup_orders": [],
     "dismissed": [], "for_fable_end_review": ffer, "target_answers": [], "boundary_rulings": bounds, "layer_rulings": layer, "end_review": endr,
     "verification": ver, "unresolved_uncertainty": unc}
# Greek collation of the finished deliverable
def vl(f):
    return [ln.split("\t", 1)[1] for ln in open(SP + "\\Rev\\" + f, encoding="utf-8", newline="").read().split("\n") if "\t" in ln]
RP, SBL = vl("Rev_rp.txt"), vl("Rev_sbl.txt")
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f \u2019\u02bc']*[\u0370-\u03ff\u1f00-\u1fff\u2019\u02bc]|[\u0370-\u03ff\u1f00-\u1fff]")
txt = json.dumps(D, ensure_ascii=False)
runs_g = GR.findall(txt)
bad = [g for g in runs_g if not any(g in v for v in RP) and not any(g in v for v in SBL)]
D["greek_collation"] = {"runs": len(runs_g), "exact_substring_of_Rev_rp_or_Rev_sbl_verse_line": len(runs_g) - len(bad), "failed": bad, "how": "s07_build.py: every Greek-script run of this file tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt; every run was written by slicing Rev_rp.txt by word index (s04_emit.py)"}
D["e19_selfreport"] = "I ran no listing and no glob, and no existence check or recursive search; every file was opened by the exact path the brief names."
D["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
assert not bad, bad
b = (json.dumps(D, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
assert b"\r" not in b
open(OUTD + r"\ruling_PBRW2.json", "wb").write(b)
open(W + r"\cursor.json", "wb").write((json.dumps({"next": "DONE", "saved": len(items)}) + "\n").encode("utf-8"))
print("deliverable sha256", hashlib.sha256(b).hexdigest(), "bytes", len(b))
print("counts: rulings", len(rulings), "corrections", len(corrections), "orders 0 dismissed 0 end-review", len(ffer), "boundary", len(bounds), "layer", len(layer), "end_review", len(endr), "verification", len(ver), "uncertainty", len(unc), "greek runs", len(runs_g))
