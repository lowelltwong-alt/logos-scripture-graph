"""The kit of the record readers K71, K72 (and K73 if it is granted): the two merged B sittings of ruling R210 (R1 = K71, R2 = K72), on claude-sonnet-5-6 (R231, R235). Derived from the
filed K70 kit by exact replacements with asserted counts; what changes and why:
 every tool reads the lane's own plan, decision_trail/readers/lean_reading_plan.<lane>.v1.json, so that no lane's plan names another lane;
 BRIEF_LEAN.v6.template.md  <- v5: dump_share v5; each fault has an id, the field it stands in and the reader's own replacement words (ruling R208: a reader's own text, put in word for
                               word, keeps that reader's read in force; the campaign's trail check reads id, decision_id, kind, where and fixes [{old, new}]); a thin or false grade says
                               which finding supplies what was missing (R33);
 dump_share.v5.py           <- v4; measure_lean.v5.py <- v4; build_lean_launch.v7.py <- v6 (the model comes from the campaign's launch check, not from this kit);
 land_lean.v4.py            <- v3: measure v5, the record and size named from the lane's plan, and the model read from the run's own transcript, which must be the one ordered.
usage: mk_lean_k71.py SP_MATT OUTDIR   (create-only; writes the five files into OUTDIR)"""
import sys
from pathlib import Path
B, O = Path(sys.argv[1]), Path(sys.argv[2])
def make(src, dst, reps):
    t = (B / src).read_text(encoding="utf-8")
    for old, new, n in reps:
        assert t.count(old) == n, (dst, old[:70], t.count(old), n); t = t.replace(old, new)
    (O / dst).open("x", encoding="utf-8", newline="\n").write(t); print(dst, "ok")
FAULT = ('- A fault is `{"kind": "false|missing", "text": "<exact words of the entry or story; for missing, the sentence it belongs beside, or empty>", "record": '
         '"<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.')
FAULT6 = ('- A fault is `{"id": "{{LANE}}-F1", "decision_id": "...", "kind": "false|missing", "where": "<the field it stands in>", "text": "<exact words of the entry or story; for missing, '
          'the sentence it belongs beside>", "fixes": [{"old": "<exact words that stand there now>", "new": "<the words that should stand in their place>"}], "record": '
          '"<RS|RF|judge|confirm|fixlist|fixlog|endreview|rows|text, and the place>", "why": "<what the record says>"}`.\n'
          '  Number the faults F1, F2, F3 and so on through your whole report. `where` is the name of the field: `story`, `still_open`, `would_change_it`, `outcome`, `escalation`, `ruling/reason`,\n'
          '  or `positions/2/view` for the third position (counted from 0). One fault is about one field; if the same mistake stands in two fields, report it twice.\n'
          '- **Every fault needs `fixes`, in your own words.** Your words may be put into the record exactly as you write them, so write what should stand there: true to the records and complete.\n'
          '  `old` is copied exactly, from within one printed line, and stands in that field only once. For something missing, `old` is the sentence it belongs beside, and `new` is that\n'
          '  sentence with the missing words added. Do not propose a fix that you have not checked against a record.\n'
          '- In `story`, `still_open` and `would_change_it`, write like the text around it: plain words, whole sentences, verses as 12:9. No Greek, no quotation marks, no decision numbers and no codes or\n'
          '  file names. Say "the Sonnet reader", "the Fable reader", "the judge", "the confirm reader" and "the writer". Do not use the words row, lane, tier, packet, pilcrow or fix list there.\n'
          '- If you grade a reason `thin` or `false`, also report what is wrong with it as a fault, with `where` as `ruling/reason`, and end `grade_why` with one sentence: either "<the fault\'s id> supplies\n'
          '  what was missing", if your own fix would make the reason real, or what would still be missing after it. The grade itself is for the reason as it stands now.')
