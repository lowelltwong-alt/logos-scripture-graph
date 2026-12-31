"""v_k17 (mk_vk17.py): v_k16, with several sets of earlier files (oldest first) and with the end-review files the record was made from.
v_k16 (mk_vk16.py): v_k15, but where a later batch left a row line and its change-list items byte-identical, the sources go on naming the earlier files (--kept-rows, --kept-list, --kept-log).
v_k15 (mk_vk15.py): v_k14 with one change, the record reader's whole number in asked_by (K72-F7).
v_k14 (mk_gen_disputes_vk14.py, mk_vk14b.py, mk_vk14c.py, mk_vk14d.py, mk_vk14e.py, mk_vk14f.py, mk_vk14g.py, mk_vk14h.py, mk_vk14i.py, mk_vk14j.py, mk_vk14k.py, mk_vk14l.py, mk_vk14m.py, mk_vk14n.py, mk_vk14o.py): P1-P19, P2 and P14 widened, see those scripts. v_k13: story_by keeps the writer's whole line. Matthew's disputes record. Facts by script: who divided how at first, how close, what was sent on, what the judge said, what the fix pass changed, what the confirm reader said.
The reason, the story, what would change the decision and what is open are written by a model and stand in decision_trail/stories/*.json.
--facts OUT writes the facts alone, one entry for each hard decision, for whoever writes the stories.
Every fact has an id, who said or did it, when, and the file and place it stands in; every sentence of a story names the ids it rests on, and the record gives the files.
usage, from SP: gen_disputes.py --rows FINAL.jsonl --fix-list F --fix-log F (--facts OUT | --out FILE) [--confirm-dir Matt/review/r1/confirm]   (refuses to replace a file)"""
import argparse, hashlib, json, re, sys
from pathlib import Path
B = Path("Matt"); T = B / "decision_trail"; sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
G = C.G; ap = argparse.ArgumentParser()
for k in ("rows", "fix-list", "fix-log"): ap.add_argument("--" + k, required=True)
ap.add_argument("--attach", help="P16: decision_trail/entry_attachments.v1.json"); ap.add_argument("--facts"); ap.add_argument("--out"); ap.add_argument("--stories", default=str(T / "stories")); ap.add_argument("--confirm-dir"); ap.add_argument("--seen", help="seen_note.py output: one sentence for each passage whose edge both blind readers had been shown"); ap.add_argument("--kept-rows", action="append", default=[]); ap.add_argument("--kept-list", action="append", default=[]); ap.add_argument("--kept-log", action="append", default=[]); ap.add_argument("--end-review-file", action="append", default=[]); ap.add_argument("--end-review-without", action="append", default=[]); a = ap.parse_args()
if len({len(x) for x in (a.kept_rows, a.kept_list, a.kept_log)}) != 1: sys.exit("REFUSED: --kept-rows, --kept-list and --kept-log go together")
ERF = dict(x.split("=", 1) for x in a.end_review_file); ER = lambda n_: Path(ERF.get(n_, B / "fable_end_review" / n_))  # v_k17
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]  # noqa: E731
sha = lambda p: hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()  # noqa: E731
if Path(a.out or a.facts).exists(): sys.exit("REFUSED: the output is there already; move it aside under a dated name first")
short = lambda s: re.sub(r"\bMatt\.(\d+)\.(\d+)", r"\1:\2", str(s)).replace("-Matt.", "-"); k = lambda s: tuple(map(int, s.split(":")))  # noqa: E731
ends = lambda s: (lambda x: (x[0], x[-1]))(["%s:%s" % q for q in re.findall(r"Matt\.(\d+)\.(\d+)", s)])  # noqa: E731
sent = lambda s, n: " ".join(re.split(r"(?<=[.;?!])\s+(?=[A-Z“\"])", str(s))[:n])  # noqa: E731
rows = {r["decision_id"]: r for r in L(a.rows)}; before = {r["decision_id"]: r for r in L(B / "review/r1/reviewed_rows.jsonl")}
m8 = Path("..").resolve(); tree = G.Tree(m8); tree.listing["Matt"] = [p for p in tree.files("Matt") if p != "sp_durable/Matt/disputes.json"]
bk = G.Book(tree, "Matt", final=("sp_durable/" + a.rows) if not Path(a.rows).is_absolute() else a.rows, lean=True); rk, _ = bk.rows(); rd = G.rank(bk, rk); want = C.hard(rk, True, rd)
if rd.gaps: print("the check misses:", [g[:120] for g in rd.gaps[:4]])
drew = {}; NAME = {"RS": "Sonnet, blind reader (claude-sonnet-5-5)", "RF": "Fable, blind reader (claude-fable-5-2)"}; V, uns, RQ = {}, {}, []
for w in NAME:
    d = J(T / "readers" / w / ("review_%s.json" % w)); V[w] = {x["decision_id"]: x for x in d["rows"]}; RQ += [(w, x["verse"], x["what"]) for x in d["end_review"]]
    uns[w] = sorted({u for p in sorted((T / "readers" / w).glob("S[123]/S*.json") if w == "RS" else (T / "readers" / w).glob("F[123]/S*.json")) for u in J(p)["unsure"]}, key=lambda z: k(z.split("/")[0]))
    drew[w] = {s.split("/")[1] for p in (T / "readers" / w).glob("%s[123]/S*.json" % w[1]) for s in J(p)["seams"]}
