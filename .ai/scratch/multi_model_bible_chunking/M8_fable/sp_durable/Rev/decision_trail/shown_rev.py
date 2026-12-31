"""shown_rev.py OUT.json: what the papers of Revelation's writer already showed of our breaks. Read only.
In Revelation no reader divided the text alone: the architect drew the 38 main divisions in the plan, the writer divided inside them with the plan before it, and every reviewer was given the writer's passages. So what is counted is what the plan and the writer's briefs name.
main: the plan draws a main division there. named: a paper writes the place as a break (5:10/5:11). edge: a paper has a verse range that ends or begins there. verse: only the number of the opening verse. none: nothing. One break counts once, under the first that applies."""
import collections, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); S = Path(__file__).resolve().parents[1]; BOOK = R / "rows_v1_final.jsonl"
tx = lambda n: collections.OrderedDict((l.split("\t", 1)[0][4:].replace(".", ":"), l.split("\t", 1)[1]) for l in (R / n).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")); RP, SB = tx("Rev_rp.txt"), tx("Rev_sbl.txt"); V = list(RP); at = {v: i for i, v in enumerate(V)}; nm = lambda i: V[i - 1] + "/" + V[i]
op = lambda p: [json.loads(l)["span"].split("-")[0][4:].replace(".", ":") for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
FINAL = [at[v] for v in op(BOOK)][1:]; FIRST = sorted(at[v] for k in range(1, 11) for v in op(R / ("writer_landed/W%d/W%d_rows.jsonl" % (k, k))))[1:]
P = json.loads((R / "strategy_plan_Rev.json").read_text(encoding="utf-8")); st = lambda x: x["start"].replace("Rev.", "").replace(".", ":"); MAIN = sorted(at[st(p)] for p in P["parents"])[1:]
PAPERS = [R / "book_strategy_Rev.md", R / "strategy_plan_Rev.json"] + [R / ("writer_lanes/BRIEF_W%d.md" % k) for k in range(1, 11)]
RANGE = re.compile(r"(?<![\d:.])(?:Rev\.)?(\d{1,2})[:.](\d{1,2})\s?[-–]\s?(?:(?:Rev\.)?(\d{1,2})[:.])?(\d{1,2})(?![\d:.]\d|\d)"); SEAM = re.compile(r"(?<![\d:.])(\d{1,2}:\d{1,2})/(\d{1,2}:\d{1,2})(?!\d)"); POINT = re.compile(r"(?<![\d:.\-–/])(?:Rev\.)?(\d{1,2})[:.](\d{1,2})(?![\d\-–/:])")
named, edge, verse = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
for p in PAPERS:
    t = p.read_text(encoding="utf-8")
    for m in SEAM.finditer(t):
        a, b = at.get(m[1]), at.get(m[2])
        if a is not None and b == a + 1: named[b].add(p.name)
    for m in RANGE.finditer(t):
        a = at.get("%s:%s" % (m[1], m[2])); b = at.get("%s:%s" % (m[3] or m[1], m[4]))
        if a is None or b is None or b < a: continue
        if a: edge[a].add(p.name)
        if b + 1 < len(V): edge[b + 1].add(p.name)
    for m in POINT.finditer(t):
        i = at.get("%s:%s" % (m[1], m[2]))
        if i: verse[i].add(p.name)
kind = lambda i: "main" if i in MAIN else "named" if i in named else "edge" if i in edge else "verse" if i in verse else "none"
first_letter = lambda t: next((c for c in unicodedata.normalize("NFC", t) if c.isalpha() and c != "\u02bc"), "")
cap = {i for i, v in enumerate(V) if v in SB and first_letter(SB[v]).isupper()}; rp = {at[x[4:].replace(".", ":")] for x in json.loads((R / "pmarks_Rev.json").read_text(encoding="utf-8"))["rp_paragraph_starts"]}; chap = {i for i, v in enumerate(V) if v.endswith(":1")}
web = (R / "Rev_web_clean.txt").read_text(encoding="utf-8"); W = {}; c = 0; order = []; dep = 0; rep = set(); cur = None
for l in re.split(r"(===== REVELATION \d+ =====|\[v\]\s*\d+)", web):
    m = re.match(r"===== REVELATION (\d+)", l); n = re.match(r"\[v\]\s*(\d+)", l)
    if m: c = int(m[1])
    elif n: cur = "%d:%s" % (c, n[1])
    elif cur and cur not in W:
        W[cur] = l; q = l.lstrip(" \n¶\t")
        if q.startswith("\u201c") and dep > 0 and cur in at: rep.add(at[cur])
        dep += l.count("\u201c") - l.count("\u201d"); dep = max(dep, 0)
        if q.startswith("\u201c") and cur in at and at[cur] in rep: dep -= 1
assert len(W) == len(V) - 0 or abs(len(W) - len(V)) <= 2, len(W)
out = {"schema": "m8.breaks_shown_first.v1", "book": "Rev", "read_only": True, "book_sha256": hashlib.sha256(BOOK.read_bytes()).hexdigest(), "no_reader_divided_alone": True, "papers": [p.name for p in PAPERS]}
for n, F in (("the writer's first draft", FIRST), ("the final book", FINAL)):
    k = collections.Counter(kind(i) for i in F); out[n] = {"breaks": len(F), **{x: k[x] for x in ("main", "named", "edge", "verse", "none")}, "none_at": [nm(i) for i in F if kind(i) == "none"], "only_a_verse_at": [nm(i) for i in F if kind(i) == "verse"], "at_an_RP_mark": sum(i in rp for i in F), "at_a_capital_in_SBLGNT": sum(i in cap for i in F), "at_a_repeated_WEB_quotation_mark": sum(i in rep for i in F), "at_a_chapter_start": sum(i in chap for i in F)}
no = [i for i in range(1, len(V)) if i not in MAIN and (i in named or i in edge)]; out["places the papers name inside a main division"] = {"all": len(no), "we_divide_there": sum(i in FINAL for i in no), "we_do_not": sum(i not in FINAL for i in no), "written_as_a_break": len([i for i in no if i in named]), "of_those_we_divide": len([i for i in no if i in named and i in FINAL])}
out["whole text"] = {"verses_after_the_first": len(V) - 1, "capital_in_SBLGNT": len([i for i in cap if i]), "RP_marks": len([i for i in rp if i]), "repeated_WEB_marks": len(rep), "chapter_starts": len(chap) - 1}
Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(json.dumps({k: v for k, v in out.items() if k != "papers"}, ensure_ascii=False, indent=0)[:3800])
