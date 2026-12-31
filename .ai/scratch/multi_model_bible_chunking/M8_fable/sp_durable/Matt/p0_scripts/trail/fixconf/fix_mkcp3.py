"""mk_confirm_packets.py third version: the writer's byte check compares with the writer's first draft (review/r1/reviewed_rows.jsonl, the rows whose spans the entry lists), leaving out only what the generator's own CREDIT pattern removes. usage: fix_mkcp3.py IN OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:70], t.count(old)); t = t.replace(old, new)
rep('''def w_writer(d, now):
    r = R7[d]; js = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]
    return ["By script: row %s field %s (%d characters) stands whole and byte for byte in NOW: %s" % (r["decision_id"], k, len(r[k]), "yes" if (r[k] in now or js(r[k]) in now) else "NO") for k in ("strongest_rejected_alternative", "boundary_rationale", "device_notes") if isinstance(r.get(k), str) and r.get(k)] + fixitems(now)''',
'''import ast
_g = (B / "p0_scripts/trail/gen_disputes.v_k14.py").read_text(encoding="utf-8"); _a = next(n for n in ast.parse(_g).body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "CREDIT")
CREDIT = eval(compile(ast.Expression(_a.value), "gen_disputes.v_k14.py", "eval"), {"re": re})
RVW = {}
for _r in L("review/r1/reviewed_rows.jsonl"): RVW.setdefault(_r["span"], []).append(_r)
def w_writer(d, now):
    js = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]; out = []
    for sp in E[d]["spans"][1:] or E[d]["spans"]:
        for r in RVW.get(sp, []):
            for k in ("strongest_rejected_alternative", "boundary_rationale", "device_notes"):
                v = r.get(k)
                if not isinstance(v, str) or not v: continue
                c = CREDIT.sub("", v).strip(); ok = "yes" if (v in now or js(v) in now) else ("yes, all but the witness-credit sentence, which the generator leaves out" if c and (c in now or js(c) in now) else "NO")
                out.append("By script: the writer's first draft (reviewed_rows.jsonl, %s %s) field %s (%d characters) stands whole and byte for byte in NOW: %s" % (r["decision_id"], r["span"], k, len(v), ok))
    return out + fixitems(now)''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
