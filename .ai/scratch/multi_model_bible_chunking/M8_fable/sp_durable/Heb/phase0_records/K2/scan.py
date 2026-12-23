"""Lane K2 scanner: read-only, exact paths. Modes:
  scan.py writes FILE...           -> lines matching write/argv patterns in each named pinned file
  scan.py grep FILE REGEX [MAX]    -> matching lines (short slices) in ONE named file
  scan.py show FILE START END      -> line range (<=120 lines)
FILE is relative to SP (backslashes ok)."""
import re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def rd(rel):
    with open(SP + "\\" + rel, encoding="utf-8") as f:
        return f.read().split("\n")
WPAT = re.compile(r"""open\([^)]*['"][wax]b?\+?['"]|\.write_text\(|\.write_bytes\(|json\.dump\(|os\.replace\(|os\.rename\(|shutil\.|\.mkdir\(|os\.makedirs\(|tempfile\.|py_compile|\.unlink\(|os\.remove\(|\.touch\(|\.open\(\s*['"][wax]""")
APAT = re.compile(r"sys\.argv|add_argument\(|argparse")
mode = sys.argv[1]
if mode == "writes":
    for rel in sys.argv[2:]:
        L = rd(rel)
        print("=== %s (%d lines)" % (rel, len(L)))
        for i, s in enumerate(L, 1):
            if WPAT.search(s) or APAT.search(s):
                print("%5d: %s" % (i, s.strip()[:150]))
elif mode == "grep":
    rel, rx = sys.argv[2], re.compile(sys.argv[3])
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 80
    n = 0
    for i, s in enumerate(rd(rel), 1):
        if rx.search(s):
            print("%5d: %s" % (i, s.rstrip()[:170])); n += 1
            if n >= mx: print("...cap"); break
elif mode == "mgrep":
    rx, mx = re.compile(sys.argv[2]), int(sys.argv[3])
    for rel in sys.argv[4:]:
        print("## " + rel)
        n = 0
        for i, s in enumerate(rd(rel), 1):
            if rx.search(s):
                print("%5d: %s" % (i, s.rstrip()[:170])); n += 1
                if n >= mx: print("...cap"); break
elif mode == "batch":
    # batch FILE:START:END ... ; each range <=120 lines
    for spec in sys.argv[2:]:
        rel, a, b = spec.rsplit(":", 2); a, b = int(a), int(b)
        assert b - a < 120, spec
        L = rd(rel)
        print("######## %s %d-%d" % (rel, a, b))
        for i in range(a, min(b, len(L)) + 1):
            print("%5d: %s" % (i, L[i-1].rstrip()[:220]))
elif mode == "facts":
    import json as _j, ast as _a
    # 1) code points at selfcheck line 201
    L = rd(r"Heb\tools\_toolkit_selfcheck.py")
    print("selfcheck L201 codepoints:", [("U+%04X" % ord(c)) for c in L[200] if ord(c) > 127])
    # 2) papyri / GA counts in citation_sweep CROSS
    src = "\n".join(rd(r"Heb\tools\citation_sweep.py"))
    m = re.search(r'\\bP\(\?:(.*?)\)\\b\(\?!-\\d\)', src, re.S)
    pap = re.findall(r"\d+", m.group(1)) if m else None
    print("papyri numbers:", len(pap) if pap else None)
    m2 = re.search(r"\)0\(\?:(.*?)\)\\b", src, re.S)
    ga = re.findall(r"\d+", m2.group(1)) if m2 else None
    print("GA numbers:", len(ga) if ga else None, ga[:3] if ga else None)
    # 3) inventory: formula keys with "_", attribution lines, integer set
    inv = _j.load(open(SP + r"\Heb\heb_device_inventory.json", encoding="utf-8"))
    fk = list(inv["formulae"])
    print("formulae keys:", len(fk), "with _:", sum("_" in k for k in fk), "without _:", [k for k in fk if "_" not in k][:10])
    at = inv.get("attribution") or {}
    print("attribution keys:", sorted(at), "greek len", len(at.get("greek") or ""), "english len", len(at.get("english") or ""))
    ints = set()
    def walk(v):
        if isinstance(v, dict):
            for x in v.values(): walk(x)
        elif isinstance(v, list):
            for x in v: walk(x)
        elif isinstance(v, int) and not isinstance(v, bool):
            ints.add(v)
    walk(inv)
    ge = sorted(x for x in ints if x >= 100)
    print("inventory distinct ints >=100:", len(ge), "in 100..999:", sum(100 <= x <= 999 for x in ints),
          "in 1000..9999:", sum(1000 <= x <= 9999 for x in ints), "max:", max(ints) if ints else None)
    print("inventory top-level keys:", sorted(inv)[:40])
    # 4) E65_EXEMPT entries count; OWN_PY count; PREDECESSOR_JSON count
    t = _a.parse("\n".join(L))
    for node in t.body:
        if isinstance(node, _a.Assign) and getattr(node.targets[0], "id", "") in ("E65_EXEMPT", "PREDECESSOR_JSON", "OWN_PY", "TOP_JSON", "PREDECESSOR_TOOLKITS", "TOOLKIT_PINS"):
            print(node.targets[0].id, "len", len(node.value.elts))
elif mode == "show":
    rel, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    assert b - a < 120
    L = rd(rel)
    for i in range(a, min(b, len(L)) + 1):
        print("%5d: %s" % (i, L[i-1].rstrip()[:200]))
