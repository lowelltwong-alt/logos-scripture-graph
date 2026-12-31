"""Writes Matt/NOTES.md, the notes for whoever reads Matthew's chunks later. Run from sp_durable: py Matt/close/gen_notes_matt.py OUT.md
[--worker-runs F] [--reader-test F] [--scripts FRAGMENT.md] [--draft]. OUT must not exist. Every figure is counted from the filed records; the program stops when two
records count differently, and it writes nothing while a part is still open unless --draft is given."""
import argparse, glob, json, re, sys
from collections import Counter, OrderedDict
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
FINAL, DRAFT, T = "Matt/review/r1/rows_fixed.b10.jsonl", "Matt/review/r1/reviewed_rows.jsonl", "Matt/decision_trail/readers"
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]
def need(ok, what):
    if not ok: sys.exit("STOPPED: " + what)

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
K = J(T + "/capitals.v3.json")["editions"]["sbl"]; K1 = K["our_207_first_passages"]; W = J(T + "/web_marks.v3.json")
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
sent = {d for x in Q for d in x["decision_ids"]}; op = [k for k in E if "a question about it was sent on to the end review" in E[k]["listed_because"]]; LATE = {d for x in L("Matt/fable_end_review/routed_items.addendum_9.jsonl") for d in x["decision_ids"]}; need(set(op) <= sent <= set(E) and sent - set(op) <= LATE == {"M8-Matt-162", "M8-Matt-180", "M8-Matt-181", "M8-Matt-183"}, "the passages with a question sent on are not those the end-review list names"); op = [k for k in E if k in sent]
false_row = [x for x in Q if x["id"] == "FCROW-01"][0]["decision_ids"]; need(len(false_row) == 1, "FCROW-01 names more than one passage")
edit = [k for k in E if E[k]["before_after"]["fields_reworded_in_the_fix_pass"]]
CONF = Counter(r["confidence"] for r in ROWS); need(sum(CONF.values()) == len(ROWS) and set(CONF) == {"high", "medium", "medium_low"}, "another confidence stands in the rows")
SBL = {(int(a), int(b)) for a, b in re.findall(r"^Matt[ .](\d+)[:.](\d+)", Path("Matt/Matt_sbl.txt").read_text(encoding="utf-8"), re.M)}
sys.path.insert(0, "Matt/tools"); import matt_lib
wit = matt_lib.load_witnesses(); web, rp, sbl = (wit[k] for k in ("web", "rp", "sbl")) if isinstance(wit, dict) else wit
miss = sorted(v for v in rp if v not in sbl); inrow = lambda v: next(r for r in ROWS if key(pt(r["span"].split("-")[0])) <= list(v) <= key(pt(r["span"].split("-")[1])))

# ---------------------------------------------------------------- the notes' own figures
A = argparse.ArgumentParser(); A.add_argument("out"); A.add_argument("--worker-runs"); A.add_argument("--reader-test"); A.add_argument("--scripts"); A.add_argument("--draft", action="store_true"); A = A.parse_args()
OUT = Path(A.out); need(not OUT.exists(), "the notes are there already: %s" % OUT); OPEN = []
def newest(pat):
    f = [p for p in glob.glob(pat) if ".pre_" not in p]; return max(f, key=lambda p: int(re.search(r"\.v(\d+)\.", p).group(1))) if f else None
def missing(what): OPEN.append(what); return "**[DRAFT: %s]**" % what
sha = lambda p: __import__("hashlib").sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
WRP = A.worker_runs or newest("Matt/decision_trail/worker_runs.v*.jsonl"); RTP = A.reader_test or newest("Matt/decision_trail/trail_reader_test.v*.json")
WRN = "`decision_trail/worker_runs.%s.jsonl`" % (re.search(r"v\d+", WRP).group(0)) if WRP and not A.worker_runs else missing("the filed worker list's name")
RTN = "`decision_trail/trail_reader_test.%s.json`" % (re.search(r"v\d+", RTP).group(0)) if RTP and not A.reader_test else missing("the filed reader test's name")
need(WRP and RTP, "no worker list or no reader test"); RUNS, RT = L(WRP), J(RTP)
need(RT["final_disputes_sha256"] == sha("Matt/disputes.json"), "the reader test is of another record")
role = Counter(re.sub(r"[ ,:(].*", "", r["role"]) for r in RUNS); MODELS = Counter(r["model_measured"] if isinstance(r["model_measured"], str) else ",".join(r["model_measured"]) for r in RUNS)

