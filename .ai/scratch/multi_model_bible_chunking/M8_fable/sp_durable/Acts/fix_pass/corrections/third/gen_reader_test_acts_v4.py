"""Write Acts' decision_trail/trail_reader_test.v1.json (T10) from the readers' own reports, the answers file and the versions of the disputes record. Nothing is typed by hand
that a report, a receipt or a record already says; what no report or answer covers is refused, not passed over.
usage (from sp_durable): gen_reader_test_acts.py CONFIG.json OUT.json
CONFIG: {"versions": [paths of the record as read, oldest first], "version_paths": [their installed paths], "final": path of the corrected record, "answers": [{"file": where
it stands now, "path": its installed path, "step": the version it corrected, counted from 1}], "worker_runs": path, "rows": path, "later_answers": {installed path: {"file": where it stands now, "note": text}}, "find_test": path or null, "earlier_find_tests": path of a list, or left out,
"earlier_readers": {reader: why it may stand there}, "readers_dir": path, "row_statements": {"file": path, "path": installed path},
"list_answers": {"K33/words/3": what was done about it}}
Exit 1 and no file when anything is uncovered."""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
sys.stdout.reconfigure(encoding="utf-8")
cfg, out = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2])
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
load = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
bad, order, U = [], ["false", "thin", "real"], "M8-Acts-"
EMARK, SMARK = C.SCALE["entry"], C.SCALE["story"]

# ---- the versions of the record
vers, final = [load(p) for p in cfg["versions"]], load(cfg["final"]); vsha = [sha(p) for p in cfg["versions"]]; fsha = sha(cfg["final"])
name = lambda i: "record version %d" % (i + 1)  # noqa: E731
AS = [dict(a, d=load(a["file"])) for a in cfg["answers"]]; steps = {a["step"]: a for a in AS}
for a in AS:
    if [a["d"]["disputes_read_sha256"], a["d"]["disputes_corrected_sha256"]] != (vsha + [fsha])[a["step"] - 1:a["step"] + 1]: bad.append("the answers file %s is about other versions of the record" % a["path"])

# ---- the readers
runs = {}
for l in Path(cfg["worker_runs"]).read_text(encoding="utf-8").splitlines():
    o = json.loads(l); m = re.match(r"acts_(?:record|prose)_([KPV]\d+)_a1#", o["run"])
    if m: runs[m.group(1)] = o                      # the last launch of an attempt stands last
