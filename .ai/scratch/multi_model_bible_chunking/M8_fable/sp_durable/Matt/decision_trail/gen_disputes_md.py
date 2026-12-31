"""Write Matthew's page of hard decisions from the book's own records. Adapted from Luke's gen_disputes_md.py (not edited).

Run from sp_durable:  py Matt/decision_trail/gen_disputes_md.py OUT.md [WEB_MARKS.json]
OUT is create-only. The numbers about our breaks and the readers' marks are counted here from the files named below, or read from a measured file
and compared; a sum that does not add up stops the run.
"""
import glob, json, re, sys
from collections import Counter, OrderedDict
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C
G = C.G
FINAL, DRAFT, T = "Matt/review/r1/rows_fixed.b10.jsonl", "Matt/review/r1/reviewed_rows.jsonl", "Matt/decision_trail/readers"
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]
def need(ok, what):
    if not ok: sys.exit("STOPPED: " + what)

OUT = Path(sys.argv[1]); need(not OUT.exists(), "the page is there already: %s" % OUT)
D = J("Matt/disputes.json"); E = {e["decision_id"]: e for e in D["entries"]}
ROWS = sorted(L(FINAL), key=lambda r: r["chunk_index_in_book"]); BY = {r["decision_id"]: r for r in ROWS}
OLD = sorted(L(DRAFT), key=lambda r: r["chunk_index_in_book"])
need(D["rows_sha256"] == __import__("hashlib").sha256(Path(FINAL).read_bytes()).hexdigest(), "disputes.json is not bound to the final rows")
need(len(E) == len(D["entries"]) and set(E) <= set(BY), "an entry names no passage, or two entries name one")

pt = lambda s: s.replace("Matt.", "").replace(".", ":")                       # Matt.1.17 -> 1:17
def nice(span):
    a, b = [pt(x) for x in span.split("-")]
    return a if a == b else a + "-" + (b.split(":")[1] if a.split(":")[0] == b.split(":")[0] else b)
def plain(text):                                                               # 13:51-13:52 -> 13:51-52, 11:1-11:1 -> 11:1
    text = re.sub(r"Matt\.(\d+)\.(\d+)", r"\1:\2", text)
    return re.sub(r"\b(\d+):(\d+)-(\d+):(\d+)\b", lambda m: nice("Matt.%s.%s-Matt.%s.%s" % m.groups()), text)
seams = lambda R: [pt(a["span"].split("-")[1]) + "/" + pt(b["span"].split("-")[0]) for a, b in zip(R, R[1:])]
key = lambda s: [int(x) for x in re.split(r"[:/]", s)]
def many(xs):
    xs = list(xs); return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
NOW, WAS = seams(ROWS), seams(OLD); now = set(NOW)

# the campaign index's own order, hardest first
tree = G.Tree(Path("..").resolve()); bk = G.Book(tree, "Matt", final="sp_durable/" + FINAL, lean=True); rk, _ = bk.rows(); G.rank(bk, rk)
order = [r["decision_id"] for r in sorted(rk, key=G.hardest_first) if r["decision_id"] in E]; need(sorted(order) == sorted(E), "the index orders other passages than the record holds")

# what each blind reader marked before it saw a row (its own files; S2_first_versions is a set of superseded copies and is not read)
CUT, UNS = {}, {}
for w, sits in (("RS", ("S1", "S2", "S3")), ("RF", ("F1", "F2", "F3"))):
    fs = [p for q in sits for p in sorted(Path(T, w, q).glob("S[0-9][0-9].json"))]; need(len(fs) == 14, "%s: %d division files, not 14" % (w, len(fs)))
    CUT[w] = {s for p in fs for s in J(p)["seams"]}; UNS[w] = {x if isinstance(x, str) else x["seam"] for p in fs for x in J(p)["unsure"]}