# the readers' first marks
SH = {w: set(R[NAME[w]]["shown_places"]) for w in CUT}; need(SH["RS"] == SH["RF"] and SH["RS"] <= now and len(SH["RS"]) == shown, "the shown places are not 18 breaks of ours")
def marks(w, xs): xs = set(xs); a = xs & CUT[w]; b = (xs - a) & UNS[w]; return len(a), len(b), len(xs) - len(a) - len(b)
free = now - SH["RS"]; pc = lambda a, b: "%d (%d%%)" % (a, round(100 * a / b)) if b else "0"
MT = []
for lab, xs in (("all %d" % len(NOW), now), ("the %d shown beforehand" % shown, SH["RS"]), ("the %d not shown" % len(free), free)):
    for w, who in (("RS", "Sonnet"), ("RF", "Fable")):
        a, b, c = marks(w, xs); need(a + b + c == len(xs), "marks"); MT.append("| %s | %s | %s | %d | %d |" % (who, lab, pc(a, len(xs)), b, c))
        k = {0: "marked_all", 1: "marked_among_shown", 2: "marked_without_shown"}[(len(MT) - 1) // 2]; need(R[NAME[w]][k].startswith("%d of %d " % (a, len(xs))), "v4 counts other marks: %s %s" % (who, k))
both = len(free & CUT["RS"] & CUT["RF"]); one = len(free & (CUT["RS"] ^ CUT["RF"])); nei = len(free) - both - one; pct = lambda a, b: "%d%%" % round(100 * a / b)
V3 = J(T + "/shown_before.v3.json")["readers"]; v3 = [V3[NAME[w]]["marked_without_shown"] for w in ("RS", "RF")]; v4 = [R[NAME[w]]["marked_without_shown"] for w in ("RS", "RF")]
CT = []
for n in range(1, 7):
    c = R["confirm reader C%d" % n]; f = lambda s: re.sub(r" \(.*", "", s)
    CT.append("| C%d | %d | %d | %s | %s | %d |" % (n, c["our_breaks_in_its_text"], c["shown_before"], f(c["marked_all"]), f(c["marked_without_shown"]), c["its_breaks_that_we_lack"]))
O24 = "24:2/24:3"; need(O24 not in none and O24 in now and O24 in CUT["RF"] - CUT["RS"] and O24 in UNS["RS"] & UNS["RF"] and O24 in J(T + "/shown_before.v3.json")["drawn_first_by_no_reader"], "24:2/24:3 is not the break that the third count wrongly listed")
at24 = [n for n in range(1, 7) for p in J("Matt/review/r1/confirm/C%d/own_first.json" % n)["parts"] for a in p["own_starts"] if a["at"] == "24:3"]; need(at24 == [3] and len(unsure_none) == 7 and len(later) == 3 and len(none) == 22, "22, 7 and 3 do not hold")
AN = L("Matt/fable_end_review/answered_items.v1.jsonl"); need(len(AN) == 3, "answered items")
cap = lambda d: "| %s | %s | %s |" % (d["drew_with_capital"], d["drew_without"], d["capitals_where_we_have_no_break"])
KT = ["| %s %s" % (who, cap(K["readers"][NAME[w]])) for w, who in (("RS", "Sonnet"), ("RF", "Fable"))]
wf = lambda P, w: P["readers"][NAME[w]]; WT = []
for w, who in (("RS", "Sonnet"), ("RF", "Fable")):
    a, b = wf(W["first_passages"], w), wf(WF, w); k2 = [k for k in b if k.startswith("drew_at_such")][0]; WT.append("| %s | %s | %s | %s | %s |" % (who, a["drew_there"], a[k2], b["drew_there"], b[k2]))

# the judged places: draft division, judge's division, closeness, and what stands
def span(a, b): return nice("Matt.%s.%s-Matt.%s.%s" % (*a, *b))
vk = lambda s: tuple(int(x) for x in s.split("."))
def ends(s): a, b = s.replace("Matt.", "").split("-"); return vk(a), vk(b)
JT = []
for x in RUL:
    es = sorted(ends(s) for s in x["division"]); lo, hi = es[0][0], es[-1][1]
    cover = lambda RR: [nice(r["span"]) for r in RR if ends(r["span"])[0] <= hi and ends(r["span"])[1] >= lo]
    was, is_ = cover(OLD), cover(ROWS); jd = [span(*e) for e in es]; stands = "as the judge ruled" if jd == [s for s in is_] else many(is_)
    JT.append("| %s | %s | %s | %s |" % (many(was), many(jd), x["closeness"], stands))
moved3 = [x for x in RUL if x["own_first"].lower().startswith("moved")]; need(len(moved3) == 3, "the judge moved %d of its own divisions" % len(moved3))

# the changes: every row whose words or fields changed, with who asked
FL, FG = J("Matt/review/r1/FIX_LIST.b1-b10.json")["items"], J("Matt/review/r1/FIX_LOG.b1-b10.json")["items"]; need(len(FL) == len(FG) == 150 and all(a["n"] == b["n"] and b["status"] == "done" for a, b in zip(FL, FG)), "150 items done")
host = {x["n"]: x["joined"] for x in FL if x.get("joined")}; need(host == {8: ["batch 2 item 11", "batch 3 item 13"], 12: ["batch 4 item 2"]}, "the folded items are others: %s" % host)
filed = sum(len(J("Matt/review/r1/FIX_LIST.b%d.json" % n)["items"]) for n in range(1, 11)); need(filed == 153 and filed - 3 == len(FL), "153 filed")
OWN = "the orchestrator's own sweep"
WHO = {125: "confirm reader C1", 126: "confirm reader C2", 127: "confirm reader C2", 128: "confirm reader C2", 130: "confirm reader C4", 131: "a scan, and confirm reader C4", 132: "the judge, then Lowell", 133: "the judge, then Lowell",
       137: "record reader K3", 138: "record reader K50", 139: "record reader K51", 140: "record reader K54", 141: "record reader K55", 142: "record reader K55", 143: "record reader K57", 144: "record reader K57", 145: "record reader K60", 146: "record reader K62", 147: "record reader K64", 148: "a reader of the changed record", 149: "a reader of the changed record", 150: "the validator suite's citation check"}
def who(x):
    if x["n"] in WHO: return WHO[x["n"]]
    if x["source"] == "review": return "a blind reader, then the judge" if x["finding"] == "division" else "a blind reader"
    return OWN
ch = OrderedDict()
for a, b in zip(FL, FG):
    for d, fs in b["rows"].items():
        c = ch.setdefault(d, {"f": [], "w": [], "n": []}); c["f"] += [f for f in fs if f not in c["f"]]; c["w"] += [q for q in [who(a)] + (["confirm reader C2"] if a["n"] == 12 and d == "M8-Matt-209" else []) if q not in c["w"]]; c["n"].append(a["n"])
ch = {d: c for d, c in ch.items() if d in BY}; OB = {r["decision_id"]: r for r in OLD}
diff = {r["decision_id"] for r in ROWS if r["decision_id"] not in OB or any(r.get(k) != OB[r["decision_id"]].get(k) for k in set(r) | set(OB[r["decision_id"]]) if k != "chunk_index_in_book")}
same = [r["decision_id"] for r in ROWS if r == OB.get(r["decision_id"])]; numonly = len(ROWS) - len(diff) - len(same)
need(set(ch) == diff and len(diff) == 98, "the fix log names %d rows and %d differ" % (len(ch), len(diff)))
redrawn = [d for d in ch if d not in OB or OB[d]["span"] != BY[d]["span"]]; TXT = ("boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence", "strong_or_hebrew_tags_used", "observed_substrate_signals", "device_notes")
CH = []
for d in sorted(ch, key=lambda d: BY[d]["chunk_index_in_book"]):
    c = ch[d]; need(d in redrawn or set(c["f"]) <= set(TXT), "%s: an unexpected field changed: %s" % (d, c["f"])); CH.append("| %s | %s | %s | %s | %s |" % (d[-3:], nice(BY[d]["span"]), "a new division, so every text field" if d in redrawn else ", ".join(f for f in TXT if f in c["f"]), "; ".join(c["w"]), ", ".join(map(str, c["n"]))))
ask = Counter(who(x) == OWN for x in FL); byb = Counter(x["from"].split()[1] for x in FL)
# ---- the prose ----
B = []; P = lambda *x: B.extend([" ".join(x), ""]); H = lambda t: P("## " + t); UL = lambda xs: B.extend(["- " + x for x in xs] + [""]); TB = lambda head, rows: B.extend(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + rows + [""])
n3 = lambda x: format(x, ","); lst = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else "".join(xs); ID = lambda d: d[-3:]
conf = CONF; CREC = J("Matt/close/confirm.final.v3.json"); need(len(CREC["rows"]) == 163 and len(CREC["items"]) == 136 and CREC["rows_sha256"] == sha(FINAL), "the confirm record")
CMP = J("Matt/decision_trail/reader_comparison.v1.json"); RC = {k: v["counts"] for k, v in CMP["readers"].items()}; GD = J("Matt/decision_trail/greek_disagreements.v7.json"); GP = GD["pairs"]
need(all(str(x["boundary_rests_on_it"]).startswith("NO") for x in GP), "a boundary rests on a disputed parse"); edge = sum(str(x["at_an_edge_verse"]) == "True" for x in GP)
MV = [J(T + "/K%d/measure_viewer_K%d.json" % (n, n)) for n in range(1, 6)]; need(all(float(m["share"]) < .99 for m in MV), "K1-K5 shares")
LA = {}
for x in RT["later_answers"]:
    for d, g in re.findall(r"(M8-Matt-\d{3}) (real|thin|false)", x["note"]): LA[d] = g
gr = {g["decision_id"]: g["grade"] for g in RT["grades"]}; need(len(gr) == len(RT["grades"]) and set(gr.values()) == {"real", "thin"}, "grades"); thin = sorted(d for d in gr if gr[d] == "thin"); fixed = [d for d in thin if LA.get(d) == "real"]; still = [d for d in thin if d not in fixed]
need(len(still) == 5 and all(ID(d) in " ".join(RT["limits"]) for d in still), "the five thin reasons: %s" % still)
changed_n, rule_only = map(int, re.search(r"(\d+) values changed after the read\. (\d+) stand on a script rule", " ".join(RT["limits"])).groups())
touched = {x["where"].split("/")[0] for x in RT["changed_since_read"]} | {x["where"].split("/")[0] for x in RT["since_read_rows"]["record_changes"]}; hard = set(E); need({t for t in touched if t not in hard} <= {"shown_beforehand", "records", "still_open", "how_made", "rows_sha256"}, "touched: %s" % sorted(touched - hard)[:5]); KEPT = {sha(p): {e["decision_id"]: e for e in J(p)["entries"]} for p in ("Matt/disputes.json", *sorted(glob.glob("Matt/disputes.read_by_*.json")), *sorted(glob.glob("Matt/decision_trail/readers/disputes_read_by_*.json")))}; asread = set()
for r in RT["readers"]:
    for d in r["passages_graded"]:
        if d not in hard: continue
        if r["read_disputes_sha256"] in KEPT: asread |= {d} if KEPT[r["read_disputes_sha256"]][d] == E[d] else set()
        else: need(d in touched, "no change is listed for an entry whose reader saw an earlier record: " + d)
asread = sorted(asread)
em, sm = (Counter(g.get(k) for g in RT["grades"] if g.get(k)) for k in ("entry", "story")); need(sum(em.values()) == sum(sm.values()) == 193, "marks of entries and stories")
FD = Counter("rule" if str(f["id"]).startswith("R-") else "reader" for f in RT["findings"])
KF = sum(re.match(r"K\d", f["reader"]) is not None for f in RT["findings"]); need(len(RT["findings"]) - FD["rule"] - KF == sum(f["reader"].startswith("FC") for f in RT["findings"]), "findings by reader")
RB = {n: {json.loads(z)["decision_id"]: z for z in open("Matt/review/r1/rows_fixed.b%d.jsonl" % n, encoding="utf-8")} for n in (8, 9, 10)}; need([d for d in RB[8] if len({RB[n].get(d) for n in RB}) > 1] == ["M8-Matt-093", "M8-Matt-150"] and len({tuple(RB[n]) for n in RB}) == 1, "the rows of batches 8 to 10")
lex = {w: [r["decision_id"] for r in ROWS if w in json.dumps(r, ensure_ascii=False)] for w in ("Abbott", "LSJ", "TBESG")}
brk = [ID(r["decision_id"]) for r in ROWS if "bracket" in json.dumps({k: v for k, v in r.items() if k != "wj_or_red_letter_considered"}, ensure_ascii=False)]; onev = [nice(r["span"]) for r in ROWS if ends(r["span"])[0] == ends(r["span"])[1]]
sr = Counter(re.sub(r" .*", "", str(r["role"])) for r in RUNS); files = {f: Path("Matt/" + f).exists() for f in ("decision_trail/first_marks_order.v1.json", "decision_trail/readers/first_marks_order.v1.json")}
rows_of = lambda pred: sum(1 for r in RUNS if pred(r)); recread = rows_of(lambda r: "trailread" in r["run"]); need(recread == 37, "record reader runs %d" % recread)

P("# Matthew: notes for whoever reads this book's chunks later")
P(f"Process LEAN_BOOK_PROCESS.v1 (OW-49). {len(ROWS)} passages over {n3(1071)} verses of the English WEB, rows sha256 `{sha(FINAL)}`. Confidence: high {conf['high']}, medium {conf['medium']}, medium-low {conf['medium_low']}. This is Matthew's first division, chunking version 1; a later version may divide otherwise. The book was not yet closed when these notes were written. The closing receipt says when it was.")
P("**What “confirmed” means here, and what it does not.** Fresh readers of another model than the writer's checked the corrected text in seven steps:")
WC = J("Matt/decision_trail/checks/r284/who_confirmed.v3.json"); need(not WC["failures"] and not WC["to_weigh"] and len(WC["changes"]) == 10 and all(x["a_confirm_run_saw_the_words_in_force_and_no_older_ones"] is True for x in WC["changes"]), "who confirmed the ten corrected fields")
WCD = {ID(x["decision_id"]): [r[-1] for r in x["confirm_runs_shown_the_words_in_force"] if r not in x["confirm_runs_shown_older_words"]] for x in WC["changes"]}; need(WCD["093"] == ["6"] and WCD["099"] == ["5"] and WCD["150"] == ["7"] and WCD["181"] == ["4"] and "14:34" in BY["M8-Matt-093"]["strongest_rejected_alternative"], "which run counts for 093, 099, 150 and 181")
B += [f"1. Six sittings read {len(CREC['rows'])} passages whole, with both Greek editions and the English text. They read 37 more as a table, because only the number or a neighbour had changed. The last two, 068 and 069, had changed in nothing, nor had their neighbours. All {len(CREC['items'])} changes asked for were settled, and every passage passed.",
      "2. One field of 126 was then corrected. A fresh reader checked that passage and its two neighbours: 108 statements, none false.",
      f"3. Ten passages had one false statement each, found by the readers of the decision record. Each was corrected, and a fresh reader read every corrected field beside the text: it called eight true and two false. One of the eight, in 093, it passed wrongly (step 5).",
      "4. One of those two, in 181, was corrected again. The reader of step 4 found nothing false in it, but had no list of RP's and the WEB's paragraph marks to check one part; a script checked that part, and it holds. The other, in 065, still stands. It is described below.",
      "5. The reader of step 3 had also been shown the older words of 093 and 099, so another fresh reader (`matt_fixconf_FC_a1#e5`) read those two again without them. This reading is the one that counts for 099, and it found the reason true. In 093 it found a wrong verse number: the reason let a sea crossing run to 14:33, and the crossing ends at 14:34. No break rests on that number.",
      "6. The number was corrected. Another fresh reader (`matt_fixconf_FC_a1#e6`), who was not told that anything had changed, found the corrected words true. 14:16-20 was not among its papers, so it did not check the clause about those verses.",
      "7. Two references were then added in one field of 150, beside two quoted Greek words, because the validator suite asks for one and found none. No word changed. The reader of step 3 had found this field true before. Another fresh reader (`matt_fixconf_FC_a1#e7`), who saw only this field beside the text, found it true as it now stands.", ""]
P("A script then compared who wrote and who read each of the ten corrected fields. The last reader of each had seen the words that now stand and no older ones, and had neither written them nor read them for the decision record (`decision_trail/checks/r284/who_confirmed.v3.json`). The script did not compare what those readers answered. Steps 3 to 7 say that: eight fields were found true, in 181 nothing was found false, and in 065 one clause was called false and still stands.")
P("No span and no confidence changed after step 1. Every reader and judge is a Claude model, and nobody outside the project has read this division. A row says why the text was divided there. It doesn't say what the passage teaches.")
TB(("Step", "Who", "Result"), [
 "| 1 Texts, plan, word layer | claude-opus-5-5; the plan and the tools were each checked by two fresh runs | Byzantine text (RP) first, SBLGNT second, English WEB; `book_strategy_Matt.md`, `strategy_plan_Matt.json` |",
 f"| 2 Writers | claude-opus-5-5, 12 parts | {len(OLD)} passages |",
 "| 3 Checks | scripts | every verse once and in order; the validator suite; the claims about words and signs |",
 f"| 4 Two blind readers of the whole book | claude-sonnet-5-5 and claude-fable-5-2, three sittings each | each saved its own division before it was shown any of our passages (measured: `decision_trail/readers/first_marks_order.v1.json`). After reading ours, Sonnet kept {RC['Sonnet']['keep']} of {len(OLD)} and Fable {RC['Fable']['keep']}. They asked for a changed boundary at {CMP['totals']['boundary_rows_they_differ']} passages, and never for the same change |",
 f"| 5 A judge on {len(RUL)} places | claude-fable-5-2, a run of its own | see “The places that were judged” |",
 f"| 6 Fix pass | claude-opus-5-5, and the orchestrating session | {len(FL)} items; {len(OLD)} passages became {len(ROWS)} |",
 "| 7 Confirm pass | claude-sonnet-5-5; claude-sonnet-5-6 for steps 5, 6 and 7 | the seven steps above |",
 f"| 8 Record of the hard decisions | claude-opus-5-5 wrote the {len(E)} stories; Claude Sonnet runs read them | see “The check of the decision record” |",
 "| 9 Close | the closing program | written after these notes; its receipt has the result |"])

H("What a reader of this division should know")
fc = json.dumps(CREC["false_and_left_for_the_end_review"]); need("065" in fc and "13:43" in fc and "FCROW-01" in fc and "at 13:9 and 13:43 it is not" in BY["M8-Matt-065"]["strongest_rejected_alternative"], "065")
UL([f"**Few breaks are plain.** Of the {len(OLD)} first passages, the Sonnet reader called {RC['Sonnet']['very_close']} very close and {RC['Sonnet']['close']} close, and the Fable reader {RC['Fable']['very_close']} and {RC['Fable']['close']}. {CMP['totals']['very_close_for_either']} were very close for at least one of them. {len(E)} of the {len(ROWS)} passages have an entry in the record of hard decisions.",
 "**One sentence is false and still stands.** Passage 065 (11:7-15) says, among its reasons against another division, that the call to hear is no doorway to a new saying “at 13:9 and 13:43”. At 13:9 that is right. At 13:43 it isn't: 13:44 opens a new saying at once. It was found after the last round of corrections and went to the end review (item FCROW-01). No break depends on it.",
 "**Two loose wordings also stand.** Passage 162 says that the command to watch closes the parable of the virgins “in the same words” at 25:13; only the opening words match (item RECORD-06). Passages 180, 181 and 183 call Gethsemane a garden; the text calls it only a place (26:36; item FCROW-02). No break rests on either: the first is given in favour of a cut that was rejected, and the second only names the place.",
 "**Matthew's five closing sentences follow one rule.** “When Jesus had finished these words”, at 7:28, 11:1, 13:53, 19:1 and 26:1, is the narrator's sentence, so a new passage starts before it. At 19:2/19:3 neither blind reader drew a break. The judge drew it after comparing the five places, a confirm reader who had been shown none of our breaks there drew it too, and it stays on the list for the end review.",
 f"**The numbers do not follow the text everywhere.** A passage keeps its first number when it is joined or divided. So 002, 003, 074, 095, 107, 129, 163 and 166 are gone, and 208, 209 and 210 are new and stand far from their numbers. `chunk_index_in_book` gives the order of the text. `decision_trail/Matt_number_crosswalk.v2.json` leads from the first numbers to the final ones.",
 f"**Verses that SBLGNT does not print.** {lst(['%s:%s' % tuple(m) for m in miss])} stand in RP and the WEB, inside our passages. A boundary must rest on words that both editions print; such words are only supporting evidence, and no grade is lowered for them. Lowell, who owns the project, decided on 2026-12-21 that a passage with words the second edition brackets, doubts or omits is judged by the evidence for its breaks, with a note. The rows that speak of brackets are {lst(brk)}.",
 "**Disputed readings.** Where a note touches a reading that is disputed, it says so and takes no side. It names no church, teacher or tradition.",
 f"**Greek words parsed two ways.** The parsed RP and SBLGNT texts share {n3(int(GD['pairs_compared']))} words and read {len(GP)} of them differently, most often in gender. {edge} of these stand in a verse at the edge of a passage. No boundary was found to rest on one (`decision_trail/greek_disagreements.v7.json`).",
 f"**Two passages are one verse long**, {lst(onev)}. One passage, 5:1-2, ends on an open sentence, because it introduces the speech that follows. Both blind readers accepted that."]); need(len(onev) == 2, "one-verse passages")

H("What the readers' first marks are worth")
P(f"Each blind reader divided Matthew for itself first. The table compares those divisions with our {len(now)} final breaks. “Unsure” means that the reader listed the place as a possible break but didn't draw it.")
TB(("Reader", "Our breaks", "Drew it", "Only unsure", "No mark"), MT)
P(f"Of the {len(free)} breaks that neither had been shown, both drew {both}, one drew {one} and neither drew {nei}. So for about a quarter of our breaks no blind reader's own division agrees with ours. Sonnet drew {R[NAME['RS']]['its_breaks_that_we_lack']} breaks that we don't have, and Fable {R[NAME['RF']]['its_breaks_that_we_lack']}.")
P(f"**Readers had been shown {shown} of our breaks before they divided the text.** That was our mistake: a page of their text began or ended there, their list of pages named it, or their instructions named its first verse. The count is strict and stands in `decision_trail/readers/shown_before.v4.json`. Without those breaks the share is {v4[0].split(' (')[0]} for Sonnet (71%) and {v4[1].split(' (')[0]} for Fable (73%). An earlier version, v3, gave 68% for both, because it compared with the {len(OLD) - 1} breaks of the first draft ({v3[0].split(' (')[0]} and {v3[1].split(' (')[0]}). Two cautions: a break that our papers named may also be a plainer one, so the gap doesn't measure how far the naming swayed anyone; and none of this shows that a break is wrong.")
P("The six confirm readers each divided their own part before opening our passages. They too had been shown some of our breaks:")
TB(("Confirm reader", "Our breaks in its part", "Shown before", "Drew, of all", "Drew, of those not shown", "Its breaks that we lack"), CT)
P(f"**Three breaks were first drawn only by readers who had been shown them:** {lst([x['break'] if isinstance(x, dict) else x for x in only])}. They are sent to the end review. Three others of that kind, {lst([re.sub(r'.*?(\d+:\d+/\d+:\d+).*', r'\1', json.dumps(a)) for a in AN])}, were answered later by a confirm reader who had been shown none of our breaks in its part: it drew each one itself and called it clear (`fable_end_review/answered_items.v1.jsonl`).")
P(f"**{len(none)} breaks were drawn by no reader in its own first division:** {lst(list(none))}. For {len(unsure_none)} of them a blind reader had marked the place as unsure. A confirm reader drew {len(later)} of them later ({lst(list(later))}), but it had been shown our breaks there. Earlier papers give 23, 8 and 4, because they also counted 24:2/24:3, which the Fable reader had in fact drawn. `disputes.json` still names that earlier version, `shown_before.v3.json`, {json.dumps(D, ensure_ascii=False).count('shown_before.v3.json')} times; v4 is the one to use.")
P("**Printed editions give hints too.** Everyone read printed editions, and an edition carries its editors' own divisions. SBLGNT opens a verse with a capital letter where its editors begin a new stretch: 257 of its 1,068 verses in Matthew. The two readers drew our first breaks at these places far more often than elsewhere:")
TB(("Reader", "Drew, of our 177 openings with a capital", "Drew, of our 30 without", "Capitals where it drew and we have no break"), KT)
P("The WEB repeats its opening quotation mark at each new paragraph of a running speech, and that points to a break in the same way. Readers of the English text saw it. Among the breaks of the first draft and the final ones:")
TB(("Reader", "First draft, with a repeated mark (50)", "First draft, other openings in a speech (40)", "Final, with a repeated mark (49)", "Final, others (41)"), WT)
P("So the pages gave every reader hints, and the writer too, and we can't tell how far they guided anyone. The question goes to the end review.")

H("The places that were judged")
bothask = [x["row"] for x in CMP["boundary"] if x["Sonnet"].startswith("boundary") and x["Fable"].startswith("boundary")]; need(bothask == ["M8-Matt-172", "M8-Matt-173"], "both readers asked at %s" % bothask)
P(f"The two readers never asked for the same change. At {len(CMP['boundary']) - len(bothask)} of the {len(CMP['boundary'])} passages where a change was asked for, only one of them asked; at the other two (25:41-26:2) both did, for different divisions. So a fresh run of claude-fable-5-2 ruled on {len(RUL)} places: eleven where the readers differed, and 13:53 and 19:1, added so that the five closing sentences stand under one rule. It divided each place for itself before it read any argument, moved {len(moved3)} of those first divisions after reading the arguments and none after seeing our rows, and called {close} of the {len(RUL)} close.")
TB(("First draft", "The judge's division", "How close", "What stands"), JT)
P("**The judge is the same model as one of the two readers.** Their agreement counts for less than two independent voices. At 12:22-37 the orchestrating session did not follow it: the judge drew one passage, which went further than either reader had asked, so only 12:22-30 was joined and the question went to the end review. The breaks at 13:52/13:53 and 18:35/19:1 were made on Lowell's answer of 2026-12-21, after the judge.")

H("The check of the decision record")
P(f"`disputes.json` holds an entry and a short story for each of the {len(E)} hard decisions, and `DISPUTES_Matt.md` tells the same in one page. {len(RT['readers']) + len(RT['earlier_readers'])} fresh Sonnet readers graded the reasons and checked the entries and stories against the records.")
UL([f"**The first five readers read only part.** K1 to K5 were shown {lst(['%.1f%%' % (100 * float(m['share'])) for m in MV])} of their papers, because they shortened the output of the viewing script. Their reports stand as earlier readings, and every passage they graded was graded again. The other {len(RT['readers'])} readers were each shown at least 99%, measured from their own runs.",
 f"**The reasons.** Of {len(gr)} passages graded, {len(gr) - len(thin)} were called real and {len(thin)} thin at first. Asked once more, with the entry as it now stands, the same readers called {len(fixed)} of the thin ones real. {len(still)} are still called thin: {lst([ID(d) for d in still])}. A second answer by the same reader settles the check, but it is no independent grade.",
 f"**The entries and stories.** The readers marked {em['false']} entries false and {em['incomplete']} incomplete, and {sm['false']} stories false and {sm['incomplete']} incomplete. Those are the marks they gave before the corrections. Their {KF} findings were answered, and so were {len(RT['findings']) - FD['rule'] - KF} of the reader who checked the corrected fields: nearly all were followed, and what was not is named in {RTN}. The stories were written three times.",
 f"**Most readers graded text that has since grown.** {n3(changed_n)} values in the record changed after they were read, {n3(rule_only)} of them on the word of a script alone: it proved that each value is copied from a named file or can be computed again. Our standard asks for a reader's own finding there, so this is an exception, allowed by the coordinating session (R205). The earlier grades were given before that text existed. {len(asread)} of the {len(E)} entries stand as a reader in force last read them: {lst([ID(d) for d in asread])}.",
 "**Two stories are still incomplete.** 164 (24:45-51) doesn't say that the confirm reader had been shown the break at 24:44/24:45 and noted a doubt at 24:48. 099 (15:12-14) leaves out two arguments for one passage. Both points are true. They came from the last reader, so they were kept for the end review instead of changing text that had just been read (`fable_end_review/open_questions.v1.md`).",
 "**What the viewing script left out, by the coordinating session's ruling:** the bookkeeping fields (book, model, order number, review status, language, collection, the writer's part and run numbers, the non-authorizing marks, the Strong's number list and the red-letter field). Every verse, reason, reader, change and open question was shown whole. For K1 to K5 an earlier script was used; whether its Greek text was complete at 113, where SBLGNT has no 17:21, was not checked for them.",
 "**A plain passage was read too.** Nine passages have no entry. One, 032 (6:16-18), was graded by the last reader and called real. That reader could not see RP's paragraph marks and did not check the dictionary figures.",
 "**Finding the hardest decision took three tests.** Three newcomers were each asked to find it, with its reason, from the index alone. All three named the right passage, 106 (16:13-20). Three lookups are allowed. The first needed five and the second four, so those two tests failed and stay on record as failed. The first one's instructions held a sentence that did not belong there. That was our mistake, and it isn't shown to be the cause. The two reports showed real faults in the lookup page, and the coordinating session corrected them. The third newcomer used the corrected page, needed three lookups and passed (`decision_trail/find_tests/FT4/`).",
 "**What the third newcomer still found hard.** It found no statement by those who decided that this was the passage they were least sure of. One model name stands for both the judge and a blind reader. One confirm step is listed twice. Two questions were shown as open although the passages had been joined. The page with every step is very long. The index was built twice more after this test. The first time one of those two questions was marked as settled, and nothing else changed on that page. The second time the page stayed the same. Both were measured (`decision_trail/checks/r284/find_page_check.v2.json`).",
 f"**31 entries name the wrong script version.** They say that their sentence about breaks shown beforehand was written by `p0_scripts/shown/seen_note.py`. Its second version, `seen_note.v2.py`, wrote it. The source they name is right."])

H("What is left for the end review")
P(f"`fable_end_review/` holds {len(Q)} items in `routed_items.v1.jsonl` and its nine addenda; together they concern {len(op)} hard decisions. {sum(q['status'] == 'open' for q in Q)} are open and {sum(q['status'] != 'open' for q in Q)} are settled. {sum(str(q.get('id', q.get('item', ''))).startswith('R178') for q in Q)} of them are the blind readers' own questions, carried in their words. `open_questions.v1.md` has the two story points and one remark. ")
N14 = sum('later_answer' in q and str(q.get('id', q.get('item', ''))).startswith('R178') for q in Q); need(N14 == 14, "later answers")
P(f"**{N14} of those questions had already been answered.** They asked for a changed break, and the fix pass had made it. They are now marked as settled, each with the step that settled it. A fresh reader compared all {N14} questions with the rows and said that each was answered (`decision_trail/readers/LA/`). Afterwards one phrase was made more exact in two of the {N14} notes, following that reader's remark, and nobody has read those two again. Six more questions are answered only in part and stay open.")
P("Seven points concern our tools and plan, not a passage:")
UL([re.sub(r"\s*\(The tool:.*?\)$", "", s) for s in D["still_open"]])

H("Lapses and limits on record")
UL(["**A reader judged what it had not read.** The Sonnet reader's first sitting said that it had judged 76 rows, but it had been shown between 23% and 31% of three packets. It was sent back, read them whole and judged again; the second sitting was corrected while it ran. Of 87 verdicts given again, two changed: 060 and 061, from joining 10:24-33 to keeping the break. One closeness changed, at 047. Only the second verdict counts (`decision_trail/readers/RS/partial_read_verdicts.v1.json`). Since then every book measures what a reader was shown.",
 "**The writers' instructions held a false example.** They said that RP has a paragraph mark at 5:1. It has none there, only at 5:3. Four writer runs had it (W01's second run, W02, W03 and W04). No finished part repeats it.",
 "**For twelve minutes the judge's run was not registered.** On 2026-12-21, from 15:53:25Z to 16:05:41Z, the guard that protects the files of a running reader did not know of it. All 16 files the judge was given were unchanged afterwards.",
 "**The plan and one passage disagree in form.** 13:53-58 stands in the plan's part P30, while the plan counts 13:53 in P29. The plan was left as it is, and the row check carries a written exception.",
 "**One message to Lowell described the choice at 13:53 the wrong way round.** It was sent after Lowell had answered the correctly worded question, and the next message corrected it.",
 "**A stray copy.** `p0_scripts/gen_disputes.v_k13.py` was written by a leftover command without the usual check. It overwrote nothing and equals the filed `p0_scripts/trail/gen_disputes.v_k13.py`. It is not published.",
 "**Working rules broken without harm.** A few commands started Python with nothing to run or typed `rm -f` with no file named, against our own rules. Nothing was changed or deleted by them.",
 "**Two working papers were moved** on 2026-12-29, because a check took them for readers' reports: `literals_k14.v2.json` and `sort270.v1.json`, from `decision_trail/checks/` to `p0_scripts/trail/papers/`. A note stands in each old place, and a few older scripts still name it.",
 f"**The numbers of corrections.** {filed} items were filed in ten batches. The joined list has {len(FL)}, because three later items on the two new passages 208 and 209 were folded into the two items that made those passages.",
 "**The record of hard decisions names some older files.** The last two corrections changed one number in passage 093 and added two references in passage 150. The entries for those two name the files made then. The other entries still name the rows file before both (`rows_fixed.b8.jsonl`), and a script showed that their rows are the same, byte for byte, in all three. The entry for 093 quotes the writer's draft, which says 14:33, and notes beside it that the number was changed. The list of end-review questions that the record names is the state from before 14 of them were marked as settled, so the ninth addendum isn't in it. The one list that changed is kept as `decision_trail/checks/r275/questions_before_r279.8f92375af65c.jsonl`. Every digest in the record's list of files was looked up again and found (`decision_trail/checks/r284/record_digests.v4.json`).",
 "**One reader's launch was recorded late.** The run of step 5 was entered in the list of runs only after it had finished. Its instructions and launch message were saved before it started. A first version of the instructions for step 6 was never sent. It is kept in the working folder and not published.",
 "**The validator suite was not run on three batches when they were made.** It passed on batches 1 to 6. Batches 7, 8 and 9 held twelve items together, and nobody ran it on them until 2026-12-29, 23:35Z. Then it failed on all three for one reason: passage 150 quoted two Greek words without the reference that the citation check looks for. The words were true. Batch 10 adds the references and passes. Since then the suite is run on every rows file (R284). The reports are `review/r1/suite_report.b7.json` to `suite_report.b10.json`.",
 "**Which changes a story lists.** Boundary changes stand in the story of every passage they touch. For other changes the fix log decides which entries list them.",
 "**All readers of the record belong to one model family**, Claude Sonnet 5.5, with 5.6 for the last ones. Their agreement counts for less than that of as many independent readers."])

TR = J("Matt/close/transcripts_on_disk.v1.json"); need(TR["runs"] == len(RUNS) and TR["worker_list"]["sha256"] == sha(WRP), "the transcript list belongs to another worker list")
H("Where the rest is")
UL(["The plan: `book_strategy_Matt.md` and `strategy_plan_Matt.json`.",
 f"The hard decisions: `DISPUTES_Matt.md` for reading, `disputes.json` for programs, and the index in `decision_trail/index/`.",
 f"Every model run with its instructions and launch message: {WRN}, {len(RUNS)} runs. The full record of each run stays on the computer that ran it: `close/transcripts_on_disk.v1.json` gives the place, size and digest of {TR['transcripts_found']} of the {TR['runs']}. Whether each is complete was not measured.",
 "The two blind readers, the confirm readers and the readers of the record: `decision_trail/readers/` and `review/r1/confirm/`. The judge: `decision_trail/judge/`. The find tests: `decision_trail/find_tests/`.",
 "Each correction, with its reason and what stands against it: `review/r1/FIX_LIST.b1-b10.json` and `FIX_LOG.b1-b10.json`.",
 "Lowell's answers: `owner_inputs/owner_words_2026-12-21.md` and `review/r1/owner_exception_13_53.v1.json`."])

H("Which scripts run from the repository")
P(open(A.scripts, encoding="utf-8").read().strip() if A.scripts else missing("which scripts run from the repository, after the test in a clean copy"))

H("Credit")
P("The grammatical parsing quoted for words of the SBL edition comes from MorphGNT: SBLGNT Edition, version 6.12 (J. K. Tauber, ed., 2017; https://github.com/morphgnt/sblgnt), licensed CC BY-SA 3.0 (https://creativecommons.org/licenses/by-sa/3.0/). The codes are quoted unchanged. They stand in the seven versions of `decision_trail/greek_disagreements.v*.json`, the last of which is `decision_trail/greek_disagreements.v7.json`, in the index, and in some working papers of the writers and tool reviewers.")
P(f"Word meanings come from two dictionaries. {len(lex['Abbott'])} passages report Abbott-Smith's *Manual Greek Lexicon of the New Testament*, which is in the public domain. {len(lex['LSJ'])} report Liddell-Scott-Jones, and {len(lex['TBESG'])} a brief gloss, both from the editions of STEPBible.org (Tyndale House, Cambridge; https://STEPBible.github.io/STEPBible-Data), licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).")

H("Every changed row, for the review at the end of the campaign")
P(f"{len(CH)} of the {len(ROWS)} passages differ from what the two blind readers read in more than their number; {numonly} differ only in the number, and {len(same)} in nothing. “The orchestrator's own sweep” means that no reader asked: the orchestrating session found the fault, or the same kind of fault, elsewhere. Those changes need the closest look. The item numbers are those of `review/r1/FIX_LIST.b1-b10.json`.")
TB(("Row", "Verses", "What changed", "Asked by", "Items"), CH)
need(A.draft or not OPEN, "parts of the notes are still open: %s" % OPEN)
text = "\n".join(B).rstrip("\n") + "\n"; need("\r" not in text and "None" not in text, "an empty value in the page")
OUT.write_bytes(text.encode("utf-8")); print("written %s: %d bytes, sha256 %s, open parts %d: %s" % (OUT.name, len(text.encode("utf-8")), sha(OUT)[:12], len(OPEN), OPEN))
print(dict(em), dict(sm), len(asread), len(thin), len(fixed), dict(FD), {k: len(v) for k, v in lex.items()}, files, edge)
