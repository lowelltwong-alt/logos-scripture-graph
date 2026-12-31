"""Lane T4: witness-byte probe (counts and short slices) and tool pattern scan. Read-only; prints to stdout."""
import re, sys, unicodedata as ud
from collections import Counter
from pathlib import Path

BK = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4\mirror\M8\sp_durable\Acts")
sys.stdout.reconfigure(encoding="utf-8")
SIGNS = "⸀⸁⸂⸃⸄⸅"


def rows(n):
    out = {}
    for line in (BK / n).read_text(encoding="utf-8").split("\n"):
        if line:
            k, t = line.split("\t", 1)
            out[k] = t
    return out


def key(r):
    return tuple(map(int, r.split(".")[1:]))


if sys.argv[1] == "witness":
    rp, sbl = rows("Acts_rp.txt"), rows("Acts_sbl.txt")
    web = (BK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n")
    print("web last empty:", web[-1] == "", "n lines", len(web) - (web[-1] == ""))
    web = web[:-1] if web[-1] == "" else web
    print("first lines:", [l[:50] for l in web[:4]])
    cls = Counter()
    for l in web:
        if re.match(r"===== .* =====$", l):
            cls["banner:" + re.sub(r"\d+", "N", l)] += 1
        elif l.startswith("[v] "):
            cls["verse"] += 1
            if re.match(r"\[v\] \d+ \[fn\]$", l):
                cls["marker"] += 1
        elif l == "¶":
            cls["pil_bare"] += 1
        elif l.startswith("¶"):
            cls["pil_text"] += 1
        elif l == "":
            cls["blank"] += 1
        elif l.startswith(" |"):
            cls["cont:" + l[2:].split(" ", 1)[0]] += 1
        else:
            cls["OTHER"] += 1
            print("  other:", repr(l[:60]))
    print("web classes", dict(cls))
    print("rp n", len(rp), "sbl n", len(sbl), "rp order sorted", list(rp) == sorted(rp, key=key))
    print("rp-sbl", sorted(set(rp) - set(sbl), key=key), "sbl-rp", sorted(set(sbl) - set(rp), key=key))
    for c in (8, 15, 19, 24, 28):
        print(" ch", c, "rp last", max(key(r)[1] for r in rp if key(r)[0] == c), "n", sum(1 for r in rp if key(r)[0] == c),
              "| sbl last", max(key(r)[1] for r in sbl if key(r)[0] == c), "n", sum(1 for r in sbl if key(r)[0] == c))
    print("rp 8.37/15.34 present:", "Acts.8.37" in rp, "Acts.15.34" in rp)
    print("rp 24.7[:60]:", rp["Acts.24.7"][:60])
    print("sbl 19.40[-70:]:", sbl["Acts.19.40"][-70:])
    print("rp 19.41:", rp["Acts.19.41"][:80])
    ch = 0
    for i, l in enumerate(web):
        m = re.match(r"===== \S+ (\d+) =====$", l)
        if m:
            ch = int(m.group(1))
        if re.match(r"\[v\] \d+ \[fn\]$", l):
            print(" marker ch%d line%d:" % (ch, i), [x[:40] for x in web[i - 1:i + 2]])
    allg = list(rp.values()) + list(sbl.values())
    print("U+037E sbl", sum(v.count(";") for v in sbl.values()), "verses", sum(1 for v in sbl.values() if ";" in v),
          "rp", sum(v.count(";") for v in rp.values()))
    print("NFC rp", all(ud.normalize("NFC", v) == v for v in rp.values()),
          "NFC sbl(modulo 037E)", all(ud.normalize("NFC", v) == v.replace(";", ";") for v in sbl.values()))
    wt = "\n".join(web)
    print("brackets", sum(s.count(c) for s in [wt] + allg for c in "⟦⟧"))
    print("hebrew", sum(1 for s in [wt] + allg for c in s if "֐" <= c <= "׿" or "יִ" <= c <= "ﭏ"))
    print("selah web", len(re.findall("selah", wt, re.I)), "σελα", sum("σελα" in v.lower() for v in allg))
    print("rp signs/brk/037e/pilcrow", sum(1 for v in rp.values() for c in v if c in SIGNS or c in "⟦⟧;¶"))
    print("apos ’", wt.count("’"), "ascii '", wt.count("'"), "[fn]", wt.count("[fn]"))
    sc = Counter(c for v in sbl.values() for c in v if c in SIGNS)
    print("sign chars", {"U+%04X" % ord(c): n for c, n in sc.items()})
    print("rp tok", sum(len(t.split()) for t in rp.values()), "sbl tok", sum(len(t.split()) for t in sbl.values()))
else:
    TOOLS = BK / "tools"
    names = sys.argv[2].split(",")
    pat = re.compile(sys.argv[3])
    for n in names:
        L = (TOOLS / n).read_text(encoding="utf-8").split("\n")
        print("#####", n, len(L))
        for i, l in enumerate(L, 1):
            if pat.search(l):
                print("%4d %s" % (i, l.strip()[:150]))
