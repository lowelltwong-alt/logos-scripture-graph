"""The packet of the last readers of Luke's decision record (T10), after Mark's mk_record_packet.py. For each hard decision, and a fixed-rule tenth of the other passages: Qnn_reasons.md holds the text and the passage's own reasons, Qnn_records.md what every reader and
judge wrote in their own files, the changes asked for, the filed entry and its story. Q_marks.md holds every first mark, Q_sources.md the packets and where each ended, when each first list was saved, and the first lists as they were saved.
The script stops if a position in the disputes record is not word for word what its owner's file says. Q_last.md, for the last reader: the passages not on the list, the Greek words the two editions parse differently, and the opening of the page a visitor reads. usage, from SP: mk_record_packet.py DISPUTES.json ROWS.jsonl OUT_DIR PER_PART READERS GREEK.json PAGE.md OLD_TODO.json OLD_DISPUTES.json ADDED,IDS CORRECTED,IDS
This is the fifth version: K6's packet, the parts of an earlier reader once more, from the final record and rows. usage, from SP: mk_record_packet_v3.py DISPUTES.json ROWS.jsonl OUT_DIR PER_PART READERS GREEK.json PAGE.md OLD_TODO.json OLD_DISPUTES.json - - SHOWN.json K6 FIX_LIST.json CONFIRM.json [CONFIRM.json ...]
The fourth version: one reader's packet from a corrected record. The reader keeps the parts of OLD_TODO, the ADDED passages follow as one more part, and Q_last.md shows for the CORRECTED passages, which lie in other readers' parts, the old line, the new one and the questions it reports."""
import glob, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); dp, rp, OUT, PER, NR = sys.argv[1], sys.argv[2], Path(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); gp, page = sys.argv[6:8]; OT = json.loads(Path(sys.argv[8]).read_text(encoding="utf-8")); OLD = {e["decision_id"]: e for e in json.loads(Path(sys.argv[9]).read_text(encoding="utf-8"))["entries"]}; ADD, COR = (["M8-Luke-" + x for x in s.split(",") if s != "-"] for s in sys.argv[10:12]); OUT.mkdir(parents=True, exist_ok=True)
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]; t = lambda v: "%d:%d" % v; sq = lambda s: re.sub(r"\s+", " ", str(s)).strip()  # noqa: E731
D, R = J(dp), L(rp); assert D["rows_sha256"] == sha(rp); BY = {r["decision_id"]: r for r in R}; E = {e["decision_id"]: e for e in D["entries"]}; ids = [r["decision_id"] for r in sorted(R, key=lambda r: r["chunk_index_in_book"])]; idx = {k: i for i, k in enumerate(ids)}
ab = lambda k: tuple(tuple(map(int, x.split(".")[1:])) for x in (BY[k]["span"].split("-") * 2)[:2])  # noqa: E731
TX = {}
for w, f in (("RP", "Luke_rp.txt"), ("SBL", "Luke_sbl.txt")):
    for l in Path("Luke/" + f).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"Luke\.(\d+)\.(\d+)\t(.*\S)", l)
        if m: TX.setdefault((int(m[1]), int(m[2])), {})[w] = m[3].strip()
ch = vs = None     # the WEB file is laid out in paragraphs: "[v] N words", and lines that go on
for l in Path("Luke/Luke_web_clean.txt").read_text(encoding="utf-8").split("\n"):
    m, n = re.match(r"===== LUKE (\d+) =====", l), re.match(r"\[v\] (\d+) ?(.*)", l)
    if m: ch, vs = int(m[1]), None
    elif n: vs = int(n[1]); TX.setdefault((ch, vs), {})["WEB"] = n[2].strip()
    elif vs and l.strip() and l.strip() != "\u00b6": TX[ch, vs]["WEB"] = (TX[ch, vs]["WEB"] + " " + re.sub(r"^\s*\|\S+\s*", "", l).strip()).strip()
