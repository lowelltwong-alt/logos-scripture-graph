#!/usr/bin/env python3
"""Sitting 6 of Matthew's confirm lane FC (R265): one field, row 093 strongest_rejected_alternative as it stands in rows_fixed.b9.jsonl, with the lines of the verses it cites.
The verses are taken by script from the field's own words; the WEB's paragraph marks around the opening are printed as witness lines, so nothing has to be looked up. The paper holds neither
the number that stood there before nor a word saying that anything was changed (checked here).
Run from sp_durable:  mk_fc_s6.py OUTDIR      (OUTDIR must not exist)"""
import json, os, re, sys
OUT = sys.argv[1]; R = "Matt/review/r1/"; D, FLD, IT = "M8-Matt-093", "strongest_rejected_alternative", "R001"
if os.path.exists(OUT): sys.exit("STOPPED: %s exists" % OUT)
rd = lambda p: open(p, encoding="utf-8").read()
rows = lambda n: {r["decision_id"]: r for r in map(json.loads, filter(str.strip, rd(R + n).split("\n")))}
now, was = rows("rows_fixed.b9.jsonl")[D], rows("rows_fixed.b8.jsonl")[D]; NOW, WAS = now[FLD].strip(), was[FLD].strip()
gone = set(re.findall(r"\d+:\d+", WAS)) - set(re.findall(r"\d+:\d+", NOW)); assert len(gone) == 1 and NOW != WAS, gone
cited = {(int(a), int(b)) for a, b in re.findall(r"(?<!\d)(\d+)[:.](\d+)(?!\d)", NOW)}; assert 1 <= len(cited) <= 10 and {a for a, _ in cited} == {14}, sorted(cited)
sys.path.insert(0, "Matt/tools"); import matt_lib  # noqa: E402
W = matt_lib.load_witnesses(); line = lambda k, v: " ".join((W[k][v] if isinstance(W[k][v], str) else W[k][v]["text"]).split())
wit = ["%s %d:%d: %s" % (n, *v, line(k, v)) for v in sorted(cited) for n, k in (("RP", "rp"), ("SBLGNT", "sbl"), ("WEB", "web"))]
# the WEB's paragraph marks, from its own file: before which verses of 14:13-14:16 a new paragraph begins
ch, mark, para = 0, False, {}
for l in rd("Matt/Matt_web_clean.txt").split("\n"):
    m = re.match(r"===== MATTHEW (\d+) =====", l)
    if m: ch = int(m[1]); mark = False; continue
    m = re.match(r"\[v\] (\d+) ", l)
    if m: para[(ch, int(m[1]))] = mark; mark = False
    elif l.strip() == "¶": mark = True
    elif l.strip(): mark = False
P = [v for v in ((14, n) for n in range(13, 17)) if para[v]]; N = [v for v in ((14, n) for n in range(13, 17)) if not para[v]]
wit.append("WEB, paragraph marks from 14:13 to 14:16: a new paragraph begins before %s; none begins before %s." % (" and before ".join("%d:%d" % v for v in P), " or before ".join("%d:%d" % v for v in N)))
text = "### %s | passage 093 | row field %s\nNOW:\n%s\nWITNESS:\n%s\n" % (IT, FLD, NOW, "\n".join("- " + x for x in wit))
bad = [x for x in [*gone] + ["changed", "corrected", "correction", "wrong", "older", "before the fix", "previous"] if x in text.replace("WEB, paragraph", "")]; assert not bad, bad
os.makedirs(OUT)
open(OUT + "/sitting_6_part_1.md", "w", encoding="utf-8", newline="\n").write(text)
open(OUT + "/items.json", "w", encoding="utf-8", newline="\n").write(json.dumps([{"kind": "R", "decision": "093", "where": "row field " + FLD, "now": NOW, "witness": wit, "id": IT, "sitting": 6, "part": 1}], ensure_ascii=False, indent=1) + "\n")
print("1 item, verses %s, %d witness lines, %d characters; the earlier number stands nowhere in the paper" % (" ".join("%d:%d" % v for v in sorted(cited)), len(wit), len(text)))
