"""The packet for the one fresh judge on Acts: one disputed seam, decided after the judge has divided a stretch of the text itself. Form after Luke/review/mk_ruling_packet.py,
with the parent's rule of 2026-12-21 that nothing the judge reads before its own division may name the disputed place.
RULING_rules.md  the book's general rules (strategy section 3 and section 6), copied by script, without a line that names a verse of the text shown.
RULING_text.md   SHOW in RP, SBLGNT and WEB, Greek in small letters, the WEB's repeated opening marks left out, no division shown: for the judge's own division of FIRST.
                 Neither the text file nor the brief names the seam. Its edges lie three verses or more from any break of the rows.
RULING_case.md   the seam, the case for a cut and the case for none, with neutral labels: it does not say which stands in the rows, who argued what, or how many did.
RULING_rows.md   the rows in full, with the book's working rule on speech openings, opened only after the ruling is written.
The source of every point goes to SOURCES.json, for the decision trail, not into the packet. Every quoted word is checked against its verse, and every count against the
word layer. Judges nothing. Create-only.
usage: mk_ruling_packet.py ROWS OUT_DIR SOURCES.json"""
import hashlib, json, os, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = Path(os.environ.get("ACTS_TRIAL_BK") or HERE.parent); sys.path.insert(0, str(BK / "tools"))  # ACTS_TRIAL_BK only for a trial run from a copy
import acts_lib  # noqa: E402
rows_p, out, src_p = map(Path, sys.argv[1:4]); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
I = {r["decision_id"][-3:]: r for r in (json.loads(x) for x in rows_p.read_text(encoding="utf-8").split("\n") if x)}
W = acts_lib.load_witnesses(); pm = json.loads((BK / "pmarks_Acts.json").read_text(encoding="utf-8")); web = sorted(W["web"])
cv = lambda r: tuple(int(x) for x in re.findall(r"\d+", r)[-2:]); vs = lambda s: tuple(int(x) for x in s.split(":")); sq = lambda s: " ".join(s.split()).replace("ʼ", "’"); sp = lambda s: " ".join(s.split())  # noqa: E731  (sq only to match quotations; the verses keep the editions' own apostrophe)
SHOW, FIRST, SEAM, EDGES = ((21, 20), (22, 26)), ((21, 24), (22, 25)), "21:39/21:40", ("21:36/21:37", "22:5/22:6")
if [I[i]["span"] for i in ("119", "120", "121", "122")] != ["Acts.21.31-Acts.21.36", "Acts.21.37-Acts.21.39", "Acts.21.40-Acts.22.5", "Acts.22.6-Acts.22.16"]: sys.exit("REFUSED: the rows are not divided as this packet supposes")
breaks = sorted(cv(r["span"].split("-")[0]) for r in I.values()); ix = {v: i for i, v in enumerate(web)}
for e in (SHOW[0], FIRST[0]):
    if min(abs(ix[e] - ix[b]) for b in breaks) < 3: sys.exit("REFUSED: the edge %d:%d lies within three verses of a break of the rows" % e)
for e in (SHOW[1], FIRST[1]):
    if min(abs(ix[e] + 1 - ix[b]) for b in breaks) < 3: sys.exit("REFUSED: the edge %d:%d lies within three verses of a break of the rows" % e)


def once(wb):
    """The WEB with each opening mark that only repeats, at a new paragraph, the mark of a speech still running left out (as review/mk_blind_texts.py)."""
    o, stack = {}, []
    for v in sorted(wb):
        t, r = " ".join(wb[v].split()), []
        for i, c in enumerate(t):
            if c == "“" and stack and stack[-1] == "“": continue
            if c in "“‘": stack.append(c)
            elif c == "”" and "“" in stack:
                while stack.pop() != "“": pass
            elif c == "’" and stack and stack[-1] == "‘" and i and not t[i - 1].isalpha(): stack.pop()
            r.append(c)
        o[v] = "".join(r)
        if v == (10, 6): stack.clear()
    return o


