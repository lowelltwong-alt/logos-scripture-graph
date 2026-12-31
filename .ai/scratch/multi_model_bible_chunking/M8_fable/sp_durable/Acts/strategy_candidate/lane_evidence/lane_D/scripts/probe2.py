"""Probe 2: the shape of the Acts inputs (mirror copies). Counts and short slices only."""
import json

A = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_D\mirror\M8\sp_durable\Acts"


def shape(x, d=0):
    if isinstance(x, dict):
        items = list(x.items())
        s = ", ".join(f"{k}:{shape(v, d+1) if d < 2 else type(v).__name__}" for k, v in items[:8])
        return "{" + s + ("...+%d" % (len(items) - 8) if len(items) > 8 else "") + "}"
    if isinstance(x, list):
        return f"list[{len(x)}]" + (f" e.g. {json.dumps(x[0], ensure_ascii=False)[:90]}" if x else "")
    if isinstance(x, str):
        return repr(x[:70])
    return repr(x)


for name in ["pmarks_Acts.json", "web_greek_offset_map.json", "verse_inventory.json", "web_greek_verse_check.json"]:
    d = json.load(open(A + "\\" + name, encoding="utf-8"))
    print("==", name)
    for k, v in d.items():
        print("  ", k, "->", shape(v)[:400])

pm = json.load(open(A + r"\pmarks_Acts.json", encoding="utf-8"))
for k in ["sbl_renumbered", "rp_separate_file", "none_prints_verses", "web_empty_verse_markers", "sbl_absent_verses"]:
    print("== pm", k, json.dumps(pm.get(k), ensure_ascii=False)[:700])
om = json.load(open(A + r"\web_greek_offset_map.json", encoding="utf-8"))
print("== zones", json.dumps(om.get("zones"), ensure_ascii=False)[:1500])

web = open(A + r"\Acts_web_clean.txt", encoding="utf-8").read().split("\n")
print("== web lines", len(web))
for i, ln in enumerate(web[:8]):
    print(i, ln[:100])
for i, ln in enumerate(web):
    if ln.startswith("[v] ") and "[fn]" in ln and len(ln) < 14:
        print("emptyish", i, repr(ln))
pref = {}
for ln in web:
    p = ln[:3]
    pref[p] = pref.get(p, 0) + 1
print("web line prefixes", sorted(pref.items(), key=lambda x: -x[1])[:12])
for name in ["Acts_rp.txt", "Acts_sbl.txt"]:
    ls = open(A + "\\" + name, encoding="utf-8").read().split("\n")
    print("==", name, "lines", len(ls), "last empty", ls[-1] == "")
    for ln in ls[:2]:
        print("  ", ln[:110])
    for ln in ls:
        if ln.startswith(("Acts.19.40\t", "Acts.19.41\t", "Acts.24.7\t", "Acts.7.2\t")):
            print("  ", ln[:240])
