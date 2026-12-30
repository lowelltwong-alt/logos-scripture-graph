"""The neutral packet for the fresh judge (execution 2). Terms set by the coordinating session on 2026-12-21: the two divisions carry
neutral labels, the division now in the rows stands second at one place and first at the other, and nothing says which division is in the
rows, who argued what, how many readers took a side, or what the readers had marked first. The points restate the arguments of the rows
and of both readers' notes (source of each point: ruling_v2_sources.json, for the decision trail, not in the packet). Every quoted
word is checked against its verse. RULING_rules.md is a slice of the strategy without the lines that name the disputed places.
usage: mk_ruling_packet_v2.py ROWS OUT_DIR SOURCES.json"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent if (HERE.parent / "tools").is_dir() else Path("Mark").resolve(); sys.path.insert(0, str(BK / "tools"))
import mark_lib  # noqa: E402
rows_p, out, src_p = map(Path, sys.argv[1:4]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
I = {r["decision_id"]: r for r in (json.loads(x) for x in rows_p.read_text(encoding="utf-8").split("\n") if x)}
Q = [{"q": 1, "rows": ["W8-001", "W8-002"], "window": [(11, 1), (11, 11)], "show": [(10, 46), (11, 19)], "in_rows": 2, "div": [["11:1-11:11"], ["11:1-11:7", "11:8-11:11"]], "cases": [[
  ("Neither time nor place changes at 11:8. The next change of day is at 11:12, {rp 11:12 τῇ ἐπαύριον}.", "reader who asked for one row"),
  ("The garments put on the colt at 11:7, {rp 11:7 τὰ ἱμάτια αὐτῶν}, are followed at once by the garments spread on the road at 11:8, {rp 11:8 τὰ ἱμάτια αὐτῶν}. One act is carried on by more people.", "reader who asked for one row; W8-001 and W8-002, rival case"),
  ("11:7 ends with Jesus seated, {rp 11:7 καὶ ἐκάθισεν ἐπ’ αὐτῷ}. Nothing within 11:1-7 follows from that. It begins the ride that 11:8-10 acclaims.", "reader who asked for one row"),
  ("11:8 goes straight on, with δέ in RP, {rp 11:8 Πολλοὶ δὲ}, and with καί in SBLGNT, {sbl 11:8 ⸂καὶ πολλοὶ⸃}. Neither RP nor the WEB begins a paragraph there.", "reader who asked for one row; W8-002, notes"),
  ("11:1 names Jerusalem and Bethany, and 11:11 comes back to both. The movement opens on the approach and closes on the entry and the return.", "reader who asked for one row; W8-001, rival case"),
  ("New actors who join a running scene do not open a division elsewhere in this book: the crowd at 9:25 and those who call the blind man at 10:49 both stand inside one.", "reader who asked for one row")], [
  ("The errand ordered at 11:2 is carried out in full at 11:7: {rp 11:2 ἀγάγετε} is answered by {rp 11:7 ἤγαγον}. SBLGNT pairs {sbl 11:2 φέρετε} with {sbl 11:7 ⸀φέρουσιν}.", "W8-001, reason"),
  ("The colt on which no one had sat, {rp 11:2 κεκάθικεν}, is the one Jesus now sits on, {rp 11:7 ἐκάθισεν}. The errand's own story is complete.", "W8-001, reason"),
  ("The word for the colt stands at 11:2, 11:4, 11:5 and 11:7, and nowhere else in Mark. All of it lies before 11:8.", "W8-001, reason"),
  ("The actors change at 11:8 from the two messengers to a crowd, {rp 11:8 Πολλοὶ} and {rp 11:8 ἄλλοι}, who carry the action through 11:10.", "W8-002, reason; reader who kept two rows"),
  ("The action moves from the borrowed animal to the road, {rp 11:8 εἰς τὴν ὁδόν}, where a procession forms before and behind the rider at 11:9.", "W8-002, reason"),
  ("11:8-11 has a goal and a close of its own: the entry, {rp 11:11 εἰσῆλθεν εἰς Ἱεροσόλυμα}, then the late hour and the departure to Bethany.", "W8-002, reason")]],
  "both": ["The outer edges, 10:52/11:1 and 11:11/11:12, are not in dispute."]},
 {"q": 2, "rows": ["W9-007"], "window": [(13, 1), (13, 4)], "show": [(12, 38), (13, 13)], "in_rows": 1, "div": [["13:1-13:4"], ["13:1-13:2", "13:3-13:4"]], "cases": [[
  ("The question of 13:4, {rp 13:4 πότε ταῦτα ἔσται}, asks about the ruin foretold at 13:2. Cut off from that verse, its pronoun points at nothing.", "W9-007, reason; both readers"),
  ("Without 13:3-4, the exchange on the stones is left as two verses with no response from its hearers.", "W9-007, rival case"),
  ("The going out, the saying and the question together set the stage for the discourse, whose own beginning is marked at 13:5, {rp 13:5 ἤρξατο λέγειν}.", "W9-007, reason"),
  ("Disciples put a question in private after a public word or deed at 7:17, 9:28 and 10:10 too, with the same verb of asking in RP. The shape is one of word and question together.", "W9-007, reason")], [
  ("13:3 changes the place and the posture: {rp 13:3 Καὶ καθημένου αὐτοῦ εἰς τὸ ὄρος τῶν Ἐλαιῶν}.", "reader who asked for two rows; W9-007, rival case"),
  ("13:3 changes the hearers to four named disciples, who ask him apart, {rp 13:3 κατ’ ἰδίαν}.", "reader who asked for two rows; W9-007, rival case"),
  ("13:1-2 is a complete exchange: the departure, the disciple's remark, and the saying {rp 13:2 Οὐ μὴ ἀφεθῇ λίθος ἐπὶ λίθῳ}. That 13:4 needs 13:2 is a dependence of content, not a continuing scene.", "reader who asked for two rows"),
  ("At 7:17, 9:28 and 10:10 this book's division falls between the public word and the private question (Part 3).", "both readers")]],
  "both": ["The outer edges, 12:44/13:1 and 13:4/13:5, are not in dispute. Under either division the question of 13:4 is parted from its answer, which begins at 13:5."], "parallels": ["W4-013", "W4-014", "W6-003", "W6-004", "W7-001", "W7-002"]}]
W, pm = mark_lib.load_witnesses(), mark_lib.load_pmarks(); web = sorted(W["web"]); sq = lambda s: " ".join(s.split()).replace("ʼ", "’"); cv = lambda r: tuple(int(x) for x in r.split(".")[-2:]); vs = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
def fill(s):
    def one(m):
        k, v, q = m.group(1), vs(m.group(2)), m.group(3)
        if sq(q) not in sq(W[k][v]) and sq(q) not in re.sub("[⸀⸁⸂⸃⸄⸅]", "", sq(W[k][v])): sys.exit("REFUSED: %r is not in %s %s" % (q, k, m.group(2)))
        return q
    return re.sub(r"\{(rp|sbl|web) (\d+:\d+) ([^}]+)\}", one, s)
# the facts the points state, tested against both texts
bare = lambda k, v: re.sub("[⸀⸁⸂⸃⸄⸅]", "", W[k][v]).lower()  # noqa: E731
assert all(sorted(v for v in W[k] if "πῶλο" in bare(k, v)) == [(11, 2), (11, 4), (11, 5), (11, 7)] for k in ("rp", "sbl")); assert all("ἱμάτια αὐτῶν" in bare("rp", v) for v in ((11, 7), (11, 8)))
P = [x for r in I.values() for x in [tuple(cv(y) for y in (r["span"].split("-") * 2)[:2])]]; assert all(any(a < v <= b for a, b in P) for v in ((9, 25), (10, 49))) and all(any(a == v for a, _ in P) for v in ((7, 17), (9, 28), (10, 10)))
assert not any(cv(x) == (11, 8) for k in ("rp_paragraph_starts", "web_paragraph_starts") for x in pm[k])
t = ["# Ruling packet, text", "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Two stretches of Mark. No division is shown.", ""]
for q in Q:
    t += ["# Stretch %d: %d:%d-%d:%d" % (q["q"], *q["show"][0], *q["show"][1]), ""]
    for v in web:
        if q["show"][0] <= v <= q["show"][1]: t += ["## %d:%d" % v] + ["%s: %s" % (n, " ".join(W[k][v].split()) if v in W[k] else "(this edition does not print the verse)") for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB"))] + [""]
o = ["# Ruling packet, the case", "", "Open this only after your own first division is written. The division with fewer rows is always listed first; the order means nothing", "else.", ""]; S = []
for q in Q:
    a, b = q["window"]; o += ["# Question %d: how is %d:%d-%d:%d divided?" % (q["q"], *a, *b), ""]
    for n in (0, 1): o += ["- Division %d: %s" % (n + 1, " and ".join(q["div"][n]))]
    for n in (0, 1):
        o += ["", "## The case for Division %d" % (n + 1), ""]
        for i, (s, w) in enumerate(q["cases"][n], 1): o.append("%d. %s" % (i, fill(s))); S.append({"question": q["q"], "division": n + 1, "point": i, "text": fill(s), "from": w})
    lo, hi = web[web.index(a) - 1], web[web.index(b) + 1]
    o += ["", "## Not in dispute", ""] + ["- %s" % x for x in q["both"]] + ["- %s begins a paragraph, from %d:%d to %d:%d, at: %s" % (n, *lo, *hi, ", ".join("%d:%d" % cv(x) for x in pm[k] if lo <= cv(x) <= hi) or "none") for n, k in (("RP", "rp_paragraph_starts"), ("The WEB", "web_paragraph_starts"))] + ["- Edition paragraphs inform a boundary and never decide one alone. SBLGNT's paragraphs are not in the data this book uses.", ""]
o += ["# Part 3: the three places both cases of Question 2 cite, as this book divides them", ""]
for d in Q[1]["parallels"]:
    r = I[d]; bad = re.search(r"13[:.][1-5]\b|11[:.](?:[1-9]|1[01])\b", r["boundary_rationale"] + str(r["strongest_rejected_alternative"]))
    if bad: sys.exit("REFUSED: %s speaks of a disputed place: %r" % (d, bad.group(0)))
    o += ["## %s-%s" % tuple("%d:%d" % cv(x) for x in (r["span"].split("-") * 2)[:2]), "", "Reason given: " + r["boundary_rationale"], "", "Strongest rival: " + str(r["strongest_rejected_alternative"]), ""]
L = (BK / "book_strategy_Mark.md").read_text(encoding="utf-8").split("\n"); at = lambda h: next(i for i, x in enumerate(L) if x.startswith(h))  # noqa: E731
rule = [x for x in L if x.startswith("- A change of audience with the same speaker")]; ex = L[at("## §3 "):at("## §4 ")] + L[at("## §6 "):at("## §7 ")]
g = ["# Mark's rules for witnesses, unit types and confidence", "", "Copied by script from the book's strategy. The general rules only.", ""] + ex + ["## A rule on audience", ""] + rule
if len(rule) != 1 or re.search(r"13:1-4|13:2/13:3|11:7/11:8|11:1-7|11:1-11\b", "\n".join(g)): sys.exit("REFUSED: the rules name a disputed division")
low = "\n".join(o + g[:4]).lower(); named = [x for x in ("fable", "sonnet", "opus", "reader", "as they stand", "as written", "w8-", "w9-", "first division was") if x in low]
if named: sys.exit("REFUSED: the case gives away %s" % named)
out.mkdir(parents=True, exist_ok=True); files = {}
for n, X in (("RULING_text.md", t), ("RULING_case.md", o), ("RULING_rules.md", g)):
    y = ("\n".join(X).rstrip("\n") + "\n").encode("utf-8"); files[n] = sha(y)
    with open(out / n, "xb") as fh: fh.write(y)
ref = lambda v: "Mark.%d.%d" % v  # noqa: E731
with open(out / "todo.json", "xb") as fh: fh.write((json.dumps({"schema": "m8_mark_ruling_todo.v2", "book": "Mark", "rows_sha256": sha(rows_p.read_bytes()), "files": files, "questions": [{"q": q["q"], "window": [ref(x) for x in q["window"]], "show": [ref(x) for x in q["show"]]} for q in Q]}, indent=1) + "\n").encode("utf-8"))
with open(src_p, "xb") as fh: fh.write((json.dumps({"schema": "m8_mark_ruling_sources.v1", "note": "For the decision trail. Not given to the judge.", "division_now_in_the_rows": {str(q["q"]): q["in_rows"] for q in Q}, "points": S}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"files": {k: (out / k).stat().st_size for k in files}, "points": len(S), "words_per_case": [[sum(len(fill(s).split()) for s, _ in c) for c in q["cases"]] for q in Q]}))
