"""Acts' page of hard decisions, made from the record's own files. Every number on the page is counted here.
Run from the folder that holds Acts/ and campaign/.  usage: gen_disputes_md.py FIGURES.json OUT.md   (OUT must not exist)
FIGURES.json is the output of Acts/close/notes_figures_acts.v2.py. Nothing but OUT is written."""
import glob, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
A = Path("Acts"); FINAL = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"
def need(ok, what):
    if not ok: sys.exit("REFUSED: " + what)
need(len(sys.argv) == 3, "usage: gen_disputes_md.py FIGURES.json OUT.md")
OUT = Path(sys.argv[2]); need(not OUT.exists(), "the page is there already: " + str(OUT))
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

ROWS = L(FINAL); BY = {r["decision_id"]: r for r in ROWS}; need(len(BY) == len(ROWS), "a passage stands twice in the rows")
D = J("Acts/disputes.json"); need(D["book"] == "Acts", "the disputes are of another book"); need(D["rows_sha256"] == sha(FINAL), "the disputes are bound to other rows")
E = {e["decision_id"]: e for e in D["entries"]}; need(len(E) == len(D["entries"]), "an entry stands twice"); need(set(E) <= set(BY), "an entry names no passage")
FIG = J(sys.argv[1]); need(FIG["rows_sha256"] == sha(FINAL), "the figures are of other rows"); need(FIG["hard_decisions"] == len(E), "the figures count another number of entries")

pt = lambda s: s.replace("Acts.", "").replace(".", ":")
def nice(span):
    a, _, b = span.partition("-"); a, b = pt(a), pt(b or a)
    return a if a == b else a + "-" + (b.split(":")[1] if a.split(":")[0] == b.split(":")[0] else b)
def plain(t):
    t = re.sub(r"Acts\.\d+\.\d+-Acts\.\d+\.\d+", lambda m: nice(m.group(0)), t)
    t = re.sub(r"\bActs\.(\d+)\.(\d+)", r"\1:\2", t)
    for a, b in (("medium_low", "medium low"), ("claude-opus-5-5", "Claude Opus 5.5"), ("claude-opus-5-6", "Claude Opus 5.6"), ("claude-fable-5-2", "Claude Fable 5.2"), ("claude-sonnet-5-5", "Claude Sonnet 5.5"), ("claude-sonnet-5-6", "Claude Sonnet 5.6")): t = t.replace(a, b)
    return t.strip()
def many(x):
    x = [str(i) for i in x]; return x[0] if len(x) == 1 else ", ".join(x[:-1]) + " and " + x[-1]
key = lambda v: tuple(map(int, v.split(":")))
for k, e in E.items(): need(e["passage"] == nice(BY[k]["span"]), "%s: its entry names %s, its row %s" % (k, e["passage"], nice(BY[k]["span"])))

# hardest first, by the campaign index's own rule
sys.path.insert(0, "campaign/decision_index"); import check_minimum_trail as C
G = C.G; bk = G.Book(G.Tree(Path("..").resolve()), "Acts", final="sp_durable/" + FINAL, lean=True); rk, _ = bk.rows(); G.rank(bk, rk)
order = [r["decision_id"] for r in sorted(rk, key=G.hardest_first) if r["decision_id"] in E]; need(sorted(order) == sorted(E), "the index's order is not of these entries")

