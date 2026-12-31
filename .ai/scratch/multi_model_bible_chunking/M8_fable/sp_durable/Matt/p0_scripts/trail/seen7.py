"""Which breaks of our rows each reader had been shown before it saved its own division, and how; and how many of our breaks it marked, with and without those places. MEASURED from the runs' own records (prompt and tool results up to the moment of saving). A confirm reader's break counts at the first part whose text holds it; a blind reader's in all its packets together, since all were saved before any row was shown.
Ways of showing: list = a range in the brief's list of packets; context = the "(context)" marks of a text file start or stop there; ends = a text file or a passage in it begins or ends exactly there; opened = a range that begins or ends there in anything of ours that the reader had opened before (rows of an earlier part, the tools' lists).
named, plan = the brief, or the plan's section on the witnesses, read before, names the first verse of one of our passages.
seen7 (mk_seen7.v2.py, R207): the blind readers are scored against the final breaks; the output names the file it corrects.
usage: seen7.py SP SUBAGENTS OUT.json FINAL_ROWS.jsonl CORRECTS.json"""
import collections, json, re, sys
from pathlib import Path
B, P = Path(sys.argv[1]) / "Matt", Path(sys.argv[2]); J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); rows = lambda n: [json.loads(l) for l in (B / "review/r1" / n).read_text(encoding="utf-8").split("\n") if l]
k = lambda v: tuple(map(int, v.split(":"))); s = lambda t: "%d:%d" % t; V = [tuple(map(int, l.split("\t")[0].split(".")[1:])) for l in (B / "Matt_rp.txt").read_text(encoding="utf-8").split("\n") if l.startswith("Matt.")]; ix = {v: i for i, v in enumerate(V)}
sp = lambda r: [tuple(map(int, z)) for z in re.findall(r"Matt\.(\d+)\.(\d+)", r["span"])]; BR = lambda R: {ix[sp(b)[0]]: s(V[ix[sp(b)[0]] - 1]) + "/" + s(sp(b)[0]) for b in R[1:]}
R0, R3 = BR(rows("reviewed_rows.jsonl")), BR(rows("rows_fixed.b3.jsonl"))
assert len(sys.argv) == 6, "seen7 needs FINAL_ROWS and CORRECTS"; FINAL = BR([json.loads(l) for l in Path(sys.argv[4]).read_text(encoding="utf-8").split("\n") if l])  # R207
RNG = [(re.compile(r"Matt\.(\d+)\.(\d+)-(?:Matt\.)?(\d+)\.(\d+)"), 4), (re.compile(r"(?<![\d:.])(\d+):(\d+)\s*[-–]\s*(\d+):(\d+)"), 4), (re.compile(r"(?<![\d:.])(\d+):(\d+)[-–](\d+)(?![\d:])"), 3), (re.compile(r"(?<![\d:.])(\d+):(\d+)/(\d+):(\d+)"), 0)]
def ranges(t):
    o = set()
    for rx, n in RNG:
        for m in rx.finditer(t):
            g = list(map(int, m.groups())); a = (g[0], g[1]); b = (g[2], g[3]) if n != 3 else (g[0], g[2])
            if a in ix and b in ix and ix[a] <= ix[b]: o |= {ix[b]} if n == 0 else {ix[a], ix[b] + 1}
    return o
def named(t, seen, ours, yes, how="named"):
    for m in re.finditer(r"(?<![\d:.-])(\d+):(\d+)(?![\d:])", t) if yes else []:
        v = tuple(map(int, m.groups()))
        if ix.get(v) in ours: seen[ix[v]].add(how)
