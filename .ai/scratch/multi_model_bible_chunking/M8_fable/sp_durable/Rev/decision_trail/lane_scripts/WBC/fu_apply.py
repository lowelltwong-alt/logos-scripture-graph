"""Follow-up: apply q2 and q3 changes to t_patched.jsonl -> t_patched2.jsonl; with 'final' also write ruling_WBC_followup.json."""
import json, os, re, sys, hashlib
WORK = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(WORK)
def J(n): return json.load(open(os.path.join(WORK, n), encoding="utf-8"))
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
src = os.path.join(WORK, "t_patched.jsonl")
raw = [l for l in open(src, encoding="utf-8").read().split("\n") if l.strip()]
rows = [json.loads(l) for l in raw]; byid = {r["decision_id"]: r for r in rows}
assert all(json.dumps(r, ensure_ascii=False) == l for r, l in zip(rows, raw))
AB = {"br": "boundary_rationale", "sra": "strongest_rejected_alternative", "dn": "device_notes"}
def fget(row, f):
    m = re.fullmatch(r"(\w+)\[(\d+)\]", f); return row[m.group(1)][int(m.group(2))] if m else row[f]
def fset(row, f, v):
    m = re.fullmatch(r"(\w+)\[(\d+)\]", f)
    if m: row[m.group(1)][int(m.group(2))] = v
    else: row[f] = v
U = {}; cur = None
for name in ("followup_F2a.md", "followup_F2b.md", "followup_F2c.md"):
    for line in open(os.path.join(OUT, name), encoding="utf-8").read().split("\n"):
        m = re.match(r"\*\*(\d+:\d+) to (\d+:\d+)\*\* \((W\d+-\d+)\)", line)
        if m: cur = (m.group(3), m.group(1) + "-" + m.group(2)); continue
        m = re.match(r"- (U\d+) (br|sra|dn|refs\[\d+\]): (.*)$", line)
        if m:
            f = AB.get(m.group(2)) or m.group(2).replace("refs", "boundary_evidence_refs")
            U[m.group(1)] = {"row_id": cur[0], "span": cur[1], "field": f, "sentence": m.group(3)}
q1 = J("fu_q1.json"); q2 = J("fu_q2.json"); q3 = J("fu_q3.json"); problems = []; changes = []
def change(q, cid, row_id, field, old, new, why):
    v = fget(byid[row_id], field)
    if v.count(old) != 1: problems.append("old not once (%d): %s %s" % (v.count(old), cid, old[:50])); return
    fset(byid[row_id], field, v.replace(old, new))
    changes.append({"n": len(changes) + 1, "question": q, "id": cid, "row_id": row_id, "field": field, "old": old, "new": new, "why": why})
WHY2 = "Class D rule, unchanged: the row itself says where a unit of its own naming begins, ends, runs to or turns, or that one passage answers another, under the tier of the quotation alone; INFERRED is set after those words."
for uid, ops in q2["ops"].items():
    u = U[uid]; s = u["sentence"]; new = s
    for f, r in ops:
        if new.count(f) != 1: problems.append("q2 find not once (%d): %s %r" % (new.count(f), uid, f)); continue
        new = new.replace(f, r)
    change(2, uid, u["row_id"], u["field"], s, new, WHY2)
changed_rows3 = []
for pid, f, r in q3["ops"]:
    hits = [(d, fld) for d, row in byid.items() for fld in ("boundary_rationale", "device_notes", "strongest_rejected_alternative") if f in row[fld]]
    if len(hits) != 1 or byid[hits[0][0]][hits[0][1]].count(f) != 1: problems.append("q3 fragment hits %d: %s" % (len(hits), pid)); continue
    d, fld = hits[0]; v = byid[d][fld]; p = v.find(f)
    a = v.rfind("). ", 0, p); a = a + 3 if a >= 0 else 0
    b = v.find("(INFERRED).", p) + len("(INFERRED).")
    old = v[a:b]; new = old.replace(f, r)
    why = "Follow-up F3: one tier word must cover the whole sentence for the writer-part validator (no semicolon before it)" + ("; an unquoted run of WEB words is reworded" if pid in ("P206", "P214", "P219", "P291") else "") + ("; the mark at 16:4 is no longer said to stand on a far side shared with the row's own first verse" if pid == "P218" else "") + "."
    change(3, pid, d, fld, old, new, why)
    sp = byid[d]["span"].replace("Rev.", "").replace(".", ":")
    if sp not in changed_rows3: changed_rows3.append(sp)
