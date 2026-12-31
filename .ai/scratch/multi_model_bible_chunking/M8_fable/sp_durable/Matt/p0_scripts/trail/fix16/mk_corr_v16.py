"""corrections.v16.json: the new words are taken by script from the record readers' own findings (their fixes, old and new), never typed. For each spec row the finding's old text must stand exactly once in the
story file's field; the sentence that holds it becomes "new", and any sentence the fix adds goes to "then" with the sources the spec gives. own_words rows are findings of kind false, applied with nothing else changed.
usage: mk_corr_v16.py SPEC.json STORIES_DIR OUT.json RECORD_CHECK.json...   (OUT create-only)"""
import json, re, sys
from pathlib import Path
SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]  # noqa: E731
FIN = {}
def walk(o, src):
    if isinstance(o, dict):
        if {"id", "decision_id", "kind", "fixes"} <= set(o): assert o["id"] not in FIN, o["id"]; FIN[o["id"]] = (o, src)
        for v in o.values(): walk(v, src)
    elif isinstance(o, list):
        for v in o: walk(v, src)
for p in sys.argv[4:]: walk(json.load(open(p, encoding="utf-8")), "decision_trail/readers/%s/%s" % (Path(p).parent.name, Path(p).name))
M = {k[-3:]: v for b in sorted(Path(sys.argv[2]).glob("b[0-9][0-9].json")) for k, v in json.load(open(b, encoding="utf-8")).items()}
WHERE = {"reason": "ruling/reason"}; out = []
for r in json.load(open(sys.argv[1], encoding="utf-8")):
    if "after_last" in r:
        out.append({"decision": r["decision"], "field": r["field"], "after_last": True, "new": r["after_last"], "sources": r["sources"], "reason": r["why"], "finding": r["finding"]}); continue
    f, src = FIN[r["finding"]]; d, fld = f["decision_id"][-3:], r["field"]; assert f["where"] == WHERE.get(fld, fld), (r["finding"], f["where"])
    assert bool(r.get("own_words")) == (f["kind"] == "false"), r["finding"]
    ss, sc, group = SPL(M[d][fld]), M[d]["sources"][fld], []
    ts = list(r.get("then_sources") or [])
    fixes, note = [dict(p) for p in f["fixes"]], "its own words"
    if "word_changed" in r:
        w0, w1 = r["word_changed"]; assert sum(p["new"].count(w0) for p in fixes) == 1; note = "its own words, with \"%s\" for \"%s\"" % (w1, w0)
        for p in fixes: p["new"] = p["new"].replace(w0, w1)
    for p in fixes:
        hit = [i for i, s in enumerate(ss) if p["old"] in s]; assert len(hit) == 1 and M[d][fld].count(p["old"]) == 1, (r["finding"], p["old"], hit)
        i = hit[0]; new = SPL(ss[i].replace(p["old"], p["new"])); c = {"decision": d, "field": fld, "old": ss[i], "new": new[0], "sources": r.get("sources") or sc[i], "reason": r["why"], "finding": "%s (%s), %s" % (r["finding"], src, note)}
        if len(new) > 1: c["then"] = [{"new": x, "sources": ts.pop(0)} for x in new[1:]]
        if r.get("own_words"): c["own_words"] = True
        out.append(c)
    assert not ts, (r["finding"], "sources left over")
assert len({(x["decision"], x["field"], x.get("old", x["new"])) for x in out}) == len(out)
rec = {"schema": "m8_story_corrections.v1", "why": "Faults that record readers K70 to K73 found when they read the record in its present form. The words are those readers' own, taken by script from their findings, except the row marked after_last, which is ours. A row marked own_words is a false statement put right with one reader's own text and nothing else changed in the entry (R208). \"then\" holds a sentence the fix adds after the corrected one.", "corrections": out}
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(rec, ensure_ascii=False, indent=1) + "\n"); print("ok", len(out), [(c["decision"], c["field"], 1 + len(c.get("then", []))) for c in out])