RIF = ["routed_items.v1.jsonl"] + sorted(q.name for q in (B / "fable_end_review").glob("routed_items.addendum_*.jsonl") if ".pre_" not in q.name and q.name not in a.end_review_without)  # P5
if set(ERF) - set(RIF) or set(a.end_review_without) & set(RIF) or not all((B / "fable_end_review" / x).exists() for x in a.end_review_without): sys.exit("REFUSED: --end-review-file or --end-review-without names a file that is not read here")
HALF = re.compile(r"half borne out|not borne out|partly borne out|stronger than the row", re.I); BADC = lambda x: "".join(" It found this statement of the row wrong (%s): \"%s\"; %s" % (w_["field"], w_["text"], w_["why"]) for w_ in x.get("claims_wrong") or []) + "".join(" Its check: %s" % k_["claim"] for k_ in x.get("checked", []) if HALF.search(k_["claim"]))  # P13
CREDIT = re.compile(r"\s*Greek witnesses: Robinson-Pierpont Byzantine Textform \(Unlicense\), primary; SBLGNT \(CC BY 4\.0\), secondary; their attribution terms travel with any quotation(?: \(EXTRACTED\))?\.?(?:\s*World English Bible \(WEB\); its attribution terms travel with any quotation(?: \(EXTRACTED\))?\.)?", re.S); DNS = lambda t_: CREDIT.sub("", t_ or "").strip()  # P17
DNW = lambda S_: (lambda z: " Its notes: " + z if z else "")(" || ".join(x_ for x_ in (DNS(before[s_].get("device_notes", "")) for s_ in S_) if x_))  # P17
SPLS = lambda t_: [x_ for x_ in re.split(r"(?<=[.;!?])\s+", t_ or "") if x_]; SV = lambda s_: ["%s:%s" % m_ for m_ in re.findall(r"Matt\.(\d+)\.(\d+)", s_)]  # P14
def NBR(w, S, a0, b0, d):  # P14: the reader's words on this passage's edges, from its review of the neighbouring row
    o_ = []
    for seam, side, near in ((("%s/%s" % (prev(a0), a0)) if a0 != "1:1" else None, "before", lambda sp: SV(sp)[-1] == prev(a0)), (("%s/%s" % (b0, nxt[d])) if nxt[d] else None, "after", lambda sp: SV(sp)[0] == nxt[d])):
        if not seam: continue
        for x_ in [y_ for y_ in before if y_ not in S and near(before[y_]["span"])]:
            r_ = V[w].get(x_)
            if not r_: continue
            own_t = json.dumps([V[w][s_] for s_ in S], ensure_ascii=False); ov = a0 if side == "before" else b0; VX = re.compile(r"(?<![\d:])%s(?!\d)" % re.escape(ov)); hit = [t_ for t_ in [r_.get("strongest_rival"), r_.get("note")] if t_ and (seam in t_ or VX.search(t_)) and t_ not in own_t] + [c_["claim"] for c_ in r_.get("checked", []) if (seam in c_["claim"] or VX.search(c_["claim"])) and c_["claim"] not in own_t]
            if hit: o_.append(" On this passage's edge %s, in its review of the row %s it (%s in the rows it reviewed): %s" % (seam, side, x_, " ".join(dict.fromkeys(hit))))
    return "".join(o_)
R178 = {"%s asked: %s" % ({"RS": "Sonnet", "RF": "Fable"}[y["id"].split("-")[1]], y["order"]): y for y in L(ER("routed_items.addendum_3.jsonl"))}  # P9
ATT = J(a.attach) if a.attach else {"attach": [], "notes": []}; QALL = {}  # P16
for f_ in RIF: QALL.update({y["id"]: {**y, "_file": f_} for y in L(ER(f_))})
ATQ = lambda d: [q_ for q_, y in R178.items() for z in ATT["attach"] if z["decision"] == d[-3:] and z["item"] == y["id"]]
NOTE = lambda w, d: "".join(" [Change list item %d says: \"%s\"]" % (z["item"], next(s_ for s_ in re.split(r"(?<=[.])\s+", FI[z["item"]]["should_stand"]) if z["contains"] in s_)) for z in ATT["notes"] if z["decision"] == d[-3:] and NAME[w].startswith(z["who"]))
WAY = {"list": "a range in the brief's list of packets", "context": "the context marks of a text file it was given", "ends": "where a text file or passage it was given began or ended", "opened": "a range in something of ours it had opened", "named": "the brief, which named the verse", "plan": "the plan's section on the witnesses, which named the verse"}  # P4
FL, FI = {x["n"]: x for x in J(a.fix_log)["items"]}, {x["n"]: x for x in J(a.fix_list)["items"]}; RUL = J(T / "judge/RULING.json"); PL = {p["place"]: p for p in RUL["places"]}; Q = [x for p in RIF for x in [{**y, "_file": p} for y in L(ER(p))] if not str(x.get("id", "")).startswith("R178-")]
# v_k16: which rows and change-list items are the same in the earlier files, byte for byte (rows) or value for value (items, numbers included)
LINES = lambda p: {json.loads(x)["decision_id"]: x for x in Path(p).read_bytes().decode("utf-8").split("\n") if x.strip()}  # noqa: E731
NR = LINES(a.rows) if a.kept_rows else {}; KS = [(p, LINES(p)) for p in a.kept_rows]; IT = lambda p: {x["n"]: x for x in J(p)["items"]}
KI = [(p, q, IT(p), IT(q)) for p, q in zip(a.kept_list, a.kept_log)]; SAID = {"row": {}, "items": {}}
def row_file(d):
    p = next((p for p, K in KS if K.get(d) == NR[d]), a.rows)
    if KS and p != KS[0][0]: SAID["row"][d] = Path(p).name
    return p
def item_files(d, its):
    r = next(((p, q) for p, q, K, G in KI if all(K.get(i["n"]) == i and G.get(i["n"]) == FL[i["n"]] for i in its)), (a.fix_list, a.fix_log))
    if KI and r[0] != KI[0][0]: SAID["items"][d] = Path(r[0]).name
    return r
seq = sorted(rows, key=lambda x: rows[x]["chunk_index_in_book"]); nxt = {x: ends(rows[y]["span"])[0] for x, y in zip(seq, seq[1:])}; nxt[seq[-1]] = None
# which reviewed rows a final row comes from, and by which division
src, div = {}, {}
for i in FI.values():
    for q in i.get("new_rows") or []: src[q["decision_id"]] = i["rows"]; div[q["decision_id"]] = i["n"]