TX.pop((17, 36), None); V = sorted(TX); pos = {v: i for i, v in enumerate(V)}; assert len(V) == 1150 and all(TX[v].get("WEB") and TX[v].get("RP") for v in V) and [t(v) for v in V if "SBL" not in TX[v]] == ["23:17"], (len(V), [t(v) for v in V if len(TX[v]) < 3][:9])
T = Path("Luke/decision_trail/readers"); RV = {w: {x["decision_id"]: x for x in J(T / w / ("review_%s.json" % w))["rows"]} for w in ("RS", "RF")}; NM = {"RS": "the Sonnet blind reader", "RF": "the Fable blind reader"}; CUT, UNS, RAW = {}, {}, {}
for w, lanes in (("RS", ("S1", "S2", "S3", "J")), ("RF", ("F1", "F2", "F3"))):
    CUT[w], UNS[w], RAW[w] = set(), set(), []
    for l in lanes:
        for p in sorted((T / w / l).glob("S[0-9][0-9].json")):
            d = J(p); u = [x if isinstance(x, str) else x["seam"] for x in d["unsure"]]; CUT[w] |= set(d["seams"]); UNS[w] |= set(u); RAW[w].append((l, p.name, d["seams"], u))
DG = {}
for q in sorted(glob.glob("Luke/review/r1/confirm_v3/C[0-9]/D[0-9][0-9].json")):
    for x in J(q)["places"]: DG[x["at"]] = x
IT = {x["n"]: x for x in J(sys.argv[14])["items"]}; RU = J("Luke/decision_trail/ruling_21/ruling.json"); rule = {x["seam"]: x for x in RU["ruling_before_the_rows"]["rulings"]}
CR = [x for p in ("Luke/close/confirm.step_1.json", "Luke/review/r1/confirm_signs/S1/confirm.json", "Luke/review/r1/confirm_signs/S2/confirm.json", "Luke/review/r1/confirm_last/L1/confirm.json", *sys.argv[15:]) for x in J(p)["rows"]]
PR = J("Luke/decision_trail/readers/RS/partial_reads.v1.json")
own = lambda k: "M8-Luke-123" if k == "M8-Luke-149" else k  # noqa: E731
for k, e in E.items():     # every quoted position stands word for word in its owner's own file
    for p in e["positions"]:
        w = "RS" if p["who"].startswith("Sonnet, blind") else "RF" if p["who"].startswith("Fable, blind") else None
        if w: x = RV[w][own(k)]; assert p["evidence"] == "Strongest rival: " + x["strongest_rival"] + (" Note: " + x["note"] if x.get("note") else "") and x["verdict"] in p["view"] and x["closeness"] in p["view"], (k, p["who"])
        elif "confirm reader" in p["who"]: assert p["evidence"] == "It named no fault in this row." or any(p["evidence"] in (x.get("note"), x.get("why")) for x in CR if x["decision_id"] == k), (k, p["who"])
        elif "judge" in p["who"]: assert any(p["evidence"] == x["decided_by"] + " What would change it: " + x["what_would_change_it"] for x in rule.values()), (k, p["who"])
