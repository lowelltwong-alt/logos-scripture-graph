"""Which of our breaks the readers had been shown in their own papers before they made their first division, and what that does to the counts.
Two sources: the briefs and pages themselves, and named_first.py, which read each reader's own record for what the book plan and other papers had named before it marked a part.
usage, from sp_durable: shown_breaks.py NAMED_FIRST.json OUT.json [DISPUTES_IN DISPUTES_OUT CHANGES_OUT]"""
import json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(Path(__file__).resolve().parent)); import first_marks as M
R = M.R; t, c = M.t, M.c; IN = [t(c(a["span"].split("-")[1])) + "/" + t(c(b["span"].split("-")[0])) for a, b in zip(R, R[1:])]; V = M.B / "review"
C = {k: {s for d in M.load("review/r1/reader_%s/S*.json" % k) for s in d["seams"]} for k in "FS"}; C["C"] = {t(c(x["after"])) + "/" + t(c(x["before"])) for d in M.load("review/r1/confirm_C*_out/D*.json") for x in d["edges"]}; U = M.UNSURE
B = [(V / n).read_text(encoding="utf-8") for n in ("BRIEF_READER_F_e2.md", "BRIEF_READER_S.md")]; ex = '"seams": ["7:30/7:31", "8:9/8:10"], "unsure": ["8:13/8:14"]'; ex2 = '["Mark.8.14-Mark.8.17", "Mark.8.18-Mark.8.21"]'; assert all(ex in b and ex2 in b for b in B)
P = json.loads((V / "r1/packets/packets.json").read_text(encoding="utf-8")); P = P if isinstance(P, list) else P["packets"]; assert all("Mark %s, %s rows" % (p["range"], p["rows"]) in b for p in P for b in B)
STORY = [  # the sentences that leaned on a mark at such a place
    ("W5-001", "story", "The end was drawn by both reviewers.", "The end was drawn by both reviewers, but their instructions had named it in an example, by our mistake."),
    ("W5-003", "story", "Both reviewers drew the break at 8:9/8:10 before seeing ours.", "Both reviewers drew the break at 8:9/8:10, but their instructions had named it in an example, by our mistake."),
    ("W5-004", "story", "Before seeing our division, both reviewers drew the breaks we have.", "Both reviewers drew the breaks we have, but their instructions had named both in an example, by our mistake."),
    ("W5-005", "story", "Both edges of this talk in the boat, 8:14-21, were drawn by both reviewers before seeing ours.", "Both edges of this talk in the boat, 8:14-21, were drawn by both reviewers, but examples in their instructions had shown both, by our mistake."),
    ("W5-006", "story", "The healing of the blind man at Bethsaida, 8:22-26, is secure as a section: both reviewers drew both edges before seeing ours.", "The healing of the blind man at Bethsaida, 8:22-26, isn't disputed as a section. Both reviewers drew both edges, but an example in their instructions had shown the start, by our mistake."),
    ("W6-003", "story", "A third reader, the confirm reader, drew the break at 9:27/9:28 before seeing our rows.", "A third reader, the confirm reader, drew the break at 9:27/9:28, but its pages had shown that a stretch began or ended there, by our mistake."),
    ("W6-003", "still_open", "the confirm reader drew a break there.", "the confirm reader drew a break there, but its pages had shown the place."),
    ("W6-004", "story", "A third reader, who checked the corrected text, drew the break before seeing our rows.", "A third reader, who checked the corrected text, drew the break, but its pages had shown the place, by our mistake.")]
WAY = {"example": ["7:30/7:31", "8:9/8:10", "8:13/8:14"], "second example": ["8:21/8:22"], "parts": [a["range"].split("-")[1] + "/" + b["range"].split("-")[0] for a, b in zip(P, P[1:])], "context": []}; W = set()
for p in sorted((V / "r1/confirm_packet").glob("P*_text.md")):
    L = [(m[1], bool(m[2])) for m in re.finditer(r"^## (\d+:\d+)( \(context\))?", p.read_text(encoding="utf-8"), re.M)]
    for (a, x), (b, y) in zip(L, L[1:]):
        if a + "/" + b in IN: W.add(a + "/" + b)
        if x != y: WAY["context"].append(a + "/" + b)
