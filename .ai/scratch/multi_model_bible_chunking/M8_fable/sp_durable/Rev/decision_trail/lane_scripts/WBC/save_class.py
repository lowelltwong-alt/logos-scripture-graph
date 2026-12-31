"""Validate one class decisions file against the draft book and class ids; append the unit; write the cursor.
usage: save_class.py dec_X.json NEXT_CURSOR
A decisions file: {"class":"L", "rule":..., "why":..., "tested_on":[...], "what_would_change_it":...,
 "edits":{id:{"ops":[[find,repl],...],"why":...}}, "tier_to":{id:TIER}, "swap_sides":[ids],
 "end_review":{id:why}}   every other id of the class is kept."""
import json, os, re, sys, hashlib, collections
WORK = os.path.dirname(os.path.abspath(__file__))
def load():
    rows = {}
    for l in open(os.path.join(WORK, "draft_book.jsonl"), encoding="utf-8").read().splitlines():
        if l.strip():
            r = json.loads(l); rows[r["decision_id"]] = r
    ci = json.load(open(os.path.join(WORK, "class_ids.v1.json"), encoding="utf-8"))
    return rows, ci
def field_value(row, field):
    m = re.fullmatch(r"(\w+)\[(\d+)\]", field)
    if m: return row[m.group(1)][int(m.group(2))]
    return row[field]
def apply_ops(sentence, ops):
    s = sentence
    for find, repl in ops:
        if s.count(find) != 1:
            raise SystemExit("op find not exactly once: %r in %r" % (find, sentence[:80]))
        s = s.replace(find, repl)
    return s
TIERS = ["MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE"]
def main():
    dec = json.load(open(os.path.join(WORK, sys.argv[1]), encoding="utf-8"))
    nxt = sys.argv[2]
    rows, ci = load()
    classes = dec["class"] if isinstance(dec["class"], list) else [dec["class"]]
    ids = [i for i in ci if i[0] in classes]
    cnt = collections.Counter(i[0] for i in ci)
    edits = dec.get("edits", {}); tier_to = dec.get("tier_to", {}); swap = dec.get("swap_sides", []); er = dec.get("end_review", {})
    swap_exact = []
    for i, e in dec.get("swap_edits", {}).items():
        c = ci[i]; val = field_value(rows[c["row_id"]], c["field"])
        if val.count(c["sentence"]) != 1: raise SystemExit("sentence not once in field: " + i)
        swap_exact.append({"id": i, "row_id": c["row_id"], "verses": c["verses"], "field": c["field"], "old": e["ops"][0][0], "new": e["ops"][0][1], "sentence_new": apply_ops(c["sentence"], e["ops"])})
        swap = swap + [i]
    dec["_swap_exact"] = swap_exact
    for group in (edits, tier_to, swap, er):
        for i in group:
            if i not in ci or i[0] not in classes: raise SystemExit("unknown id " + i)
    allc = list(edits) + list(tier_to) + list(swap) + list(er)
    dup = [i for i, n in collections.Counter(allc).items() if n > 1]
    if dup: raise SystemExit("id in two lists: %s" % dup)
    out_rw = []
    for i, e in edits.items():
        c = ci[i]; val = field_value(rows[c["row_id"]], c["field"])
        if val.count(c["sentence"]) != 1: raise SystemExit("sentence not once in field: " + i)
        new = apply_ops(c["sentence"], e["ops"])
        why = e.get("why")
        if not why:
            m = re.match(r"^(\S+) \[([^\]]+)\]", c["sentence"])
            ref = m.group(1) if m else ""; tag = m.group(2) if m else ""
            tiers_in = [t2 for t2 in TIERS if t2 in c["sentence"]]
            phrase = e.get("phrase") or e["ops"][0][0].strip(" ,")
            why = dec["why_template"].format(verses=c["verses"], ref=ref, tag=tag, phrase=phrase, tier=" and ".join(tiers_in), field=c["field"])
        out_rw.append({"id": i, "row_id": c["row_id"], "verses": c["verses"], "field": c["field"], "old": c["sentence"], "new": new, "why": why})
    for i, t in tier_to.items():
        c = ci[i]
        found = [t2 for t2 in TIERS if t2 in c["sentence"]]
        n = sum(c["sentence"].count(t2) for t2 in TIERS)
        if n != 1: raise SystemExit("tier_to on a sentence with %d tier words: %s %s" % (n, i, found))
    keep = [i for i in ids if i not in set(allc)]
    unit = {"schema": "m8_review_delta.v1", "reviewer_id": "rev_review_wbc_a1", "execution_id": "rev_review_wbc_a1#e1",
            "accepted": False, "status": "partial", "unit": "class " + "+".join(classes),
            "input_identities": json.load(open(os.path.join(WORK, "pins_matched.json"), encoding="utf-8")),
            "decisions_file": sys.argv[1], "decisions_sha256": hashlib.sha256(open(os.path.join(WORK, sys.argv[1]), "rb").read()).hexdigest(),
            "counts": {"ids": len(ids), "keep": len(keep), "tier_to": len(tier_to), "swap_sides": len(swap), "rewrite": len(out_rw), "end_review": len(er)},
            "rule": dec.get("rule"), "why": dec.get("why"), "rewrite": out_rw, "tier_to": tier_to, "swap_sides": swap, "end_review": er, "keep": keep,
            "next_cursor": nxt, "pending_checks": dec.get("pending_checks", [])}
    with open(os.path.join(WORK, "items.jsonl"), "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(unit, ensure_ascii=False) + "\n")
    saved = sum(1 for _ in open(os.path.join(WORK, "items.jsonl"), encoding="utf-8"))
    open(os.path.join(WORK, "cursor.json"), "w", encoding="utf-8", newline="\n").write(json.dumps({"next": nxt, "saved": saved}))
    print("class", classes, "ids by prefix", dict(cnt), "this unit", unit["counts"], "saved units", saved, "next", nxt)
main()