rest = [k for k in ids if k not in E]; sample = OT["sample"]; PIN = [(x["part"], x["ids"]) for x in OT["parts"]]; PIN += [(PIN[-1][0] + 1, ADD)] if ADD else []; todo = [k for _, z in PIN for k in z]; assert all(k in E or k in sample for k in todo) and not any(k in E for k in sample); files, parts = {}, []; LIC = re.compile(r"\n?(?:Greek witnesses: Robinson-Pierpont Byzantine Textform \(Unlicense\), primary; SBLGNT \(CC BY 4\.0\), secondary; their attribution terms travel with any quotation|World English Bible \(WEB\); its attribution terms travel with any quotation)\.?")
def put(n, x): (OUT / n).open("xb").write(x.encode("utf-8")); files[n] = hashlib.sha256(x.encode("utf-8")).hexdigest(); return n
sm = lambda a, b: t(a) + "/" + t(b)  # noqa: E731
def edge(k): a, b = ab(k); i = idx[k]; return ([sm(ab(ids[i - 1])[1], a)] if i else []) + ([sm(b, ab(ids[i + 1])[0])] if i + 1 < len(ids) else [])
key = lambda s: tuple(map(int, s.split("/")[1].split(":"))); ALL = {s for k in ids for s in edge(k)}  # noqa: E731
SBF = J(sys.argv[12]); told = lambda w, s: " (it had been shown this place)" if SBF["shown_to_either"].get(s.split("/")[1], {}).get("Sonnet" if w == "RS" else "Fable") else " (its sitting on the joins had been shown this place)" if w == "RS" and s.split("/")[1] in SBF["sittings"]["J"]["shown"] else ""  # noqa: E731
def say(w, s): return say0(w, s) + told(w, s)
def say0(w, s): return ("drew a break" + (", and listed it as unsure" if s in UNS[w] else "")) if s in CUT[w] else "unsure" if s in UNS[w] else "no mark"
def conf(s): x = DG.get(s.split("/")[1]); return "not asked" if not x else x["turn"] + (" (it had been shown this place)" if s.split("/")[1] in SBF["confirm_readers"]["asked_ours_shown"] else "")
def table(S): return ["| place | the Sonnet blind reader | the Fable blind reader | the first confirm readers: does the thought turn there? |", "|---|---|---|---|"] + ["| %s%s | %s | %s | %s |" % (s, "" if s in ALL else " (no break of ours)", say("RS", s), say("RF", s), conf(s)) for s in sorted(S, key=key)]
def marks(k): a, b = ab(k); return table(set(edge(k)) | {s for w in CUT for s in CUT[w] | UNS[w] if a < key(s) <= b})
for n, ks in PIN:
    near = {pos[x] + d for k in ks for x, s in ((ab(k)[0], (-1, 0)), (ab(k)[1], (0, 1))) for d in s if 0 <= pos[x] + d < len(V)}; o = ["# Record check, part %d: the text and the reasons" % n, "", "RP = Robinson-Pierpont, the first Greek witness. SBL = SBLGNT, the second. WEB = World English Bible. The WEB is printed for every verse of these passages; the Greek is printed here for the verses at each edge, and whole in the two Greek files your brief names. The passage's own notes are whole but for the closing lines on the licences of the texts, which say the same in every passage.", ""]
    for k in ks:
        r = BY[k]; a, b = ab(k); o += ["## %s, %s to %s" % (k, t(a), t(b)), "", "Confidence: %s. Kind of passage: %s." % (r["confidence"], r["literature_type_guess"]), "", "**Why it begins and ends here**: " + r["boundary_rationale"], "", "**The best rival, and why it was refused**: " + r["strongest_rejected_alternative"], "", "**The passage's own notes**: " + LIC.sub("", r["device_notes"] if isinstance(r["device_notes"], str) else " ".join(r["device_notes"])).strip(), "", "**The text**", ""]
        for i in range(max(0, pos[a] - 1), min(len(V), pos[b] + 2)):
            v = V[i]; o.append("%s%s WEB: %s" % (t(v), "" if a <= v <= b else " (outside)", TX[v]["WEB"]))
            if i in near: o += ["    RP: " + TX[v]["RP"], "    SBL: " + TX[v].get("SBL", "(SBLGNT does not print this verse)")]
        o.append("")
    f1 = put("Q%02d_reasons.md" % n, "\n".join(o)); o = ["# Record check, part %d: the records, the entries and the stories" % n, ""]
    for k in ks:
        a, b = ab(k); o += ["## %s, %s to %s" % (k, t(a), t(b)), ""]
        if k not in E: o += ["(This passage is not on the list of hard decisions. It has no entry; it is here so that its reasons are graded.)", ""]; continue
        e = E[k]; o += ["### The records", "", "**First marks, made before any of our rows was shown**", ""] + marks(k) + [""] + ["The first confirm readers' reasons at these places, given before they saw the rows of that part:", ""] + (["- at %s: %s. %s" % (v, DG[v]["turn"], DG[v].get("why") or "(no reason given)") for v in dict.fromkeys(s.split("/")[1] for s in sorted(set(edge(k)) | {s for w in CUT for s in CUT[w] | UNS[w] if a < key(s) <= b}, key=key)) if v in DG] or ["- not asked at any of them"]) + [""] + (["**Two Sonnet sittings read this passage**: " + json.dumps(PR, ensure_ascii=False), ""] if PR["decision_id"] == k else [])
        for w in ("RS", "RF"):
            x = RV[w][own(k)]; o += ["**%s, after reading the row**: verdict %s, boundary %s, closeness: %s. Strongest rival: %s%s%s" % (NM[w][0].upper() + NM[w][1:], x["verdict"], x["boundary"], x["closeness"], x["strongest_rival"], " Note: " + x["note"] if x.get("note") else " It left no note.", " Claims it called wrong: " + json.dumps(x["claims_wrong"], ensure_ascii=False) if x["claims_wrong"] else " It called no claim wrong."), ""]
        for p in e["positions"]:
            if "judge" in p["who"] or "confirm" in p["who"]: o += ["**%s**: %s. %s" % (p["who"], p["view"].rstrip("."), p["evidence"]), ""]
        for i in e["before_after"].get("fix_list_items", []): x = IT[i["n"]]; o += ["**Change asked for, number %d, by %s**: %s%s" % (i["n"], x["source"], i["what_was_wrong"], " It stands now: " + x["stands_now"] if x.get("stands_now") else ""), ""]
        o += ["### The entry", "", "- Listed because: " + "; ".join(e["listed_because"]), "- Limit on the first marks: " + e.get("first_marks_limit", "none: no reader had been shown a place in this passage or at its edges"), "- Escalation: " + e["escalation"], "- Ruling, by: " + e["ruling"]["by"], "- Ruling, decision: " + e["ruling"]["decision"], "- Ruling, reason: " + e["ruling"]["reason"], "- Before and after: %s; %s; fields reworded: %s" % (e["before_after"]["verses_before"], e["before_after"]["verses_after"], ", ".join(e["before_after"]["fields_reworded_in_the_fix_pass"]) or "none"), "- Outcome: " + e["outcome"], "- What would change it: " + e["would_change_it"], "- Still open: " + e["still_open"], "", "### The story", "", e["story"], ""]
    f2 = put("Q%02d_records.md" % n, "\n".join(o)); parts.append({"part": n, "files": [f1, f2], "ids": ks, "no_entry": [k for k in ks if k not in E]})