WAY["context"] = sorted(set(WAY["context"]), key=lambda s: tuple(map(int, s.split("/")[0].split(":")))); assert all(s in IN for w in WAY.values() for s in w)
two = lambda S: {"breaks": len(S), "Fable_drew": sum(s in C["F"] for s in S), "Sonnet_drew": sum(s in C["S"] for s in S), "both_drew": sum(s in C["F"] and s in C["S"] for s in S), "both_drew_and_neither_was_unsure": sum(s in C["F"] and s in C["S"] and s not in U["F"] | U["S"] for s in S), "neither_drew": sum(s not in C["F"] | C["S"] for s in S)}
one = lambda S: {"breaks": len(S), "drew": len(S & C["C"]), "unsure_only": len((S & U["C"]) - C["C"]), "no_mark": len(S - C["C"] - U["C"])}
less = lambda *w: [s for s in IN if s not in {x for q in w for x in WAY[q]}]
N = {"two_full_readers": {"all": two(IN), "without_the_example": two(less("example")), "without_both_examples": two(less("example", "second example")), "without_both_examples_and_the_joins_of_their_parts": two(less("example", "second example", "parts"))}, "confirm_readers": {"all_shown_on_both_sides": one(W), "shown_by_the_word_context": one(set(WAY["context"])), "without_those": one(W - set(WAY["context"]))}}
NF = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); NC = {**NF["C1"]["breaks"], **NF["C2"]["breaks"]}; OWN = {x for q in ("example", "second example", "parts") for x in WAY[q]}; EDGE = ("named", "edge")
seen = {"F": {x for x in IN if x in OWN or NF["F"]["breaks"][x]["anywhere"] in EDGE}, "S": {x for x in IN if x in OWN or NF["S"]["breaks"][x]["anywhere"] in EDGE}, "C": {x for x in W if x in WAY["context"] or NC[x]["anywhere"] in EDGE}}; drew = lambda x: [k for k in "FSC" if x in C[k]]  # noqa: E731
EITHER = [x for x in IN if x in seen["F"] | seen["S"]]; NEITHER = [x for x in IN if x not in seen["F"] | seen["S"]]; FAIR = {x: [k for k in drew(x) if x not in seen[k]] for x in IN}
for k, n in (("F", "Fable"), ("S", "Sonnet")):
    late = [x for x in IN if NF[k]["breaks"][x]["part"] > 1]; pl = [x for x in late if NF[k]["breaks"][x]["in_the_plan"] in EDGE]; no = [x for x in IN if x not in seen[k]]; cn = lambda S: {"breaks": len(S), "drew": sum(x in C[k] for x in S), "unsure_only": sum(x in U[k] and x not in C[k] for x in S), "no_mark": sum(x not in C[k] | U[k] for x in S)}  # noqa: E731
    N["two_full_readers"][n] = {"parts_2_to_11": cn(late), "named_in_the_plan_or_edge_of_a_verse_range_there": cn(pl), "not_so_named_in_the_plan": cn([x for x in late if x not in pl]), "shown_nowhere_in_the_whole_book": cn(no)}
N["two_full_readers"]["shown_to_one_or_both_in_any_way"] = two(EITHER); N["two_full_readers"]["shown_to_neither"] = two(NEITHER); N["confirm_readers"]["shown_in_no_way"] = one(W - seen["C"]); N["confirm_readers"]["shown_in_any_way"] = one(W & seen["C"])
# three hints stood in every text page: SBLGNT opens some verses with a capital letter, probably where its paragraphs open (inferred); the WEB repeats its opening quotation mark at a new paragraph inside a running speech; and the chapter numbers
first = lambda x: next((y for y in unicodedata.normalize("NFD", x) if y.isalpha()), ""); CAPS = {t(c(l.split("\t", 1)[0])) for l in (M.B / "Mark_sbl.txt").read_text(encoding="utf-8").split("\n") if l.startswith("Mark.") and first(l.split("\t", 1)[1]).isupper()}; op = lambda x: x.split("/")[1]  # noqa: E731
at_c, off_c = [x for x in IN if op(x) in CAPS], [x for x in IN if op(x) not in CAPS]; other = CAPS - {op(x) for x in IN} - {"1:1"}; oc = lambda k: sum(op(x) in other for x in C[k]); bd = lambda S: [sum(x in C["F"] and x in C["S"] for x in S), len(S)]  # noqa: E731
raw = (M.B / "Mark_web_clean.txt").read_text(encoding="utf-8"); ch, WT = 0, {}
for l in raw.split("\n"):
    m = re.match(r"=+ MARK (\d+) =+$", l); w = re.match(r"\s*\[v\] (\d+)(.*)", l)
    if m: ch = m[1]
    elif w: cur = "%s:%s" % (ch, w[1]); WT[cur] = w[2]
    elif l.strip(" ¶"): WT[cur] += " " + l
st, REP = [], []
for v, x in WT.items():
    for i, k in enumerate(x):
        if k in "“‘":
            if st and st[-1] == k: REP.append((v, not x[:i].strip(" ¶")))
            else: st.append(k)
        elif k == "”" and st and st[-1] == "“": st.pop()
        elif k == "’" and st and st[-1] == "‘" and not x[i + 1:i + 2].isalpha(): st.pop()
