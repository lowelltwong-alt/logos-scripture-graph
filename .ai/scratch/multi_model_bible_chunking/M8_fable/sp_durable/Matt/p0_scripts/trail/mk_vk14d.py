"""v_k14 fourth step, P9: each reader's question in the escalation carries its R178 id (fable_end_review/routed_items.addendum_3.jsonl, the reader's words byte for byte), and a question filed under other passages says so and stands in a sentence of its own
("Sent on to the end review under another passage, but naming a verse, an edge or the row of this one: ..."). Readers K9, K10, K11, K51, K55 and K69 found such questions listed with no sign that they belong to a neighbour (033, 043, 047, 062, 064, 102, 113).
Every listed question must match one R178 item, or the run stops. usage: mk_vk14d.py V_K14C OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('    if asks or own: ES.append("Sent on to the end review. " + " ".join(asks + own))',
    '    for q_ in asks:\n        if q_ not in R178: raise SystemExit("P9: %s lists a question that no R178 item carries: %s" % (d, q_[:90]))\n'
    '    fq = lambda q_: q_.replace(" asked: ", " asked (%s%s): " % (R178[q_]["id"], "" if d in R178[q_]["decision_ids"] else ", filed under " + ", ".join(R178[q_]["decision_ids"])), 1); a_in = [fq(q_) for q_ in asks if d in R178[q_]["decision_ids"]]; a_out = [fq(q_) for q_ in asks if d not in R178[q_]["decision_ids"]]  # P9\n'
    '    if a_in or own: ES.append("Sent on to the end review. " + " ".join(a_in + own))\n'
    '    if a_out: ES.append("Sent on to the end review under another passage, but naming a verse, an edge or the row of this one: " + " ".join(a_out))')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("RIF = "))
L[i + 1:i + 1] = ['R178 = {"%s asked: %s" % ({"RS": "Sonnet", "RF": "Fable"}[y["id"].split("-")[1]], y["order"]): y for y in L(B / "fable_end_review" / "routed_items.addendum_3.jsonl")}  # P9']
t = "\n".join(L); rep('"""v_k14 (mk_gen_disputes_vk14.py, mk_vk14b.py): P1-P8, see those scripts.', '"""v_k14 (mk_gen_disputes_vk14.py, mk_vk14b.py, mk_vk14c.py, mk_vk14d.py): P1-P9, see those scripts.')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