put("Q_marks.md", "\n".join(["# Every first mark in Luke", "", "The two blind readers made their marks packet by packet before any of our rows was shown to them. The first confirm readers were asked later, at a list of places that mixed our breaks with others, before the rows of that part were shown; they had read the book plan. \"yes\", \"close\" and \"no\" are their answers.", "", "Where a reader had been shown a place before it marked its own divisions, the table says so: the edge of a packet of text, an example in its instructions, or, for the confirm readers, the book plan. A mark there is not independent. Every reader also saw SBLGNT's capital letters at the start of 242 verses, most of them probably that edition's own paragraph openings.", ""] + table(ALL | CUT["RS"] | CUT["RF"] | UNS["RS"] | UNS["RF"]) + [""]))
FO = J(T / "first_marks_order.v1.json")["readers"]; pk = []
for f in sorted(glob.glob("Luke/review/r1/packets/P[0-9][0-9]_text.md") + [f for f in glob.glob("Luke/review/r1/joins/**/*.md", recursive=True) if "text" in f]): h = re.findall(r"(?m)^#+ (\d+:\d+)|^(\d+:\d+) ", Path(f).read_text(encoding="utf-8")); h = [x or y for x, y in h]; pk.append("- %s: %s to %s printed; its title names its own stretch, %s" % (Path(f).name, h[0], h[-1], re.match(r"# Packet \d\d, text: Luke (\S+)\n", Path(f).read_text(encoding="utf-8"))[1]))
o = ["# Sources: the packets, the first lists, and when they were saved", "", "## 1. The packets the blind readers read, first and last verse printed", ""] + pk + ["", "A verse outside a packet's own stretch is printed with the word (context) beside it. So the title and those marks showed the reader where the stretch began and ended, and that is what the limit lines in the entries mean by a new packet that began at a place. Neighbouring packets share a few verses, so that each packet edge stands inside another packet or a join packet. A reader could mark a place only in a packet that printed both its verses.", "", "## 2. When each first list was saved, and when rows and plan were first shown", ""]
for r_, x in FO.items(): o.append("- %s: %s" % (r_, json.dumps({k: v for k, v in x.items()}, ensure_ascii=False)))
o += ["", "## 3. The first lists, as the readers saved them", ""]
for w in ("RS", "RF"): o += ["**%s**" % (NM[w][0].upper() + NM[w][1:]), ""] + ["- run %s, %s: breaks %s; unsure %s" % (l, f, ", ".join(s), ", ".join(u) or "none") for l, f, s, u in RAW[w]] + [""]
put("Q_sources.md", "\n".join(o)); GR = J(gp); assert GR["rows_sha256"] == sha(rp); GP = GR["pairs"]; pw = lambda x: "%s, %s" % (x["word"], "; ".join("%s %s" % z for z in x["reads"].items()))  # noqa: E731
o = ["# Record check, the last part", "", "## 1. The %d passages that are not on the list of hard decisions" % len(rest), "", "A passage belongs on the list if its confidence is medium_low or low, if a reader asked for a change of boundary or a confirm reader failed it, if a blind reader first divided it differently, held one of its edges or a place inside it unsure, or called its boundary very close, if its boundary moved, or if a question about it was sent on. A confirm reader's \"close\" alone does not put a passage on the list, and neither does a correction of words that only the coordinating session asked for.", ""]
for k in rest:
    a, b = ab(k); o += ["### %s, %s to %s, confidence %s" % (k, t(a), t(b), BY[k]["confidence"]), ""] + marks(k) + [""]
    for w in ("RS", "RF"): x = RV[w][own(k)]; o += ["%s: %s, closeness %s. %s" % (NM[w][0].upper() + NM[w][1:], x["verdict"], x["closeness"], x["note"] or "(no note)")]
    o += ["%s: %s. %s" % ("Confirm reader", x["verdict"], x.get("note") or "(no note)") for x in CR if x["decision_id"] == k] + [""]
