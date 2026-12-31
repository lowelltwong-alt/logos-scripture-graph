"""P11: an item of the last batch found by a record reader says so in its `wrong` ("Record reader K3 found ..."); the change list then names a record reader as the one who asked, not "our own check". usage: p_k7.py GEN"""
import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding="utf-8")
old = '    if i.get("source") == "orchestrator" and CR.search(i["wrong"]): return'
new = '    if i.get("source") == "orchestrator" and RK.search(i["wrong"]): return "a record reader (%s)" % RK.search(i["wrong"]).group(0).split()[-1]\n' + old
assert t.count(old) == 1 and "RK = " not in t; t = t.replace(old, new).replace('CR = re.compile(r"[Cc]onfirm reader C\\d")', 'RK = re.compile(r"[Rr]ecord reader K\\d")\nCR = re.compile(r"[Cc]onfirm reader C\\d")', 1)
assert "RK = re.compile" in t; p.write_bytes(t.encode("utf-8")); print("patched P11")