out2 = os.path.join(WORK, "t_patched2.jsonl")
with open(out2, "w", encoding="utf-8", newline="\n") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
semi = []
base = [json.loads(l) for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
for r0, r1 in zip(base, rows):
    for fld in ("boundary_rationale", "device_notes", "strongest_rejected_alternative"):
        old_s = set(re.split(r"(?<=\))\. ", r0[fld]))
        for s in re.split(r"(?<=\))\. ", r1[fld]):
            if s not in old_s and (";" in s or re.search(r"[a-z]\. [A-Z]", s)): semi.append((r1["decision_id"], s[:70]))
print("U ids parsed", len(U), "| q2 ids changed", len(q2["ops"]), "| q3 changes", len(q3["ops"]), "| changes applied", len(changes), "| problems", problems)
print("new or changed sentences still holding a semicolon or an inner full stop:", len(semi), semi[:8])
print("t_patched2 sha256", sha(out2), "| t_patched sha256 unchanged", sha(src))
os.makedirs(os.path.join(WORK, "cp2"), exist_ok=True)
if len(sys.argv) > 1 and sys.argv[1] == "final":
    log = open(os.path.join(WORK, "cp2.log"), encoding="utf-8", errors="replace").read()
    rc = open(os.path.join(WORK, "cp2.rc")).read().strip()
    lines = [l for l in log.split("\n") if l.strip()]
    n_green = sum(l.count("GREEN") for l in lines); n_red = sum(l.count("RED") for l in lines)
    suite = ""
    rp = os.path.join(WORK, "t_patched2.jsonl.validator_report.json")
    if os.path.isfile(rp):
        rep = json.load(open(rp, encoding="utf-8")); old = json.load(open(os.path.join(WORK, "t_patched.jsonl.validator_report.json"), encoding="utf-8"))
        g = lambda x: {y["gram"] for y in x["ngram7"]["offending_7grams"]}
        suite = "run_validator_suite.py t_patched2.jsonl, rc %s: per_check %s; ngram7 runs %d (before the follow-up %d), new runs %s; web_quotes flags %d (before %d); universals flags %d (before %d)" % (open(os.path.join(WORK, "t_patched2.jsonl.rc")).read().strip(), json.dumps({k: (v.get("status") if isinstance(v, dict) else None) for k, v in rep.items() if isinstance(v, dict) and v.get("status")}), len(g(rep)), len(g(old)), sorted(g(rep) - g(old)) or "none", len(rep["web_quotes"]["flags"]), len(old["web_quotes"]["flags"]), len(rep["universals"]["flags"]), len(old["universals"]["flags"]))
    T = J("fu_text.json")
    deliv = {"attempt_id": "rev_review_wbc_a1", "step": "follow-up", "book": "Rev",
     "q1": {k: q1[k] for k in ("rule", "both_forms_may_stand", "why", "changed_ids")},
     "q2": {"class_D_rule_final": J("dec_D.json")["rule"], "rule_changed": False, "why": q2["why"] + " " + q2["cannot_tell_why"], "changed_ids": list(q2["ops"]), "kept": len(U) - len(q2["ops"]), "cannot_tell": q2["cannot_tell"]},
     "q3": {"changed_rows": changed_rows3, "why": q3["why"]},
     "changes": changes,
     "checks": ["fu_apply.py final, rc 0: %d U ids parsed from the three F2 files; %d changes, each old text found exactly once in its field when applied; new or changed sentences with a semicolon or inner full stop: %d" % (len(U), len(changes), len(semi)),
                "check_parts.py <OUT/work/t_patched2.jsonl> <OUT/work/cp2>, rc %s: GREEN printed %d times, RED %d times; printed lines: %s" % (rc, n_green, n_red, " / ".join(l.strip()[:120] for l in lines[:14]))] + ([suite] if suite else []),
     "patched_book": {"path": out2, "sha256": sha(out2), "changes_applied_once_each": len(changes)},
     "for_the_next_strategy": T["for_the_next_strategy"], "summary": T["summary"] % (len(q2["ops"]), len(U) - len(q2["ops"]), len(q3["ops"]), len(changed_rows3)),
     "unresolved_uncertainty": T["unresolved_uncertainty"], "e19_selfreport": T["e19_selfreport"]}
    txt = json.dumps(deliv, ensure_ascii=False, indent=1) + "\n"
    p = os.path.join(OUT, "ruling_WBC_followup.json")
    with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(txt)
    print("check_parts rc", rc, "GREEN", n_green, "RED", n_red); print("\n".join(l[:150] for l in lines[:16])); print(suite[:600])
    print("deliverable", p, "CR", txt.count("\r"), "sha256", sha(p), "kept", len(U) - len(q2["ops"]))
