"""mk_fc_s4.v4.py from mk_fc_s4.v3.py: E items by class. confirm -> the installed position with the same 'who' (read by pattern); escalation -> the installed entry's escalation whole;
any other class -> the installed text of the entry (any depth) that holds the packets.v1 text's first 150 characters, whole. usage: fix_s4e2.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
old = '''who = json.loads(re.match(r'\\{"who": ("(?:[^"\\\\]|\\\\.)*")', x["now"]).group(1)); new = [p for p in E[d]["positions"] if p.get("who") == who]; assert len(new) == 1, (i, who, len(new)); new = new[0]; now = json.dumps(new, ensure_ascii=False)
        if now != x["now"]: note += "; the part as it now stands, whole"
        t = " ".join(str(new.get(k, "")) for k in ("view", "evidence"))'''
new = '''if x["where"] == "confirm":
            who = json.loads(re.match(r'\\{"who": ("(?:[^"\\\\]|\\\\.)*")', x["now"]).group(1)); new = [p for p in E[d]["positions"] if p.get("who") == who]; assert len(new) == 1, (i, who, len(new)); now = json.dumps(new[0], ensure_ascii=False); t = " ".join(str(new[0].get(k, "")) for k in ("view", "evidence"))
        elif x["where"] == "escalation": now = t = E[d]["escalation"] if isinstance(E[d]["escalation"], str) else json.dumps(E[d]["escalation"], ensure_ascii=False)
        else:
            def walk(o, p=""):
                if isinstance(o, dict):
                    for k, v in o.items(): yield from walk(v, p + "." + k)
                elif isinstance(o, list):
                    for j, v in enumerate(o): yield from walk(v, p + "[%d]" % j)
                elif isinstance(o, str): yield p, o
            hit = [(p, s) for p, s in walk(E[d]) if x["now"][:150] in s]; assert len(hit) >= 1, (i, "text not found in the installed entry")
            now = t = hit[0][1]; note += "; the whole text of the entry's %s" % hit[0][0].lstrip(".")
        if now != x["now"]: note += "; the part as it now stands, whole"'''
assert t.count(old) == 1; Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t.replace(old, new)); print("ok")