for d in rows: src.setdefault(d, [d])
def cover(s, place): a0, b0 = map(k, ends(s)); xs = [ends(z) for z in PL[place]["division"]]; return k(xs[0][0]) <= b0 and a0 <= k(xs[-1][1])  # noqa: E702
CH = re.compile(r"\b(?:Roman|Catholic\w*|Protestant\w*|Orthodox\w*|Lutheran\w*|Reformed|Reformers|Anabaptist\w*|Calvin\w*|Arminian\w*|Luther|Marian|Jehovah\W?s?|Adventist\w*|Pentecostal\w*|Baptist (?:church|tradition)\w*|Jesuit\w*|Anglican\w*|papal|[Cc]hurch(?:es)? (?:hold|teach|read)\w*|[Cc]hurches|[Tt]raditions?|Augustin\w*|Chrysostom|Origen|Jerome|scholars|commentators)\b")
plain = lambda i: ("the change list found here (%s) a note that named %s with no saved source, and asked: \"%s\" The fix log marks it %s. The old words stand in the item's own file." % (i.get("finding"), "a church or a tradition" if CH.search(i["wrong"]) else "what readers hold or hear", str(i.get("should_stand", "")).strip(), FL.get(i["n"], {}).get("status", "not logged"))) if i.get("finding") == "R40" or CH.search(i["wrong"]) else i["wrong"]  # noqa: E731
CD = sorted(Path(a.confirm_dir).glob("C[0-9]*")) if a.confirm_dir else []; CF = [(p, x) for q in CD for p in sorted(q.glob("A[0-9][0-9].json")) for x in J(p).get("rows", [])]; CA = [(p, x) for q in CD for p in sorted(q.glob("A[0-9][0-9].json")) for x in J(p).get("edges", [])]; CE = [(p, g) for q in CD for p in sorted(q.glob("E[0-9][0-9].json")) for g in J(p)["passages"]]; E = []
PK = [(p["n"], *map(k, p["range"].split("-"))) for f in ("packets", "joins/packets") for p in J(B / "review/r1" / f / "packets.json")["packets"]]; MK = {w: {J(p)["packet"]: (p.as_posix(), J(p)) for p in sorted((T / "readers" / w).glob("%s[123]/S*.json" % w[1]))} for w in NAME}
LAST = {}
for x in re.findall(r"(?m)^Matt\.(\d+)\.(\d+)\t", (B / "Matt_rp.txt").read_text(encoding="utf-8")): LAST[int(x[0])] = max(int(x[1]), LAST.get(int(x[0]), 0))
def prev(v): c, n = k(v); return "%d:%d" % ((c, n - 1) if n > 1 else (c - 1, LAST.get(c - 1, 0)))
def hits(t, a0, b0, S=()):
    A, B = k(a0), k(b0)
    for m in re.finditer(r"(?<![\d:])(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?(?!\d|:\d)", t):
        c1, v1 = int(m.group(1)), int(m.group(2)); c2 = int(m.group(3) or c1); v2 = int(m.group(4) or v1)
        if (c2, v2) < (c1, v1): continue
        if A <= (c1, v1) <= B or A <= (c2, v2) <= B or (c1 == c2 and v2 - v1 <= 40 and (c1, v1) <= B and A <= (c2, v2)): return True
    return bool(re.search(r"\brows?\b", t)) and bool({s[-3:] for s in S} & set(re.findall(r"(?<![\d.:])\d{3}(?![\d.:])", t)))
def marked(w, x, y):  # what a blind reader saved about one edge, before any row was shown: from each part of the text that holds the edge
    got = [(f, "%s/%s" % (x, y) in m["seams"], "%s/%s" % (x, y) in m["unsure"]) for n, lo, hi in PK for f, m in [MK[w][str(n) if str(n) in MK[w] else n]] if lo <= k(y) and k(x) <= hi]
    return sorted({f for f, _, _ in got}), ("marked a break" if any(s for _, s, _ in got) else "marked no break") + (", and noted that it was unsure" if any(u for _, _, u in got) else "")
RULED = {d: {"who": "our side", "when": "after the judge", "file": ["Matt/freeze/CYCLE_STATE.md"], "at": "sections of 2026-12-21T16:08:34Z and 16:24:26Z, on the judge's decisions", "text": "The judge's 12:22-12:37 goes further than either reader asked: one of them asked for 12:22-12:30, and both had kept 12:30/12:31 and 12:32/12:33 after reading our reasons. So 12:22-12:30 was joined as that reader asked, the later breaks were kept, and the question whether the passage should run on to 12:37 was sent to the end review."} for d in ("M8-Matt-073", "M8-Matt-075", "M8-Matt-076")}  # the coordinating session's rulings on places where the judge went further than either reader
OWN = json.loads((B / "review/r1/owner_exception_13_53.v1.json").read_text(encoding="utf-8"))["owner"]  # Lowell's answer about the closing sentences at 13:53 and 19:1, copied from the filed record
OX = {d: "13:53" for d in ("M8-Matt-088", "M8-Matt-089")} | {d: "19:1" for d in ("M8-Matt-121", "M8-Matt-122", "M8-Matt-210")}
AFTER = {"13:53": "So 13:53 became the first verse of 13:53-13:58, and the passage before it now ends at 13:52. In our rows until then the break stood after 13:53.", "19:1": "So 19:1-19:2 became a passage of its own, and the passage before it now ends at 18:35. In our rows until then 19:1-19:2 stood at the end of 18:23-19:2. The break at 19:2/19:3 was there before; it was not part of the question, and it was kept and sent to the end review."}
RULED |= {d: {"who": "Lowell", "when": "%s, after both readers and the judge" % OWN["at"], "file": ["Matt/review/r1/owner_exception_13_53.v1.json", "ERROR_PATTERN_LEDGER.v1.md"], "at": "owner; OW-54", "text": "Both readers had drawn the break before %s themselves, and both kept our row after reading it. So the judge's division was not covered by Lowell's first yes, which was for places where a reader asked for a change, and it waited for Lowell's answer. Asked: \"%s\" Lowell chose: \"%s\" %s" % (v, OWN["question"], OWN["words"], AFTER[v])} for d, v in OX.items()}
SHOWN = {("the %s" % w.replace("blind ", "") if w.startswith("blind") else "the confirm reader of %s" % w.rsplit(" ", 1)[1]): x["shown_places"] for w, x in J(T / "readers/shown_before.v3.json")["readers"].items()}
def edge_of_confirm(y):  # the confirm reader's own judgement of one edge, saved before it was shown our rows
    o = []
    for p, g in CE:
        if k(g["from"]) < k(y) <= k(g["to"]): s = [x for x in g["starts"] if x["at"] == y]; o.append((p.as_posix(), "%s%s: %s" % (y, " (in the piece of text %s-%s)" % (g["from"], g["to"]) if sum(q.parts[-2] == p.parts[-2] and k(h["from"]) < k(y) <= k(h["to"]) for q, h in CE) > 1 else "", "a new passage starts there (%s): %s" % (s[0]["sure"].replace("_", " "), s[0]["why"]) if s else "marked no start there")))
    return o
