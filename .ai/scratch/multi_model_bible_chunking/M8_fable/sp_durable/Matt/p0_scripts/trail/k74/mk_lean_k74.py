"""build_lean_launch.v8.py from v7: K74 alone, with its own plan, and the two end-review lists filed since (addendum_7 and addendum_8) among the inputs. usage: mk_lean_k74.py V7 OUT (create-only)"""
import sys
s = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
r('"""v7 (mk_lean_k71.py):', '"""v8 (mk_lean_k74.py): K74, five decisions read again after the corrections v16 (034, 070, 099, 138, 164); every end-review list. v7 (mk_lean_k71.py):')
r('choices=["K71", "K72", "K73"]', 'choices=["K74"]')
a = '("Matt/fable_end_review/routed_items.addendum_6.jsonl", "sent on, list 7"),'
r(a, a + ' ("Matt/fable_end_review/routed_items.addendum_7.jsonl", "sent on, list 8"), ("Matt/fable_end_review/routed_items.addendum_8.jsonl", "sent on, list 9"),')
open(sys.argv[2], "x", encoding="utf-8", newline="").write(s); print("ok")
