from pathlib import Path
p = Path(__file__).resolve().parent / "pilot_check.py"; t = p.read_text(encoding="utf-8")
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:50]); t = t.replace(a, b)
rep('if "tier" in o: yield o.get("tier"), o.get("src")\n',
    'if "tier" in o:\n            yield o.get("tier"), o.get("src")\n            if o.get("rule") and not o.get("src"): yield o.get("tier"), "rule " + str(o["rule"])   # a rule-derived field (twin) names its rule, not a source\n')
rep('f = str(l.get("field", "")).split(".")[0].split("[")[0]\n', 'f = re.split(r"[.\\[= (]", str(l.get("field", "")))[0]\n')
rep('print(json.dumps({"lens": Path(sys.argv[1]).name',
    '# the expected pairs by identity: a twin pair whose decoded case, gender or number is given on both sides and differs; extra entries are allowed\n'
    'want = set()\n'
    'for r in words.values():\n'
    '    s = words.get((r.get("twin") or {}).get("value")) if r["witness"] == "rp" else None\n'
    '    a, b = (r["parse_decoded"].get("value") or {}), ((s or {}).get("parse_decoded") or {}).get("value") or {}\n'
    '    if s and any(a.get(k) and b.get(k) and str(a[k]).lower() != str(b[k]).lower() for k in ("case", "gender", "number")): want.add((r["id"], s["id"]))\n'
    'if len(want) != EXPECT[part]: bad.append("computed %d expected pairs, the boss gives %d: %s" % (len(want), EXPECT[part], sorted(want)))\n'
    'miss = [w for w in sorted(want) if not set(w) & toks]\n'
    'if len(miss) > (1 if part == "W4" else 0): bad.append("parse pairs not listed: %s" % miss)\n'
    'print(json.dumps({"lens": Path(sys.argv[1]).name')
i = t.index("sys.exit(0 if not bad"); t = t[:i] + "sys.exit(1 if bad else 0)\n"
p.write_text(t, encoding="utf-8", newline="\n")