LATER = lambda S_: (lambda ns: " [The fix pass later changed the writer's words in this row: change list item%s %s.]" % ("s" if len(ns) > 1 else "", ", ".join(map(str, ns))) if ns else "")(sorted(i_["n"] for i_ in FI.values() if set(i_["rows"]) & set(S_) and set(i_.get("fields") or []) & {"boundary_rationale", "strongest_rejected_alternative", "device_notes"}))  # P6
for d in sorted(want, key=lambda x: rows[x]["chunk_index_in_book"]):
    r, S = rows[d], src[d]; now = short(r["span"]); was = [short(before[s]["span"]) for s in S]; moved = d in div and was != [now]; a0, b0 = ends(r["span"]); P = []; o = "; "
    P.append({"who": "the writer (%s)" % before[S[0]]["writer_model"], "view": "divided here: %s. Confidence %s. Strongest rival it weighed: %s" % (" | ".join(was), ", ".join(before[s]["confidence"] for s in S), " || ".join(before[s]["strongest_rejected_alternative"] for s in S)), "evidence": " || ".join(before[s]["boundary_rationale"] for s in S) + DNW(S) + LATER(S)})
    for w in NAME:
        X = [V[w][s] for s in S]; lo, hi = min(k(ends(before[s]["span"])[0]) for s in S), max(k(ends(before[s]["span"])[1]) for s in S); u = [s for s in sorted(uns[w], key=lambda z: k(z.split("/")[0])) if k(s.split("/")[1]) >= lo and k(s.split("/")[0]) <= hi]
        P.append({"who": NAME[w], "view": "Before it saw any of our rows it divided here: %s.%s After it read the row: %s." % (" | ".join(dict.fromkeys(short(x["my_reading_first"]) for x in X)), " It was unsure at %s." % ", ".join(u) if u else "", o.join("%s, boundary %s" % (x["verdict"].replace("_", " "), x["closeness"].replace("_", " ")) for x in X)),
                  "evidence": " || ".join("Strongest rival: %s%s%s" % (x["strongest_rival"], " Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X) + NBR(w, S, a0, b0, d) + NOTE(w, d)})
    jp = [p for p in PL if any(cover(before[s]["span"], p) and any(V[w][s]["boundary"] == "wrong" for w in NAME) for s in S)]; asked_owner = d in OX  # neither reader asked for these changes; the judge was asked about all five closing sentences, and the owner then about these two places
    if asked_owner: jp += [p for p in PL if p not in jp and r["span"] in PL[p]["division"]]
    for p in jp: q = PL[p]; P.append({"who": "the judge (claude-fable-5-2)", "view": "divided here: %s; boundary %s" % (" | ".join(short(z) for z in q["division"]), q["closeness"]), "evidence": q["why"] + " Against it: " + q["against"] + " Its own first division: " + q["own_first"]})  # P15
    own_c = [z for y in (a0, nxt[d]) if y for z in edge_of_confirm(y)] + [(p_.as_posix(), "%s: a new passage starts there (%s), inside this passage: %s" % (s_["at"], s_["sure"].replace("_", " "), s_["why"])) for p_, g_ in CE for s_ in g_["starts"] if k(a0) < k(s_["at"]) <= k(b0)] + [(p_.as_posix(), "%s: it noted a doubt there: %s" % (q_["at"], q_["why"])) for p_, g_ in CE for q_ in g_.get("doubts") or [] if k(a0) <= k(q_["at"]) <= k(b0) or q_["at"] in (nxt[d], prev(a0) if a0 != "1:1" else None) or hits(q_["why"], a0, b0)]; said_c = [(p, x) for p, x in CF if x["decision_id"] == d]; edge_c = [(p, x) for p, x in CA if x["at"] in (a0, nxt[d]) or k(a0) < k(x["at"]) <= k(b0)]
    WH = sorted({Path(p).parts[-2] for p, _ in own_c + said_c + edge_c}); two = len(WH) > 1  # where more than one confirm reader looked at the passage, each mark says whose it is
    own_c, said_c, edge_c = (sorted(z, key=lambda e: Path(e[0]).parts[-2]) for z in (own_c, said_c, edge_c)); tag = lambda p: "" if not two else "[%s confirm reader%s] " % (("the first", "the second", "the third")[WH.index(Path(p).parts[-2])], ", who read it after the last correction" if Path(p).parts[-2] >= "C5" and (d in {x["decision_id"] for q, x in said_c if Path(q).parts[-2] == Path(p).parts[-2]}) else (", who judged the edge but was not given this passage to check" if d not in {x["decision_id"] for q, x in said_c if Path(q).parts[-2] == Path(p).parts[-2]} else ""))
    SHL = ["%sthe break at %s, by %s" % (tag("x/%s/y" % w_), s_, ", ".join(WAY.get(v_, v_) for v_ in vv)) for w_ in WH for s_, vv in sorted(SHOWN.get("the confirm reader of %s" % w_, {}).items()) if k(a0) <= k(s_.split("/")[1]) <= k(b0) or s_.split("/")[1] == nxt[d]]; SHQ = " (it had, though, been shown %s beforehand)" % "; ".join(SHL) if SHL else ""  # P4
    if said_c: P.append({"who": "the confirm reader (claude-sonnet-5-5)", "view": "Before it saw any of our rows%s: %s. After it read the row: %s." % (SHQ, o.join(tag(p) + z for p, z in own_c) or "no judgement of these two edges is saved", o.join("%s%s%s" % (tag(p), x["verdict"], ", kind " + x["kind"] if x["verdict"] == "fail" else "") for p, x in said_c)), "evidence": " || ".join([tag(p) + x["note"] for p, x in said_c if x.get("note")] + ["%s%s: %s" % (tag(p), x["at"], x["why"]) for p, x in edge_c]) or "it wrote no note"})
    if own_c and not said_c: P.append({"who": "the confirm reader (claude-sonnet-5-5)", "view": "Before it saw any of our rows%s: %s. It was not given this passage to check after it read our rows." % (SHQ, o.join(tag(p) + z for p, z in own_c)), "evidence": " || ".join("%s%s: %s" % (tag(p), x["at"], x["why"]) for p, x in edge_c) or "it wrote no note"})  # P3
    CPOS = 1 if (said_c or own_c) else 0
    EDGE_V = {x for x in (nxt[d], prev(a0) if a0 != "1:1" else None) if x}; EDGE_P = ["%s/%s" % (prev(a0), a0)] * (a0 != "1:1") + ["%s/%s" % (b0, nxt[d])] * (nxt[d] is not None)
    ref = {a0, b0}; asks = ["%s asked: %s" % (NAME[w].split(",")[0], t) for w, v, t in RQ if any(k(a0) <= k(z) <= k(b0) for z in re.findall(r"\d+:\d+", v)) or set(re.findall(r"\d+:\d+", v)) & EDGE_V or any(e_ in t for e_ in EDGE_P) or hits(t, a0, b0, S) or "sent on to the end review" in " ".join(want[d]) and ref & set(re.findall(r"\b\d+:\d+\b", t))]
    asks += [q_ for q_ in ATQ(d) if q_ not in asks]  # P16
    i0 = seq.index(d); NB = {seq[j]: w_ for j, w_ in ((i0 - 1, "previous"), (i0 + 1, "next")) if 0 <= j < len(seq)}; RX = re.compile(r"(?<![\d:])(%s|%s)(?!\d)" % (re.escape(a0), re.escape(b0))); qn = {}
    for x in Q:
        tx = " ".join(str(v) for kk, v in x.items() if kk not in ("id", "decision_ids", "source", "rows_sha256", "_file", "schema", "book", "from"))
        if d not in x["decision_ids"] and x["id"].startswith(("THIN-", "WEBHEAD-")): continue  # P19
        if d in x["decision_ids"] or set(x["decision_ids"]) & set(S) and any(k(a0) <= k(z_) <= k(b0) for z_ in re.findall(r"(?<![\d:])\d+:\d+", tx)): qn[x["id"]] = (x, None)
        elif d not in x["decision_ids"] and x["id"].startswith("CAPITALS") and any(NB.get(y) == "next" for y in x["decision_ids"]): qn.setdefault(x["id"], (x, "next"))
        elif d not in x["decision_ids"] and (RX.search(tx) or hits(tx, a0, b0) or nxt[d] and re.search(r"\b(?:seams?|breaks?)\b", tx) and re.search(r"(?<![\d:])%s(?![\d]|-)" % re.escape(nxt[d]), tx)): qn.setdefault(x["id"], (x, next((NB[y] for y in x["decision_ids"] if y in NB), "another")))
    for z in ATT["attach"]:  # P16
        if z["decision"] == d[-3:] and z["item"] in QALL and not z["item"].startswith("R178-"): x = QALL[z["item"]]; qn.setdefault(x["id"], (x, next((NB[y] for y in x["decision_ids"] if y in NB), "another")))
    qo = [(x, w_) for x, w_ in qn.values() if not str(x.get("status", "")).startswith("settled")]; qs = [x for x, w_ in qn.values() if str(x.get("status", "")).startswith("settled") and (w_ is None or not str(x.get("status", "")).startswith("settled_in_the_fix_pass"))]  # P7
    own = ["%s, from %s%s: %s" % (x["id"], x.get("from", "an unnamed source"), "" if w_ is None else ", filed under %s passage" % ("another" if w_ == "another" else "the " + w_), x["order"]) for x, w_ in qo]; ES = []
    if asked_owner: ES.append("The closing sentence at %s was put to a judge (claude-fable-5-2) with the four others like it; the judge divided the text before it was shown any argument. Neither reader had asked for the change it made, so it was not applied until Lowell was asked, on 2026-12-21." % OX[d])
    elif jp: ES.append("The two blind readers disagreed here, so the place went to a judge (claude-fable-5-2), who divided the text before it was shown any argument.")
    for q_ in asks:
        if q_ not in R178: raise SystemExit("P9: %s lists a question that no R178 item carries: %s" % (d, q_[:90]))
    fq = lambda q_: q_.replace(" asked: ", " asked (%s%s): " % (R178[q_]["id"], "" if d in R178[q_]["decision_ids"] else ", filed under " + ", ".join(R178[q_]["decision_ids"])), 1); a_in = [fq(q_) for q_ in asks if d in R178[q_]["decision_ids"]]; a_out = [fq(q_) for q_ in asks if d not in R178[q_]["decision_ids"]]  # P9
    if a_in or own: ES.append("Sent on to the end review. " + " ".join(a_in + own))
    if a_out: ES.append("Sent on to the end review under another passage, but naming a verse, an edge or the row of this one: " + " ".join(a_out))
    if qs: ES.append("Sent on, and since settled: " + " ".join("%s (%s)" % (x["id"], x.get("decision", "")) for x in qs))
    X0 = {"T": {"who": "the text", "file": ["Matt/Matt_web_clean.txt", "Matt/Matt_rp.txt", "Matt/Matt_sbl.txt"], "at": "%s to %s" % (a0, b0), "text": ""}, "W": {"who": "the writer", "when": "first draft", "file": ["Matt/review/r1/reviewed_rows.jsonl"], "at": ", ".join(S), "text": P[0]["view"] + " Its reason: " + P[0]["evidence"]}}
    for w, c, q in (("RS", "S", P[1]), ("RF", "F", P[2])):
        e2 = [(prev(a0), a0)] * (a0 != "1:1") + [(b0, nxt[d])] * (nxt[d] is not None); mk = [(x, y, marked(w, x, y)) for x, y in e2]; nm = "the %s reader" % NAME[w].split(",")[0]; XX = [V[w][s] for s in S]
        X0[c + "1"] = {"who": nm, "when": "before it saw any of our rows", "file": sorted({f for _, _, m in mk for f in m[0]}), "at": ", ".join("%s/%s" % z[:2] for z in mk), "text": " ".join("At %s/%s it %s." % (x, y, m[1]) for x, y, m in mk) + " " + q["view"].split(" After it read the row:")[0].replace("Before it saw any of our rows it", "It")}
        X0[c + "2"] = {"who": nm, "when": "after it read the row", "file": ["Matt/decision_trail/readers/%s/review_%s.json" % (w, w)], "at": ", ".join(S), "text": o.join("%s, boundary %s" % (x["verdict"].replace("_", " "), x["closeness"].replace("_", " ")) for x in XX) + ". " + q["evidence"] + ("" if any(x.get("note") for x in XX) else " It wrote no note, so it gave no reason beyond the rival."), "note": any(x.get("note") for x in XX)}
        z = ["at %s: %s" % (v, t) for ww, v, t in RQ if ww == w and any("%s asked: %s" % (NAME[w].split(",")[0], t) == q0 for q0 in asks)]
        if z: X0[c + "3"] = {"who": nm, "when": "in its own list for the end review", "file": ["Matt/decision_trail/readers/%s/review_%s.json" % (w, w)], "at": "end_review", "text": " || ".join(z)}
    span_ends = lambda z: [tuple(map(int, v)) for v in (re.findall(r"(\d+)[.:](\d+)", z) * 2)[:2]]; near = [p for p in PL if p not in jp and any(span_ends(z)[0] <= span_ends(r["span"])[0] and span_ends(r["span"])[1] <= span_ends(z)[1] for z in PL[p]["division"]) and [span_ends(z) for z in PL[p]["division"]].count(span_ends(r["span"])) == 0]
    for n, p in enumerate(near, 1): q = PL[p]; X0["J%d" % n] = {"who": "the judge", "when": "asked about a place beside this passage, after dividing the text for itself first", "file": ["Matt/decision_trail/judge/RULING.json"], "at": "places/%s" % p, "text": "Not asked about this passage by itself. Its division of the stretch takes these verses in: %s; boundary %s. %s Against it: %s Its own first division: %s What would change it: %s" % (" | ".join(short(z) for z in q["division"]), q["closeness"], q["why"], q["against"], q["own_first"], q["would_change"])}
    PTX = lambda p: json.dumps({kk: vv for kk, vv in PL[p].items() if kk not in ("place", "division")}, ensure_ascii=False); NAMED = lambda v, p: bool(re.search(r"(?<![\d:])%s(?!\d)" % re.escape(v), PTX(p)))
    adj = [(p, "ends at %s, just before this passage, and its words name %s" % (short(PL[p]["division"][-1]).split("-")[-1], a0)) for p in PL if p not in jp and p not in near and a0 != "1:1" and span_ends(PL[p]["division"][-1])[1] == k(prev(a0)) and NAMED(a0, p)] + [(p, "begins at %s, just after this passage, and its words name %s" % (nxt[d], b0)) for p in PL if p not in jp and p not in near and nxt[d] and span_ends(PL[p]["division"][0])[0] == k(nxt[d]) and NAMED(b0, p)]  # P11
    for n, (p, how) in enumerate(adj, len(near) + 1): q = PL[p]; X0["J%d" % n] = {"who": "the judge", "when": "asked about the place next to this passage, after dividing the text for itself first", "file": ["Matt/decision_trail/judge/RULING.json"], "at": "places/%s" % p, "text": "Not asked about this passage. Its division of the place next to it %s: %s; boundary %s. %s Against it: %s Its own first division: %s What would change it: %s" % (how, " | ".join(short(z) for z in q["division"]), q["closeness"], q["why"], q["against"], q["own_first"], q["would_change"])}
    for p, how in adj: q = PL[p]; P.insert(len(P) - CPOS, {"who": "the judge (claude-fable-5-2), asked about the place next to this passage", "view": "its division of the place next to this passage %s: %s; boundary %s" % (how, " | ".join(short(z) for z in q["division"]), q["closeness"]), "evidence": q["why"] + " Against it: " + q["against"] + " Its own first division: " + q["own_first"]})  # P18
    for p in near: q = PL[p]; P.insert(len(P) - CPOS, {"who": "the judge (claude-fable-5-2), asked about a place beside this passage", "view": "its division of the stretch takes these verses in: %s; boundary %s" % (" | ".join(short(z) for z in q["division"]), q["closeness"]), "evidence": q["why"] + " Against it: " + q["against"] + " Its own first division: " + q["own_first"]})  # P18
    for n, p in enumerate(jp, 1): q = PL[p]; X0["J%d" % n] = {"who": "the judge", "when": "after dividing the text for itself first", "file": ["Matt/decision_trail/judge/RULING.json"], "at": "places/%s" % p, "text": "Divided here: %s; boundary %s. %s Against it: %s Its own first division: %s What would change it: %s" % (" | ".join(short(z) for z in q["division"]), q["closeness"], q["why"], q["against"], q["own_first"], q["would_change"])}
    if own_c: X0["C1"] = {"who": "the confirm reader", "when": "before it saw any of our rows", "file": sorted({f for f, _ in own_c}), "at": "%s, %s" % (a0, nxt[d]), "text": " || ".join(tag(p) + z for p, z in own_c), **({"shown_beforehand": SHL} if SHL else {})}
    if said_c: X0["C2"] = {"who": "the confirm reader", "when": "after it read the row", "file": sorted({p.as_posix() for p, _ in said_c + edge_c}), "at": d, "text": P[-1]["view"].split("After it read the row: ")[1] + " " + P[-1]["evidence"], "note": bool(edge_c) or any(x.get("note") for _, x in said_c)}
    if own: X0["Q"] = {"who": "our side", "when": "sent on to the end review", "file": sorted({"Matt/fable_end_review/" + x["_file"] for x, w_ in qo}), "at": ", ".join(x["id"] for x, w_ in qo), "text": " ".join(own)}
    if qs: X0["Q0"] = {"who": "our side", "when": "sent on to the end review, then settled", "file": sorted({"Matt/fable_end_review/" + x["_file"] for x in qs}), "at": ", ".join(x["id"] for x in qs), "text": " ".join("%s: %s" % (x["id"], x.get("decision", "")) for x in qs)}
    its = [i for i in FI.values() if set(i["rows"]) & set(S + [d]) and (i["n"] != div.get(d) or i["kind"] == "boundary") and (i["kind"] == "boundary" or d in (FL[i["n"]].get("rows") or {}))]; fields = sorted({f for i in its for f in (FL[i["n"]].get("rows") or {}).get(d, [])} - {"span"})
    P[len(P) - CPOS:len(P) - CPOS] = [{"who": "the judge (claude-fable-5-2), in a question it sent on", "view": x["order"], "evidence": "Matt/fable_end_review/%s, %s" % (x["_file"], x["id"])} for x, w_ in qo if w_ is None and str(x.get("from", "")).startswith("the judge")]
    E.append({"decision_id": d, "spans": [r["span"]] + [before[s]["span"] for s in S if before[s]["span"] != r["span"]], "listed_because": want[d], "positions": P, "escalation": " ".join(ES) or "Not escalated: neither blind reader asked for another boundary here, and no question about it was sent on.",
              "before_after": {"verses_before": was, "verses_after": [short(rows[x]["span"]) for x in rows if d in div and div.get(x) == div[d]] or [now], "confidence_before": [before[s]["confidence"] for s in S], "confidence_after": r["confidence"], "fields_reworded_in_the_fix_pass": fields, **({"fix_list_items": [{"n": i["n"], "asked_by": "a reader" if i.get("source") == "review" else "the orchestrating session", "what_was_wrong": plain(i)} for i in its]} if its else {})},
              "readers": {w: {"first": [short(V[w][s]["my_reading_first"]) for s in S], "closeness": [V[w][s]["closeness"] for s in S], "verdict": [V[w][s]["verdict"] for s in S], "unsure": [z for z in uns[w] if k(a0) <= k(z.split("/")[1]) and k(z.split("/")[0]) <= k(b0)], "drew_front": a0 in drew[w] or a0 == "1:1", "drew_back": nxt[d] is None or nxt[d] in drew[w]} for w in NAME}, "next": nxt[d],
               "facts": X0, "moved": moved, "judge": [{"place": p, "would_change": PL[p]["would_change"]} for p in jp], "row_now": {"span": now, "confidence": r["confidence"], "why": r["boundary_rationale"], "rival": r["strongest_rejected_alternative"], "notes": DNS(r.get("device_notes", ""))}})
RK = re.compile(r"[Rr]ecord reader K\d+")
CR = re.compile(r"[Cc]onfirm reader C\d")  # a wording change of the last batch names the confirm reader who found the fault
def asker(i, S):
    if i["kind"] == "boundary" and set(i["rows"]) & set(OX) and i.get("source") == "orchestrator": return "our side, on Lowell's yes to the judge's division,"
    if i.get("source") == "orchestrator" and RK.search(i["wrong"]): return "a record reader (%s)" % RK.search(i["wrong"]).group(0).split()[-1]
    if i.get("source") == "orchestrator" and CR.search(i["wrong"]): return {"confirm reader": "a confirm reader", "sign label": "a confirm reader", "R40": "after a remark by a confirm reader, our own check"}.get(i.get("finding"), "our own check and a confirm reader")
    w = [NAME[w].split(",")[0] for w in NAME if any(V[w][s]["boundary"] == "wrong" if i["kind"] == "boundary" else V[w][s]["claims_wrong"] for s in S if s in V[w])]; return " and ".join("the %s reader" % x for x in w) if i.get("source") == "review" and w else "our own check"
for e in E:
    S, x, b = src[e["decision_id"]], e["facts"], e["before_after"]; its = [i for i in FI.values() if i["n"] in {z["n"] for z in b.get("fix_list_items") or []}]
    for z, i in zip(b.get("fix_list_items") or [], its): z["asked_by"] = asker(i, S) if i["n"] == z["n"] else sys.exit("item order")
    if its: x["O"] = {"who": "the change list", "when": "after both readers and the judge", "file": [Path(p).as_posix() for p in item_files(e["decision_id"], its)], "at": "items " + ", ".join(str(i["n"]) for i in its), "text": " || ".join(dict.fromkeys("%s asked: %s" % (z["asked_by"], "a note on where the signs of SBLGNT stand was wrong or incomplete, and was corrected; no edge rests on it." if i["finding"] == "sign label" else CR.sub("a confirm reader", re.sub(r"Found by the scan after C\d, and by confirm reader C\d", "Found by a script and by a confirm reader", re.sub(r" ?Confirm reader C\d read [^.]*\.", "", z["what_was_wrong"])))) for z, i in zip(b["fix_list_items"], its)))}
    x["N"] = {"who": "the row as it stands now", "file": [Path(row_file(e["decision_id"])).as_posix()], "at": e["decision_id"], "text": "Edges %s, confidence %s%s. Reason: %s Strongest rival: %s" % (e["row_now"]["span"], b["confidence_after"], "" if [b["confidence_after"]] == b["confidence_before"] else " (before: %s)" % ", ".join(b["confidence_before"]), e["row_now"]["why"], e["row_now"]["rival"]) + (" Its notes: " + e["row_now"]["notes"] if e["row_now"]["notes"] else "")}
    a1, b1 = ends(e["spans"][0]); ed = ["%s/%s" % (prev(a1), a1)] * (a1 != "1:1") + ["%s/%s" % (b1, e["next"])] * bool(e["next"])
    if e["decision_id"] in RULED: x["K"] = RULED[e["decision_id"]]
    sh = ["%s: %s" % (z, ", ".join(w for w in SHOWN if z in SHOWN[w])) for z in ed if any(z in SHOWN[w] for w in SHOWN)]
    if sh: x["B"] = {"who": "our own check", "when": "after the readers had finished", "file": ["Matt/decision_trail/readers/shown_before.v3.json"], "at": ", ".join(z.split(": ")[0] for z in sh), "text": "Breaks of ours that had reached a reader before its own division, by our mistake. " + "; ".join(sh)}
    e["doubt"] = {"confidence_below_high": b["confidence_after"] != "high", "sent_on": [z for z in ("S3", "F3", "Q") if z in x], "unsure_at_an_edge": {w: [z for z in ed if z in uns[w]] for w in NAME}, "confirm_reader": [z for z in ("very close", "unsure") if "C1" in x and z in x["C1"]["text"]]}
big = lambda e: any(not C.WORDING.search(w) for w in e["listed_because"])  # the check's own rule for 4 to 8 sentences
full = lambda e: e["moved"] or e["judge"] or any(re.search(r"first read it|very close|spoke of moving|objected|is wrong|asked for a change|could not be placed", w) for w in e["listed_because"])  # noqa: E731
print("hard", len(E), "full", sum(map(bool, map(full, E))), "brief", sum(big(e) and not full(e) for e in E), "wording only", sum(not big(e) for e in E), "moved", sum(e["moved"] for e in E), "judged", sum(bool(e["judge"]) for e in E))
if a.kept_rows: print("oldest earlier files kept in the sources, except: rows", SAID["row"], "change-list items", SAID["items"])
if ERF or a.end_review_without: print("end-review files read elsewhere:", ERF, "left out:", a.end_review_without)
if a.facts:
    for e in E: e["story_length"] = "4 to 8 sentences" if full(e) else "4 sentences, and short ones are enough" if big(e) else "1 to 3 sentences"
    Path(a.facts).write_bytes((json.dumps(E, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("facts", Path(a.facts).stat().st_size); sys.exit(0)
H = {}
for p in sorted(Path(a.stories).glob("b[0-9][0-9].json")):
    for key, v in J(p).items():
        if key in H: sys.exit("REFUSED: %s has two stories" % key)
        H[key] = {**v, "file": p.name}
miss = [e["decision_id"][-3:] for e in E if e["decision_id"][-3:] not in H]; extra = [x for x in H if "M8-Matt-" + x not in want]
if miss or extra: sys.exit("REFUSED: no story for %s; stories for rows that are not hard: %s" % (miss, extra))
ent = []
for e in E:
    h = H[e["decision_id"][-3:]]; by = "the judge (claude-fable-5-2), applied by the orchestrating session (claude-opus-5-5)" if e["judge"] else "the orchestrating session (claude-opus-5-5), which let the writer's boundary stand after both blind readers had weighed it"; ba = e["before_after"]
    SE = lambda z: [tuple(map(int, v)) for v in (re.findall(r"(\d+)[.:](\d+)", z) * 2)[:2]]; ju = [PL[j["place"]] for j in e["judge"]]
    if ju and not any(SE(z) == SE(e["row_now"]["span"]) for q in ju for z in q["division"]): by = "the orchestrating session (claude-opus-5-5); the judge (claude-fable-5-2), asked about the place, drew %s, and this passage is not one of its units" % " | ".join(short(z) for q in ju for z in q["division"])  # P12
    if e["decision_id"] in OX and e["moved"]: by = "Lowell, asked on 2026-12-21 after the judge (claude-fable-5-2) had drawn this division; applied by the orchestrating session (claude-opus-5-5)"
    if h.get("ruled_by"): by = h["ruled_by"]
    ent.append({"spans": e["spans"], "decision_id": e["decision_id"], "listed_because": e["listed_because"], "positions": e["positions"], "escalation": e["escalation"], "ruling": {"by": by, "decision": ("divide here: " if e["moved"] else "keep ") + " | ".join(ba["verses_after"]), "reason": h["reason"], "reason_worded_by": h["by"]}, "before_after": ba,
                "outcome": ("boundary changed in the fix pass" if e["moved"] else "boundary kept") + ("; reworded in: %s" % ", ".join(ba["fields_reworded_in_the_fix_pass"]) if ba["fields_reworded_in_the_fix_pass"] else "; no word of the row changed"), "would_change_it": h["would_change_it"], "still_open": h["still_open"], "story": h["story"], "sources": {f: [["%s, %s" % (" and ".join(e["facts"][z]["file"]), e["facts"][z]["at"]) for z in s] for s in v] for f, v in h["sources"].items()}, "story_by": h["by"], "story_date": h["date"]})
SEEN = json.loads(Path(a.seen).read_text(encoding="utf-8")) if a.seen else {}
for x in ent:
    if x["decision_id"] in SEEN: x["shown_beforehand"] = {"sentence": SEEN[x["decision_id"]]["sentence"], "written_by": "script p0_scripts/shown/seen_note.py, from decision_trail/readers/shown_before.v3.json"}
rec = {"sonnet": sha(T / "readers/RS/review_RS.json"), "fable": sha(T / "readers/RF/review_RF.json"), "judge": sha(T / "judge/RULING.json"), "order_of_first_divisions": sha(T / "readers/first_marks_order.v1.json"), "fix_list": sha(a.fix_list), "fix_log": sha(a.fix_log), "shown_beforehand": sha(a.seen) if a.seen else None, "end_review_items": [sha(ER(p)) for p in RIF], "stories": {p.name: sha(p) for p in sorted(Path(a.stories).glob("b[0-9][0-9].json"))}, "confirm": {p.as_posix(): sha(p) for q in CD for p in sorted(q.glob("[AE][0-9][0-9].json"))}}
if a.attach: rec["attachments"] = sha(a.attach)  # P16
def gl_cite(s):
    if "greek_lib.py" not in s: return s
    return s + " (The tool: greek_substrate/tools/greek_lib.py, sha256 %s; an unchanged copy is saved as Matt/p0_scripts/greek_lib.py.)" % hashlib.sha256(Path("../greek_substrate/tools/greek_lib.py").read_bytes()).hexdigest()
doc = {"schema": "m8_disputes.v1", "book": "Matt", "chunking_version": 1, "rows_sha256": hashlib.sha256(Path(a.rows).read_bytes()).hexdigest(), "how_made": "Positions, first divisions, closeness, questions sent on and before/after come by script from the files under records. The reason, the story, what would change the decision and what is still open were written after the readers' work was done, by the model and on the day each entry names; no reader wrote them. That each blind reader had saved its own division before it was shown any of our rows is measured in decision_trail/readers/first_marks_order.v1.json.", "records": rec, "still_open": [gl_cite("%s: %s" % (x["id"], x["order"])) for x in Q if not x["decision_ids"]], "shown_beforehand": [{"decision_id": k, "sentence": v["sentence"], "has_an_entry_here": any(x["decision_id"] == k for x in ent)} for k, v in sorted(SEEN.items())], "entries": ent}
Path(a.out).write_bytes((json.dumps(doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("entries", len(ent), "bytes", Path(a.out).stat().st_size, "sha256", sha(a.out)[:12], "moved", sum(e["moved"] for e in E), "reworded", sum(bool(e["before_after"]["fields_reworded_in_the_fix_pass"]) for e in ent))