# counts
CONF = Counter(r["confidence"] for r in ROWS); need(set(CONF) == {"high", "medium", "medium_low"}, "another confidence stands in the rows")
spoken = lambda k, w: any(w in x for x in E[k]["listed_because"])
moved = [k for k in E if spoken(k, "The boundary moved")]; need(sorted(moved) == ["M8-Acts-027", "M8-Acts-028"], "other boundaries moved than 7:1's")
judged = [k for k in E if E[k]["ruling"]["by"].startswith("the judge")]; need(sorted(judged) == ["M8-Acts-120", "M8-Acts-121"], "the judge ruled on other passages")
Q = [x for p in sorted(glob.glob("Acts/fable_end_review/routed_items*.jsonl")) if ".pre_" not in p for x in L(p)]; need(len(Q) == FIG["end_review_lines"], "the figures count another number of end-review items")
sent = {d for x in Q for d in x.get("decision_ids") or []}; op = {k for k in E if spoken(k, "A question about it was sent on to the end review")}; need(op == sent, "the passages with a question sent on are not those the end-review list names")
done = sum(str(x.get("status", "")).startswith("settled") for x in Q)
FT = [x for x in Q if x.get("id") == "Acts-FIND-TEST"]; need(len(FT) == 1 and FT[0]["status"] == "open", "the find-test item is missing or not open")
TR = J("Acts/decision_trail/trail_reader_test.v1.json"); steps = [t["steps"] for t in [*(TR["earlier_find_tests"] if isinstance(TR["earlier_find_tests"], list) else [TR["earlier_find_tests"]]), TR["find_test"]]]; need(steps == [4, 4], "the find tests are not two of four lookups: %s" % steps)

# what a reader called false in a row
W = J("Acts/fix_pass/row_statements_called_false.v4.json"); need(W["rows_sha256"] == sha(FINAL), "the list of false statements is of other rows"); false = {}
for i in W["items"] + W["also_called_false_in_a_finding"]:
    need(i["statement"] in " ".join(str(v) for v in BY[i["decision_id"]].values()), "%s: the statement called false is not in the row" % i["decision_id"])
    false.setdefault(i["decision_id"], {}).setdefault(i["statement"], i["why_the_reader_calls_it_false"])
nf = sum(map(len, false.values())); need(nf == W["statements_with_those_in_findings"] and len(false) == W["passages_with_those_in_findings"], "the list of false statements does not count itself right"); need(set(false) <= set(E), "a passage with a false statement has no entry"); need(set(false) <= op, "a passage with a false statement has no end-review item")

F = FIG["first_divisions_final"]; by56 = [k for k in E if E[k]["story_by"] == "claude-opus-5-6"]; need(all(E[k]["story_by"] in ("claude-opus-5-5", "claude-opus-5-6") for k in E), "another model wrote a story")
V1 = {e["decision_id"]: e for e in J("Acts/decision_trail/disputes.as_read.v1.json")["entries"]}; part = lambda e: (e["story"], e["ruling"]["reason"], e["still_open"], e["would_change_it"])
late = [k for k in E if k in V1 and part(E[k]) != part(V1[k])]; una = [k for k in E if "UNAVAILABLE" in E[k]["would_change_it"]]
o = ["# Acts: the hard decisions, and why they went the way they did", "",
 "The book of Acts is divided into %d passages. Claude Opus 5.5 wrote them. Two reviewers, Claude Sonnet 5.5 (“the Sonnet reader” below) and Claude Fable 5.2 (“the Fable reader”), then each read the whole book alone. This page lists the %d passages where the choice was hard: our confidence is medium low, the lowest grade given in this book; a reader objected; a reader first divided the text differently, could go either way or called the boundary very close; a boundary moved; or a question about the passage was sent on. They stand hardest first, in the order the campaign's index gives them. The other %d are in the rows file with their reasons. What was done with this book, step by step, is in `NOTES.md`." % (len(ROWS), len(E), len(ROWS) - len(E)), "",
 "**Our confidence.** It is high for %d passages, medium for %d and medium low for %d." % (CONF["high"], CONF["medium"], CONF["medium_low"]), "",
 "**What moved.** One break: Stephen's speech now opens with the high priest's question at 7:1, no longer at 7:2, so the passages are 6:8-15 and 7:1-8. Both readers had drawn that break before they saw ours, and both asked for it. The coordinating session (Claude Opus 5.5) ruled it.", "",
 "**What a judge ruled.** The Fable reader wanted 21:37-39 joined to 21:40-22:5; the Sonnet reader kept them apart. A fresh run of Claude Fable 5.2 ruled that the break at 21:39/21:40 stays, at medium low. The judge is the same model as the reader who asked for the join, so its ruling is weaker evidence than a third model's would be.", "",
 "In all the other passages the writer's boundaries stood after both readers had weighed them.", "",
 "**What the readers' first marks are worth.** Each reader divided the text for itself before it opened our rows. Of our %d breaks the Sonnet reader had drawn %d, the Fable reader %d, both %d, and neither %d. Both drew %d that we do not have: %s. `NOTES.md` says what could have shown them our breaks." % (F["breaks"], F["sonnet"], F["fable"], F["both"], F["neither"], len(F["both_drew_we_lack"]), many(F["both_drew_we_lack"])), "",
 "**Statements in the rows that a reader called false.** There are %d, in %d passages. The rows were not changed, so that the rows that were read are the rows that are published. Each such statement is shown at its passage below, with what the reader said against it, and is a question for the end review. No reader asked for a different break because of them." % (nf, len(false)), "",
 "**What is open.** %d of these passages have a question on the list for the review of the whole book at the end of the campaign (`fable_end_review/`, %d items, %d of them already settled in the fix pass and marked so). Under “What would change it”, %d passages say UNAVAILABLE: nobody on record had said what would change the decision, and we did not make an answer up." % (len(op), len(Q), done, len(una)), "",
 "**One check is not met.** A new reader, given only the index and the lookup script, must find one of the three hardest decisions, and why it was made so, in three lookups or fewer. Two readers tried; both found it and both used four lookups. The limit stands and the check is recorded as not met; `NOTES.md` says on whose word the book may close with it.", "",
 "Every side's own words are in `disputes.json`.", ""]