RD, names = Path(cfg["readers_dir"]), []
for p in sorted(RD.glob("*/record_check_*.json"), key=lambda p: (p.parent.name[0] == "P", int(p.parent.name[1:]))): names.append(p.parent.name)
rep, info = {}, {}
RS = load(cfg["row_statements"]["file"]); listed = {(x["reader"], x["decision_id"], x["statement"]) for x in RS["items"]}; told, LA, LU = set(), cfg["list_answers"], set()
if RS["rows_sha256"] != sha(cfg["rows"]): bad.append("the list of row statements is about other rows")
for k in names:
    p = RD / k / ("record_check_%s.json" % k); d = load(p); w = runs.get(k); rep[k] = d
    if not w: bad.append("%s is not on the worker list" % k); continue
    lm = [load(x["file"])["models"] for x in (cfg.get("later_answers") or {}).values() if load(x["file"])["run"] == w["run"]]      # a later answer may have run on a newer model than the report
    if any(m["first_reading"] != [d["reviewer_model"]] for m in lm): bad.append("%s: its later answer names another model for the first reading" % k)
    if w["model_measured"] != sorted({d["reviewer_model"]} | {y for m in lm for y in m["later_answer"]}): bad.append("%s: the report names %s, its later answer %s, measured %s" % (k, d["reviewer_model"], [m["later_answer"] for m in lm], w["model_measured"]))
    if d["rows_sha256"] != sha(cfg["rows"]): bad.append("%s read other rows" % k)
    # what a report says outside its findings: never passed over in silence
    told |= {(k, x["decision_id"], x["text"]) for x in d["row_statements_false"]}
    if d["boundary_wrong"]: bad.append("%s calls a boundary wrong: %s" % (k, [x["decision_id"] for x in d["boundary_wrong"]]))
    for q in ["%s/%s/%s" % (k, part, x["n"]) for part in ("words", "others") for x in d.get(part) or [] if x["verdict"] != "true"] + ["%s/missing_from_list/%s" % (k, x["decision_id"]) for x in d.get("missing_from_list") or []]:
        LU.add(q)
        if not LA.get(q): bad.append("nothing says what was done about %s" % q)
    if d["disputes_sha256"] not in vsha: bad.append("%s read a version that is not kept" % k); continue
    v = vsha.index(d["disputes_sha256"]); cov = load(RD / k / "landing_cover.json"); least = min(cov["share_of_each_given_file_shown"].values()) / 100
    if least < 0.99: bad.append("%s was shown %.4f of a given file" % (k, least))
    pw = RD / k / "landing_part_windows.json"; parts = load(pw)["parts"] if pw.exists() else None
    m = {"least_share_of_a_packet_file_shown": least, "file": "Acts/decision_trail/readers/%s/landing_cover.json" % k}
    if parts is not None:
        if not any(q["grade_saved"] is not None for q in parts): bad.append("%s: no part has a grade that was timed" % k)
        m["parts"] = [{"part": q["part"], "stands": q["stands"]} for q in parts]; m["parts_file"] = "Acts/decision_trail/readers/%s/landing_part_windows.json" % k
        m["graded_the_reasons_before_it_opened_the_records"] = all(q["measures"]["records_seen_before_the_grade"] == 0 for q in parts if q["grade_saved"] is not None)  # a part that holds only a list has no grade
    else:
        m["graded_the_reasons_before_it_opened_the_records"] = ("no, by its own report: %s" % cfg["order_faults"][k]) if k in cfg["order_faults"] else "not measured by a script for this reader; its report names no fault of order"
    info[k] = {"run": w["run"], "reader": k, "model_ordered": w["model_ordered"], "record": "Acts/decision_trail/readers/%s/record_check_%s.json" % (k, k), "record_sha256": sha(p),
               "read_disputes": cfg["version_paths"][v], "read_disputes_sha256": vsha[v], "version_read": name(v), "own_verdict": d["verdict"], "counts": d["counts"],
               "passages_graded": [g["decision_id"] for g in d["grades"]], "measured_reading": m}
bad += ["a row statement called false is not on the list: %s %s" % x[:2] for x in sorted(told - listed)] + ["the list of row statements names one no report has: %s %s" % x[:2] for x in sorted(listed - told)] + ["an answer to nothing: %s" % q for q in sorted(set(LA) - LU)]
# ---- the prose readers: they grade nothing; they read the finished sentences after the readers' words had been put in
prose, setaside = [], {}
for p in sorted(RD.glob("V*/prose_check_V*.json"), key=lambda p: int(p.parent.name[1:])):
    k = p.parent.name; d = load(p); w = runs.get(k)
    if not w: bad.append("%s is not on the worker list" % k); continue
    if w["model_measured"] != [d["reviewer_model"]] or d["rows_sha256"] != sha(cfg["rows"]) or d["disputes_sha256"] not in vsha: bad.append("%s: another model, other rows or a version that is not kept" % k); continue
    v = vsha.index(d["disputes_sha256"]); parts = load(p.parent / "landing_part_windows.json")["parts"]; least = min(load(p.parent / "landing_cover.json")["share_of_each_given_file_shown"].values()) / 100; good, off, hers = [], [], {}
    for q in parts:
        a = load(p.parent / ("A%s.json" % q["part"])); (good if q["stands"] else off).extend(x["decision_id"] for x in a["read"]); hers.update({f["id"]: q["stands"] for f in a["findings"]})
    if set(hers) != {f["id"] for f in d["findings"]}: bad.append("%s: its answer files and its report hold other findings" % k)
    rep[k] = dict(d, findings=[f for f in d["findings"] if hers[f["id"]]]); setaside[k] = sorted(i for i, ok in hers.items() if not ok)
    prose.append({"run": w["run"], "reader": k, "model_ordered": w["model_ordered"], "report": "Acts/decision_trail/readers/%s/%s" % (k, p.name), "report_sha256": sha(p), "read_disputes": cfg["version_paths"][v], "read_disputes_sha256": vsha[v], "version_read": name(v),
                  "least_share_of_a_given_file_shown": least, "parts": [{"part": q["part"], "stands": q["stands"]} for q in parts], "passages_read": good, "passages_set_aside": off, "findings_that_stand": len(rep[k]["findings"]), "findings_set_aside": setaside[k]})