o += ["## 2. The %d Greek words that the two editions parse differently" % len(GP), "", "For each: is the answer to \"does the boundary rest on it\" true?", ""]
for i, x in enumerate(GP, 1): r = BY[x["decision_id"]]; o.append("%d. %s, in %s (%s to %s): RP %s; SBLGNT %s. Differs in %s. Does the boundary rest on it? %s" % (i, x["verse"].replace("Luke.", "").replace(".", ":"), x["decision_id"], t(ab(x["decision_id"])[0]), t(ab(x["decision_id"])[1]), pw(x["rp"]), pw(x["sblgnt"]), ", ".join(x["differs_in"]), x["boundary_rests_on_it"]))
o += ["", "## 3. The opening of DISPUTES_Luke.md, the page a visitor reads first", "", Path(page).read_text(encoding="utf-8").split("\n## 1.")[0], ""]; o += ["## 4. %d entries of other parts whose line on what was sent on was wrong, and has been corrected" % len(COR), "", "The first three readers read an earlier version of the record. These entries said that no question was sent on, because a script showed a question that names several passages on one of them only. Each reader's question is printed here whole, as it stands in the reader's own file. Is the new line true, and does it leave out a question that names the passage?", ""]
RQ4 = [(w, x["verse"], x["what"]) for w in ("RS", "RF") for x in J(T / w / ("review_%s.json" % w))["end_review"]]
for i, k in enumerate(COR, 1):
    a, b = ab(k); lo, hi = (a[0], a[1] - 3), (b[0], b[1] + 3); o += ["### %d. %s, %s to %s" % (i, k, t(a), t(b)), "", "- Old line: " + OLD[k]["escalation"], "- New line: " + E[k]["escalation"], "- Listed because: " + "; ".join(E[k]["listed_because"]), "- Still open: " + E[k]["still_open"], "", "Every question that either blind reader filed at a verse of this passage, or at one of the three verses before or after it:", ""] + (["- %s, filed at %s: %s" % (NM[w], v, x) for w, v, x in RQ4 if lo <= tuple(map(int, re.findall(r"\d+", v)[:2])) <= hi] or ["- none"]) + [""]
put("Q_last.md", "\n".join(o)); size = {f: (OUT / f).stat().st_size for f in files}; tot = [sum(size[f] for f in p["files"]) for p in parts]; lanes, cur, acc = [], [], 0
lanes = {int(sys.argv[13][1:]): parts}
for i, pp in lanes.items():
    end = False; ff = ["Q_marks.md", "Q_sources.md"] + [f for p in pp for f in p["files"]] + (["Q_last.md"] if end else []); d = {"schema": "m8_record_todo.v1", "book": "Luke", "reader": "K%d" % i, "readers": NR, "others": len(COR) if end else 0, "rows_sha256": sha(rp), "disputes_sha256": sha(dp), "greek_sha256": sha(gp), "page_sha256": sha(page), "words": len(GP), "not_listed": rest, "parts": pp, "last_part": end, "ids": [k for p in pp for k in p["ids"]], "sample": [k for p in pp for k in p["no_entry"]], "files": {f: files[f] for f in ff}, "bytes": sum(size[f] for f in ff)}
    (OUT / ("todo_K%d.json" % i)).open("xb").write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print("K%d" % i, "parts", pp[0]["part"], "-", pp[-1]["part"], "passages", len(d["ids"]), "sample", d["sample"], "bytes", d["bytes"])
print("hard", len(E), "not listed", len(rest), "| all bytes", sum(size.values()), "| marks", size["Q_marks.md"], "sources", size["Q_sources.md"], "last", size["Q_last.md"], "| part sizes", [(size[p["files"][0]] // 1000, size[p["files"][1]] // 1000) for p in parts])
