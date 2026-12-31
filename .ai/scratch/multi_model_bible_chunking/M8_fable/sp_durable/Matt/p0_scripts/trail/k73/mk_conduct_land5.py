import re,sys
from pathlib import Path
K=Path(sys.argv[1]); SP=Path(sys.argv[2])
def rep(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:80]); return t.replace(a,b)
t=(K/"conduct.v1.py").read_text(encoding="utf-8")
t=rep(t,'''closing reports said "no listing and no glob").''','''closing reports said "no listing and no glob": not so for K71; true for K72, which named its content searches itself).''')
t=rep(t,'says_none = bool(report) and bool(re.search(r"\\bno listing\\b", report))','listed = [h for h in hits if h["kind"] != "Grep tool"]; says_none = bool(report) and bool(re.search(r"\\bno listing\\b", report)); told = bool(report) and bool(re.search(r"search", report)); wrong = says_none and (listed or not told)')
t=rep(t,'"self_report_true": not (says_none and hits)','"self_report_true": not wrong')
t=rep(t,'report, " (not so)." if says_none else ".")','(report or "nothing about it").rstrip("."), " - not so." if wrong else ".")')
t=rep(t,'says: \\"%s\\"%s"','says: \\"%s\\"%s"')
(K/"conduct.v2.py").open("x",encoding="utf-8",newline="\n").write(t)
l=(SP/"Matt/p0_scripts/trail/land_lean.v4.py").read_text(encoding="utf-8")
l=rep(l,'"""One landing of a lean record reader with its own plan (land_lean.v4.py, made by mk_lean_k71.py; K71-K73):','"""v5 (mk73a.py): also measures what the reader really ran under E-19 (conduct.v1.py) and says so in the landing row; stops if a step left its own folder. One landing of a lean record reader with its own plan (land_lean.v4.py, made by mk_lean_k71.py; K71-K73):')
l=rep(l,'usage: land_lean.py SP','usage: land_lean.v5.py SP')
l=rep(l,'rc = O / ("record_check_%s.json" % lane); r =','cf = L / ("conduct_%s.json" % lane)\nif not cf.exists(): run([py, str(SP / "Matt/p0_scripts/trail/conduct.v1.py"), lane, str(A), str(O), str(cf)])\nc = json.loads(cf.read_text(encoding="utf-8"))\nif c["hits_outside_own_folder"] or c["transcript"] != A.name: sys.exit("STOP: %s" % c["sentence"])\nrc = O / ("record_check_%s.json" % lane); r =')
l=rep(l,'format(real, ","), calls))\nof =','format(real, ","), calls)) + " " + c["sentence"] + (" The statements_checked numbers are estimates, by the reader\'s own word." if "approximate" in str(r.get("note")) else "")\nof =')
l=rep(l,'(mf, "measure_lean_%s.json")):','(mf, "measure_lean_%s.json"), (cf, "conduct_%s.json")):')
(K/"land_lean.v5.py").open("x",encoding="utf-8",newline="\n").write(l)
