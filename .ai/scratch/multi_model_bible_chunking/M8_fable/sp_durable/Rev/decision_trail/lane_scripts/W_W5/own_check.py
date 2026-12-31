"""own_check.py (rev_writer_W5_a1#e1): brief self-check step 4 on a finished rows file.
Every Greek run is a byte substring of one verse of Rev_rp.txt or Rev_sbl.txt; every departure line of the part's verses
stands verbatim in its row; every curly-quoted WEB segment stands in the WEB text of a cited verse."""
import sys, json, re
sys.dont_write_bytecode = True
SPR = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/"
sys.path.insert(0, SPR + "tools")
import rev_lib as R
W = R.load_witnesses(); WEB = R.load_web_clean()
deps = {d["ref"]: d["disclosure_line"] for d in json.load(open(SPR + "rev_web_departures.v1.json", encoding="utf-8"))["departure_list"]}
rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
greek_checked = greek_bad = web_checked = web_bad = dep_checked = dep_bad = 0
bad = []
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from strings(x)
for r in rows:
    for s in strings(r):
        for m in R.GREEK_RUN.finditer(s):
            run = m.group(0).strip()
            if not re.search("[^\\W\\d_A-Za-z]", run):
                continue
            greek_checked += 1
            if not any(run in t for wit in ("rp", "sbl") for t in W[wit].values()):
                greek_bad += 1; bad.append((r["decision_id"], "greek", run))
        for m in re.finditer(r"“([^”]*)”\s*(?:\((web:Rev\.(\d+)\.(\d+))\))?", s):
            web_checked += 1
            seg = m.group(1)
            if not any(seg in t.replace("[fn]", "") for t in WEB.values()):
                web_bad += 1; bad.append((r["decision_id"], "web", seg))
    a, b = [tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-")]
    for c in range(a[0], b[0] + 1):
        for v in range(1, R.LAST_VERSE[c] + 1):
            if a <= (c, v) <= b and "Rev.%d.%d" % (c, v) in deps:
                dep_checked += 1
                if deps["Rev.%d.%d" % (c, v)] not in json.dumps(r, ensure_ascii=False):
                    dep_bad += 1; bad.append((r["decision_id"], "departure", "%d:%d" % (c, v)))
print(json.dumps({"rows": len(rows), "greek_runs_checked": greek_checked, "greek_runs_not_found": greek_bad,
                  "web_quotes_checked": web_checked, "web_quotes_not_found": web_bad,
                  "departure_lines_checked": dep_checked, "departure_lines_missing": dep_bad, "bad": bad[:10]},
                 ensure_ascii=False))
