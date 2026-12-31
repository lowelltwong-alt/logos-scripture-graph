from pathlib import Path
p = Path("kit10/join_sittings.py"); t = p.read_text(encoding="utf-8")
def one(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
one("PACKET_TODO,ROWS_FILE,OWN_FIRST,ANSWER[,ANSWER...]; ROWS_FILE is the rows the packet was made from.", "PACKET_TODO,ROWS_FILE,LIST,OWN_FIRST,ANSWER[,ANSWER...]; ROWS_FILE and LIST are the ones the packet was made from.")
one("todo, rf, own, *ans = spec", "todo, rf, lf, own, *ans = spec")
one('    if T["rows_sha256"] != sha(rf): E.append("sitting %d: its packet was made from other rows" % s); continue\n', '    if T["rows_sha256"] != sha(rf) or T["fix_list_sha256"] != sha(lf): E.append("sitting %d: its packet was made from other rows or another list" % s); continue\n')
one('; ID = {json.dumps([i["rows"], i["wrong"], i["evidence"], i["should_stand"]], ensure_ascii=False): i["n"] for i in lst["items"]}\n', '; LI, FI = ({i["n"]: [i["rows"], i["kind"], i["wrong"], i["evidence"], i["should_stand"], i.get("new_rows")] for i in q["items"]} for q in (j(lf), lst))\n')
one('        for n in p["items"]: item_by[n] = {"sitting": s, "part": p["part"]}\n', '        for n in p["items"]:\n            item_by[n] = {"sitting": s, "part": p["part"]}\n            if LI[n] != FI.get(n): E.append("item %s was worded otherwise when sitting %d answered it" % (n, s))\n')
p.write_bytes(t.encode("utf-8"))
