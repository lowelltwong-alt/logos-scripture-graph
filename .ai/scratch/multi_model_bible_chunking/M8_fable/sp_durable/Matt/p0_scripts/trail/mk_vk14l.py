"""v_k14 twelfth step, P16: an optional --attach file (decision_trail/entry_attachments.v1.json) names, one by one, what no class rule reaches, each with the reader finding behind it:
 attach: an end-review item listed under a passage it does not name (as 'filed under another passage'), or a reader's R178 question added to its questions;
 notes: a change-list item's own sentence added, in brackets, to a blind reader's position that says what the item says not to say.
The words always come from the records (the item's order, the change list's should_stand), never from the file. usage: mk_vk14l.py V_K14K OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('ap.add_argument("--facts");', 'ap.add_argument("--attach", help="P16: decision_trail/entry_attachments.v1.json"); ap.add_argument("--facts");')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("R178 = "))
L[i + 1:i + 1] = ['ATT = J(a.attach) if a.attach else {"attach": [], "notes": []}; QALL = {}  # P16',
 'for f_ in RIF: QALL.update({y["id"]: {**y, "_file": f_} for y in L(B / "fable_end_review" / f_)})',
 'ATQ = lambda d: [q_ for q_, y in R178.items() for z in ATT["attach"] if z["decision"] == d[-3:] and z["item"] == y["id"]]',
 'NOTE = lambda w, d: "".join(" [Change list item %d says: \\"%s\\"]" % (z["item"], next(s_ for s_ in re.split(r"(?<=[.])\\s+", FI[z["item"]]["should_stand"]) if z["contains"] in s_)) for z in ATT["notes"] if z["decision"] == d[-3:] and NAME[w].startswith(z["who"]))']
t = "\n".join(L)
rep('" Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X) + NBR(w, S, a0, b0, d)})', '" Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X) + NBR(w, S, a0, b0, d) + NOTE(w, d)})')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("    ref = {a0, b0}; asks = "))
L[i + 1:i + 1] = ['    asks += [q_ for q_ in ATQ(d) if q_ not in asks]  # P16']
j = next(n for n, l in enumerate(L) if l.startswith("    qo = [(x, w_) for x, w_ in qn.values()"))
L[j:j] = ['    for z in ATT["attach"]:  # P16', '        if z["decision"] == d[-3:] and z["item"] in QALL and not z["item"].startswith("R178-"): x = QALL[z["item"]]; qn.setdefault(x["id"], (x, next((NB[y] for y in x["decision_ids"] if y in NB), "another")))']
k_ = next(n for n, l in enumerate(L) if l.startswith("rec = {"))
L[k_ + 1:k_ + 1] = ['if a.attach: rec["attachments"] = sha(a.attach)  # P16']
t = "\n".join(L); rep('mk_vk14j.py, mk_vk14k.py): P1-P15, P2 widened', 'mk_vk14j.py, mk_vk14k.py, mk_vk14l.py): P1-P16, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