HEAD = [v for v, at_head in REP if at_head]; assert len(WT) == 678 and len(REP) == 11 and len(HEAD) == 10, (len(WT), REP); at_q = [x for x in IN if op(x) in HEAD]; at_1 = [x for x in IN if op(x).endswith(":1")]
K = {"verses_that_SBLGNT_opens_with_a_capital": len(CAPS), "our_breaks_at_one": len(at_c), "our_breaks_without_one": off_c, "capitals_where_we_have_no_break": sorted(other, key=lambda v: tuple(map(int, v.split(":")))), "Fable_drew": {"our breaks at a capital": sum(x in C["F"] for x in at_c), "our breaks without one": sum(x in C["F"] for x in off_c), "capitals that are not our breaks": oc("F")}, "Sonnet_drew": {"our breaks at a capital": sum(x in C["S"] for x in at_c), "our breaks without one": sum(x in C["S"] for x in off_c), "capitals that are not our breaks": oc("S")},
     "named_in_no_paper_of_the_two": {"at a capital: both drew, of": bd([x for x in NEITHER if x in at_c]), "without one: both drew, of": bd([x for x in NEITHER if x in off_c])}, "no_hint_that_we_know_of": [x for x in NEITHER if x in off_c and x not in at_q and x not in at_1]}