dot = lambda t: t.rstrip().rstrip(".") + "."
def why(t):
    if t == "Confidence medium_low": return "our confidence is medium low"
    t = plain(t); return t[0].lower() + t[1:]
for n, k in enumerate(order, 1):
    e = E[k]; r = e["ruling"]
    o += ["## %d. Acts %s" % (n, e["passage"]), "", "*Listed because: %s.*" % "; ".join(why(w).rstrip(".") for w in e["listed_because"]), "", plain(e["story"]), "",
          "- **Decided:** " + dot(plain(r["decision"])), "- **By:** " + dot(plain(r["by"])), "- **Why:** " + dot(plain(r["reason"])), "- **Still open:** " + dot(plain(e["still_open"])), "- **What would change it:** " + dot(plain(e["would_change_it"]))]
    for s, w in false.get(k, {}).items(): o += ["- **Called false in the row:** “%s”. The reader: %s" % (s, dot(plain(w)))]
    o += [""]
o += ["*Claude Opus 5.5 wrote %d of the stories and Claude Opus 5.6 the other %d (Acts %s), from the records named in `disputes.json`. In %d entries the story, the reason, the open point or what would change it was corrected after it was first filed; `NOTES.md` says who checked them and what they found. Made by `decision_trail/gen_disputes_md.py`.*" % (len(E) - len(by56), len(by56), many(E[k]["passage"] for k in by56), len(late)), ""]
text = "\n".join(o); need("\r" not in text, "a carriage return in the page"); need(sum(x.startswith("## ") for x in o) == len(E), "the page has not one part for each entry"); need(sum(x.startswith("- **Called false") for x in o) == nf, "a false statement is not on the page")
need(not re.search(r"\bNone\b(?! of)|\ba[0-9a-f]{16}\b|\bacts_[a-z]+_[A-Z]", text), "an agent id, a run name or an empty value is on the page")
OUT.open("xb").write(text.encode("utf-8"))
print("written", len(text.encode("utf-8")), "bytes,", len(E), "passages,", nf, "false in", len(false), ", first", E[order[0]]["passage"], E[order[1]]["passage"], ", corrected later", len(late), ", ids left:", dict(Counter(re.findall(r"claude-[a-z]+-[\d-]+|\bFX\d|\bM8-\w+-\d+|\bCR\d|\bK\d+|\bCD\d|\bR\d{2,3}\b|\b[RS][FS]-\d+|\bI\d{3}\b", text)).most_common(14)))
