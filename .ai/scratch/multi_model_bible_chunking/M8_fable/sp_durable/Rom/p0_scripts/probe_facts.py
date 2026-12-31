import collections, json, re, sys, importlib.util
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SPB = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom")
spec = importlib.util.spec_from_file_location("greek_lib", SPB.parent.parent / "greek_substrate/tools/greek_lib.py")
g = importlib.util.module_from_spec(spec); sys.modules["greek_lib"] = g; spec.loader.exec_module(g)
raw = (SPB / "Rom_web_clean.txt").read_text(encoding="utf-8").split("\n")
kinds = collections.Counter()
for ln in raw:
    if ln.startswith("[v] ") or ln.startswith("=====") or ln == "":
        continue
    m = re.match(r"\s*(\|[a-z]+\d*|¶ ?)", ln)
    kinds[(m.group(1) if m else ln[:12]) + ("+text" if len(ln.strip()) > 3 else "")] += 1
print("continuation kinds", dict(kinds))
print("bare ¶", raw.count("¶"), "¶ +text", sum(1 for x in raw if x.startswith("¶ ")))
for ln in raw:
    if ln.startswith(" |") and not ln.startswith(" |q"):
        print("  other marker line:", ln[:80])
pm = json.loads((SPB / "pmarks_Rom.json").read_text(encoding="utf-8"))
print("web mid", pm["web_paragraph_midverse"])
sbl = {}
for l in (SPB / "Rom_sbl.txt").read_text(encoding="utf-8").splitlines():
    r, t = l.split("\t"); _, c, v = r.split("."); sbl[(int(c), int(v))] = t
rp = {}
for l in (SPB / "Rom_rp.txt").read_text(encoding="utf-8").splitlines():
    r, t = l.split("\t"); _, c, v = r.split("."); rp[(int(c), int(v))] = t
SIG = "⸀⸁⸂⸃⸄⸅"
signs = {"U+%04X" % ord(c): sum(t.count(c) for t in sbl.values()) for c in SIG}
print("signs", signs, sum(signs.values()), "verses", sum(1 for t in sbl.values() if any(c in t for c in SIG)))
print("other 2E block", collections.Counter(c for t in sbl.values() for c in t if 0x2E00 <= ord(c) <= 0x2E7F and c not in SIG))
print("double brackets", sum(t.count(c) for t in list(sbl.values()) + list(rp.values()) for c in "⟦⟧"))
# WEB clean vs greek_lib load_web
def norm(s):
    s = re.sub(r"\[fn(?: [^\]]*)?\]", " ", s)
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'").replace("—", "-").replace("–", "-")
    return re.sub(r"\s+", " ", s).strip()
out, ch, last = {}, None, None
for line in raw:
    if line.startswith("===== ROMANS "):
        ch = int(line.split()[2])
    elif line.startswith("[v] "):
        n, text = line[4:].split(" ", 1); last = (ch, int(n)); out[last] = text.strip()
    elif line in ("", "¶"):
        continue
    else:
        text = line.strip()
        for mark in ("|q1", "|q2", "|nb", "|m", "¶"):
            if text.startswith(mark):
                text = text[len(mark):].strip()
        if text:
            out[last] = out[last] + " " + text
gw = g.load_web()["Rom"]
print("clean keys", len(out), "lib keys", len(gw), "clean-only", sorted(set(out) - set(gw)))
differ = sorted(x for x in gw if norm(out[x]) != norm(gw[x]))
print("differ", differ)
for x in differ[:5]:
    print("  ", x, norm(out[x])[:100], "|", norm(gw[x])[:100])
fn = {x: out[x].count("[fn]") for x in out if "[fn]" in out[x]}
print("fn", sum(fn.values()), len(fn))
print("16:25 clean", repr(out.get((16, 25))))
diff = [x for x in rp if x in sbl and g.skeleton(rp[x]) != g.skeleton(sbl[x])]
print("diffs", len(diff))
for key in ((1, 1), (1, 17), (3, 28), (5, 1), (8, 28)):
    print(key, "RP:", rp[key][:110]); print("   SBL:", sbl[key][:110])
print("14:24 RP", rp[(14, 24)][:80])
print("16:20", rp[(16, 20)])
print("16:24 sbl", sbl[(16, 24)])