SB = J(T + "/shown_before.v4.json"); R = SB["readers"]; NAME = {"RS": "blind Sonnet reader", "RF": "blind Fable reader"}
tell = []
for w, who in (("RS", "The Sonnet reader"), ("RF", "The Fable reader")):
    a, b = now & CUT[w], (now - CUT[w]) & UNS[w]; c = len(NOW) - len(a) - len(b); s = R[NAME[w]]
    need(s["marked_all"].startswith("%d of %d " % (len(a), len(NOW))), "shown_before.v4 counts other marks for " + who)
    need(len(CUT[w] - now) == s["its_breaks_that_we_lack"], "shown_before.v4 counts other breaks we lack for " + who)
    tell.append("%s drew %d of the %d (and listed %d of those as unsure too), listed %d more as unsure, and did not mark %d." % (who, len(a), len(NOW), len(a & UNS[w]), len(b), c))
lack = {w: sorted(CUT[w] - now, key=key) for w in CUT}; alike = sorted(set(lack["RS"]) & set(lack["RF"]), key=key)
nob = [s for s in NOW if s not in CUT["RS"] | CUT["RF"]]; none = SB["drawn_first_by_no_reader"]; only = [x["break"] for x in SB["drawn_first_only_by_readers_who_had_been_shown_it"]]
need(set(none) <= set(nob), "a break listed as drawn by no reader was drawn by a blind reader")
for q in ("13:52/13:53", "18:35/19:1"):                                         # the page says both readers had drawn them
    need(q in now & CUT["RS"] & CUT["RF"], "not drawn by both blind readers: " + q)
need("13:52/13:53" in UNS["RS"] & UNS["RF"], "13:52/13:53 was not marked unsure by both")
unsure_none = [s for s in none if s in UNS["RS"] | UNS["RF"]]
later = []                                                                     # drawn by a confirm reader in a later part of its reading
for n in range(1, 7):
    at = {a["at"] for p in J("Matt/review/r1/confirm/C%d/own_first.json" % n)["parts"] for a in p["own_starts"]}
    later += [s for s in none if s.split("/")[1] in at]
later = sorted(set(later), key=key)
shown = R["blind Sonnet reader"]["shown_before"]; need(shown == R["blind Fable reader"]["shown_before"] and set(R["blind Sonnet reader"]["shown_places"]) == set(R["blind Fable reader"]["shown_places"]), "the two blind readers were shown different places")

# capitals, and the WEB's repeated opening marks
K = J(T + "/capitals.v3.json")["editions"]["sbl"]; K1 = K["our_207_first_passages"]; W = J(sys.argv[2] if len(sys.argv) > 2 else T + "/web_marks.v3.json")
WF = W["final_passages"]; need(WF["rows_sha256"] == D["rows_sha256"] and WF["passages"] == len(ROWS), "the WEB count is of other rows")

# what moved, and who ruled
gone, new = [s for s in WAS if s not in now], [s for s in NOW if s not in set(WAS)]; need(len(WAS) - len(gone) + len(new) == len(NOW), "the moved breaks do not add up")
def ruler(k):
    by = E[k]["ruling"]["by"]; return "judge" if by.startswith("the judge") else "Lowell" if by.startswith("Lowell") else "ours, the judge asked" if "the judge (claude-fable-5-2), asked" in by else "stands"
rl = {k: ruler(k) for k in E}
def places(who):
    out = OrderedDict()
    for k in sorted((k for k in E if rl[k] == who), key=lambda k: BY[k]["chunk_index_in_book"]):
        b = E[k]["before_after"]; out.setdefault(tuple(b["verses_before"]), []).append(nice(BY[k]["span"]))
    merged = []
    for was, spans in out.items():
        i = BYSPAN[spans[0]]
        if merged and merged[-1]["last"] == i - 1 and set(was) & merged[-1]["was"]: merged[-1]["was"] |= set(was); merged[-1]["order"] += [w for w in was if w not in merged[-1]["order"]]; merged[-1]["now"] += spans
        else: merged.append({"was": set(was), "order": list(was), "now": list(spans)})
        merged[-1]["last"] = BYSPAN[spans[-1]]
    return merged
BYSPAN = {nice(r["span"]): r["chunk_index_in_book"] for r in ROWS}
def move(m):
    was, is_ = [plain(x) for x in m["order"]], m["now"]
    return "%s stays as it was" % many(is_) if was == is_ else "%s (before: %s)" % (many(is_), many(was))