make("review/BRIEF_LEAN.v5.template.md", "BRIEF_LEAN.v6.template.md", [("dump_share.v4.py", "dump_share.v5.py", 1), (FAULT, FAULT6, 1)])
make("p0_scripts/trail/dump_share.v4.py", "dump_share.v5.py", [
    ('"""v4 (mk_lean_k70.py): reads plan k70 and the viewer v5 (rows b8), lane K70 alone.', '"""v5 (mk_lean_k71.py): reads the lane\'s own plan, lean_reading_plan.<lane>.v1.json. v4 (mk_lean_k70.py): read plan k70 and the viewer v5 (rows b8), lane K70 alone.', 1),
    ('"decision_trail/readers/lean_reading_plan.k70.v1.json"', '("decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())', 1)])
make("p0_scripts/trail/measure_lean.v4.py", "measure_lean.v5.py", [
    ('"""v4 (mk_measure_v4.py): plan k70 and the viewer v5, lane K70.', '"""v5 (mk_lean_k71.py): the lane\'s own plan, lean_reading_plan.<lane>.v1.json. v4 (mk_measure_v4.py): plan k70 and the viewer v5, lane K70.', 1),
    ('"decision_trail/readers/lean_reading_plan.k70.v1.json"', '("decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())', 1)])
make("review/build_lean_launch.v6.py", "build_lean_launch.v7.py", [
    ('"""v6 (mk_lean_k70.py): K70 alone,', '"""v7 (mk_lean_k71.py): K71, K72 and K73, each with its own plan (R210, R231, R235); template v6, dump v5. v6 (mk_lean_k70.py): K70 alone,', 1),
    ('choices=["K70"]', 'choices=["K71", "K72", "K73"]', 1),
    ('SH = "Matt/decision_trail/readers/lean_reading_plan.k70.v1.json"', 'SH = "Matt/decision_trail/readers/lean_reading_plan.%s.v1.json" % a.lane.lower()', 1),
    ('"Matt/p0_scripts/trail/dump_share.v4.py"', '"Matt/p0_scripts/trail/dump_share.v5.py"', 1), ('"BRIEF_LEAN.v5.template.md"', '"BRIEF_LEAN.v6.template.md"', 1)])
make("p0_scripts/trail/land_lean.v3.py", "land_lean.v4.py", [
    ('"""One landing of a lean record reader of plan v3 (land_lean.v3.py, made by mk_lean_v3.py): save the final message, measure (measure_lean.v2.py),', '"""One landing of a lean record reader with its own plan (land_lean.v4.py, made by mk_lean_k71.py; K71-K73): save the final message, read the model from the transcript, measure (measure_lean.v5.py),', 1),
    ('py = sys.executable; mf = L / ("measure_%s.json" % lane)\n',
     'py = sys.executable; mf = L / ("measure_%s.json" % lane); plan = json.loads((SP / ("Matt/decision_trail/readers/lean_reading_plan.%s.v1.json" % lane.lower())).read_text(encoding="utf-8"))\n'
     'ran = sorted({(json.loads(l).get("message") or {}).get("model") for l in A.read_text(encoding="utf-8").split("\\n") if l.strip()} - {None, "<synthetic>"})\n'
     'ordered = [x["model"] for x in (json.loads(l) for l in Path(REC).read_text(encoding="utf-8").split("\\n") if l.strip()) if x.get("attempt_id") == "matt_trailread_%s_a1" % lane and x.get("record_kind") == "launch"]\n'
     'if len(ran) != 1 or len(ordered) != 1 or ran != ordered: sys.exit("STOP: the transcript names %s, the launch row ordered %s" % (ran, ordered))\n', 1),
    ('"Matt/p0_scripts/trail/measure_lean.v3.py"', '"Matt/p0_scripts/trail/measure_lean.v5.py"', 1),
    ('(decisions %s-%s of 8d5d8b89d923, plan v3)', '(decisions %s of %s, plan lean_reading_plan.%s.v1, %s characters; model read from the transcript: %s)', 1),
    ('Measured on landing against rc_view.v3: share %.1f%%, %s (measure_lean.v2.py).', 'Measured on landing against rc_view.v5: share %.1f%%, %s (measure_lean.v5.py).', 1),
    ('% (lane, ids[0], ids[-1], g["real"]', '% (lane, ", ".join(ids), plan["disputes_sha256"][:12], lane.lower(), format(plan["chars"], ","), ran[0], g["real"]', 1),
    ('"--model", "claude-sonnet-5-5"', '"--model", ran[0]', 1)])
