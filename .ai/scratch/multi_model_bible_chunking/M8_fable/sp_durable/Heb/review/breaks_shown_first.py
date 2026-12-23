"""Which of our breaks had each full reader's papers printed before the reader divided the text? Measured on the run's own record: the launch message and every tool result up to the moment named below.
named: written as a break (5:10/5:11). edge: the end or start of a verse range (5:11-6:20). verse: only the number of the verse where a passage of ours opens, as in a list of places of a word. not printed: none of these. The verse numbers of the Bible text itself are not counted.
usage: breaks_shown_first.py HEB_FOLDER RF_RECORD.jsonl RS_RECORD.jsonl OUT.json"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); H, RF, RS, O = (Path(x) for x in sys.argv[1:5]); rd = lambda p: (H / p).read_text(encoding="utf-8")
V = [l.split("\t")[0][4:].replace(".", ":") for l in rd("Heb_rp.txt").split("\n") if l.startswith("Heb.")]; at = {v: i for i, v in enumerate(V)}; nm = lambda i: "%s/%s" % (V[i - 1], V[i]); sq = lambda s: re.sub(r"[\s\\\"]+", "", s)
OUR = [nm(at[json.loads(x)["span"].split("-")[0][4:].replace(".", ":")]) for x in rd("review/Heb_rows.v1.jsonl").split("\n")[1:] if x]
RANGE = re.compile(r"(?<![\d:.])(?:Heb\.)?(\d{1,2})[:.](\d{1,2})\s?[-–]\s?(?:(?:Heb\.)?(\d{1,2})[:.])?(\d{1,2})(?![\d:.]\d|\d)"); SEAM = re.compile(r"(?<![\d:.])(\d{1,2}:\d{1,2})/(\d{1,2}:\d{1,2})(?!\d)"); POINT = re.compile(r"(?<![\d:.\-–/])(\d{1,2}:\d{1,2})(?![\d\-–/:])")
def read(rec, brief, stop):
    F = {"the plan": sq(rd("book_strategy_Heb.md")), "the instructions": sq(rd("review/BRIEF_%s.md" % brief))}; got = {}; n = 0; mail = []
    def where(t, m): k = sq(t[max(0, m.start() - 12):m.end() + 12]); return [f for f, x in F.items() if k in x][:1]
    def look(t):
        def put(b, kind, m):
            w = where(t, m)
            if kind == "verse" and not w: return
            got.setdefault(b, {}).setdefault(kind, set()).update(w or ["another paper"])
        for m in RANGE.finditer(t):
            a, b = "%s:%s" % m.group(1, 2), "%s:%s" % (m.group(3) or m.group(1), m.group(4))
            if a in at and b in at and at[a] <= at[b]:
                if at[a]: put(nm(at[a]), "edge", m)
                if at[b] + 1 < len(V): put(nm(at[b] + 1), "edge", m)
        for m in SEAM.finditer(t):
            if m.group(2) in at and at[m.group(2)] and V[at[m.group(2)] - 1] == m.group(1): put(m.group(0), "named", m)
        for m in POINT.finditer(t):
            if m.group(1) in at and at[m.group(1)]: put(nm(at[m.group(1)]), "verse", m)
    for l in open(rec, encoding="utf-8"):
        m = json.loads(l); c = (m.get("message") or {}).get("content")
        if (m.get("timestamp") or "")[:19] >= stop: break
        if m.get("type") != "user": continue
        for b in [{"type": "text", "text": c}] if isinstance(c, str) else c or []:
            q = b.get("text") or "" if b.get("type") == "text" else b.get("content") if b.get("type") == "tool_result" else ""; q = q if isinstance(q, str) else " ".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); n += b.get("type") == "tool_result"; look(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q))
    return {b: next(k for k in ("named", "edge", "verse") if k in g) for b, g in got.items()}, {b: sorted(set().union(*(v for k, v in g.items() if k != "verse" or len(g) == 1))) for b, g in got.items()}, n
STOP = {"RF": ("2026-12-14T16:11:39", "Fable saved its whole division"), "RS": ("2026-12-14T16:08:15", "the first words of a row of ours came on Sonnet's screen")}
k1, w1, n1 = read(RF, "RF", STOP["RF"][0]); k2, w2, n2 = read(RS, "RS", STOP["RS"][0]); assert {b: k1.get(b) for b in OUR} == {b: k2.get(b) for b in OUR}, "the two readers' papers differ"
own = [m.group(1) for m in (re.match(r"(\d+:\d+)", x) for x in re.split(r"\s*\|\s*|\n", rd("freeze/first_divisions_2026-12-21/RF_my_reading_first.txt"))) if m]; own = {nm(at[v]) for v in own if at[v]}
ch, par, on = 0, set(), False
for l in rd("Heb_web_clean.txt").split("\n"):
    m = re.match(r"=+ HEBREWS (\d+)", l); ch = int(m.group(1)) if m else ch; on = on or "¶" in l; m = re.search(r"\[v\] (\d+)", l)
    if m:
        v = "%d:%s" % (ch, m.group(1)); on and at.get(v) and par.add(nm(at[v])); on = False
B = [{"break": b, "printed": k1.get(b, "not printed"), "printed_in": w1.get(b, []), "english_paragraph_mark_there": b in par, "fable_drew_it_first": b in own} for b in OUR]; T = lambda ks: [sum(x["fable_drew_it_first"] for x in B if x["printed"] in ks), sum(x["printed"] in ks for x in B)]
packet = [x["break"] for x in B if "the instructions" in x["printed_in"]]; other = [b for b, k in k1.items() if k in ("named", "edge") and b not in OUR]
o = {"schema": "m8_heb_breaks_shown_first.v1", "book": "Heb", "what": "Which of our 62 breaks the papers of the two full readers had printed before the reader divided the text. Measured by breaks_shown_first.py on the runs' own records. Both readers had the same papers: the plan (book_strategy_Heb.md) and the instructions (BRIEF_RF.md, BRIEF_RS.md).",
     "measured_up_to": {k: {"time": v[0] + "Z", "when": v[1], "tool_results_read": n} for (k, v), n in zip(STOP.items(), (n1, n2))}, "fable_drew_of": {"all": T(("named", "edge", "verse", "not printed")), "named_as_a_break": T(("named",)), "edge_of_a_verse_range": T(("edge",)), "printed_either_way": T(("named", "edge")), "not_printed_either_way": T(("verse", "not printed")), "only_the_verse_number": T(("verse",)), "not_printed_at_all": T(("not printed",))},
     "packet_ranges_in_the_instructions": {"our_breaks": packet, "fable_drew": sum(b in own for b in packet), "fable_drew_of_the_other": [sum(b in own for b in OUR if b not in packet), len(OUR) - len(packet)]}, "other_edges_printed_that_are_not_ours": {"count": len(other), "fable_drew": sorted(b for b in other if b in own)}, "drawn_but_not_ours": {b: k1.get(b, "not printed") for b in sorted(own) if b not in OUR},
     "number_of_our_passages_told_to_both": 63, "english_paragraph_marks": {"at_a_verse": len(par), "our_breaks": sum(b in par for b in OUR), "of_the_breaks_drawn_that_were_not_printed_either_way": sum(b in par and b in own for b in OUR if k1.get(b) not in ("named", "edge")), "shown_to": "Fable, with the text, before its division"},
     "sonnet": "The list of all 63 of our passages, with their verse ranges, came on its screen at 2026-12-14T16:08:19Z, before it had read the letter. It wrote every reading down later. So no agreement is counted for it.", "confirm_readers": "C1 and C2 judged changes of wording and made no division. C3's text packets were headed with our passages, so its word on an edge is a judgment on our break, not a break it found.", "breaks": B}
O.write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: v for k, v in o.items() if k not in ("breaks", "what")}, ensure_ascii=False, indent=1))