red = {u for x in prose for u in x["passages_read"]}
bad += ["no prose reader's accepted reading covers %s" % u for u in sorted({u for x in prose for u in x["passages_set_aside"]} - red)]
early = cfg["earlier_readers"]; inforce = [k for k in names if k in info and k not in early]

# ---- the findings and their answers
FA = {f["id"]: dict(f, at=a["path"]) for a in AS for f in a["d"]["findings"]}; findings, seen, notf = [], set(), []
if len(FA) != sum(len(a["d"]["findings"]) for a in AS): bad.append("two answers files answer one finding")
for k in names + [x["reader"] for x in prose]:
    for f in rep[k]["findings"]:
        a = FA.get(f["id"]); seen.add(f["id"])
        if not a: bad.append("no answer to %s" % f["id"]); continue
        if a["decision_id"] != f["decision_id"]: bad.append("%s: the answer is about another passage" % f["id"])
        o = {"id": f["id"], "reader": k, "decision_id": f["decision_id"], "where": f["where"], "kind": f["kind"], "text": f["text"], "why": f["why"], "answer": a["answer"]}
        o["reason" if a.get("why_not") else "how"] = a.get("why_not") or a["how"]; o["answered_in"] = a["at"]; findings.append(o)
        if a.get("why_not"): notf.append({"decision_id": f["decision_id"], "finding": f["id"], "why_not": a["why_not"]})
bad += ["the answers file answers %s, which no report holds" % i for i in FA if i not in seen]

# ---- what changed since version 1, and why
edits = {i: collections.defaultdict(list) for i in steps}
for i, a in steps.items():
    for e in a["d"]["edits"]:
        ids = re.findall(r"[KPV]\d+-\d+", e["because"] if isinstance(e["because"], str) else " ".join(e["because"])); edits[i][U + e["id"] + "/" + e["field"]].append(ids)
        if e["field"] not in cfg["own_rule_fields"] and not ids: bad.append("an edit of %s/%s names no finding" % (e["id"], e["field"]))
L = [C.leaves(d)[0] for d in vers] + [C.leaves(final)[0]]; diff = lambda a, b: {k for k in a.keys() | b.keys() if a.get(k, C) != b.get(k, C)}  # noqa: E731
total, chg, used, R = diff(L[0], L[-1]), {}, set(), collections.OrderedDict(); every = set()
for r in cfg["rules"]: R[r["id"]] = dict(r, units=set())
field_of = lambda k: "/".join(k.split("/")[:3]) if k.split("/")[1] in ("ruling",) else "/".join(k.split("/")[:2])  # noqa: E731
new_units = lambda i: {k.split("/")[0] for k in L[i + 1]} - {k.split("/")[0] for k in L[i]}  # noqa: E731
for i in range(len(L) - 1):
    fresh, step = new_units(i), (name(i + 1) if i + 2 < len(L) else "the final record, corrected after all the readers"); here = edits.get(i + 1, {}); every |= diff(L[i], L[i + 1])
    for k in sorted(diff(L[i], L[i + 1])):
        unit, hit = k.split("/")[0], False
        if "/".join(k.split("/")[1:]) not in cfg["own_rule_fields"]:
            for at, ids in here.items():
                if k == at or k.startswith(at + "/"):
                    hit = True; used.add((i + 1, at))
                    for g in ids:
                        for x in g: chg[at, x] = step
        if hit and unit not in fresh: continue
        r = next((r for r in R.values() if r["step"] == i + 1 and (unit in r["only"] if r.get("only") else True) and re.fullmatch(r["fields"], "/".join(k.split("/")[1:]))), None)
        if not r:
            if not hit: bad.append("no cause for %s in %s" % (k, step))
            continue
        r["units"].add(unit); chg.setdefault((field_of(k), r["id"]), step)
bad += ["the edit of %s changed nothing in the end" % a for i in edits for a in edits[i] if (i, a) not in used and a.split("/", 1)[1] not in cfg["own_rule_fields"]]
back = every - total  # values that changed on the way and stand again as they did in version 1
changed = [{"where": a, "finding": x, "step": s} for (a, x), s in sorted(chg.items(), key=lambda q: (q[0][0], q[0][1]))]
for r in R.values():
    if r["units"]: findings.append({"id": r["id"], "reader": "not a reader: %s" % r["by"], "decision_ids": sorted(r["units"]), "where": r["where"], "kind": "missing", "why": r["why"], "answer": "followed"})
    else: bad.append("the rule %s covers nothing" % r["id"])

