"""Measure the Revelation facts rev_lib's docstring and selftest will assert (read-only)."""
import collections
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SPB = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev")
sys.path.insert(0, str(SPB.parent.parent / "greek_substrate" / "tools"))
import greek_lib as g  # noqa: E402

raw = (SPB / "Rev_web_clean.txt").read_text(encoding="utf-8").split("\n")
marks = collections.Counter()
for ln in raw:
    if ln.startswith("[v] ") or ln.startswith("=====") or ln == "":
        continue
    m = re.match(r"\s*(\|[a-z]+\d*|¶)", ln)
    marks[m.group(1) if m else "OTHER:" + ln[:20]] += 1
print("continuation marks", dict(marks))
print("lines exactly ¶", raw.count("¶"), "lines starting '¶ '", sum(1 for x in raw if x.startswith("¶ ")))
print("bare |m lines", sum(1 for x in raw if x.strip() == "|m"))


def fold(markset):
    out, ch, last = {}, None, None
    for line in raw:
        if line.startswith("===== REVELATION "):
            ch = int(line.split()[2])
        elif line.startswith("[v] "):
            n, text = line[4:].split(" ", 1)
            last = (ch, int(n))
            out[last] = text.strip()
        elif line in ("", "¶"):
            continue
        else:
            text = line.strip()
            for mark in markset:
                if text.startswith(mark):
                    text = text[len(mark):].strip()
            if text:
                out[last] = out[last] + " " + text
    return out


def norm(s):
    s = re.sub(r"\[fn(?: [^\]]*)?\]", " ", s)
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\u2014", "-").replace("\u2013", "-")
    return re.sub(r"\s+", " ", s).strip()


ms = sorted([k for k in marks if not k.startswith("OTHER")], key=len, reverse=True)
w = fold(ms)
gw = g.load_web()["Rev"]
differ = sorted(x for x in gw if norm(w.get(x, "")) != norm(gw[x]))
print("fold marks used", ms, "verses", len(w), "differ", differ[:20], len(differ))
for x in differ[:3]:
    a, b = norm(w[x]), norm(gw[x])
    i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
    print(x, repr(a[max(0, i - 30):i + 30]), "|", repr(b[max(0, i - 30):i + 30]))
fn = {x: t.count("[fn]") for x, t in w.items() if "[fn]" in t}
print("fn in fold", sum(fn.values()), len(fn))
pm = json.loads((SPB / "pmarks_Rev.json").read_text(encoding="utf-8"))
print("pmarks fn", sum(pm["web_footnote_verses"].values()), len(pm["web_footnote_verses"]))
print("web mid", pm["web_paragraph_midverse"])
rp = {tuple(map(int, l.split("\t")[0].split(".")[1:])): l.split("\t")[1] for l in (SPB / "Rev_rp.txt").read_text(encoding="utf-8").splitlines()}
sb = {tuple(map(int, l.split("\t")[0].split(".")[1:])): l.split("\t")[1] for l in (SPB / "Rev_sbl.txt").read_text(encoding="utf-8").splitlines()}
for x in [(1, 1), (1, 3), (1, 8), (22, 21)]:
    print(x, "RP", rp[x][:120])
    print(x, "SB", sb[x][:120])
print("web 1:3", w[(1, 3)][:150])
print("sbl 12:18 exact", repr(sb[(12, 18)]))
print("chapters", len({c for c, _ in w}), "last verses", {c: max(v for cc, v in w if cc == c) for c in range(1, 23)})