RUL = J("Matt/decision_trail/judge/RULING.json")["places"]; need(len(RUL) == 13, "the judge ruled on %d places" % len(RUL))
close = sum(x["closeness"] == "close" for x in RUL); need(close + sum(x["closeness"] == "clear" for x in RUL) == len(RUL), "a place is neither close nor clear")
OWNER = J("Matt/review/r1/owner_exception_13_53.v1.json"); need("Yes, both (Recommended)" in json.dumps(OWNER, ensure_ascii=False), "Lowell's words are not in the owner's file")

# what is open
Q = [x for p in sorted(glob.glob("Matt/fable_end_review/routed_items*.jsonl")) if ".pre_" not in p for x in L(p)]; need(len({x["id"] for x in Q}) == len(Q), "two items of the end review carry one id")
sent = {d for x in Q for d in x["decision_ids"]}; op = [k for k in E if "a question about it was sent on to the end review" in E[k]["listed_because"]]; need(set(op) == sent & set(E) == sent, "the passages with a question sent on are not those the end-review list names")
false_row = [x for x in Q if x["id"] == "FCROW-01"][0]["decision_ids"]; need(len(false_row) == 1, "FCROW-01 names more than one passage")
edit = [k for k in E if E[k]["before_after"]["fields_reworded_in_the_fix_pass"]]
CONF = Counter(r["confidence"] for r in ROWS); need(sum(CONF.values()) == len(ROWS) and set(CONF) == {"high", "medium", "medium_low"}, "another confidence stands in the rows")
SBL = {(int(a), int(b)) for a, b in re.findall(r"^Matt[ .](\d+)[:.](\d+)", Path("Matt/Matt_sbl.txt").read_text(encoding="utf-8"), re.M)}
sys.path.insert(0, "Matt/tools"); import matt_lib
wit = matt_lib.load_witnesses(); web, rp, sbl = (wit[k] for k in ("web", "rp", "sbl")) if isinstance(wit, dict) else wit
miss = sorted(v for v in rp if v not in sbl); inrow = lambda v: next(r for r in ROWS if key(pt(r["span"].split("-")[0])) <= list(v) <= key(pt(r["span"].split("-")[1])))

