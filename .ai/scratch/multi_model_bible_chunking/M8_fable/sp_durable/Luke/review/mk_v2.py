"""Make the second versions of the assembler, the template and the builder from the first by counted edits (the joins between sittings).
The first versions stay as they are: the running Sonnet sittings pin them. Create-only.
What is new: a sitting's verses are the verses of its rows, so two places apart can be read together; join packets (91, 92) give
join_review.json; --join-readings works them into the joined record: for a row read twice by one reader, the verdict that asks for a change
stands, the closer of the two closeness calls stands, the join's own seam comes from the reading that saw both sides, and both
readings are kept whole under join_readings."""
from pathlib import Path
H = Path(__file__).resolve().parent


def make(src, dst, pairs):
    t = (H / src).read_bytes().decode("utf-8")
    for a, b in pairs:
        assert t.count(a) == 1, (src, t.count(a), a[:70]); t = t.replace(a, b)
    with open(H / dst, "xb") as fh: fh.write(t.encode("utf-8"))


MERGE = '''def merge_joins(files, jfiles, jman, jrows, rows, lanes):
    """Work one reader's join packets into its sitting files, in memory. Returns (files, what each reading said)."""
    F = {n: json.loads(t) for n, t in files.items()}; told, i = [], 0; pos = {r["decision_id"]: k for k, r in enumerate(rows)}
    where = {x["decision_id"]: (n, k) for n, d in F.items() if n[0] == "R" for k, x in enumerate(d["rows"])}
    for p in jman["packets"]:
        mine = jrows[i:i + p["rows"]]; i += p["rows"]; s, r = (json.loads(jfiles["%s%02d.json" % (k, p["n"])]) for k in "SR")
        files_of = [where[x["decision_id"]][0] for x in mine]; k = next(q for q in range(1, len(mine)) if files_of[q] != files_of[q - 1])
        a, b = mine[k - 1]["span"].split("-")[-1], mine[k]["span"].split("-")[0]; seam = "/".join("%s:%s" % tuple(v.split(".")[1:]) for v in (a, b)); said = {}
        for n in (files_of[k - 1], files_of[k]):
            d = F["S" + n[1:]]; said[n[1:3]] = "seam" if seam in d["seams"] else "unsure" if seam in d["unsure"] else "no seam"
            for q in ("seams", "unsure"): d[q] = [x for x in d[q] if x != seam] + ([seam] if seam in s[q] else [])
        one = {"packet": p["n"], "lane": lanes.get(p["n"]), "join": seam, "this_reading": "seam" if seam in s["seams"] else "unsure" if seam in s["unsure"] else "no seam", "sittings": said, "rows": []}
        for x in r["rows"]:
            n, q = where[x["decision_id"]]; old = F[n]["rows"][q]; one["rows"].append({"decision_id": x["decision_id"], "sitting": old, "this_reading": x})
            new = dict(x if x["verdict"] == "change" and old["verdict"] == "keep" else old); new["closeness"] = max((old["closeness"], x["closeness"]), key=CLOSE.index); F[n]["rows"][q] = new
        F[files_of[k]]["end_review"] = F[files_of[k]]["end_review"] + r["end_review"]; told.append(one)
    return {n: json.dumps(d, ensure_ascii=False) for n, d in F.items()}, told


def selftest():
'''
TEST = '''    X = lambda d, span: {"decision_id": d, "span": span}  # noqa: E731
    jm = {"packets": [{"n": 91, "rows": 2}]}; jr = [X(*R[1]), X(*R[2])]; rw = [X(*q) for q in R]
    def both_ways(s91, r91, s1=S1, s2=S2):
        f = {"S01.json": json.dumps(s1), "S02.json": json.dumps(s2), "R01.json": json.dumps({"packet": 1, "rows": [K("A-1"), K("A-2", closeness="close")], "open_end_rulings": E, "end_review": []}), "R02.json": json.dumps({"packet": 2, "rows": [K("B-1")], "end_review": []})}
        g, told = merge_joins(f, {"S91.json": json.dumps(s91), "R91.json": json.dumps(r91)}, jm, jr, rw, {91: "J"})
        return assemble(raw, man, g, "claude-fable-5-2", web, TX, None, J), told
    y, told = both_ways({"packet": 91, "seams": [], "unsure": []}, {"rows": [B("A-2", ["Luke.1.5-Luke.1.12"], closeness="very close"), B("B-1", ["Luke.1.5-Luke.1.12"])], "end_review": [{"verse": "1:9", "what": "x"}]})
    if [q["verdict"] for q in y["rows"]] != ["keep", "change", "change"] or [q["closeness"] for q in y["rows"]] != ["clear", "very close", "clear"]: bad.append("a join reading's change stands")
    if y["rows"][1]["my_reading_first"] != "Luke.1.5-Luke.1.12" or told[0]["sittings"] != {"01": "no seam", "02": "seam"} or told[0]["this_reading"] != "no seam" or len(y["end_review"]) != 1 or not y["coverage"]["once"]: bad.append("the join's seam comes from the join reading")
    y, told = both_ways({"packet": 91, "seams": ["1:8/1:9"], "unsure": []}, {"rows": [K("A-2"), K("B-1")], "end_review": []}, s2=dict(S2, seams=[]))
    if y["rows"][2]["my_reading_first"] != "Luke.1.9-Luke.1.12" or y["rows"][1]["closeness"] != "close" or y["packet_edges_marked_on_one_side_only"]: bad.append("a join marked by the join reading only")
    apart = [(1, v) for v in (1, 2, 3, 4, 9, 10, 11, 12)]; ar = raw.split(b"\\n"); ar = ar[0] + b"\\n" + ar[2] + b"\\n"; am = {"rows_file_sha256": hashlib.sha256(ar).hexdigest(), "open_ends": [], "packets": [{"n": 91, "rows": 1}, {"n": 92, "rows": 1}]}
    f = {"S91.json": json.dumps({"packet": 91, "seams": [], "unsure": []}), "S92.json": json.dumps({"packet": 92, "seams": [], "unsure": []}), "R91.json": json.dumps({"packet": 91, "rows": [K("A-1")], "end_review": []}), "R92.json": json.dumps({"packet": 92, "rows": [K("B-1")], "end_review": []})}
    try: assemble(ar, am, f, "claude-fable-5-2", web, TX, (91, 92))
    except SystemExit as x: bad.append("two places apart: %s" % x)
    print(json.dumps({"selftest": "FAIL" if bad else "PASS", "cases": len(T) + 9, "fails": bad}, ensure_ascii=False)); return 1 if bad else 0
'''
make("assemble_review.py", "assemble_review.v2.py", [
    ('usage: assemble_review.py --out OUT', 'Version 2 (mk_v2.py): join packets, see --join-readings "J=DIR:91-92" with --join; alone they give OUT/join_review.json.\nusage: assemble_review.v2.py --out OUT'),
    ('    lo, hi = cover(rows[0]["span"], W, "row")[0], cover(rows[-1]["span"], W, "row")[1]; part = [v for v in web if lo <= v <= hi]\n',
     '    part = []\n    for r in rows: x, y = cover(r["span"], W, "row"); part += [v for v in web if x <= v <= y]\n'),
    ('inner = {v for v in own if lo <= v <= hi}', 'inner = own & set(part)'),
    ('def selftest():\n', MERGE),
    ('    print(json.dumps({"selftest": "FAIL" if bad else "PASS", "cases": len(T) + 5, "fails": bad}, ensure_ascii=False)); return 1 if bad else 0\n', TEST),
    ('"--join", "--to"): ap', '"--join", "--to", "--join-readings"): ap'),
    ('        target = Path(a.to)\n', '''        target = Path(a.to); told = []
        if a.join_readings:
            jk = HERE / "r1/joins/packets"; jm = json.loads((jk / "packets.json").read_text(encoding="utf-8")); jraw = (jk.parent / "reviewed_rows.jsonl").read_bytes(); jf, lanes = {}, {}
            for x in a.join_readings.split(","):
                lane, rest = x.split("=", 1); d, r = rest.rsplit(":", 1); lo, hi = two(r); got = take(d, lo, hi); jf.update(got); lanes.update({n: lane for n in range(lo, hi + 1)})
                sit.append({"lane": lane, "packets": r, "files": {n: hashlib.sha256(t.encode("utf-8")).hexdigest() for n, t in sorted(got.items())}})
            assemble(jraw, jm, jf, a.reviewer_model, web, T, (91, 92))
            files, told = merge_joins(files, jf, jm, [json.loads(q) for q in jraw.decode("utf-8").split("\\n") if q], [json.loads(q) for q in raw.decode("utf-8").split("\\n") if q], lanes)
'''),
    ('rng = two(a.packets_range); files = take(a.out, *rng); target = Path(a.out) / "part_review.json"', 'rng = two(a.packets_range); files = take(a.out, *rng); target = Path(a.out) / ("join_review.json" if rng[0] > 90 else "part_review.json")'),
    ('a.reviewer_model, web, T, rng, sit)\n', 'a.reviewer_model, web, T, rng, sit)\n    if a.join and told: j["join_readings"] = told\n'),
])
t = (H / "BRIEF_READER.template.md").read_text(encoding="utf-8")
make("BRIEF_READER.template.md", "BRIEF_READER.template.v2.md", [
    ("**This sitting is packets {{FIRST}} to {{LAST}}: Luke {{RANGE}}, {{MY_ROWS}} rows.** The other sittings\ntake the rest.", "{{SITTING}}"),
    ("`SP\\Luke\\review\\assemble_review.py` (it writes only\n  `{{OUT}}\\part_review.json`)", "`SP\\Luke\\review\\assemble_review.v2.py` (it writes only\n  `{{OUT}}\\part_review.json` and `{{OUT}}\\join_review.json`)"),
    ("For each packet nn from {{FIRST}} to {{LAST}}:", "For each packet nn, {{EACH}}:"),
    ("Run `python -B SP\\Luke\\review\\assemble_review.py --out {{OUT}} --reviewer-model {{MODEL}} --packets-range {{PRANGE}}`, with SP written\nout in full. It checks", "{{RUN}}, with SP written out in full. It checks"),
    ("then writes `{{OUT}}\\part_review.json`. If it refuses", "then writes {{WRITES}}. If it refuses"),
    ("Do not write or edit `part_review.json` by hand.", "Do not write or edit {{WRITES}} by hand."),
    ('"part_review_sha256": "<sha256 of part_review.json>"', '"review_sha256": {"<each file the assembler wrote>": "<its sha256>"}'),
])
make("build_reader_launch.py", "build_reader_launch.v2.py", [
    ('usage: build_reader_launch.py --lane S1|S2|S3|F1|F2|F3', 'Version 2 (mk_v2.py): F1 and F2 also take a join packet, and lane J (Sonnet) reads the two joins alone.\nusage: build_reader_launch.v2.py --lane J|F1|F2|F3'),
    ('SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 11)}', 'SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 11)}; JOIN = {"J": [91, 92], "F1": [91], "F2": [92], "F3": []}'),
    ('def pins(lo, hi):\n', 'def pins(lane, lo, hi):\n'),
    ('mine = [k for k in man["packets"] if lo <= k["n"] <= hi]; p = []\n', 'mine = [k for k in man["packets"] if lo <= k["n"] <= hi and lane != "J"]; p = []\n    jm = json.loads((HERE / ROUND / "joins/packets/packets.json").read_text(encoding="utf-8")); mine += [dict(k, dir="joins/packets") for k in jm["packets"] if k["n"] in JOIN[lane]]\n    if jm["taken_from_sha256"] != man["rows_file_sha256"]: raise SystemExit("REFUSED: the join packets were built from other rows")\n'),
    ('f = "Luke/review/%s/packets/%s" % (ROUND, k[q]["file"])', 'f = "Luke/review/%s/%s/%s" % (ROUND, k.get("dir", "packets"), k[q]["file"])'),
    ('    base = "Luke/review/%s/" % ROUND\n', '    base = "Luke/review/%s/" % ROUND\n    if JOIN[lane]: p += [(base + "joins/packets/packets.json", "for assemble_review.v2.py", "the list of the packets numbered 91 and 92"), (base + "joins/reviewed_rows.jsonl", "for assemble_review.v2.py; never open it", "the rows of packets 91 and 92, as data")]\n'),
    ('          ("Luke/review/assemble_review.py", "RUN', '          ("Luke/review/assemble_review.v2.py", "RUN'), ('writes your part_review.json"', 'writes your review file"'),
    ('choices=[r + s for r in "SF" for s in "123"]', 'choices=list(JOIN)'),
    ('SITTING[a.lane[1]]; att', 'SITTING.get(a.lane[1:], (1, 11)); att'), ('MODEL[a.lane[0]]', 'MODEL["F" if a.lane[0] == "F" else "S"]'),
    ('P, led = pins(lo, hi)', 'P, led = pins(a.lane, lo, hi)'),
    ('ext = wj["extracts"][lo - 1:hi]\n', 'need = set(range(lo, hi + 1)) if a.lane != "J" else {4, 5, 8, 9}; need |= {5} if a.lane == "F1" else {9} if a.lane == "F2" else set(); ext = [e for n, e in enumerate(wj["extracts"], 1) if n in need]\n'),
    ('    fill = {', '''    cmd = lambda x: "`python -B SP\\\\Luke\\\\review\\\\assemble_review.v2.py --out %s --reviewer-model %s %s`" % (out, model, x)  # noqa: E731
    jn = JOIN[a.lane]; own = [k for k in mine if k["n"] < 90]; jj = [k for k in mine if k["n"] > 90]; jcmd = jn and cmd("--packets SP\\\\Luke\\\\review\\\\r1\\\\joins\\\\packets --packets-range %d-%d" % (jn[0], jn[-1]))
    if a.lane == "J":
        sit = "**This is a short separate reading: packets 91 and 92, Luke %s and %s, 8 rows.** Other readings\\ntake the rest." % tuple(k["range"] for k in jj); each, run, wr = "91 and then 92", "Run " + jcmd, "`%s\\\\join_review.json`" % out
    else:
        sit = "**This sitting is packets %02d to %02d: Luke %s-%s, %d rows%s.** The other sittings\\ntake the rest.%s" % (lo, hi, own[0]["range"].split("-")[0], own[-1]["range"].split("-")[1], sum(k["rows"] for k in own), ", and one short extra packet, %d: Luke %s, 4 rows" % (jn[0], jj[0]["range"]) if jn else "",
              " Packet %d overlaps your last packet and runs on into the next sitting's verses. Two of its rows are also in packet %02d: judge them again there, with the wider view, and let the two verdicts differ if they do." % (jn[0], hi) if jn else "")
        each, run, wr = "from %02d to %02d%s" % (lo, hi, ", and then %d" % jn[0] if jn else ""), "Run " + cmd("--packets-range %d-%d" % (lo, hi)) + (", and then " + jcmd if jn else ""), "`%s\\\\part_review.json`" % out + (", or `join_review.json` for packet %d" % jn[0] if jn else "")
    fill = {"{{SITTING}}": sit, "{{EACH}}": each, "{{RUN}}": run, "{{WRITES}}": wr, '''),
    ('"{{RANGE}}": "%s-%s" % (mine[0]["range"].split("-")[0], mine[-1]["range"].split("-")[1]),', '"{{RANGE}}": ", ".join(k["range"] for k in mine),'),
    ('"{{CALLS}}": "120"', '"{{CALLS}}": "40" if a.lane == "J" else "130"'),
    ('(HERE / "BRIEF_READER.template.md")', '(HERE / "BRIEF_READER.template.v2.md")'),
])
print("three second versions written")
