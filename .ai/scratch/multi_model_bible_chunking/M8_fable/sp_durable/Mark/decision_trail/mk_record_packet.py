"""The packet of the last reader (the record check): for each hard decision of Mark, and a fixed-rule tenth of the other rows, first the verses and the row's reasons (Qnn_reasons.md), then
what every reader and judge wrote, the filed entry and its story (Qnn_records.md). The records are taken from the readers' and judges' own files, not from disputes.json; the script stops if a
position in disputes.json isn't word for word what its owner's file says. Q_marks.md holds every first mark; Q_last.md the passages not listed as hard, the Greek words and the opening of the page. --split N gives parts 1..N to reader K1 and the rest to K2.
usage: mk_record_packet.py DISPUTES.json GREEK.json DISPUTES_Mark.md OUTDIR PER_PART [--split N] [--confirm C.json --edges DIR ...]
With --as-read, --changes and --reports it makes the packet of the later readers (K3 and, with --split, K4), who check a corrected record: only the entries that changed, each whole, with the old wording, the finding and the new wording,
and Q_sources.md with what the first two readers' packets lacked (the packet list, the confirm readers' own first lists, the writers' own reports of what they were unsure of).
usage: ... OUTDIR PER_PART --confirm C.json --edges DIR ... --as-read OLD.json --changes CHANGES.json --greek-as-read OLD.json --reports K1.json K2.json WITHDRAWN.json [--first-part 11]"""
import argparse, glob, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ("disputes", "greek", "md", "out")]; ap.add_argument("per", type=int); ap.add_argument("--split", type=int); ap.add_argument("--confirm", required=True); ap.add_argument("--edges", nargs="+", required=True); [ap.add_argument("--" + x) for x in ("as-read", "changes", "greek-as-read")]; ap.add_argument("--reports", nargs="+", default=[]); ap.add_argument("--first-part", type=int, default=1); a = ap.parse_args()
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
D = J(a.disputes); FINAL = D["rows_file"]; assert sha(FINAL) == D["rows_sha256"]; R = L(FINAL); BY = {r["decision_id"]: r for r in R}; E = {e["decision_id"]: e for e in D["entries"]}; IT = {x["n"]: x for x in J("Mark/review/r1/FIX_LIST.v2.json")["items"]}
c = lambda q: tuple(map(int, q.split(".")[1:])); A = lambda r: c(r["span"].split("-")[0]); B = lambda r: c(r["span"].split("-")[-1]); t = lambda v: "%d:%d" % v  # noqa: E731
TX = {}
for w, f in (("RP", "Mark_rp.txt"), ("SBL", "Mark_sbl.txt"), ("WEB", "Mark_web_clean.txt")):
    for l in Path("Mark/" + f).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"(?:Mark\.|Mark |MRK )?(\d+)[.:](\d+)[\t |:]+(.*\S)", l)
        if m: TX.setdefault((int(m.group(1)), int(m.group(2))), {})[w] = m.group(3).strip()
# The WEB file is laid out in paragraphs: "[v] N words", and lines that go on. The first version of this script missed that, so the packets its two readers had said "(not printed in this edition)" for the WEB at every verse.
ch = vs = None
for l in Path("Mark/Mark_web_clean.txt").read_text(encoding="utf-8").split("\n"):
    m, n = re.match(r"===== MARK (\d+) =====", l), re.match(r"\[v\] (\d+) ?(.*)", l)
    if m: ch, vs = int(m.group(1)), None
    elif n: vs = int(n.group(1)); TX.setdefault((ch, vs), {})["WEB"] = n.group(2).strip()
    elif vs and l.strip() and l.strip() != "\u00b6": TX[(ch, vs)]["WEB"] = (TX[(ch, vs)]["WEB"] + " " + re.sub(r"^\s*\|\S+\s*", "", l).strip()).strip()
