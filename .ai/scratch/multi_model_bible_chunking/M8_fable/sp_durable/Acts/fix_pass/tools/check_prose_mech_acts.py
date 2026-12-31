"""The fields of the corrected record that no reader is asked to read, checked by script against the files on hand (2026-12-29).
A. every end-review item of every entry: its file is there, at the digest given; one line of that id; the line's "what" is the item's words; the line names the passage.
B. ruling/reason_written_by, wherever it changed: it names exactly the findings that changed the reason, each with its reader and that reader's model, and every changed reason has one.
Known differences, checked and not hidden: two items of M8-Acts-028 carry finding K2-05's wording, so their filed lines keep the older words.
usage (from SP): check_prose_mech_acts.py PROSE_SET.json DISPUTES.json ANSWERS.json [--selftest]"""
import copy, hashlib, json, re, sys; from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
P, D, A = (json.loads(Path(x).read_text(encoding="utf-8")) for x in sys.argv[1:4])
KNOWN = {("M8-Acts-028", "Acts-READERS-NEITHER_DREW-05"), ("M8-Acts-028", "Acts-READERS-BOTH_DREW_WE_LACK-01")}; FT = {f["id"]: f for f in A["findings"]}
model = lambda r: "claude-sonnet-5-5" if r in ("K1", "K2", "K3", "P1") else "claude-sonnet-5-6"
def check(P, D):
    bad = []; known = set(); n = {"items": 0, "written_by": 0}
    for e in D["entries"]:
        for q in e.get("end_review_items") or []:
            n["items"] += 1; k = e["decision_id"]; f = next((x for x in (Path(q["file"]), Path("..", q["file"]), Path("Acts", q["file"])) if x.is_file()), None)
            if f is None: bad.append("A %s %s: no such file" % (k, q["item"])); continue
            if hashlib.sha256(f.read_bytes()).hexdigest() != q["sha256"]: bad.append("A %s %s: the file is at another digest" % (k, q["item"]))
            r = [y for y in (json.loads(l) for l in f.read_text(encoding="utf-8").split("\n") if l.strip()) if y["id"] == q["item"]]
            if len(r) != 1: bad.append("A %s %s: %d lines of that id" % (k, q["item"], len(r))); continue
            if r[0]["what"] != q["words"]:
                if (k, q["item"]) in KNOWN: known.add((k, q["item"]))
                else: bad.append("A %s %s: its words are not the filed line's" % (k, q["item"]))
            if k not in json.dumps(r[0]): bad.append("A %s %s: the filed line does not name the passage" % (k, q["item"]))
    if known != KNOWN: bad.append("A: the known differences are not what this tool says: %s" % sorted(known))
    X = {}; [X.setdefault((x["decision_id"], x["field"]), []).append(x) for x in P["items"]]; E = {e["decision_id"]: e for e in D["entries"]}
    for (k, fld), xs in X.items():
        if fld == "ruling/reason" and xs[0]["old"] and (k, "ruling/reason_written_by") not in X: bad.append("B %s: the reason changed and nothing says who wrote it" % k)
        if fld != "ruling/reason_written_by": continue
        n["written_by"] += 1; x = xs[0]; w = E[k]["ruling"]["reason_written_by"]
        if x["new"] != w: bad.append("B %s: the record holds other words than the set" % k)
        if not x["old"]: continue
        named = dict((f, (r, m)) for r, m, f in re.findall(r"record reader ([KP]\d+) \((claude-[\w-]+), findings? ([KP]\d+-\d+)", w)); more = set(re.findall(r"[KP]\d+-\d+", w)); want = set(xs[0]["findings"]); why = set((X.get((k, "ruling/reason")) or [{"findings": []}])[0]["findings"])
        if more != why or not want <= more: bad.append("B %s: names %s; the set says %s; the reason was changed by %s" % (k, sorted(more), sorted(want), sorted(why)))
        for f, (r, m) in named.items():
            if f not in FT or FT[f]["decision_id"] != "%s" % k or FT[f]["reader"] != r or m != model(r): bad.append("B %s: %s is not that reader's finding on this passage, or the model is wrong" % (k, f))
        if not named: bad.append("B %s: no reader named" % k)
    return bad, n
bad, n = check(P, D); print(json.dumps(n), "faults:", len(bad)); print("\n".join(bad[:30]))
if "--selftest" in sys.argv:
    def t(name, f, want):
        p, d = copy.deepcopy(P), copy.deepcopy(D); f(p, d); b, _ = check(p, d); ok = any(want in y for y in b); print("caught" if ok else "MISSED", name); return ok
    e = lambda d, k: [x for x in d["entries"] if x["decision_id"] == k][0]; it = lambda d: next(x for x in d["entries"] if x.get("end_review_items") and x["decision_id"] != "M8-Acts-028")["end_review_items"][0]
    ok = [t("digest", lambda p, d: it(d).update(sha256="0" * 64), "another digest"), t("words", lambda p, d: it(d).update(words="x"), "not the filed line"), t("no line", lambda p, d: it(d).update(item="x"), "0 lines"), t("no file", lambda p, d: it(d).update(file="x"), "no such file"),
          t("other passage", lambda p, d: e(d, "M8-Acts-005").setdefault("end_review_items", []).append(dict(it(d))), "does not name the passage") if it(D) not in (e(D, "M8-Acts-005").get("end_review_items") or []) else True,
          t("wrong finding", lambda p, d: [x.update(new=x["new"].replace("K1-01", "K1-02")) for x in p["items"] if x["field"] == "ruling/reason_written_by"] and e(d, "M8-Acts-001")["ruling"].update(reason_written_by=e(d, "M8-Acts-001")["ruling"]["reason_written_by"].replace("K1-01", "K1-02")), "B M8-Acts-001"),
          t("wrong model", lambda p, d: [x.update(new=x["new"].replace("K1 (claude-sonnet-5-5", "K1 (claude-sonnet-5-6")) for x in p["items"] if x["field"] == "ruling/reason_written_by"] and e(d, "M8-Acts-001")["ruling"].update(reason_written_by=e(d, "M8-Acts-001")["ruling"]["reason_written_by"].replace("K1 (claude-sonnet-5-5", "K1 (claude-sonnet-5-6")), "the model is wrong")]
    if not all(ok): sys.exit(2)
sys.exit(1 if bad else 0)
