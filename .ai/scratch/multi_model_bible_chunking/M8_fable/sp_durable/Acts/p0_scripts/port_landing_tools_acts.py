"""Acts' landing tools from Matthew's, by counted edits: verify_landed_part, land_part, check_landed_wording (writer_lanes)
and check_all_quotes, check_mark_claims, check_tradition_claims (p0_scripts). Acts writes Greek in «», quotes RP's 24:7
that WEB does not print, and uses "church", "fathers" and "school" as words of its own text. The landing tool runs the three
p0 checks itself and files their output; it refuses a part with an unfound quotation unless the orchestrator's reading of
each is given. usage: port_landing_tools_acts.py SP OUT_DIR LANES_DIR"""
import hashlib, re, sys
from pathlib import Path
SP, OUT, LANES = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sha = lambda t: hashlib.sha256(t.encode("utf-8")).hexdigest()  # noqa: E731


def edit(src, dst, reps, cut=None):
    t = (SP / src).read_bytes().decode("utf-8"); s0 = sha(t)[:12]
    for a, b, n in reps:
        if t.count(a) != n: raise SystemExit("REFUSED %s: %r matches %d, expected %d" % (src, a[:70], t.count(a), n))
        t = t.replace(a, b)
    if cut:
        i = t.index(cut[0]); t = t[:i] + cut[2] + t[t.index(cut[1], i):]
    t = t.replace("_matt.py", "_acts.py").replace("_matt import", "_acts import").replace("matt_lib", "acts_lib").replace("matt_writer", "acts_writer")
    t = t.replace("matt_w", "acts_w").replace("Matt/", "Acts/").replace("_Matt.json", "_Acts.json").replace('"Matt.', '"Acts.').replace("-Matt.%d", "-Acts.%d").replace("Matt.C.V", "Acts.C.V")
    t = t.replace("writer_part_matt", "writer_part_acts").replace("_validate_writer_part_matt", "_validate_writer_part_acts")
    t = re.sub(r"\bMatthew's\b", "Acts'", t); t = re.sub(r"\bMatthew\b", "Acts", t)
    left = [x for x in re.findall(r".{0,30}(?i:matt(?!er)).{0,30}", t) if '"Matt", "Acts", "Mark"' not in x]
    if left: raise SystemExit("RESIDUE %s: %s" % (dst, left[:6]))
    if "\r" in t: raise SystemExit("CR")
    compile(t, dst, "exec"); (OUT / Path(dst).name).write_bytes(t.encode("utf-8")); print(Path(dst).name, s0, "->", sha(t))


