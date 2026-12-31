"""Second script for one kind of text in Matthew's decision record (R205: a value that stands on a rule must be recomputed by a different script).
Where the fix pass changed a writer's words, the writer's position ends with "[The fix pass later changed the writer's words in this row: change list items ...]".
This script works those numbers out again from the joined change list and the reviewed rows the position itself quotes
(it opens "divided here: 13:51-13:53 | 13:54-13:58."; the crosswalk gives the reviewed row of each such run of verses),
without the record's generator, and compares them for every entry.
usage, from SP: change_list_tails.py DISPUTES.json JOINED_FIX_LIST.json CROSSWALK.json OUT.json   (OUT is create-only)"""
import hashlib, json, re, sys
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
WORDS = ("boundary_rationale", "strongest_rejected_alternative", "device_notes")
TAIL = re.compile(r"\[The fix pass later changed the writer's words in this row: change list (item|items) ([0-9, ]+)\.\]$")
def load(p):
    b = open(p, "rb").read(); assert b"\r" not in b, p
    return json.loads(b.decode("utf-8")), hashlib.sha256(b).hexdigest()
rec, h_rec = load(sys.argv[1]); lst, h_lst = load(sys.argv[2]); cw, h_cw = load(sys.argv[3])
row_at = {r["reviewed_verses"].replace("Matt.", ""): r["reviewed_decision_id"] for r in cw["rows"]}; assert len(row_at) == len(cw["rows"])
def quoted(e):
    m = re.match(r"divided here: ([0-9:| -]+)\. ", e["positions"][0]["view"]); assert m, e["decision_id"]
    out = set()
    for s in m.group(1).split(" | "):
        a, _, b = s.partition("-"); b = b or a; b = b if ":" in b else a.split(":")[0] + ":" + b
        out.add(row_at[a.replace(":", ".") + "-" + b.replace(":", ".")])
    return out
by_row = {}
for it in lst["items"]:
    if any(f in WORDS for f in it.get("fields") or []):
        for r in it["rows"]: by_row.setdefault(r, set()).add(it["n"])
held, none, bad = [], 0, []
for e in rec["entries"]:
    said = []
    for i, p in enumerate(e["positions"]):
        for k, v in p.items():
            if isinstance(v, str) and "later changed the writer's words" in v:
                m = TAIL.search(v); said.append((i, k, m))
    want = sorted({n for r in quoted(e) for n in by_row.get(r, ())})
    if not said:
        none += 1
        if want: bad.append({"decision_id": e["decision_id"], "record": None, "change_list": want})
        continue
    for i, k, m in said:
        got = [int(x) for x in m.group(2).split(",")] if m else None
        ok = got == want and i == 0 and k == "evidence" and (m.group(1) == "items") == (len(want) > 1)
        (held if ok else bad).append({"decision_id": e["decision_id"], "field": f"positions/{i}/{k}", "record": got, "change_list": want})
out = {"schema": "matt_change_list_tails.v1", "disputes_sha256": h_rec, "fix_list_sha256": h_lst, "crosswalk_sha256": h_cw, "entries": len(rec["entries"]), "with_the_sentence": len(held) + sum(1 for b in bad if b["record"]), "without_it_and_rightly": none - sum(1 for b in bad if b["record"] is None and b["change_list"]), "agree": len(held), "disagree": len(bad), "disagreements": bad, "each": held}
with open(sys.argv[4], "xb") as f: f.write((json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print({k: out[k] for k in ("entries", "with_the_sentence", "without_it_and_rightly", "agree", "disagree")}); print(bad[:4]); sys.exit(1 if bad else 0)
