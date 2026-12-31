"""mk_fc_s4.v3.py from mk_fc_s4.v2.py: an E item's 'who' is read by pattern from its packets.v1 text (some were cut and are not whole JSON); the installed position is shown whole. usage: fix_s4e.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
old = '''old = json.loads(x["now"]); new = next(p for p in E[d]["positions"] if p.get("who") == old.get("who")); now = json.dumps(new, ensure_ascii=False)
        if new != old: note += "; the part as it now stands (it changed since packets.v1)"'''
new = '''who = json.loads(re.match(r'\\{"who": ("(?:[^"\\\\]|\\\\.)*")', x["now"]).group(1)); new = [p for p in E[d]["positions"] if p.get("who") == who]; assert len(new) == 1, (i, who, len(new)); new = new[0]; now = json.dumps(new, ensure_ascii=False)
        if now != x["now"]: note += "; the part as it now stands, whole"'''
assert t.count(old) == 1; Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t.replace(old, new)); print("ok")