V = sorted(TX); assert len(V) == 678, len(V)
for w in ("RP", "SBL", "WEB"): assert sum(w not in TX[v] for v in V) < 10, "%s is missing at %d verses" % (w, sum(w not in TX[v] for v in V))
RD = {k: {x["decision_id"]: x for f in glob.glob("Mark/review/r1/reader_%s/R*.json" % k) for x in J(f)["rows"]} for k in "FS"}; CUT = {k: {s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % k) for s in J(f)["seams"]} for k in "FS"}; UNS = {k: {s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % k) for s in J(f)["unsure"]} for k in "FS"}
CR = {x["decision_id"]: x for x in J(a.confirm)["rows"]}; DG = [J(f) for d in a.edges for f in sorted(glob.glob(d + "/D*.json"))]; cc = lambda x: t(c(x["after"])) + "/" + t(c(x["before"])); CUT["C"], UNS["C"] = {cc(x) for d in DG for x in d["edges"]}, {cc(x) for d in DG for x in d["unsure"]}  # noqa: E731
E2, E1 = J("Mark/review/r1/ruling_e2_out/ruling.json"), J("Mark/review/r1/ruling_e1_stopped_SEALED/ruling.json"); WAS = {"W8-001": ["W8-001", "W8-002"], "W9-014": ["W9-007"]}; Q = {"W8-001": 0, "W9-007": 1, "W9-014": 1}
sq = lambda s: re.sub(r"\s+", " ", str(s)).strip()  # noqa: E731
for k, e in E.items():     # every quoted position stands word for word in its owner's own file
    for p in e["positions"]:
        o = WAS.get(k, [k]); who = p["who"]; r_ = "F" if who.startswith("the Fable reader") else "S" if who.startswith("the Sonnet reader") else None
        if r_: assert p["evidence"] in (" || ".join(RD[r_][x]["note"] for x in o if RD[r_][x]["note"]) or "It left no note on this passage.", *[RD[r_][x]["note"] for x in o]), (k, who)
        elif "judge" in who: assert p["evidence"] in (E1["rulings"][Q[k]]["decided_by"], E2["rulings"][Q[k]]["decided_by"]), (k, who)
        elif "confirm" in who: assert p["evidence"] == (CR[k]["note"] or "It left no note on this passage."), (k, who)