Q = {"verses_the_WEB_opens_with_a_repeated_quotation_mark": HEAD, "our_breaks_at_one": at_q, "Fable_drew": [x for x in at_q if x in C["F"]], "Sonnet_drew": [x for x in at_q if x in C["S"]], "drawn_by_either_at_the_others": [v for v in HEAD if v not in {op(x) for x in IN} and any(op(x) == v for k in "FS" for x in C[k])], "chapters_after_the_first_that_open_at_a_break_of_ours": len(at_1), "of_chapters": 15}
Path(sys.argv[2]).write_bytes((json.dumps({"schema": "m8_mark_shown_breaks.v1", "how": {"example": "named in the example of the answer's form, in both full readers' briefs", "second example": "an edge of the second example, Mark.8.14-Mark.8.17 and Mark.8.18-Mark.8.21, in the same briefs; the cut inside it is invented", "parts": "a join between two of the parts listed in the same briefs, with the number of rows in each part", "plan": "named_first.v1.json: written as a break, or the start or end of a verse range, in what the reader had been shown before it marked the part", "context": "in the confirm readers' pages, the place where the verses marked (context) begin or end"}, "breaks": WAY, "shown_to_neither_full_reader": NEITHER, "drawn_first_by_a_reader_who_had_not_been_shown_it": [x for x in IN if FAIR[x]], "drawn_first_only_by_readers_who_had_been_shown_it": [x for x in IN if drew(x) and not FAIR[x]], "drawn_first_by_no_reader": [x for x in IN if not any(x in C[k] for k in "FSC")], "capital_letters_in_SBLGNT": K, "other_hints_in_the_text_pages": Q, "counts": N}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps(N))
if len(sys.argv) > 3:
    D = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); ch = []; a2 = lambda L: L[0] if len(L) == 1 else ", ".join(L[:-1]) + " and " + L[-1]  # noqa: E731
    for e in D["entries"]:
        ed = [s for s in M.EDGES[e["decision_id"]]]; h = lambda w: [s for s in ed if s in WAY[w]]; x = []  # noqa: E731
        g = lambda k, q: [y for y in ed if y in NF[k]["breaks"] and y not in OWN and NF[k]["breaks"][y]["anywhere"] == q]; pl = [y for y in ed if y not in OWN and y in seen["F"] | seen["S"]]  # noqa: E731
        nb, ne = [y for y in pl if y in g("F", "named") + g("S", "named")], [y for y in pl if y not in g("F", "named") + g("S", "named")]; f = lambda L: a2([y + ("" if y in seen["F"] and y in seen["S"] else " (seen by the Sonnet reader only)" if y in seen["S"] else " (seen by the Fable reader only)") for y in L])  # noqa: E731
        if pl: x.append("before they marked this part, the plan or another paper had " + " and had ".join(z for z in ("named the break%s %s" % ("s" * (len(nb) > 1), f(nb)) if nb else "", "given %s as the edge of a verse range" % f(ne) if ne else "") if z))
        if h("example"): x.append("the two full readers' briefs had named %s in an example of the answer's form, by our mistake" % a2(h("example")))
        if h("second example"): x.append("the second example in those briefs ended at 8:21")
        if h("parts"): x.append("the list of the parts they were given showed %s" % a2(h("parts")))
        if h("context"): x.append("the confirm reader's pages showed %s by where its stretch began or ended" % a2(h("context")))
        free = [y for y in ed if y in IN and y not in seen["F"] | seen["S"]]
        if not x: e["first_marks_limit"] += " No paper of the two full readers had named %s as a division." % a2(free) if free else ""
        else:
            y = "; ".join(x); e["first_marks_limit"] += " " + y[0].upper() + y[1:] + ". A first mark there is not independent." + (" No paper of the two full readers had named %s as a division." % a2(free) if free else "")
        ch.append({"where": e["decision_id"] + "/first_marks_limit", "finding": "RULE-%s-shown" % e["decision_id"]})
    E = {e["decision_id"]: e for e in D["entries"]}
    for w, f, old, new in STORY:
        assert E[w][f].count(old) == 1, (w, f); E[w][f] = E[w][f].replace(old, new); ch.append({"where": "%s/%s" % (w, f), "finding": "RULE-%s-shown-%s" % (w, f)})
        if f == "story": assert 4 <= len(re.split(r"(?<=[.!?])\s+(?=[A-Z\"“])", E[w][f])) <= 8, w
    n, k = N["two_full_readers"], N["confirm_readers"]
    note = D["first_marks_note"]; a, b = note.index("Of the book's 120 boundaries neither reader drew 15 first"), note.index("The two confirm readers (one for 1:1 to 9:50"); z, y = N["two_full_readers"], N["confirm_readers"]
    D["first_marks_note"] = ("Both readers, and nobody else, marked their own divisions before any text of our rows for that part was shown to them (measured from the times in their records, decision_trail/seen_before_dividing/). But their papers had already named most of our breaks, so most of these marks are not independent of our work. "
        "The main source was the book plan: before they marked anything from 2:1 on, the Fable reader had read its sections 3 and 5 to 7 and the Sonnet reader all of it. By our mistake, an example in their briefs also named three of our breaks (7:30/7:31, 8:9/8:10 and 8:13/8:14), a second example ended at a fourth (8:21/8:22), and the list of their parts showed ten more. "
        "Of our 120 breaks, %d had been named, or given as the edge of a verse range, to one or both of them before they marked that part, and both drew %d of these. Of the %d that no paper of either had named, both drew %d. The text pages held hints for everyone. SBLGNT opens a verse with a capital letter at %d of our 120 breaks and at only %d other verses after 1:1, probably where its paragraphs open (inferred), and all %d are among the %d. The WEB repeats an opening quotation mark at the head of %d verses, and %d of our passages open there. The chapter numbers stood on the page, and %d of the 15 chapters after the first open at a break of ours. So no agreement of these two is free of every hint, and we can't tell how far any hint guided them. The breaks that a plan names may also be the plainer ones, so the gap doesn't measure how far the naming swayed them (decision_trail/shown_breaks.v1.json). "
        % (z["shown_to_one_or_both_in_any_way"]["breaks"], z["shown_to_one_or_both_in_any_way"]["both_drew"], z["shown_to_neither"]["breaks"], z["shown_to_neither"]["both_drew"], len(at_c), len(other), bd([x for x in NEITHER if x in at_c])[0], len(at_c), len(HEAD), len(at_q), len(at_1))) + note[a:]
    assert bd([x for x in NEITHER if x in at_c])[0] == z["shown_to_neither"]["both_drew"]
    old = "and marked nothing at 15:28/15:29, 16:13/16:14, 16:18/16:19."; assert D["first_marks_note"].count(old) == 1
    D["first_marks_note"] = D["first_marks_note"].replace(old, old + " They had read the whole plan, and their pages showed 26 of those breaks by the word context beside the verses outside each stretch. Of the %d that none of their papers had shown they drew %d and held %d as unsure." % (y["shown_in_no_way"]["breaks"], y["shown_in_no_way"]["drew"], y["shown_in_no_way"]["unsure_only"]))
    ch.append({"where": "first_marks_note", "finding": "RULE-shown-note"}); [Path(p).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")) for p, o in ((sys.argv[4], D), (sys.argv[5], {"changed": ch, "not_followed": [], "other": [], "answers": [{"finding": q["finding"], "decision_id": q["where"].split("/")[0] if "/" in q["where"] else None, "where": q["where"].split("/")[-1], "answer": "added", "why": "The coordinating session found that a brief had named real breaks; a search of all papers the readers had then found the rest."} for q in ch]}))]
    print(len(ch), "changes"); print(D["first_marks_note"]); print([e["first_marks_limit"] for e in D["entries"] if e["decision_id"] in ("W5-001", "W5-005", "W1-011", "W5-003")])