# ---- the grades: the lowest mark of the readers in force; every mark stays
marks = collections.defaultdict(list)
for k in names:
    ent = {r["decision_id"]: r for r in rep[k]["records"]}; F = collections.defaultdict(list)
    for f in rep[k]["findings"]: F[f["decision_id"]].append(f["id"])
    for g in rep[k]["grades"]:
        e = ent.get(g["decision_id"], {}); m = {"reader": k, "grade": g["grade"], "why": g["why"], "findings": F[g["decision_id"]]}
        for q in ("entry", "story"):
            if e.get(q): m[q] = e[q]
        if g.get("finding"): m["finding"] = g["finding"]
        if e.get("note"): m["note_on_the_entry"] = e["note"]
        marks[g["decision_id"]].append(m)
    bad += ["%s marks the entry of %s and grades nothing there" % (k, u) for u in ent if u not in {g["decision_id"] for g in rep[k]["grades"]}]
grades = []
for u in sorted(marks):
    now = [m for m in marks[u] if m["reader"] in inforce]; old = [m for m in marks[u] if m["reader"] not in inforce]
    if not now: bad.append("%s was graded only by an earlier reader" % u); continue
    worst = min(now, key=lambda m: order.index(m["grade"])); o = {"decision_id": u, "grade": worst["grade"]}
    for q, scale in (("entry", EMARK), ("story", SMARK)):
        v = [m[q] for m in now if q in m]
        if v: o[q] = min(v, key=scale.index)
    o["why"] = worst["why"]
    if worst["grade"] != "real" and worst.get("finding"): o["finding"] = worst["finding"]
    o["marks"] = now
    if old: o["earlier_marks"] = old
    grades.append(o)

# ---- an earlier reader's last word on a reason it called thin or false
E = []
for k in early:
    E.append(dict(info[k], note=early[k]))
    for g in rep[k]["grades"]:
        if g["grade"] != "real": bad.append("%s graded %s %s: carry it under findings with what was corrected afterwards" % (k, g["decision_id"], g["grade"]))

T = {"schema": "m8_trail_reader_test.v1", "book": "Acts", "rows_sha256": sha(cfg["rows"]), "disputes_sha256": vsha[0],
     "read_version": {"path": cfg["version_paths"][0], "sha256": vsha[0], "note": cfg["read_version_note"]},
     "readers": [info[k] for k in inforce], "earlier_readers": E, "prose_readers": prose,
     "later_answers": [{"run": load(x["file"])["run"], "record": p, "record_sha256": sha(x["file"]), "note": x["note"]} for p, x in (cfg.get("later_answers") or {}).items()],
     "readers_note": cfg["readers_note"], "limits": cfg["limits"], "row_statements_called_false": {"file": cfg["row_statements"]["path"], "sha256": sha(cfg["row_statements"]["file"]), "statements": RS["statements"], "passages": RS["passages"]}, "list_answers": LA, "grades": grades, "findings": findings, "changed_since_read": changed, "not_followed": notf,
     "final_disputes_sha256": fsha}
if cfg.get("find_test"): T["find_test"] = load(cfg["find_test"])
if cfg.get("earlier_find_tests"): T["earlier_find_tests"] = load(cfg["earlier_find_tests"])
print(json.dumps({"readers": len(inforce), "earlier": list(early), "graded": len(grades), "grades": collections.Counter(g["grade"] for g in grades), "findings": len(findings), "not_followed": len(notf),
                  "prose_readers": len(prose), "findings_set_aside": {k: len(x) for k, x in setaside.items()}, "values_that_differ_from_version_1": len(total), "changed_and_back": sorted(back), "changed_since_read": len(changed), "rules": {k: len(r["units"]) for k, r in R.items()}, "refused": len(bad)}, ensure_ascii=False))
if bad:
    print("REFUSED"); [print(" -", b) for b in bad[:25]]; sys.exit(1)
out.write_bytes((json.dumps(T, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("written", out.name, sha(out)[:12], out.stat().st_size)
