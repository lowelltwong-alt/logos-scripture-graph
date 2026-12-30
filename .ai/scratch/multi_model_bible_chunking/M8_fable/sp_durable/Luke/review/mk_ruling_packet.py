"""The packet for the one fresh judge on Luke 21:10-21:36 (two seams, decided together: 21:19/21:20 and 21:33/21:34). Form after Mark/review/mk_ruling_packet_v2.py.
RULING_rules.md  the book's general rules, copied by script, without a line that names a verse of 21:5-38.
RULING_text.md   20:45-22:2 in RP, SBLGNT and WEB, no division shown: for the judge's own first division of 21:5-38.
RULING_case.md   for each seam the case for a cut and the case for none, with neutral labels: it does not say which stands in the rows, who argued what, or how many did.
RULING_rows.md   the rows in full, opened only after the ruling is written, to find false statements in them.
The source of every point goes to SOURCES.json, for the decision trail, not into the packet. Every quoted word is checked against its verse. Judges nothing.
usage: mk_ruling_packet.py ROWS OUT_DIR SOURCES.json"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; sys.path.insert(0, str(BK / "tools"))
import luke_lib  # noqa: E402
rows_p, out, src_p = map(Path, sys.argv[1:4]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
I = {r["decision_id"][-3:]: r for r in (json.loads(x) for x in rows_p.read_text(encoding="utf-8").split("\n") if x)}
W, pm = luke_lib.load_witnesses(), luke_lib.load_pmarks(); W["web"] = W.get("web") or luke_lib.load_web_clean(); web = sorted(W["web"])
cv = lambda r: tuple(int(x) for x in re.findall(r"\d+", r)[-2:]); vs = lambda s: tuple(int(x) for x in s.split(":")); sq = lambda s: " ".join(s.split()).replace("ʼ", "’").replace("ʼ", "’")  # noqa: E731
A, B, SHOW = (21, 10), (21, 36), ((20, 45), (22, 2))
if [I[i]["span"] for i in ("120", "121", "122", "123", "124")] != ["Luke.21.5-Luke.21.9", "Luke.21.10-Luke.21.19", "Luke.21.20-Luke.21.28", "Luke.21.29-Luke.21.36", "Luke.21.37-Luke.21.38"]: sys.exit("REFUSED: the rows are not divided as this packet supposes")
Q = [{"q": 1, "seam": "21:19/21:20", "first": "no cut", "cases": {"no cut": [
  ("The narrator says nothing at 21:20. In 21:5-36 he introduces speech at 21:5, 21:7, 21:8, 21:10 and 21:29, and nowhere between 21:10 and 21:29.", "row 122, rival case"),
  ("The two words that open 21:20, {rp 21:20 Ὅταν δὲ}, also open 21:9, {rp 21:9 Ὅταν δὲ}. There they stand in the middle of a reply and start nothing.", "row 122, reason"),
  ("That 21:18-19 is a finished promise is a reading of the sayings. No formula in the text says so.", "row 122, reason"),
  ("If a new subject were enough, the speech would divide at other places too: at 21:12, {rp 21:12 Πρὸ δὲ τούτων πάντων}, where nations and earthquakes give way to arrests, and at 21:25, {rp 21:25 Καὶ ἔσται σημεῖα}, where the view goes from the city to the sky.", "row 121, reason and rival case; row 122, rival case; both readers")], "a cut": [
  ("The sayings on persecution end on two promises: that {web 21:18 not a hair of your head will perish}, and {rp 21:19 Ἐν τῇ ὑπομονῇ ὑμῶν}. The word for endurance stands in Luke only here and at 8:15, {rp 8:15 ἐν ὑπομονῇ}, where it ends the explanation of the sown seed.", "row 121, reason"),
  ("21:20 has a form of its own, a sight joined to a conclusion: {rp 21:20 Ὅταν δὲ ἴδητε}, and then {rp 21:20 τότε γνῶτε}. It answers the question of 21:7, which asked for a time and a sign.", "row 122, reason; a reader's note"),
  ("The subject changes from the hearers' own trials to a city under siege, {rp 21:20 κυκλουμένην ὑπὸ στρατοπέδων}.", "row 121, reason; row 122, reason"),
  ("One verb frames 21:20-28: the desolation has come near, {rp 21:20 ἤγγικεν ἡ ἐρήμωσις}, and the redemption comes near, {rp 21:28 ἐγγίζει ἡ ἀπολύτρωσις}.", "row 122, reason; a reader's note")]}},
 {"q": 2, "seam": "21:33/21:34", "first": "a cut", "cases": {"a cut": [
  ("21:32-33 close what is said about the parable: a saying with {rp 21:32 Ἀμὴν λέγω ὑμῖν}, and then the promise {rp 21:33 οἱ δὲ λόγοι μου οὐ μὴ παρέλθωσιν}. In form that is a closing saying.", "row 123, rival case; a reader's note"),
  ("21:34 turns from statement to command: {rp 21:34 Προσέχετε δὲ ἑαυτοῖς}.", "row 123, rival case; a reader's note"),
  ("21:34-36 is the closing appeal of the whole discourse, not of the parable. 21:36, {rp 21:36 τὰ μέλλοντα γίνεσθαι}, takes up the question of 21:7, {rp 21:7 ὅταν μέλλῃ ταῦτα γίνεσθαι}, and at 21:37 the narrator turns to how Jesus spent his days and nights.", "a reader's note"),
  ("{web 21:34 that day} reaches back to the coming told at 21:27 as readily as to the kingdom of 21:31.", "a reader's note"),
  ("The command to take care stands in Luke at 12:1, 17:3, 20:46 and 21:34, in both editions. At 12:1 and at 20:46 it opens a warning.", "a reader's note; the list is measured in the word layer, G4337")], "no cut": [
  ("The narrator is silent at 21:34. He last spoke at 21:29, and δὲ, {rp 21:34 Προσέχετε δὲ}, carries the address on.", "row 123, rival case; a reader's note"),
  ("{web 21:34 that day} needs the coming kingdom of 21:31, {rp 21:31 ἐγγύς ἐστιν ἡ βασιλεία τοῦ θεοῦ}, to give it a content.", "row 123, rival case; a reader's note"),
  ("Of the four places of the command to take care (12:1, 17:3, 20:46 and 21:34), 17:3 falls inside a speech already under way. At 12:1 and at 20:46 the narrator has just introduced the speaker, and at 21:34 he has not.", "row 123, rival case, with its list of places corrected; the second sentence is measured in the text"),
  ("21:36, {rp 21:36 τὰ μέλλοντα γίνεσθαι}, returns to the question of 21:7, so the speech that the parable belongs to ends on what was asked.", "row 123, reason; a reader's note")]}}]
S = []
def fill(s):
    def one(m):
        k, v, q = m[1], vs(m[2]), m[3]
        if k == "web": q_ = q; ok = sq(q).lower() in sq(W["web"][v]).lower(); q = "“%s” (WEB, %s)" % (q_, m[2])
        else: ok = sq(q) in sq(W[k][v])
        if not ok: sys.exit("REFUSED: %r is not in %s %s" % (m[3], k, m[2]))
        return q
    return re.sub(r"\{(rp|sbl|web) (\d+:\d+) ([^}]+)\}", one, s)
def verses(a, b):
    L = []
    for v in web:
        if a <= v <= b: L.append("## %d:%d" % v); L += ["%s: %s" % (n, sq(W[k][v]) if v in W[k] else "(this edition does not print the verse)") for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB"))] + [""]
    return L
t = ["# Ruling packet, text", "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Luke %d:%d-%d:%d. No division is shown." % (*SHOW[0], *SHOW[1]), "Divide 21:5-21:38 yourself. The verses before and after are there for the context only.", ""] + verses(*SHOW)
o = ["# Ruling packet, the case", "", "Open this only after your own first division is written. The order of the two answers under each seam means nothing.", "", "# What is asked", "",
     "The speech of 21:10-21:36: is there a cut at 21:19/21:20, and is there a cut at 21:33/21:34? The two are decided together. The outer edges, 21:9/21:10 and 21:36/21:37, and the", "seam at 21:28/21:29, where the narrator speaks again, are not in dispute.", ""]
for q in Q:
    o += ["# Seam %d: %s" % (q["q"], q["seam"]), ""]
    for name in sorted(q["cases"], key=lambda n: n != q["first"]):
        o += ["## The case for %s" % name, ""]
        for n, (p, src) in enumerate(q["cases"][name], 1): o.append("%d. %s" % (n, fill(p))); S.append({"seam": q["seam"], "case": name, "point": n, "source": src, "text": fill(p)})
        o.append("")
opens_in_speech = [r for r in I.values() if W["web"][cv(r["span"].split("-")[0])].lstrip().startswith("“") and not (21, 5) <= cv(r["span"].split("-")[0]) <= (21, 38)]
quoted = lambda v: "%d:%d-%d" % (v[0][0], v[0][1], v[1][1])  # noqa: E731
marks = lambda k: ", ".join("%d:%d" % v for v in sorted(cv(x) for x in pm[k]) if (21, 5) <= v <= (21, 38)) or "none"  # noqa: E731
o += ["# What ties the two seams", "", "Both lie inside one running speech, at a verse where the narrator is silent. If a cut inside a speech always needs the narrator's voice, neither seam stands. If a finished saying and a new form", "are enough, both may stand. RULING_rules.md has the book's rule on seams inside a speech. It was written for the parables and sayings clusters it names (11:1-13, 15:1-32, 16:1-31, 18:9-14), and it does not name this speech. Say whether it holds here. Say which rule you follow, follow it at both places, and say whether the two places are really alike.", "",
      "# Facts, not arguments", "", "- RP begins a paragraph, from 21:5 to 21:38, at: %s." % marks("rp_paragraph_starts"), "- The WEB begins a paragraph there at: %s." % marks("web_paragraph_starts"), "- Edition paragraphs inform a boundary and never decide one alone. SBLGNT's paragraphs are not in the data this book uses.",
      "- The command to take care stands with the word for \"to yourselves\" at 12:1, 17:3 and 21:34, and without it at 20:46, in both editions.",
      "- Elsewhere this book has %d divisions that open inside a speech, at a verse whose first words are the speaker's and not the narrator's: %s. This list was made by script and is not evidence." % (len(opens_in_speech), ", ".join("%d:%d (%s)" % (*cv(r["span"].split("-")[0]), r["confidence"].replace("_", " ")) for r in opens_in_speech)), "",
      "# The places the arguments cite, in full", ""]
for a, b in (((8, 15), (8, 15)), ((12, 1), (12, 1)), ((17, 1), (17, 4)), ((20, 45), (20, 46))): o += verses(a, b)
st = (BK / "book_strategy_Luke.md").read_text(encoding="utf-8").split("\n"); hd = [i for i, x in enumerate(st) if x.startswith("## §")] + [len(st)]; sec = {re.match(r"## (§\d+)", st[i])[1]: st[i:j] for i, j in zip(hd, hd[1:])}
drop = lambda L: [x for x in L if not re.search(r"\b21:(?:[5-9]|[12]\d|3\d)\b|P57", x)]  # noqa: E731
g = ["# Luke's rules for witnesses, seams, unit types and size", "", "Copied by script from the book's strategy. Lines that name a verse of 21:5-38 are left out.", ""]; n0 = sum(len(sec[k]) for k in ("§3", "§6")); g += drop(sec["§3"]) + [""] + drop(sec["§6"])
if not any("A row seam inside a speech is allowed only at one of these" in x for x in g): sys.exit("REFUSED: the rule on seams inside a speech is not in the slice")
low = ("\n".join(o)).lower(); bad = [x for x in ("fable", "sonnet", "opus", "reader", "as the rows", "row 12", "m8-luke", "stands in the rows", "currently") if x in low]
if bad: sys.exit("REFUSED: the case gives away %s" % bad)
FALSE = "the command to take care stands at 12:1, 17:3 and 21:34 in a sweep of the 1150 RP verses"; TRUE = "[corrected by script: the command to take care stands at 12:1, 17:3, 20:46 and 21:34 in RP and in SBLGNT]"
rw = ["# Ruling packet, the rows in full", "", "Open this only after ANSWERS.json is written. The three rows as they stand. One sentence of the third was false and is corrected in square brackets.", ""]
for i in ("121", "122", "123"):
    r = I[i]; rw += ["### Luke %s" % re.sub(r"Luke\.(\d+)\.(\d+)", r"\1:\2", r["span"]), ""]
    for k, v in r.items():
        if k in ("decision_id", "book", "span", "model_id", "language", "chunk_index_in_book", "review_status", "non_authorizing", "wj_or_red_letter_considered", "frontier_flag_considered", "continuation") or k.startswith("writer") or v in (None, "", [], {}): continue
        v = [str(x) for x in v] if isinstance(v, list) else str(v)
        if i == "123" and k == "strongest_rejected_alternative":
            if v.count(FALSE) != 1: sys.exit("REFUSED: the false sentence is not there once")
            v = v.replace(FALSE, TRUE)
        rw += ["**%s**" % k] + (["- " + x for x in v] if isinstance(v, list) else [v]) + [""]
if any(x in "\n".join(rw).lower() for x in ("fable", "sonnet", "opus", "claude")): sys.exit("REFUSED: the rows name a model")
out.mkdir(parents=True, exist_ok=True); files = {}
for n, L in (("RULING_rules.md", g), ("RULING_text.md", t), ("RULING_case.md", o), ("RULING_rows.md", rw)):
    b = ("\n".join(L).rstrip("\n") + "\n").encode("utf-8"); files[n] = sha(b)
    with open(out / n, "xb") as fh: fh.write(b)
todo = {"schema": "m8_luke_ruling_todo.v1", "book": "Luke", "rows_sha256": sha(rows_p.read_bytes()), "files": files, "window": ["Luke.21.10", "Luke.21.36"], "first_window": ["Luke.21.5", "Luke.21.38"], "fixed_seams": ["21:28/21:29"], "seams_to_decide": [q["seam"] for q in Q]}
with open(out / "todo.json", "xb") as fh: fh.write((json.dumps(todo, indent=1) + "\n").encode("utf-8"))
with open(src_p, "xb") as fh: fh.write((json.dumps({"schema": "m8_luke_ruling_sources.v1", "note": "where each point of RULING_case.md comes from; for the decision trail, never shown to the judge", "points": S}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"points": len(S), "strategy_lines_left_out": n0 - len(drop(sec["§3"])) - len(drop(sec["§6"])), "bytes": {n: (out / n).stat().st_size for n in files}, "opens_in_speech": len(opens_in_speech), "files": {n: h[:12] for n, h in files.items()}}))