def events(rec):
    use = {}; told = False
    for l in open(rec, encoding="utf-8"):
        x = json.loads(l)
        if x.get("type") not in ("user", "assistant"): continue
        c = (x.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else [{"type": "text", "text": c or ""}]:
            if b.get("type") == "tool_use": use[b["id"]] = json.dumps(b["input"], ensure_ascii=False).replace("\\\\", "/").replace("\\", "/"); yield "use", use[b["id"]], b["name"]
            elif b.get("type") == "tool_result":
                t = b.get("content"); yield "got", t if isinstance(t, str) else "\n".join(q.get("text", "") for q in t or [] if isinstance(q, dict)), use.get(b.get("tool_use_id"), "")
            elif b.get("type") == "text" and x["type"] == "user" and not told: told = True; yield "got", b["text"], "PROMPT"  # later user texts are the run's own summaries
def edges(t):
    H = [(tuple(map(int, m.group(1, 2))), bool(m.group(3))) for m in re.finditer(r"^\s*(?:\d+\t)?## (\d+):(\d+)( \(context\))?\s*$", t, re.M)]; H = [(v, c) for v, c in H if v in ix]; ends, ctx = set(), set()
    for n, (v, c) in enumerate(H):
        if n == 0 or ix[H[n - 1][0]] != ix[v] - 1: ends |= {ix[v]} | ({ix[H[n - 1][0]] + 1} if n else set())
        elif H[n - 1][1] != c: ctx.add(ix[v])
    if H: ends.add(ix[H[-1][0]] + 1)
    return ends, ctx, {ix[v] for v, _ in H}
rec = {x["lane"]: x["agent_id"] for x in map(json.loads, (B / "matt_review_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines()) if x["record_kind"] == "launch"}
import hashlib
out = {"schema": "m8_matt_shown_before.v1", "book": "Matt", "corrects": {"path": Path(sys.argv[5]).relative_to(B).as_posix(), "sha256": hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest(), "ruling": "R207 (2026-12-22T17:23:49Z)", "what_was_wrong": "It scored the two blind readers against our first-draft breaks (reviewed_rows.jsonl), so a break adopted after their read could not count as drawn by them. 24:2/24:3, which the blind Fable reader drew in decision_trail/readers/RF/F3/S10.json (under seams, and also under unsure), was listed as drawn by no reader, making 23 instead of 22. This file scores both blind readers against the final breaks (%s); the confirm readers are scored as before, against the rows they were shown (b3; b4 for C5)." % Path(sys.argv[4]).relative_to(B).as_posix(), "made_by": "p0_scripts/trail/seen7.py (made by mk_seen7.v2.py from seen6.py)"}, "how": __doc__.split("\n")[0], "ways": " ".join(__doc__.split("\n")[1:3]), "readers": {}}
def run(name, lanes, ours):
    seen, marked, asked, unsure = collections.defaultdict(set), set(), set(), set(); files = []
    first = {}
    for lane, folder, nums, letter in lanes:
        seen = collections.defaultdict(set)
        ev = list(events(P / ("agent-%s.jsonl" % rec[lane])))
        for n in nums:
            f = "%s%02d.json" % (letter, n)
            cut = max(i for i, (a, t, w) in enumerate(ev) if a == "use" and f in t and ("seams" in t)) if letter == "S" else next(i for i, (a, t, w) in enumerate(ev) if a == "use" and f in t and (w == "Write" or (w == "Bash" and re.search(r">\s*" + re.escape(f), t)))) if lane in ALL_FIRST else next(i for i, (a, t, w) in enumerate(ev) if a == "got" and w != "PROMPT" and "BRIEF_" not in w and re.search(r"P%02d_rows\.md|Confirm packet %d of \d+, rows" % (n, n), t))
            txt = None
            for a, t, w in ev[:cut]:
                if a != "got": continue
                if "P%02d_text.md" % n in w and "## " in t:
                    e, c, vs = edges(t); txt = (txt or set()) | vs; [seen[(q)].add("ends") for q in e]; [seen[q].add("context") for q in c]
                elif "_text.md" in w and "## " in t:
                    e, c, vs = edges(t); [seen[q].add("context") for q in c]
                elif "BRIEF_" in w or w == "PROMPT": [seen[q].add("list") for q in ranges(t)]; named(t, seen, ours, "BRIEF_" in w)
                elif ("_rows.md" in w or "open_part.py" in w or "book_strategy" in w or "reviewed_rows" in w): [seen[(q)].add("opened") for q in ranges(t)]; named(t, seen, ours, "book_strategy" in w, "plan")
            assert txt, (lane, n); files.append(f); inner = {q for q in txt if q - 1 in txt}
            x = J(folder / f)
            if letter == "S":
                m = {ix[k(z.split("/")[1])] for z in x["seams"]}; u = {ix[k(z.split("/")[1])] for z in x["unsure"]}; asked |= {q for q in inner} | m
            else: m = {ix[k(z["at"])] for g in x["passages"] for z in g["starts"]}; u = {ix[k(z if isinstance(z, str) else z.get("at", "1:1"))] for g in x["passages"] for z in g.get("doubts") or g.get("unsure") or []}; asked |= inner
            marked |= m; unsure |= u
            for q in inner | m:
                if q not in first: first[q] = (sorted(seen.get(q, ())), q in m, f)
                elif letter == "S": first[q] = (sorted(set(first[q][0]) | seen.get(q, set())), first[q][1] or q in m, first[q][2])  # both files were saved before any row was shown
                elif q in m and q not in ours and not first[q][1]: first[q] = (first[q][0], True, f)
    S = {q: v[0] for q, v in first.items()}; marked = {q for q, v in first.items() if v[1]}; bs = {q for q in ours if q in first}; sh = {q for q in bs if S.get(q)}; pc = lambda a, b: "%d of %d (%.0f%%)" % (len(a), len(b), 100 * len(a) / max(1, len(b))); un = bs - sh; extra = marked - set(ours)
    by = collections.Counter(w for q in sh for w in S[q]); r = {"division_files": files, "our_breaks_in_its_text": len(bs), "shown_before": len(sh), "shown_by_way": dict(by), "marked_all": pc(bs & marked, bs), "marked_without_shown": pc(un & marked, un), "marked_among_shown": pc(sh & marked, sh), "its_breaks_that_we_lack": len(extra), "its_breaks_that_stand_with_us_all": pc(marked & set(ours), marked), "its_breaks_that_stand_with_us_without_shown": pc((marked - set(S)) & set(ours) | {q for q in marked & set(ours) if not S.get(q)}, {q for q in marked if not S.get(q)}),
         "shown_places": {ours[q]: sorted(S[q]) for q in sorted(sh)}}
    out["readers"][name] = r; DR[name] = {q: (q in marked, sorted(S.get(q, ())), q in unsure) for q in bs}; print(name, {a: b for a, b in r.items() if a not in ("shown_places", "division_files")})
ALL_FIRST = {"CONFIRM_C5", "CONFIRM_C6"}  # these divided all their texts before any row, so the first saving of each file is the moment that counts
SE, DR = {}, {}; D = B / "decision_trail/readers"
run("blind Sonnet reader", [("READER_S1", D / "RS/S1", (1, 2, 3, 4, 91), "S"), ("READER_S2", D / "RS/S2", (5, 6, 7, 8, 92), "S"), ("READER_S3", D / "RS/S3", (9, 10, 11, 12), "S")], FINAL)  # R207: was R0
run("blind Fable reader", [("READER_F1", D / "RF/F1", (1, 2, 3, 4, 91), "S"), ("READER_F2", D / "RF/F2", (5, 6, 7, 8, 92), "S"), ("READER_F3", D / "RF/F3", (9, 10, 11, 12), "S")], FINAL)  # R207: was R0
for n, p in ((1, range(1, 8)), (2, range(8, 15)), (3, range(15, 22)), (4, range(22, 30))): run("confirm reader C%d" % n, [("CONFIRM_C%d" % n, B / ("review/r1/confirm/C%d" % n), p, "E")], R3)
for n, p, rs in ((5, range(30, 34), "rows_fixed.b4.jsonl"), (6, range(34, 36), "rows_fixed.b5.jsonl")): run("confirm reader C%d" % n, [("CONFIRM_C%d" % n, B / ("review/r1/confirm/C%d" % n), p, "E")], BR(rows(rs)))
final = set(R3) if len(sys.argv) < 5 else set(BR([json.loads(l) for l in Path(sys.argv[4]).read_text(encoding="utf-8").split("\n") if l])); O = []
for q in sorted(final):
    dr = {n: d[q] for n, d in DR.items() if q in d and d[q][0]}
    if dr and all(w for _, w, _ in dr.values()): O.append({"break": s(V[q - 1]) + "/" + s(V[q]), "drawn_first_by": {n: w for n, (_, w, _) in dr.items()}, "marked_unsure_by": sorted(n for n, (_, _, u) in dr.items() if u), "had_it_in_the_text_and_did_not_draw_it": {n: {"shown": d[q][1], "marked_unsure": d[q][2]} for n, d in DR.items() if q in d and not d[q][0]}})
none = [s(V[q - 1]) + "/" + s(V[q]) for q in sorted(final) if not any(q in d and d[q][0] for d in DR.values())]
out["drawn_first_only_by_readers_who_had_been_shown_it"] = O; out["drawn_first_by_no_reader"] = none; print(len(final), "breaks now;", len(O), "drawn only where shown;", len(none), "drawn by none"); [print(o["break"], {n[-6:]: "+".join(w) for n, w in o["drawn_first_by"].items()}, "unsure:", [x[-6:] for x in o["marked_unsure_by"]], "not drawn by:", {n[-6:]: v["marked_unsure"] for n, v in o["had_it_in_the_text_and_did_not_draw_it"].items()}) for o in O]
open(sys.argv[3], "wb").write((json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
