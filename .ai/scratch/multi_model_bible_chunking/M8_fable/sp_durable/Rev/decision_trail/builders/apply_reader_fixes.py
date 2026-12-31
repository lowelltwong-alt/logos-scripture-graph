"""apply_reader_fixes.py DISPUTES_IN OUT REPORT...: put each record reader's replacement words into the entries, word for word.
A fix {old, new} in field `where` (story, rival, positions, still_open, outcome, listed_because, ruling/by, ruling/reason, would_change_it, ...) of the
entry that holds the finding's decision: old is replaced once by new; an empty old appends new to the field. Refuses an old that does not stand
there, and reports every fix it applied. Nothing is reworded here: the words are the reader's."""
import json, sys
from pathlib import Path
D = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); E = D["entries"]; log, bad, rowfix = [], [], []
def ent(u, span): return next((e for e in E if e.get("decision_id") == u or span in e.get("spans", [])), None)
def strings(e, where):
    """(container, key) pairs for every string the field holds"""
    k = where.split("/"); v = e
    for x in k[:-1]: v = v.get(x, {})
    last = k[-1]; t = v.get(last)
    if isinstance(t, str): return [(v, last)]
    if isinstance(t, list): return [(t, i) for i, y in enumerate(t) if isinstance(y, str)] + [(y, kk) for y in t if isinstance(y, dict) for kk, z in y.items() if isinstance(z, str)]
    return []
for rp in sys.argv[3:]:
    R = json.loads(Path(rp).read_text(encoding="utf-8")); span = {x["decision_id"]: x.get("span") for x in R.get("records", []) + R.get("grades", [])}
    for f in R["findings"]:
        e = ent(f["decision_id"], span.get(f["decision_id"]))
        if e is None: bad.append("%s: no entry for %s" % (f["id"], f["decision_id"])); continue
        if f["where"] == "reasons": rowfix.append(f["id"]); continue   # a fix to the passage's own reasons is a fix to the rows, not to the entry: listed apart, never applied here
        for fx in f["fixes"]:
            old, new = fx["old"], fx["new"]
            pos = [q for q in e.get("positions", []) if isinstance(q, dict) and old in "%s (evidence: %s)" % (q.get("view", ""), q.get("evidence", ""))]
            if f["where"].startswith("positions") and pos and not any(old in q.get("view", "") for q in e.get("positions", [])):
                q = pos[0]; suf = " (evidence: %s)" % q.get("evidence", ""); s2 = (q["view"] + suf).replace(old, new, 1)   # the papers print a position as 'view (evidence: path)'
                if not s2.endswith(suf): bad.append("%s: the fix changes a position's evidence path" % f["id"]); continue
                q["view"] = s2[:-len(suf)]; log.append((f["id"], f["where"], "replaced")); continue
            if not old.strip():
                S = strings(e, f["where"])
                if not S: bad.append("%s: field %s holds no text" % (f["id"], f["where"])); continue
                c, k = S[0] if f["where"] != "listed_because" else (None, None)
                if f["where"] == "listed_because": e["listed_because"].append(new)
                else: c[k] = (c[k].rstrip() + " " + new).strip()
                log.append((f["id"], f["where"], "added")); continue
            hit = [(c, k) for c, k in strings(e, f["where"]) if old in c[k]]
            if not hit: hit = [(c, k) for w in ("story", "rival", "still_open", "outcome", "would_change_it", "positions", "ruling/reason", "ruling/by", "ruling/decision", "listed_because", "escalation", "before_after", "title") for c, k in strings(e, w) if old in c[k]]
            if not hit: bad.append("%s: old not found in %s of %s: %s" % (f["id"], f["where"], f["decision_id"], old[:80])); continue
            c, k = hit[0]; c[k] = c[k].replace(old, new, 1); log.append((f["id"], f["where"], "replaced"))
if bad: print("REFUSED %d:\n" % len(bad) + "\n".join(bad[:30])); sys.exit(1)
Path(sys.argv[2]).write_text(json.dumps(D, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n"); print("fixes to the rows, not applied here:", rowfix); print("applied", len(log), "fixes:", sorted({(w, a) for _, w, a in log}))
