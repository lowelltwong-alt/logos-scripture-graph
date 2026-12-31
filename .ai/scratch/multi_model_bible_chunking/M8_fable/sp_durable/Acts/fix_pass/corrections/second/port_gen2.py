"""Ports gen_reader_test_acts.py to v2: several answers files, one per step of the record, and the prose readers. Every replacement must fit exactly once. usage: port_gen2.py OLD NEW"""
import sys
s = open(sys.argv[1], encoding="utf-8").read(); n = 0
def r(a, b):
    global s, n
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b); n += 1
r('"final": path of the corrected record, "answers": path of\nthe answers file, "answers_path": its installed path,', '"final": path of the corrected record, "answers": [{"file": where\nit stands now, "path": its installed path, "step": the version it corrected, counted from 1}],')
r('''A = load(cfg["answers"])
if A["disputes_read_sha256"] != vsha[-1] or A["disputes_corrected_sha256"] != fsha: bad.append("the answers file is about other versions of the record")
''', '''AS = [dict(a, d=load(a["file"])) for a in cfg["answers"]]; steps = {a["step"]: a for a in AS}
for a in AS:
    if [a["d"]["disputes_read_sha256"], a["d"]["disputes_corrected_sha256"]] != (vsha + [fsha])[a["step"] - 1:a["step"] + 1]: bad.append("the answers file %s is about other versions of the record" % a["path"])
''')
r(r'm = re.match(r"acts_record_([KP]\d+)_a1#", o["run"])', r'm = re.match(r"acts_(?:record|prose)_([KPV]\d+)_a1#", o["run"])')
r('''early = cfg["earlier_readers"]; inforce =''', '''# ---- the prose readers: they grade nothing; they read the finished sentences after the readers' words had been put in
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
early = cfg["earlier_readers"]; inforce =''')
r('FA = {f["id"]: f for f in A["findings"]}; findings', 'FA = {f["id"]: dict(f, at=a["path"]) for a in AS for f in a["d"]["findings"]}; findings')
r('''for k in names:
    for f in rep[k]["findings"]:
        a = FA.get(f["id"])''', '''if len(FA) != sum(len(a["d"]["findings"]) for a in AS): bad.append("two answers files answer one finding")
for k in names + [x["reader"] for x in prose]:
    for f in rep[k]["findings"]:
        a = FA.get(f["id"])''')
r('o["answered_in"] = cfg["answers_path"]', 'o["answered_in"] = a["at"]')
r('''edits = collections.defaultdict(list)
for e in A["edits"]: edits[U + e["id"] + "/" + e["field"]].append(re.findall(r"[KP]\\d+-\\d+", e["because"] if isinstance(e["because"], str) else " ".join(e["because"])))
''', '''edits = {i: collections.defaultdict(list) for i in steps}
for i, a in steps.items():
    for e in a["d"]["edits"]:
        ids = re.findall(r"[KPV]\\d+-\\d+", e["because"] if isinstance(e["because"], str) else " ".join(e["because"])); edits[i][U + e["id"] + "/" + e["field"]].append(ids)
        if e["field"] not in cfg["own_rule_fields"] and not ids: bad.append("an edit of %s/%s names no finding" % (e["id"], e["field"]))
''')
r('used, R = diff(L[0], L[-1]), {}, set(), collections.OrderedDict()', 'used, R = diff(L[0], L[-1]), {}, set(), collections.OrderedDict(); every = set()')
r('''"the final record, corrected after all the readers")
    for k in sorted(diff(L[i], L[i + 1]) & total):''', '''"the final record, corrected after all the readers"); here = edits.get(i + 1, {}); every |= diff(L[i], L[i + 1])
    for k in sorted(diff(L[i], L[i + 1])):''')
r('''if i + 2 == len(L) and "/".join(k.split("/")[1:]) not in cfg["own_rule_fields"]:
            for at, ids in edits.items():''', '''if "/".join(k.split("/")[1:]) not in cfg["own_rule_fields"]:
            for at, ids in here.items():''')
r('hit = True; used.add(at)', 'hit = True; used.add((i + 1, at))')
r('''for a in edits if a not in used and a.split("/", 1)[1] not in cfg["own_rule_fields"]]''', '''for i in edits for a in edits[i] if (i, a) not in used and a.split("/", 1)[1] not in cfg["own_rule_fields"]]''')
r('changed = [{"where": a, "finding": x, "step": s}', 'back = every - total  # values that changed on the way and stand again as they did in version 1\nchanged = [{"where": a, "finding": x, "step": s}')
r('"readers": [info[k] for k in inforce], "earlier_readers": E,', '"readers": [info[k] for k in inforce], "earlier_readers": E, "prose_readers": prose,')
r('"values_that_differ_from_version_1": len(total),', '"prose_readers": len(prose), "findings_set_aside": {k: len(x) for k, x in setaside.items()}, "values_that_differ_from_version_1": len(total), "changed_and_back": sorted(back),')
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(s); print("replacements", n)
