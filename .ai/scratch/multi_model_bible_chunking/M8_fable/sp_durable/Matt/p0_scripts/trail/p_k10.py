"""P13: a change item belongs to an entry only if the entry is among the item's own rows or its fix-log rows (boundary items as before). P14: in hits(), a colon after a reference ends it unless a digit follows (RF's "4:1-4:11: one purpose clause").
usage: p_k10.py GEN_IN GEN_OUT (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:60]); t = t.replace(old, new)
rep('its = [i for i in FI.values() if set(i["rows"]) & set(S + [d]) and (i["n"] != div.get(d) or i["kind"] == "boundary")]',
    'its = [i for i in FI.values() if set(i["rows"]) & set(S + [d]) and (i["n"] != div.get(d) or i["kind"] == "boundary") and (i["kind"] == "boundary" or d in i["rows"] or d in (FL[i["n"]].get("rows") or {}))]')
rep(r'''re.finditer(r"(?<![\d:])(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?(?![\d:])", t)''', r'''re.finditer(r"(?<![\d:])(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?(?!\d|:\d)", t)''')
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