OUT.mkdir(parents=True, exist_ok=True)
edit("Matt/writer_lanes/verify_landed_part_matt.py", "verify_landed_part_acts.py", [
    ("order = sorted(WEB)\n", "order = sorted(set(WEB) | set(RP))   # RP alone prints 24:7\n", 1),
    ("en(WEB[v])", 'en(WEB.get(v, ""))', 2),
    ("R.g.GREEK_RUN", "R.GREEK_RUN", 1),
    ('+ str(r["device_notes"]), re.I):', '+ str(r["device_notes"]) + str(r["counterevidence"]), re.I):', 1),
])
edit("Matt/writer_lanes/check_landed_wording_matt.py", "check_landed_wording_acts.py", [])
edit("Matt/p0_scripts/check_all_quotes.v2.py", "check_all_quotes_acts.py", [
    ('  greek    a "..." string with Greek letters', '  greek    a «...» (or "...") string with Greek letters', 1),
    ("rp:Matt.9.35 stands", "rp:Acts.6.8, or RP 6:8, stands", 1),
    ('\\sp_durable\\Matt")', '\\sp_durable\\Acts")', 1),
    ('''Q = re.compile('"([^"]*)"|\\u201c([^\\u201c\\u201d]*)\\u201d')''', '''Q = re.compile('«([^«»]*)»|"([^"]*)"|\\u201c([^\\u201c\\u201d]*)\\u201d')''', 1),
    ('REF = r"(rp|sbl|web):Matt\\.(\\d+)\\.(\\d+)(?:-(?:Matt\\.)?(?:(\\d+)\\.)?(\\d+))?"',
     'REF = r"(rp:Acts\\.|sbl:Acts\\.|web:Acts\\.|\\bRP |\\bSBLGNT |\\bWEB )(\\d+)[.:](\\d+)(?:-(?:Acts\\.)?(?:(\\d+)[.:])?(\\d+))?"\n'
     'ORDER = sorted(set(T["web"]) | set(T["rp"]))   # RP alone prints 24:7', 1),
    ('# "rp:Matt.23.14 = web:Matt.23.14" (a dual cite for a verse the editions number differently) binds a Greek run to its rp: half\n', "", 1),
    ('PRE, POST = re.compile(REF + r"(?:\\s*=\\s*web:Matt\\.\\d+\\.\\d+)?\\s*$"), re.compile(r"^\\s*\\(" + REF)', 'PRE, POST = re.compile(REF + r"\\)?\\s*$"), re.compile(r"^\\s*\\(" + REF)', 1),
    ('    return m[1], [v for v in sorted(T["web"]) if a <= v <= b]', '    return {"r": "rp", "s": "sbl", "w": "web"}[m[1][0].lower()], [v for v in ORDER if a <= v <= b]', 1),
    ("        q = m[1] if m[1] is not None else m[2]\n", "        q = next(x for x in m.groups() if x is not None)\n", 1),
    ("        if not greek and m[1] is not None:\n", "        if not greek and (m[1] is not None or m[2] is not None):   # a «gloss» or a plain-quoted label is not a quotation\n", 1),
    ('''        g = T["rp"][(9, 35)][:22]
''', '''        g, h = (" ".join(T["rp"][v].split()[:4]) for v in ((6, 8), (24, 7)))
        e = " ".join(T["web"][(6, 8)].split()[:4])
''', 1),
], cut=('        cases = [', '        bad = [(c, list(check(c)))', '''        cases = [("rp:Acts.6.8 «%s»" % g, "ok"), ("«%s» (rp:Acts.6.8)" % g, "ok"), ("RP 6:8 «%s»" % g, "ok"), ("rp:Acts.6.9 «%s»" % g, "WRONG"),
                 ("rp:Acts.6.8 «%sξξ»" % g, "ABSENT"), ("rp:Acts.24.7 «%s»" % h, "ok"), ("web:Acts.6.8 \\u201c%s\\u201d" % e, "ok"),
                 ("\\u201c%s\\u201d (web:Acts.5.1)" % e, "WRONG"), ("\\u201c%s purple\\u201d" % e, "ABSENT"), ("the RP «%s» reads so" % g, "ok")]
'''))
edit("Matt/p0_scripts/check_mark_claims.v2.py", "check_mark_claims_acts.py", [
    ('\\sp_durable\\Matt")', '\\sp_durable\\Acts")', 1), ('.replace("Matt.", "")', '.replace("Acts.", "")', 1),
], cut=('        want = [(', '        bad = [(t, g(t)) for t, e in want', '''        k = lambda x: tuple(map(int, x.split(":")))  # noqa: E731
        lone = sorted(SET["WEB"] - SET["RP"], key=k); A, A2 = lone[0], lone[1]          # WEB marks them, RP does not
        both = sorted(SET["WEB"] & SET["RP"], key=k); C = next(x for x in both if k(x)[1] > 2)
        c = k(C); lo, hi = "%d:%d" % (c[0], c[1] - 1), "%d:%d" % (c[0], c[1] + 1)
        assert "6:8" in SET["RP"]
        want = [("RP pilcrow %s, where he goes up." % A, [("RP", A, False, False)]), ("RP pilcrow 6:8, on Stephen.", [("RP", "6:8", False, True)]),
                ("WEB paragraph at %s but no RP pilcrow at %s." % (A, A), [("WEB", A, False, True), ("RP", A, True, True)]),
                ("No RP pilcrow stands at 6:8.", [("RP", "6:8", True, False)]),
                ("no RP pilcrow at the count %s or the prayer %s" % (A, A2), [("RP", A, True, True), ("RP", A2, True, True)]),
                ("RP pilcrow: none on the lot %s, one on Stephen 6:8" % A, [("RP", A, True, True), ("RP", "6:8", False, True)]),
                ("Marks, which do not decide: the RP pilcrow stands at 6:8", [("RP", "6:8", False, True)]),
                ("neither RP nor WEB has a mark between %s and %s" % (lo, hi), [("RP", C, True, False), ("WEB", C, True, False)])]
'''))
edit("Matt/p0_scripts/check_tradition_claims.py", "check_tradition_claims_acts.py", [
    ('because "tradition" and "teaching" are also words of Matthew\'s own text (15:2-6, 7:28-29, 16:12).',
     'because some of the words are also Acts\' own. "Church", "fathers", "school" and "reception" are ordinary words of Acts\n(5:11, 7:2, 19:9), so they count only beside a word that says what someone holds.', 1),
    ('[Pp]atristic|[Ff]athers|[Cc]hurch(?:es)?|', '[Pp]atristic|Church Fathers?|Pentecostal\\w*|[Cc]essationist\\w*|Restorationist\\w*|Oneness|Anglican\\w*|Baptists?|Methodist\\w*|Adventist\\w*|Jehovah\\w*|', 1),
    ('holds? that|[Ss]chool|[Ii]nterpreters|[Cc]ommentators?|[Ss]cholars?|[Rr]abbinic|[Rr]eception|[Ee]xegetes?)\\b")',
     'holds? that|[Ii]nterpreters|[Cc]ommentators?|[Ss]cholars?|[Rr]abbinic|[Ee]xegetes?|readers (?:have|differ|divide)|"\n'
     '               r"(?:[Cc]hurch(?:es)?|[Ss]chools?|[Tt]heologians|[Rr]eaders) (?:\\w+ )?(?:hold|teach|read|see|understand|take|claim|argue|baptize|held|taught|differ|divide)\\w*|"\n'
     '               r"history of (?:interpretation|reception)|reception history)\\b")\n'
     'LINES = [x for x in json.loads((Path(__file__).resolve().parents[1] / "acts_device_inventory.json").read_text(encoding="utf-8"))["attribution"].values()]', 1),
    ("            for s in re.split(r\"(?<=[.;])\\s+\", t):\n", "            for x in LINES:   # the licence lines are no claim; only their own words are set aside\n                t = t.replace(x, \"\\n\")\n            for s in re.split(r\"(?<=[.;])\\s+|\\n\", t):\n", 1),
    (' and "attribution terms travel" not in s:', ':', 1),
])
edit("Matt/writer_lanes/land_part_matt.py", "land_part_acts.py", [
    ('C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\114047245999\\scratchpad\\matt_w', LANES, 1),
    ('"book": "Matt", "attempt_id"', '"book": "Acts", "attempt_id"', 1),
    ('name = "draft_rows_%s.jsonl" % a.part', 'name = "%s_rows.jsonl" % a.part', 1),
    ('ap.add_argument("--dry", action="store_true"', 'ap.add_argument("--quotes-read", help="FILE: the orchestrator\'s reading of each quotation the all-fields check did not find")\nap.add_argument("--dry", action="store_true"', 1),
    ('for b in BOOKS:\n    g = run(', '''more = {}
for k, tool in (("quotations_every_field", "check_all_quotes_acts.py"), ("paragraph_marks", "check_mark_claims_acts.py"),
                ("church_claims", "check_tradition_claims_acts.py")):
    x = run(BK / "p0_scripts" / tool, d / name)
    if x.returncode not in (0, 1) or not x.stdout.strip():
        sys.exit("REFUSED: %s gave no result: %s" % (tool, x.stderr[-300:]))
    more[k] = {"rc": x.returncode, "output": x.stdout.strip().split("\\n")}
if more["quotations_every_field"]["rc"] and not a.quotes_read:
    print(json.dumps(more, ensure_ascii=False, indent=1))
    sys.exit("REFUSED: a quotation was not found; read each one and give --quotes-read")
v["checks_run_by_the_landing_tool"] = more
if a.quotes_read:
    v["quotations_not_found_as_read_by_the_orchestrator"] = Path(a.quotes_read).read_text(encoding="utf-8").strip()
for b in BOOKS:
    g = run(''', 1),
    ('plan[kept / "orchestrator_verification.json"] =', '''lm = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
lm = [x for x in lm if x.get("record_kind") == "launch" and x.get("execution_id") == "acts_writer_%s_a1#e%d" % (a.part, a.execution)]
if len(lm) != 1:
    sys.exit("REFUSED: %d launch rows for this execution" % len(lm))
plan[kept / "launch_message.txt"] = Path(lm[0]["launch_message"]).read_bytes().replace(b"\\r\\n", b"\\n")
plan[kept / "orchestrator_verification.json"] =''', 1),
])