BARE = lambda t: t.split(" (")[0]
CLAUSE = "at 13:9 and 13:43 it is not"; need(BY[false_row[0]]["strongest_rejected_alternative"].count(CLAUSE) == 1, "the clause FCROW-01 speaks of is not in the row")
c = lambda n: R["confirm reader C%d" % n]
o = ["# Matthew: the hard decisions, and why they went the way they did", "",
 "The Gospel of Matthew is divided into %d passages. Claude Opus 5.5 wrote them. Two reviewers, Claude Sonnet 5.5 and Claude Fable 5.2, then read the whole book without seeing each other's work, and fresh Sonnet readers checked the corrected text. This page lists the %d passages where the choice was hard: our confidence is medium low, the lowest grade given in this book, someone objected, a reviewer first divided the text differently, could go either way or called the boundary very close, a boundary moved, or a question about the passage was sent on. They stand hardest first, in the order the campaign's index gives them. The other %d are in the rows file with their reasons." % (len(ROWS), len(E), len(ROWS) - len(E)), "",
 "**Our confidence.** It is high for %d passages, medium for %d and medium low for %d." % (CONF["high"], CONF["medium"], CONF["medium_low"]), "",
 "**What moved.** The draft had %d passages. %d of its breaks are gone (%s) and %d are new (%s)." % (len(OLD), len(gone), many(gone), len(new), many(new)), "",
 "A fresh run of Claude Fable 5.2, the judge, ruled on %d places. Eleven were the places where the two readers did not agree. The other two, 13:53 and 19:1, were added so that Matthew's five closing sentences (“when Jesus had finished these words”, at 7:28, 11:1, 13:53, 19:1 and 26:1) stand under one rule: the sentence is the narrator's, so a new passage starts before it. The judge divided each place for itself before it read any argument, and called %d of the %d close. It is the same model as the Fable reviewer, so its ruling is weaker evidence than a third model's would be." % (len(RUL), close, len(RUL)), "",
 "- **On the judge's ruling:** %s." % "; ".join(move(m) for m in places("judge")),
 "- **On Lowell's answer, after the judge:** %s. Both readers had drawn these two breaks themselves, each marking 13:52/13:53 as unsure, but on reading our rows neither asked for them, so Lowell was asked on 2026-12-21. The answer Lowell chose was “Yes, both (Recommended)”, described there as following the judge's rule and matching how 7:28, 11:1 and 26:1 were already treated." % "; ".join(move(m) for m in places("Lowell")),
 "- **On our own ruling:** %s. The judge drew 12:22-37 as one passage, which went further than either reader had asked. We joined 12:22-30, as the Fable reader asked, kept the breaks at 12:30/12:31 and 12:32/12:33, and sent the question of 12:37 to the end review." % "; ".join(move(m) for m in places("ours, the judge asked")), "",
 "In the other %d of these passages the writer's boundaries stood after both readers had weighed them." % sum(v == "stands" for v in rl.values()), "",
 "**What the reviewers' first marks are worth.** Both blind readers saved every one of their own divisions before any of our rows was shown to them (measured from the times in their own records). Our final division has %d breaks between passages. %s Neither drew %d of our breaks at first." % (len(NOW), " ".join(tell), len(nob)), "",
 "Some of these marks are not independent. By our mistake both readers had been shown %d of the breaks before they made their own division: a page of their text began or ended there, their list of pages named it, or their instructions named its first verse. Without those %d places the Sonnet reader drew %s and the Fable reader %s. Each passage below that is touched by this says so. Readers who had been shown them were also the only ones to draw %d of our breaks at first (%s); these go to the end review." % (shown, shown, R["blind Sonnet reader"]["marked_without_shown"], R["blind Fable reader"]["marked_without_shown"], len(only), many(only)), "",
 "No reader, blind or confirm, drew %d of our breaks in its own first division: %s. A blind reader had listed %d of them as unsure (%s). A confirm reader drew %d of them later, after it had been shown our breaks there (%s)." % (len(none), many(none), len(unsure_none), many(unsure_none), len(later), many(later)), "",
 "The Sonnet reader drew %d breaks we do not have (%s) and the Fable reader %d (%s). Both drew %s of these: %s." % (len(lack["RS"]), many(lack["RS"]), len(lack["RF"]), many(lack["RF"]), {1: "one"}.get(len(alike), len(alike)), many(alike)), "",
 "**Two more limits apply to every reader and to our writers.** They all read printed editions, and an edition carries its editors' own divisions. SBLGNT, one of the two Greek editions, opens some verses with a capital letter where its editors begin a new stretch of text: %d of its %d verses in Matthew. Of the %d passages of our draft %d open at such a capital and %d do not. The Sonnet reader drew %s breaks of the first kind and %s of the second; the Fable reader %s and %s. The English text, the WEB, repeats its opening quotation mark at each new paragraph of a running speech, and %d of our %d passages begin at such a repeated mark. The Sonnet reader drew a break at %s of these and the Fable reader at %s. So nobody worked without these hints, and we cannot tell how far they guided the readers or us. The question goes to the end review." % (
   K["verses_opening_with_a_capital"], K["verses"], len(OLD), K1["open_with_a_capital"], K1["without"], *[K["readers"][NAME[w]][x] for w in ("RS", "RF") for x in ("drew_with_capital", "drew_without")],
   WF["begin_at_a_repeated_mark"], WF["passages"], WF["readers"]["blind Sonnet reader"]["drew_there"], WF["readers"]["blind Fable reader"]["drew_there"]), "",
 "**The readers who checked the corrected text.** Six fresh Sonnet readers, called the confirm readers on this page, each checked a part of the book. Before opening our passages each divided its part for itself. Of our breaks that stood in its text, the first drew %s, the second %s, the third %s, the fourth %s, the fifth %s and the sixth %s. The first four had been shown some of those breaks beforehand (%s); without them they drew %s. The last two had been shown none. The six drew %s breaks, in that order, that we do not have." % (
   *[BARE(c(n)["marked_all"]) for n in range(1, 7)], many(str(c(n)["shown_before"]) for n in range(1, 5)), many(BARE(c(n)["marked_without_shown"]) for n in range(1, 5)), many(str(c(n)["its_breaks_that_we_lack"]) for n in range(1, 7))), "",
 "**What is open.** Questions about %d of these passages go to the review of the whole book at the end of the campaign (`fable_end_review/routed_items.v1.jsonl` and its addenda, %d items). In the fix rounds %d of these passages had their wording corrected. One clause that a confirm reader found false still stands in the rows file, under the strongest alternative for %s. It says of the call to hear, as a doorway to what follows, “%s”; but at 13:43 a new saying follows at once, at 13:44. It was found after the last round of corrections, so the row was left as it is and the point was sent to the end review (item FCROW-01)." % (len(op), len(Q), len(edit), nice(BY[false_row[0]]["span"]), CLAUSE), "",
 "**A question the owner has answered.** SBLGNT does not print %s, which the other Greek edition and the WEB have. These verses stand in our passages %s. How to grade such a passage was a question for the owner, Lowell. On 2026-12-21 Lowell chose this answer, in the words of the choice: “judge passages holding words that our second Greek edition brackets, doubts or omits by the evidence for their breaks, with a note, as you decided for Mark 16:9-20.” So no grade is lowered for such words. As before, a boundary must rest on words that both editions print, and such words are only supporting evidence." % (many("%d:%d" % v for v in miss), many(nice(inrow(v)["span"]) for v in miss)), "",
 "Every side's own words are in `disputes.json`.", ""]