rest = [r["decision_id"] for r in R if r["decision_id"] not in E]; n_s = -(-len(rest) // 10); sample = sorted(rest, key=lambda k: hashlib.sha256((D["rows_sha256"] + k).encode()).hexdigest())[:n_s]
todo = [r["decision_id"] for r in R if r["decision_id"] in E or r["decision_id"] in sample]; idx = {r["decision_id"]: i for i, r in enumerate(R)}
if a.changes:
    CH = J(a.changes); OLDD = J(a.as_read); OE = {e["decision_id"]: e for e in OLDD["entries"]}; todo = [k for k in todo if k in E and E[k] != OE[k]]; sample = []; ANS = {}; FI = {}
    for x in CH["answers"]: x["answer"] == "followed elsewhere" or ANS.setdefault((x["decision_id"], x["where"].split("/")[0]), []).append(x)
    for f in a.reports:
        y = J(f)
        for n_, x in enumerate(y["findings"] if isinstance(y, dict) else y, 1): FI[x["id"] if isinstance(y, dict) else "K2-T%d" % n_] = x
    assert {k for k, _ in ANS if k} == set(todo), (sorted({k for k, _ in ANS if k} ^ set(todo)))
out = Path(a.out); out.mkdir(parents=True, exist_ok=True); parts = []; files = {}


def put(n, x): (out / n).write_bytes(x.encode("utf-8")); files[n] = hashlib.sha256(x.encode("utf-8")).hexdigest(); return n


def marks(k):
    r, i = BY[k], idx[k]; lo, hi = A(r), B(r); key = lambda s: tuple(map(int, s.split("/")[1].split(":")))  # noqa: E731
    ed = ([t(B(R[i - 1])) + "/" + t(lo)] if i else []) + ([t(hi) + "/" + t(A(R[i + 1]))] if i + 1 < len(R) else []); inn = sorted({s for q in "FSC" for s in CUT[q] | UNS[q] if lo < key(s) <= hi}, key=key)
    return "| place | the Fable reader | the Sonnet reader | the confirm reader |\n|---|---|---|---|\n" + "\n".join("| %s%s | %s |" % (s, "" if s in ed else " (inside)", " | ".join((("drew a break, and unsure" if s in UNS[q] else "drew a break") if s in CUT[q] else "unsure" if s in UNS[q] else "no mark" if q != "C" or k in CR else "not given this passage") for q in "FSC")) for s in ed + inn)


def was(k):
    """What was corrected in this entry since the first two readers: the finding, the old words whole, and what was done."""
    o, e, b = ["### What was changed since the first two readers read it", "", "(The new wording stands above. This is the old one.)", ""], E[k], OE[k]
    for f in e:
        if e[f] == b[f]: continue
        if f == "before_after": o += ["- **before_after**, was: the list of Greek word numbers showed only %s, then %s." % next((", ".join(x["before"]), ", ".join(x["after"])) for x in b[f]["changed"] if x["field"] == "strong_or_hebrew_tags_used")]
        else: o += ["- **%s**, was: %s" % (f, b[f] if isinstance(b[f], str) else "; ".join(map(str, b[f])))]
        hit = [x for (u, w), z in ANS.items() if u == k and w == f for x in z]; assert hit, (k, f)
        for x in hit:
            y = FI.get(x["finding"]); o += ["  - %s: %s%s" % (x["finding"], ("%s reader's finding: \"%s\" %s" % ("The first" if x["finding"].startswith("K1") else "The second", sq(y["text"]), sq(y["why"]))) if y else "from the rule on open doubts, or a fault of the same kind found by search", " | what was done: %s. %s" % (x["answer"], x.get("why", "")))]
    return o + [""]


for j in range(0, len(todo), a.per):
    ks = todo[j:j + a.per]; n = j // a.per + a.first_part; want = set()
    for k in ks: i, z = V.index(A(BY[k])), V.index(B(BY[k])); want |= set(V[max(0, i - 1):z + 2])
    o = ["# Record check, part %d: the verses and the reasons" % n, "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible.", ""]
    for v in sorted(want): o += ["**%s**" % t(v), *["%s: %s" % (w, TX[v].get(w, "(not printed in this edition)")) for w in ("RP", "SBL", "WEB")], ""]
    for k in ks: r = BY[k]; o += ["## %s, Mark %s-%s, confidence %s" % (k, t(A(r)), t(B(r)), r["confidence"]), "", "**The reason.** " + r["boundary_rationale"], "", "**The best rival, and why it lost.** " + r["strongest_rejected_alternative"], ""]
    f1 = put("Q%02d_reasons.md" % n, "\n".join(o)); o = ["# Record check, part %d: the records, the entries and the stories" % n, ""]
    for k in ks:
        if k not in E: continue
        e = E[k]; o += ["## %s, Mark %s" % (k, e["passage"]), "", "### What the records say", "", "First marks, each made before the reader was shown our rows:", "", marks(k), ""]
        for q, nm in (("F", "The Fable reader"), ("S", "The Sonnet reader")):
            for x in WAS.get(k, [k]): y = RD[q][x]; ch = {p: v for p, v in y.items() if p not in ("decision_id", "verdict", "note", "checked")}; o += ["%s on %s: **%s**. %s%s" % (nm, x, y["verdict"], y["note"] or "(no note)", " | asked for: " + json.dumps(ch, ensure_ascii=False) if y["verdict"] != "keep" else ""), ""]
        for z, nm in ((E1, "The first judge, stopped and sealed"), (E2, "The judge")):
            if k in Q: y = z["rulings"][Q[k]]; o += ["%s: %s; confidence %s. %s Decided by: %s Best case against: %s Why it did not win: %s What would change it: %s Still open: %s" % (nm, ", ".join(y["spans"]), json.dumps(y["confidence"]), y["ruling_in_plain_words"], y["decided_by"], y["best_case_against"], y["why_it_did_not_win"], y["what_would_change_it"], json.dumps(y["still_open"], ensure_ascii=False)), ""]
        if k in CR: o += ["The confirm reader: **%s**. %s" % (CR[k]["verdict"], CR[k]["note"] or "(no note)"), ""]
        for w in e.get("wording", []): x = IT[w["item"]]; o += ["Change %d asked for (%s, by %s): %s | because: %s | should stand: %s" % (x["n"], x["kind"], x.get("source"), sq(x["wrong"]), sq(x.get("evidence")), sq(x.get("should_stand"))), ""]
        b = e["before_after"]; o += ["### The entry", "", "- Listed because: %s." % "; ".join(e["listed_because"]), "- Escalation: " + e["escalation"], "- Ruling by: " + e["ruling"]["by"], "- Decision: " + e["ruling"]["decision"], "- Reason: " + e["ruling"]["reason"]]
        if isinstance(b, dict):
            o += ["- Before and after: %s became %s; confidence %s became %s." % (" and ".join(b["before"]), " and ".join(b["after"]), " and ".join(b["confidence"][0]), b["confidence"][1])]
            for x in b["changed"]:
                if x["field"] in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess", "confidence") and k not in Q: o += ["  - %s, was: %s" % (x["field"], sq(" ".join(x["before"]))), "    now: %s" % sq(" ".join(x["after"]))]
                else: o += ["  - %s: changed" % x["field"]]
        for x in ("order_of_events", "fault_in_the_process", "judges_limit", "what_each_had_seen", "why_lowered"): o += ["- %s: %s" % (x.replace("_", " "), e[x])] if e.get(x) else []
        if a.changes:
            for x in b["changed"] if isinstance(b, dict) else []: o += ["  - the Greek word numbers, whole: before %s; after %s." % (", ".join(x["before"]), ", ".join(x["after"]))] if x["field"] == "strong_or_hebrew_tags_used" else []
            o += ["- First marks, as the entry gives them: " + " ".join("%s: %s" % (p["who"], p["view"]) for p in e["positions"] if "reader" in p["who"]), "- Limit: " + e["first_marks_limit"]]
        o += ["- Outcome: " + e["outcome"], "- Still open: " + e["still_open"], "- What would change it: " + e["would_change_it"], "", "### The story", "", e["story"], ""] + (was(k) if a.changes else [])
    f2 = put("Q%02d_records.md" % n, "\n".join(o)); parts.append({"part": n, "files": [f1, f2], "ids": ks, "no_entry": [k for k in ks if k not in E]})
def MARKS():
    key2 = lambda s: tuple(map(int, s.split("/")[1].split(":"))); ALL = {t(B(x)) + "/" + t(A(y)) for x, y in zip(R, R[1:])}  # noqa: E731
    mk = ["# Record check: every first mark in the book", "", "What each reader marked before it was shown our rows. \"no mark\" = it marked nothing there. The confirm readers were given only the changed passages and their neighbours; \"not given both\" = they were not given both passages at that boundary.", "", "| boundary | Fable reader | Sonnet reader | confirm reader |", "|---|---|---|---|"]
    for x, y in zip(R, R[1:]): s = t(B(x)) + "/" + t(A(y)); mk.append("| %s | %s |" % (s, " | ".join("drew, unsure" if s in CUT[q] & UNS[q] else "drew" if s in CUT[q] else "unsure" if s in UNS[q] else "no mark" if q != "C" or (x["decision_id"] in CR and y["decision_id"] in CR) else "not given both" for q in "FSC")))
    nm3 = ("the Fable reader", "the Sonnet reader", "the confirm readers"); lst = lambda z: ", ".join(sorted(z, key=key2)) or "none"  # noqa: E731
    mk += [""] + ["Breaks that our rows don't have, drawn by %s: %s." % (n_, lst(CUT[q] - ALL)) for n_, q in zip(nm3, "FSC")] + ["", "Places inside our passages held unsure (not drawn) by:", ""] + ["- %s: %s." % (n_, lst(UNS[q] - ALL - CUT[q])) for n_, q in zip(nm3, "FSC")] + [""]; put("Q_marks.md", "\n".join(mk))


if a.changes:
    pk = J("Mark/review/r1/packets/packets.json")["packets"]; o = ["# Record check: sources the first two readers' packets lacked", "", "## 1. The parts of the text the two full readers were given, one after the other", "", "At the end of a part the reader had not yet been shown the next verse.", ""] + ["- part %d: %s" % (x["n"], x["range"]) for x in pk]
    o += ["", "## 2. The confirm readers' own first lists, made from the text before they opened our rows, with their reasons", ""]
    for d in a.edges:
        o += ["### %s" % Path(d).name.replace("_out", ""), ""]
        for f in sorted(glob.glob(d + "/D*.json")):
            y = J(f)
            for kind in ("edges", "unsure"): o += ["- %s %s: %s" % ("drew" if kind == "edges" else "unsure", cc(x), sq(x.get("why") or "(no reason)")) for x in y[kind]]
        o += [""]
    o += ["## 3. What the writers themselves reported as uncertain", "", "The writer worked in eleven parts, W1 to W11, and reported on each. An entry that says \"the writer's own report\" rests on these lines.", ""]
    for n_ in range(1, 12):
        s_ = Path("Mark/decision_trail/writer_reports/W%d_REPORT.md" % n_).read_text(encoding="utf-8"); q = r'((?:[^"\\]|\\.)*)'; L_ = ["%s (%s)" % m for m in re.findall(r'\{"what":\s*"%s",\s*"why_it_matters":\s*"%s"' % (q, q), s_)]
        if not L_: L_ = re.findall(r'(?m)^  "%s"' % q, s_[s_.index('"unresolved_uncertainty"'):].split("]")[0])
        assert L_, n_; o += ["### W%d" % n_, ""] + ["- " + x for x in L_] + [""]
    g, g0 = J(a.greek), J(a.greek_as_read); dif = [(i, x, y) for i, (x, y) in enumerate(zip(g0["disagreements"], g["disagreements"]), 1) if x != y]; md = Path(a.md).read_text(encoding="utf-8").split("\n## 1.")[0]
    z = ["# Record check: three corrections that belong to no single entry", "", "## 1. The note on the first marks", "", "Finding K2-P1: the second reader said the counts were wrong.", "", "Was: " + OLDD["first_marks_note"], "", "Now: " + D["first_marks_note"], "", "## 2. A Greek word that the two editions parse differently", ""]
    for i, x, y in dif: z += ["Word %d, %s (finding K2-W%d)." % (i, y["verse"], i), "", "Was: " + json.dumps(x, ensure_ascii=False), "", "Now: " + json.dumps(y, ensure_ascii=False), ""]
    z += ["## 3. The opening of DISPUTES_Mark.md, the page a visitor reads first", "", md, ""]; put("Q_others.md", "\n".join(z)); put("Q_sources.md", "\n".join(o))
    MARKS(); size = {f: len((out / f).read_text(encoding="utf-8")) for f in files}; assert len(dif) == 1; cut = a.split or len(parts)
    for i, pp in enumerate([parts[:cut], parts[cut:]] if cut < len(parts) else [parts], 3):
        end = pp[-1] is parts[-1]; ks = [k for p in pp for k in p["ids"]]; ff = ["Q_marks.md", "Q_sources.md"] + [f for p in pp for f in p["files"]] + (["Q_others.md"] if end else [])
        d = {"book": "Mark", "rows_sha256": D["rows_sha256"], "disputes_sha256": sha(a.disputes), "disputes_read_by_K1_K2_sha256": sha(a.as_read), "greek_sha256": sha(a.greek), "words": 0, "not_listed": [], "others": 3 if end else 0, "corrected": True, "reader": "K%d" % i, "readers": 4 if cut < len(parts) else 3, "parts": pp, "last_part": False, "ids": ks, "sample": [], "files": {f: files[f] for f in ff}, "characters": sum(size[f] for f in ff)}
        (out / ("todo_K%d.json" % i)).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("K%d" % i, "parts", len(pp), "decisions", len(ks), "characters", d["characters"])
    sys.exit(0)
g = J(a.greek); md = Path(a.md).read_text(encoding="utf-8").split("\n## 1.")[0]; w = g["disagreements"]; assert len(w) == g["words"]
MARKS()
last = ["# Record check, the last part", "", "## 1. The %d passages that are not on the list of hard decisions" % len(rest), "", "A passage belongs on the list if its confidence is low or medium_low, if a reader asked for a change to it, if one of the two full readers (Fable, Sonnet) first drew a break inside it, held a place inside it unsure, or left out or held unsure one of its edges, if a confirm reader drew a break inside it, if its boundary moved, or if a question about it was sent on. A confirm reader's \"unsure\" alone doesn't put a passage on the list, and neither does a correction that only the coordinating session asked for.", ""]
for k in rest:
    r = BY[k]; last += ["### %s, Mark %s-%s, confidence %s" % (k, t(A(r)), t(B(r)), r["confidence"]), "", marks(k), ""] + ["%s: **%s**. %s" % (n_, RD[q][x]["verdict"], RD[q][x]["note"] or "(no note)") for q, n_ in (("F", "Fable reader"), ("S", "Sonnet reader")) for x in WAS.get(k, [k])] + (["Confirm reader: **%s**. %s" % (CR[k]["verdict"], CR[k]["note"] or "(no note)")] if k in CR else []) + [""]
last += ["## 2. The %d Greek words that the two editions parse differently" % len(w), "", "For each: does the boundary rest on it?", ""]
for i, x in enumerate(w, 1): last += ["%d. %s, in %s (%s): RP %s, %s; SBLGNT %s, %s. Differs in %s. Row sentences that name it: %s | Does the boundary rest on it? %s | %s" % (i, x["verse"], x["row"], x["row_span"], x["rp"]["word"], x["rp"]["parse"], x["sblgnt"]["word"], x["sblgnt"]["parse"], ", ".join(x["differs_in"]), json.dumps(x["row_sentences_naming_the_verse"], ensure_ascii=False), x["boundary_rests_on_it"], json.dumps({p: v for p, v in x.items() if p not in ("verse", "row", "row_span", "rp", "sblgnt", "differs_in", "row_sentences_naming_the_verse", "boundary_rests_on_it", "in_first_verse", "in_last_verse")}, ensure_ascii=False))]
last += ["", "## 3. The opening of DISPUTES_Mark.md, the page a visitor reads first", "", md, ""]; put("Q_last.md", "\n".join(last)); size = {f: len((out / f).read_text(encoding="utf-8")) for f in files}
base = {"book": "Mark", "rows_sha256": D["rows_sha256"], "disputes_sha256": sha(a.disputes), "greek_sha256": sha(a.greek), "words": len(w), "not_listed": rest}; cut = a.split or len(parts); lanes = [parts[:cut], parts[cut:]] if cut < len(parts) else [parts]
for i, pp in enumerate(lanes, 1):
    end = i == len(lanes); ff = [f for p in pp for f in p["files"]] + ["Q_marks.md"] + (["Q_last.md"] if end else []); d = {**base, "reader": "K%d" % i, "readers": len(lanes), "parts": pp, "last_part": end, "ids": [k for p in pp for k in p["ids"]], "sample": [k for p in pp for k in p["no_entry"]], "files": {f: files[f] for f in ff}, "characters": sum(size[f] for f in ff)}
    (out / ("todo_K%d.json" % i)).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("K%d" % i, "parts", len(pp), "decisions", len(d["ids"]), "sample", d["sample"], "characters", d["characters"])
print("decisions", len(todo), "not listed", len(rest), "marks", size["Q_marks.md"], "last", size["Q_last.md"])
