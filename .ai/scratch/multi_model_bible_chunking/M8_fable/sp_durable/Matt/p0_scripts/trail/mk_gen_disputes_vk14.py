"""gen_disputes.v_k14.py from v_k13 (the after-lanes batch, the orchestrating session's rulings 2026-12-22). Each change is an exact replacement that must stand once.
 P1 the writer's position gives its whole strongest_rejected_alternative and boundary_rationale (was: first 2 and 3 sentences; 'For it: ...' and bare 'Back edge' cuts).
 P2 the confirm readers' recorded doubts at or inside the passage join their own first marks (they were never read).
 P3 a confirm reader that marked the passage before it saw our rows gets a position even when it was not given the passage to check after (it was dropped).
 P4 where the plan or our files had shown a confirm reader a break of this passage beforehand, its 'Before it saw any of our rows' says so (shown_before.v3.json).
 P5 every routed_items file is read and recorded (v1 first, then the addenda); the R178 items (addendum 3) are left out of the escalation text, which already quotes those questions as 'X asked: ...'.
 P6 where the fix pass later changed the writer's rival or rationale, the writer's evidence says which change list items did.
usage: mk_gen_disputes_vk14.py V_K13 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('"""v_k13 (mk_gen_disputes_vk13.py): story_by keeps the writer\'s whole line.', '"""v_k14 (mk_gen_disputes_vk14.py): P1-P6, see that script. v_k13: story_by keeps the writer\'s whole line.')
rep('sent(before[s]["strongest_rejected_alternative"], 2)', 'before[s]["strongest_rejected_alternative"]')                                   # P1
rep('"evidence": " || ".join(sent(before[s]["boundary_rationale"], 3) for s in S)})', '"evidence": " || ".join(before[s]["boundary_rationale"] for s in S) + LATER(S)})')  # P1 + P6
rep('for p_, g_ in CE for s_ in g_["starts"] if k(a0) < k(s_["at"]) <= k(b0)]; said_c =',
    'for p_, g_ in CE for s_ in g_["starts"] if k(a0) < k(s_["at"]) <= k(b0)] + [(p_.as_posix(), "%s: it noted a doubt there: %s" % (q_["at"], q_["why"])) for p_, g_ in CE for q_ in g_.get("doubts") or [] if k(a0) <= k(q_["at"]) <= k(b0) or q_["at"] == nxt[d]]; said_c =')  # P2
rep('"view": "Before it saw any of our rows: %s. After it read the row: %s." % (o.join(', '"view": "Before it saw any of our rows%s: %s. After it read the row: %s." % (SHQ, o.join(')  # P4
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith('    if said_c: P.append({"who": "the confirm reader (claude-sonnet-5-5)"'))
L[i:i] = ['    SHL = ["%sthe break at %s, by %s" % (tag("x/%s/y" % w_), s_, ", ".join(WAY.get(v_, v_) for v_ in vv)) for w_ in WH for s_, vv in sorted(SHOWN.get("the confirm reader of %s" % w_, {}).items()) if k(a0) <= k(s_.split("/")[1]) <= k(b0) or s_.split("/")[1] == nxt[d]]; SHQ = " (it had, though, been shown %s beforehand)" % "; ".join(SHL) if SHL else ""  # P4']
L[i + 2:i + 2] = ['    if own_c and not said_c: P.append({"who": "the confirm reader (claude-sonnet-5-5)", "view": "Before it saw any of our rows%s: %s. It was not given this passage to check after it read our rows." % (SHQ, o.join(tag(p) + z for p, z in own_c)), "evidence": " || ".join("%s%s: %s" % (tag(p), x["at"], x["why"]) for p, x in edge_c) or "it wrote no note"})  # P3',
                  '    CPOS = 1 if (said_c or own_c) else 0']
t = "\n".join(L)
assert t.count("len(P) - bool(said_c)") == 3; t = t.replace("len(P) - bool(said_c)", "len(P) - CPOS")                                                  # P3
rep('"text": " || ".join(tag(p) + z for p, z in own_c)}', '"text": " || ".join(tag(p) + z for p, z in own_c), **({"shown_beforehand": SHL} if SHL else {})}')  # P4
rep('Q = [x for p in ("routed_items.v1.jsonl", "routed_items.addendum_1.jsonl", "routed_items.addendum_2.jsonl") for x in [{**y, "_file": p} for y in L(B / "fable_end_review" / p)]]',
    'Q = [x for p in RIF for x in [{**y, "_file": p} for y in L(B / "fable_end_review" / p)] if not str(x.get("id", "")).startswith("R178-")]')  # P5
rep('"end_review_items": [sha(B / "fable_end_review" / p) for p in ("routed_items.v1.jsonl", "routed_items.addendum_1.jsonl", "routed_items.addendum_2.jsonl")]', '"end_review_items": [sha(B / "fable_end_review" / p) for p in RIF]')  # P5
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("FL, FI = "))
L[i:i] = ['RIF = ["routed_items.v1.jsonl"] + sorted(q.name for q in (B / "fable_end_review").glob("routed_items.addendum_*.jsonl") if ".pre_" not in q.name)  # P5',
          'WAY = {"list": "a range in the brief\'s list of packets", "context": "the context marks of a text file it was given", "ends": "where a text file or passage it was given began or ended", "opened": "a range in something of ours it had opened", "named": "the brief, which named the verse", "plan": "the plan\'s section on the witnesses, which named the verse"}  # P4']
j = next(n for n, l in enumerate(L) if l.startswith("for d in sorted(want"))
L[j:j] = ['LATER = lambda S_: (lambda ns: " [The fix pass later changed the writer\'s words in this row: change list item%s %s.]" % ("s" if len(ns) > 1 else "", ", ".join(map(str, ns))) if ns else "")(sorted(i_["n"] for i_ in FI.values() if set(i_["rows"]) & set(S_) and set(i_.get("fields") or []) & {"boundary_rationale", "strongest_rejected_alternative"}))  # P6']
t = "\n".join(L); Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