WEB = once(W["web"]); small = lambda k, s: s if k == "web" else s.lower()  # noqa: E731
LAYER = {}
for l in open(BK / "lexical/acts_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(l)
    if r["witness"] == "rp":
        for k in (r.get("lexeme_keys") or (r.get("strongs") or {}).get("value") or []): LAYER.setdefault(k, set()).add(tuple(map(int, r["ref"].split(".")[-2:])))
def places(g): return " ".join("%d:%d" % v for v in sorted(LAYER.get(g, ())))
NEED = {"G2010": "21:39 21:40 26:1 27:3 28:16", "G4377": "21:40 22:2"}
for g, want in NEED.items():
    if places(g) != want: sys.exit("REFUSED: %s stands at %s in RP's Acts, not %s" % (g, places(g), want))
CASES = {"a cut": [
  ("At 21:40 Paul turns from one officer to the crowd below: {rp 21:40 κατέσεισεν τῇ χειρὶ τῷ λαῷ}. The hearers change, a gesture is made, and a hush falls.", "row 120, boundary_rationale; row 121, boundary_rationale; a reader's note"),
  ("The language changes with the hearers. The talk of 21:37-39 is in Greek, {rp 21:37 ἑλληνιστὶ γινώσκεις}, and at 21:40 Paul speaks {rp 21:40 τῇ ἑβραΐδι διαλέκτῳ}.", "row 120, boundary_rationale and strongest_rejected_alternative; row 121, boundary_rationale"),
  ("21:40 holds the verb that brings in the speech, {rp 21:40 προσεφώνει τῇ ἑβραΐδι διαλέκτῳ λέγων}, and the speech itself begins at 22:1, {rp 22:1 ἄνδρες ἀδελφοὶ καὶ πατέρες}. A unit that opens with the speech opens with its frame.", "row 121, boundary_rationale and strongest_rejected_alternative; a reader's note"),
  ("22:2 looks back to 21:40 in its own words: {rp 22:2 τῇ ἑβραΐδι διαλέκτῳ προσεφώνει αὐτοῖς}. In RP's Acts this verb of address stands only at 21:40 and 22:2.", "row 121, strongest_rejected_alternative; both readers checked the count; the places are measured in the word layer, G4377"),
  ("21:37-39 is a private exchange between two men, begun as Paul is about to be taken inside, {rp 21:37 μέλλων τε εἰσάγεσθαι εἰς τὴν παρεμβολὴν}. It has its own speakers and its own subject, who Paul is, and it ends on his request, {rp 21:39 ἐπίτρεψόν μοι λαλῆσαι πρὸς τὸν λαόν}.", "row 120, boundary_rationale; a reader's note")],
 "no cut": [
  ("21:39 ends on a request with no answer, {rp 21:39 ἐπίτρεψόν μοι λαλῆσαι πρὸς τὸν λαόν}, and 21:40 opens with the answer in the same verb, {rp 21:40 ἐπιτρέψαντος δὲ αὐτοῦ}. In RP's Acts that verb stands at 21:39, 21:40, 26:1, 27:3 and 28:16, so request and grant are its two neighbouring uses.", "a reader's change and note; row 120, counterevidence; the places are measured in the word layer, G2010"),
  ("The pronoun of the grant, {rp 21:40 ἐπιτρέψαντος δὲ αὐτοῦ}, has its only antecedent in the officer of 21:37-39, {rp 21:37 λέγει τῷ χιλιάρχῳ}. 21:40 cannot be read without the verses before it.", "a reader's change and note"),
  ("The place does not change. Paul is on the stairs at 21:35, {rp 21:35 ἐπὶ τοὺς ἀναβαθμούς}, and still there at 21:40, {rp 21:40 ἑστὼς ἐπὶ τῶν ἀναβαθμῶν}.", "a reader's change and note"),
  ("21:39 has no close of its own: no outcome is told, no one leaves, nothing is summed up. Only the far side of the seam carries marks of a beginning, and a seam needs evidence on both of its sides.", "a reader's change and note"),
  ("What Paul tells the officer about himself, {rp 21:39 ἐγὼ ἄνθρωπος μέν εἰμι ἰουδαῖος, ταρσεὺς τῆς κιλικίας}, he tells the people again at 22:3, {rp 22:3 εἰμι ἀνὴρ ἰουδαῖος, γεγεννημένος ἐν ταρσῷ τῆς κιλικίας}. The exchange exists to obtain the leave that 21:40 gives.", "row 120, counterevidence and strongest_rejected_alternative; a reader's note")]}
S = []
def fill(s):
    def one(m):
        k, v, q = m[1], vs(m[2]), m[3]
        if k == "web": ok = sq(q).lower() in sq(WEB[v]).lower(); return "“%s” (WEB, %s)" % (q, m[2]) if ok else sys.exit("REFUSED: %r is not in web %s" % (q, m[2]))
        if not sq(q).lower() in sq(W[k][v]).lower(): sys.exit("REFUSED: %r is not in %s %s" % (q, k, m[2]))
        return "«%s» (%s %s)" % (sq(q).lower(), k.upper().replace("SBL", "SBLGNT"), m[2])
    return re.sub(r"\{(rp|sbl|web) (\d+:\d+) ([^}]+)\}", one, s)
def verses(a, b):
    L = []
    for v in web:
        if a <= v <= b: L.append("## %d:%d" % v); L += ["%s: %s" % (n, small(k, sp((WEB if k == "web" else W[k])[v])) if v in W[k] else "(this edition does not print the verse)") for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB"))] + [""]
    return L
t = ["# Ruling packet, text", "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Acts %d:%d-%d:%d. No division is shown. Both Greek texts are set in small letters throughout," % (*SHOW[0], *SHOW[1]),
     "since SBLGNT's capitals follow its own printed division; where the WEB repeats, at a new paragraph, the opening mark of a speech still running, that repeated mark is left out.",
     "Divide %d:%d-%d:%d yourself, from its first verse to its last. The verses before and after are there for the context only. The stretch may begin or end in the middle of a unit." % (*FIRST[0], *FIRST[1]), ""] + verses(*SHOW)
o = ["# Ruling packet, the case", "", "Open this only after your own first division is written. The order of the two cases means nothing.", "", "# What is asked", "",
     "Is there a cut at %s? The edges of the stretch, %s and %s, are not in dispute, and neither is the place of the speech's own first words: a unit that holds them holds the verse that introduces them." % (SEAM, *EDGES), ""]
for name in ("a cut", "no cut"):
    o += ["## The case for %s" % name, ""]
    for n, (p, src) in enumerate(CASES[name], 1): o.append("%d. %s" % (n, fill(p))); S.append({"seam": SEAM, "case": name, "point": n, "source": src, "text": fill(p)})
    o.append("")
mk = lambda k: ", ".join("%d:%d" % v for v in sorted(cv(x) for x in pm[k]) if FIRST[0] <= v <= FIRST[1]) or "none"  # noqa: E731
mid = ", ".join("%d:%d" % cv(x) for x in pm["rp_paragraph_midverse"] if FIRST[0] <= cv(x) <= FIRST[1]) or "none"
o += ["# Facts, not arguments", "", "- From %d:%d to %d:%d, RP begins a paragraph at: %s; and inside a verse at: %s." % (*FIRST[0], *FIRST[1], mk("rp_paragraph_starts"), mid),
      "- The WEB begins a paragraph there at: %s." % mk("web_paragraph_starts"), "- Edition paragraphs inform a boundary and never decide one alone. SBLGNT's paragraphs are not in the data this book uses.",
      "- In RP's Acts the verb of 21:39 and 21:40, 'to permit' (G2010), stands at %s; the verb of address of 21:40 (G4377) stands at %s. Counted in the word layer." % (places("G2010"), places("G4377")), "",
      "# The places the arguments cite, in full", ""]
for a, b in (((26, 1), (26, 2)), ((27, 3), (27, 3)), ((28, 16), (28, 16))): o += verses(a, b)
st = (BK / "book_strategy_Acts.md").read_text(encoding="utf-8").split("\n"); hd = [i for i, x in enumerate(st) if x.startswith("## §")] + [len(st)]; sec = {re.match(r"## (§\d+)", st[i])[1]: st[i:j] for i, j in zip(hd, hd[1:])}
def names_shown(x):
    for m in re.finditer(r"(?<![\d.:])(\d{1,2})[:.](\d{1,3})(?![\d])", x):
        if SHOW[0] <= (int(m[1]), int(m[2])) <= SHOW[1]: return True
    return bool(re.search(r"M8-Acts-1[12]\d|\bP1[01]\b", x))
drop = lambda L: [x for x in L if not names_shown(x)]  # noqa: E731
g = ["# Acts' rules for witnesses, unit types and size", "", "Copied by script from the book's strategy, sections 3 and 6. Lines that name a verse of the text you are given are left out.", ""]; n0 = sum(len(sec[k]) for k in ("§3", "§6")); g += drop(sec["§3"]) + [""] + drop(sec["§6"])
SRC = re.compile(r" \(a2, C\d [A-Z0-9]+; working answer, claude-opus-5-5, grader_fallback \(OW-25\); not Fable's ruling\)"); ns = sum(len(SRC.findall(x)) for x in g)
if ns != 2: sys.exit("REFUSED: the strategy's source notes naming a model are not the two this script was written for (%d)" % ns)
g = [SRC.sub(" [source note left out]", x) for x in g]; g[2] += " Two source notes that name the step and the model that wrote a rule are left out too, each marked [source note left out]: each said that its rule is a working answer, not a ruling."
if re.search(r"claude-|fable|opus|sonnet|grader", "\n".join(g), re.I): sys.exit("REFUSED: the rules still name a model")
low = ("\n".join(o)).lower(); bad = [x for x in ("fable", "sonnet", "opus", "reader", "as the rows", "row 1", "m8-acts", "stands in the rows", "currently", "in use") if x in low]
if bad: sys.exit("REFUSED: the case gives away %s" % bad)
pre = ("\n".join(g + t)).lower()
hit = [x for x in ("21:39/21:40", "21:40/", "/21:40", "21:39/", "m8-acts", "row 1") if x in pre]
if hit: sys.exit("REFUSED: a paper read before the division names the seam: %s" % [pre[max(0, pre.index(x) - 90):pre.index(x) + 40] for x in hit])
R4 = [x for x in st if x.startswith("4. A speech address opens a speech row only with its introduction")]
if len(R4) != 1 or R4[0].count(" (a2, C2 B;") != 1: sys.exit("REFUSED: the strategy's rule on speech openings is not there once, or its source note has another form")
R4 = [R4[0].split(" (a2, C2 B;")[0] + ". [The source note in brackets that ends the rule in the strategy is left out here: it names the step and the models that wrote it, and says that the rule is a working answer, not a ruling.]"]
rw = ["# Ruling packet, the rows in full", "", "Open this only after ANSWERS.json is written.", "", "## The book's working rule on speech openings, under which these rows were written", "",
      "Copied from the book's strategy, section 2. It was written before any reading of the book and is one argument, not a ruling:", "", "> " + R4[0], "", "## The rows as they stand", ""]
for i in ("119", "120", "121", "122"):
    r = I[i]; rw += ["### Acts %s" % re.sub(r"Acts\.(\d+)\.(\d+)", r"\1:\2", r["span"]), ""]
    for k, v in r.items():
        if k in ("decision_id", "book", "span", "model_id", "language", "chunk_index_in_book", "review_status", "non_authorizing", "wj_or_red_letter_considered", "frontier_flag_considered", "provenance", "notice_scope") or k.startswith("writer") or v in (None, "", [], {}): continue
        v = [str(x) for x in v] if isinstance(v, list) else str(v)
        rw += ["**%s**" % k] + (["- " + x for x in v] if isinstance(v, list) else [v]) + [""]
if any(x in "\n".join(rw).lower() for x in ("fable", "sonnet", "opus", "claude")): sys.exit("REFUSED: the rows name a model")
out.mkdir(parents=True, exist_ok=True); files = {}
for n, L in (("RULING_rules.md", g), ("RULING_text.md", t), ("RULING_case.md", o), ("RULING_rows.md", rw)):
    b = ("\n".join(L).rstrip("\n") + "\n").encode("utf-8"); files[n] = sha(b)
    with open(out / n, "xb") as fh: fh.write(b)
todo = {"schema": "m8_acts_ruling_todo.v1", "book": "Acts", "rows_sha256": sha(rows_p.read_bytes()), "files": files, "show": ["Acts.%d.%d" % SHOW[0], "Acts.%d.%d" % SHOW[1]], "first_window": ["Acts.%d.%d" % FIRST[0], "Acts.%d.%d" % FIRST[1]],
        "window": ["Acts.21.37", "Acts.22.5"], "fixed_seams": list(EDGES), "seams_to_decide": [SEAM]}
with open(out / "todo.json", "xb") as fh: fh.write((json.dumps(todo, indent=1) + "\n").encode("utf-8"))
first = {"schema": "m8_acts_ruling_todo_first.v1", "book": "Acts", "note": "for the first sitting: the stretch only, so that nothing the judge is given before its own division names the seam", "first_window": todo["first_window"]}
with open(out / "todo_first.json", "xb") as fh: fh.write((json.dumps(first, indent=1) + "\n").encode("utf-8"))
with open(src_p, "xb") as fh: fh.write((json.dumps({"schema": "m8_acts_ruling_sources.v1", "note": "where each point of RULING_case.md comes from; for the decision trail, never shown to the judge", "points": S}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"points": len(S), "strategy_lines_left_out": n0 - len(drop(sec["§3"])) - len(drop(sec["§6"])), "bytes": {n: (out / n).stat().st_size for n in files}, "files": {n: h[:12] for n, h in files.items()}}))