WORDS = [(r"^claude-sonnet-5-5's own reading was (.+)$", r"the Sonnet reader first read it as \1"), (r"^confirm reader claude-sonnet-5-5", "a confirm reader"), (r"^claude-sonnet-5-5", "the Sonnet reader"), (r"^claude-fable-5-2", "the Fable reader"), (r"^confidence medium_low$", "our confidence is medium low")]
def why(t):
    for a, b in WORDS:
        t, n = re.subn(a, b, t)
        if n: break
    return plain(t)
dot = lambda t: t.rstrip().rstrip(".") + "."
for n, k in enumerate(order, 1):
    e = E[k]; s = e.get("shown_beforehand"); by = e["ruling"]["by"].replace("the judge (claude-fable-5-2)", "the judge (Claude Fable 5.2)").replace("(claude-opus-5-5)", "(Claude Opus 5.5)")
    o += ["## %d. Matthew %s" % (n, nice(BY[k]["span"])), "", "*Listed because %s.*" % "; ".join(why(w) for w in e["listed_because"]), "", plain(e["story"]), ""]
    if s: o += ["*What the readers had been shown:* " + s["sentence"], ""]
    o += ["- **Decided:** " + dot(re.sub(r"^divide here: ([\d:-]+)$", r"one passage: \1", plain(e["ruling"]["decision"]))), "- **By:** " + dot(plain(by).replace("and this passage is not one of its units", "so this passage is not one the judge drew")), "- **Why:** " + plain(e["ruling"]["reason"]), "- **Still open:** " + plain(e["still_open"]), "- **What would change it:** " + plain(e["would_change_it"])]
    if k in false_row: o += ["- **Known to be false in the row:** the clause “%s”, in the strongest alternative of this passage (item FCROW-01; see “What is open” above)." % CLAUSE]
    o += [""]
o += ["*Claude Opus 5.5 wrote the stories (%s), from the records named in `disputes.json`. Sentences in %d of them were corrected afterwards, on 2026-12-29, by Claude Opus 5.6 (`decision_trail/stories/corrections.v16.json`). Made by `decision_trail/gen_disputes_md.py`.*" % (max(e["story_date"] for e in E.values()), sum("corrections.v16" in e["story_by"] for e in E.values())), ""]
text = "\n".join(o)
need("\r" not in text, "a carriage return in the page"); bad = re.findall(r"claude-(?:sonnet|fable|opus)-[\d-]+|\bagent[ _]?id\b|\ba[0-9a-f]{16}\b|None\b", text)
need(len([x for x in o if x.startswith("## ")]) == len(E), "the page has not one part for each entry")
OUT.open("xb").write(text.encode("utf-8"))
print("written", OUT, len(text.encode("utf-8")), "bytes,", len(E), "passages; left in the words of others:", dict(Counter(bad)))
