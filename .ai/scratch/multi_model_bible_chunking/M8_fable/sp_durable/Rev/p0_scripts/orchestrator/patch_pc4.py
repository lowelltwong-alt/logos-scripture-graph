from pathlib import Path
S = Path(__file__).resolve().parent; p = S / "pilot_check.py"; t = p.read_text(encoding="utf-8")
def rep(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
rep('            if src is None: bad.append(', '            if src is None and x["verdict"] == "UNAVAILABLE" and l.get("tier") == "UNAVAILABLE" or src is None and x["verdict"] == "UNAVAILABLE" and "outside" in str(l.get("field")): n["outside_extract"] = n.get("outside_extract", 0) + 1; continue   # disclosed as outside the extract\n            if src is None: bad.append(')
rep('            have = set(pairs(src.get(f, src)))\n',
    '            have = set(pairs(src.get(f, src)))\n'
    '            m = re.fullmatch(r"parse_code = (.+?); parse_decoded = (.+)", str(l.get("field", "")))\n'
    '            if m:   # a record naming both fields with the decode table as its source: verify both values and accept that source\n'
    '                have |= set(pairs(src["parse_decoded"])); dv = src["parse_decoded"].get("value") or {}\n'
    '                norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).split()\n'
    '                allv = set(norm(" ".join(str(v) for v in dv.values() if v))); said = set(norm(m.group(2)))\n'
    '                if src["parse_code"].get("value") != m.group(1): bad.append("%s %s parse code stated %s, the row has %s" % (rid, l["row"], m.group(1), src["parse_code"].get("value")))\n'
    '                if dv and not said <= allv: bad.append("%s %s decoded stated %s, the row has %s" % (rid, l["row"], m.group(2), dv))\n'
    '                if not dv and "not decoded" not in m.group(2): bad.append("%s %s decoded stated %s, the row is undecoded" % (rid, l["row"], m.group(2)))\n'
    '                if not dv: continue\n')
p.write_text(t, encoding="utf-8", newline="\n")
# the landing helper runs the check itself and puts its real result into the outcome (no hand-written "pass")
p = S / "gen_review_landing.py"; t = p.read_text(encoding="utf-8")
rep('att = "rev_review_%s_%s_a1"', '''otext = Path(outcome_file).read_text(encoding="utf-8").strip()
if lane in ("L2", "L2O"):
    if re.search(r"ORCHESTRATOR.S( PILOT)? CHECK", otext): raise SystemExit("REFUSED: the outcome text states a check result; leave it out, this helper runs the check and writes its result")
    q = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", "pilot_check.py", outs[0]["path"], part], capture_output=True, text=True, encoding="utf-8")
    note = [a[len("--check-note="):] for a in sys.argv[10:] if a.startswith("--check-note=")]
    if q.returncode and not note: raise SystemExit("REFUSED: pilot_check.py is not clean; read it, then pass --check-note=<why it still lands>\\n" + q.stdout[:1500])
    j = json.loads(q.stdout.splitlines()[0])
    otext += " ORCHESTRATOR'S CHECK (pilot_check.py, run by this helper): rc %d, %d problems, %d records, parse pairs %d (expected %d)%s" % (q.returncode, j["problems"], j["counts"]["records"], j["end_review"]["parse_pairs"], j["end_review"]["expected_pairs"], "; note: " + note[0] if note else ".")
    print("check rc", q.returncode)
att = "rev_review_%s_%s_a1"''')
rep('Path(outcome_file).read_text(encoding="utf-8").strip(),\n', 'otext,\n'); rep("import os\n", "import os\nimport re\n")
p.write_text(t, encoding="utf-8", newline="\n")
