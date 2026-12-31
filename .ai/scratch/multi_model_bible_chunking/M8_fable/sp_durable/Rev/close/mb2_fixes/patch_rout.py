"""DF-5 of boss ruling rev_merged_close_boss_mb2_a1: the routed-items generator also transcribes the boss ruling's own end-review items."""
import hashlib
t = open("rec/df/rout/gen/gen_routed_items_rev.installed.py", encoding="utf-8", newline="").read()
assert hashlib.sha256(t.encode()).hexdigest().startswith("6a272f1e2082") and "\r" not in t
a = "# the plan's own list of questions, and the sentences in which a reviewed row itself sends a question to the end review; both word for word\n"
b = ('# the Fable boss ruling on the merged close sends its own questions (boss ruling rev_merged_close_boss_mb2_a1, DF-5): each item of its\n'
     '# end_review_items that names no existing item, word for word. That list replaces the first boss ruling\'s (boss_mb_e1), whose items it carries.\n'
     'BR = SP / "Rev/merged_close/boss_mb2_e1/ruling.json"; bb = BR.read_bytes(); nb = 0\n'
     'for k, x in enumerate(json.loads(bb)["end_review_items"], 1):\n'
     '    if x.get("existing_item_id"): continue\n'
     '    nb += 1; y = {"id": "REV-FE-BOSS-%02d" % nb, "book": "Rev", "from": "the Fable boss ruling on the merged close", "ruling": "none: sent to the end review by the boss ruling", "verses": x.get("verses", ""), "verses_from": "the item\'s own words", "source": {"path": "Rev/merged_close/boss_mb2_e1/ruling.json", "sha256": sha(bb), "list": "end_review_items", "position": k}, "what": x["what"], "why": x["why"], "status": "open", "tier": "TRANSCRIBED", "holds": x.get("holds")}\n'
     '    if x.get("carried_from_a1"): y["carried_from"] = "Rev/merged_close/boss_mb_e1/ruling.json, item %s%s" % (x["carried_from_a1"], ", text unchanged" if x.get("text_unchanged") else "")\n'
     '    if x.get("amends_a1_item"): y["amends"] = "Rev/merged_close/boss_mb_e1/ruling.json, item %s" % x["amends_a1_item"]\n'
     '    out.append(y)\n')
c = 'if y["id"].startswith(("REV-FE-ROW", "REV-FE-PLAN", "REV-FE-ORCH")): continue'
d = 'if y["id"].startswith(("REV-FE-ROW", "REV-FE-PLAN", "REV-FE-ORCH", "REV-FE-BOSS")): continue'
assert t.count(a) == 1 and t.count(c) == 1
t = t.replace(a, b + a).replace(c, d); compile(t, "r", "exec")
open("rec/df/rout/gen/gen_routed_items_rev.py", "w", encoding="utf-8", newline="\n").write(t); print("new", hashlib.sha256(t.encode()).hexdigest()[:12])
