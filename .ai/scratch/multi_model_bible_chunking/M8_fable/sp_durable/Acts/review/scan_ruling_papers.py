"""What could the Acts judge learn about the disputed place, or about our breaks in its stretch, before its own division is frozen? Read-only; prints one JSON report.
It scans every paper of the first sitting: the launch message, the first brief, the method lines that brief names, RULING_rules.md, RULING_text.md, todo_first.json,
the continuation contract and the ledger lines the brief names. It uses the functions of Acts/review/scan_giveaways.py (the readers' scan) and refuses (exit 1) on:
  S  a place inside the shown verses, in any paper but the text file, other than the two bare ranges the papers name; or any seam written with a slash in the
     launch message, the brief or todo_first.json (a seam elsewhere in the book, in the rules or the method, is listed below with the other places);
  C  a context mark of the readers' kind, or a count of rows, units, seams or breaks;
  T  in the text file: a heading that is not a bare verse, a gap or repeat in the verses, a Greek capital, a number or mark inside a verse, an opening quotation mark
     repeated inside a running speech, or a line that is neither a verse nor one of the four header lines;
  E  an end of the shown verses or of the stretch to divide within NEAR verses of an edge of our rows;
  M  a model's name in the rules or the text, or the words of the case ("for a cut", "no cut") or of the rows' fields anywhere before the division.
It lists, without refusing, every place outside the shown verses that the papers name, so that a reader of the report can see them.
usage: scan_ruling_papers.py ROWS.jsonl PACKET_DIR SHOW_DIR      (SHOW_DIR holds BRIEF_RULING.md and launch_message_RULING.txt, as build_ruling_launch.py --show writes them)"""
import json, os, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); NEAR = 3
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); sys.path.insert(0, str(SP / "Acts/review"))
import scan_giveaways as sg  # noqa: E402
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]; P, SH = Path(sys.argv[2]), Path(sys.argv[3]); rd = lambda p: Path(p).read_text(encoding="utf-8")  # noqa: E731
cv = lambda s: tuple(int(x) for x in s.split(".")[1:]); V = [cv(l.split("\t")[0]) for l in rd(SP / "Acts/Acts_rp.txt").split("\n") if l.startswith("Acts.")]; ix = {v: i for i, v in enumerate(V)}  # noqa: E731
starts = {ix[cv(r["span"].split("-")[0])] for r in rows[1:]}  # a break stands before each of these verses
brief, msg, text = rd(SH / "BRIEF_RULING.md"), rd(SH / "launch_message_RULING.txt"), rd(P / "RULING_text.md")
heads = [tuple(map(int, m)) for m in re.findall(r"(?m)^## (\d+):(\d+)$", text)]; lo, hi = heads[0], heads[-1]
fw = [tuple(map(int, x)) for x in re.findall(r"(\d+):(\d+)", json.dumps(json.loads(rd(P / "todo_first.json"))["first_window"]).replace(".", ":"))]
fw = [tuple(map(int, re.findall(r"\d+", x)[-2:])) for x in json.loads(rd(P / "todo_first.json"))["first_window"]]
ml = re.search(r"CHUNKING_METHOD\.v9\.md`, lines (\d+)-(\d+)", brief) or re.search(r"lines (\d+)-(\d+) and no other part", brief); M = rd(SP.parent / "BIBLE_CHUNKING_METHOD.v9.md").split("\n")
ll = re.search(r"LEDGER\.v1\.md`: READ lines (\d+)-(\d+) and (\d+)-(\d+)", brief); L = rd(SP.parent / "ERROR_PATTERN_LEDGER.v1.md").split("\n")
papers = {"launch message": msg, "first brief": brief, "method lines %s-%s" % (ml[1], ml[2]): "\n".join(M[int(ml[1]) - 1:int(ml[2])]), "RULING_rules.md": rd(P / "RULING_rules.md"),
          "todo_first.json": rd(P / "todo_first.json"), "continuation contract": rd(SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md"), "ledger lines": "\n".join(L[int(ll[1]) - 1:int(ll[2])] + L[int(ll[3]) - 1:int(ll[4])])}
allow = ["%d:%d-%d:%d" % (*lo, *hi), "%d:%d-%d:%d" % (*fw[0], *fw[1])]; F = []; outside = {}
inshow = lambda c, v: (c, v) in ix and ix[lo] <= ix[(c, v)] <= ix[hi]  # noqa: E731
for name, t in papers.items():
    p = sg.prose(t, allow)
    for ref, ctx in p["places"]:
        g = [int(x) for x in re.findall(r"\d+", ref)]
        if inshow(g[0], g[1]) or (len(g) == 4 and inshow(g[2], g[3])) or (len(g) == 3 and inshow(g[0], g[2])): F.append("S %s names %s: %s" % (name, ref, ctx))
        else: outside.setdefault(name, []).append(ref)
    if re.search(r"(?<![\d:])\d+:\d+/\d+:\d+", t) and name in ("launch message", "first brief", "todo_first.json"): F.append("S %s writes a seam with a slash: %s" % (name, re.findall(r"(?<![\d:])\d+:\d+/\d+:\d+", t)[:3]))
    known = [c for c in p["counts"] if not any(k in c for k in sg.KNOWN)]
    if p["context_marks"]: F.append("C %s has a context mark: %s" % (name, p["context_marks"][:2]))
    if known: F.append("C %s gives a count: %s" % (name, known[:2]))
    low = t.lower()
    for x in ("for a cut", "no cut", "the case for", "rows 1", "m8-acts", "decision_id", "boundary_rationale", "unit_type\":", "reviewed_rows"):
        if x in low and not (name == "first brief" and x == "reviewed_rows"): F.append("M %s has the words %r" % (name, x))
for name in ("RULING_rules.md",):
    if re.search(r"claude-|fable|opus|sonnet|grader", papers[name], re.I): F.append("M the rules name a model")
if re.search(r"claude-|fable|opus|sonnet|grader", text, re.I): F.append("M the text file names a model")
# T: the text file
other = [l for l in text.split("\n") if l and not re.match(r"## \d+:\d+$|(?:RP|SBL|WEB): ", l)]
if len(other) != 4 or not other[0].startswith("# Ruling packet, text"): F.append("T lines that are no verse: %r" % [x[:60] for x in other[:6]])
if len(heads) != len(re.findall(r"(?m)^## ", text)): F.append("T a heading is not a bare verse")
if [ix[h] for h in heads] != list(range(ix[lo], ix[hi] + 1)): F.append("T the verses are not every verse from %d:%d to %d:%d once, in order" % (*lo, *hi))
for l in text.split("\n"):
    if re.match(r"(?:RP|SBL|WEB): ", l) and (re.search(r"\d", l) or sg.MARK.search(l) or "¶" in l): F.append("T a number or mark inside a verse: %s" % l[:70])
big = [l[:50] for l in text.split("\n") if re.match(r"(?:RP|SBL): ", l) and sg.capital(l)]
if big: F.append("T %d Greek lines with a capital, first: %s" % (len(big), big[0]))
op = False
for l in text.split("\n"):
    if not l.startswith("WEB: "): continue
    if op and l.startswith("WEB: “"): F.append("T an opening mark repeated inside a speech: %s" % l[:50])
    for c in l: op = True if c == "“" else False if c == "”" else op
# Letter by letter against the editions, loaded by acts_lib (not by the builder): a Greek letter may differ only where the edition has a capital and the file the same letter
# small; the WEB may differ only by opening quotation marks left out, and the scan lists each verse where one is.
import unicodedata  # noqa: E402
sys.path.insert(0, str(SP / "Acts/tools")); import acts_lib  # noqa: E402
W = acts_lib.load_witnesses(); sq = lambda s: unicodedata.normalize("NFC", " ".join(s.split()))  # noqa: E731
lines = {}; cur = None
for l in text.split("\n"):
    m = re.match(r"## (\d+):(\d+)$", l)
    if m: cur = (int(m[1]), int(m[2])); continue
    m = re.match(r"(RP|SBL|WEB): (.*)$", l)
    if m and cur: lines[(cur, m[1])] = m[2]
web_marks_left_out = []
for v in heads:
    for k, w_ in (("RP", "rp"), ("SBL", "sbl")):
        a_, b_ = sq(lines.get((v, k), "")), sq(W[w_].get(v, ""))
        if b_ == "" and a_.startswith("(this edition"): continue
        if len(a_) != len(b_) or any(x != y and not (y != y.lower() and x == y.lower()) for x, y in zip(a_, b_)): F.append("T %s %d:%d is not the edition's text in small letters" % (k, *v))
    a_, b_ = sq(lines.get((v, "WEB"), "")), sq(W["web"].get(v, ""))
    if a_ != b_:
        if a_ == b_.replace("“", "", b_.count("“") - a_.count("“")) or re.sub("“", "", a_) == re.sub("“", "", b_): web_marks_left_out.append("%d:%d" % v)
        else: F.append("T WEB %d:%d differs from the edition in more than opening marks" % v)
per = [l for l in text.split("\n") if l.startswith(("RP: ", "SBL: ", "WEB: "))]
if len(per) != 3 * len(heads): F.append("T not three texts under every verse (%d lines, %d verses)" % (len(per), len(heads)))
# E: the ends, measured in verses to the nearest break of ours (a break before verse i; an end at verse j: the text ends after j, a break at j+1 would meet it)
dist = {}
for what, (a, b) in (("shown verses", (lo, hi)), ("stretch to divide", tuple(fw))):
    da = min(abs(ix[a] - s) for s in starts); db = min(abs(ix[b] + 1 - s) for s in starts); dist[what] = {"%d:%d (start)" % a: da, "%d:%d (end)" % b: db}
    if da < NEAR or db < NEAR: F.append("E the %s end within %d verses of a break of ours: %s" % (what, NEAR, dist[what]))
inside = sorted("%d:%d/%d:%d" % (*V[s - 1], *V[s]) for s in starts if ix[fw[0]] < s <= ix[fw[1]])
print(json.dumps({"status": "REFUSED" if F else "PASS", "faults": F, "papers_scanned": {k: len(v.encode("utf-8")) for k, v in papers.items()} | {"RULING_text.md": len(text.encode("utf-8"))},
                  "verses_shown": len(heads), "web_opening_marks_left_out_at": web_marks_left_out, "ends_in_verses_from_our_nearest_break": dist, "our_breaks_inside_the_stretch": len(inside),
                  "places_named_outside_the_shown_verses": {k: sorted(set(v)) for k, v in outside.items()}}, ensure_ascii=False, indent=1)); sys.exit(1 if F else 0)
