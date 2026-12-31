"""Packets for the judge of Matthew's disputed places. J1_text.md: the passages alone, every verse whole in RP, SBLGNT and WEB. J2_arguments.md: for each place the possible divisions under neutral labels in a
shuffled order, each with its reasons as EXACT excerpts of what was written about it; arguments from the book's own plan stand apart and are labelled as ours. J3_rows.md: the rows whole. judge_key.json: where
each excerpt came from (never named in the brief). Refuses wording that shows who wrote an excerpt or how many agreed. usage: mk_judge_packets.py SP_MATT OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); M, out = Path(sys.argv[1]), Path(sys.argv[2]); SPL = re.compile(r"(?<=[.;?])\s+(?=[A-Z0-9\"“(Ͱ-Ͽἀ-῿])"); SRC = {}
for tag, f in (("S", "RS/review_RS.json"), ("F", "RF/review_RF.json"), ("G", "RF/F2/part_review.json")):
    for r in json.loads((M / "decision_trail/readers" / f).read_text(encoding="utf-8"))["rows"]:
        for k in ("strongest_rival", "note"):
            for i, s in enumerate(SPL.split(r[k]) if r[k] else []): SRC["%s%s.%s%d" % (tag, r["decision_id"][-3:], k[0], i)] = s
for l in (M / "review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n"):
    r = json.loads(l) if l.strip() else None
    for i, s in enumerate(SPL.split(r["boundary_rationale"]) if r else []): SRC["R%s.b%d" % (r["decision_id"][-3:], i)] = s
TIER = r" ?\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)[^)]*\)"
clean = lambda t: re.sub(r"\((?:rp|web|sbl):Matt\.(\d+)\.(\d+)\)", r"(\1:\2)", re.sub(TIER, "", re.sub(r"(?<!\()(?:rp|web|sbl):Matt\.(\d+)\.(\d+) ", r"\1:\2 ", t)))  # the rows' own labels go, so that no excerpt shows it came from a row
verse, rowsec = {}, {}
for n in range(1, 13):
    for b in re.split(r"(?m)^(?=## )", (M / ("review/r1/packets/P%02d_text.md" % n)).read_text(encoding="utf-8"))[1:]: v = re.match(r"## (\d+:\d+)", b).group(1); verse.setdefault(v, "## %s\n%s\n" % (v, "\n".join(l for l in b.strip().split("\n")[1:])))
    for b in re.split(r"(?m)^(?=## )", (M / ("review/r1/packets/P%02d_rows.md" % n)).read_text(encoding="utf-8"))[1:]:
        m = re.match(r"## (M8-Matt-(\d+))", b); rowsec.setdefault(m.group(2), b.strip() + "\n") if m else None
k = lambda v: tuple(map(int, v.split(":"))); allv = sorted(verse, key=k); sp = lambda a, b: allv[allv.index(a):allv.index(b) + 1]
WIN = [("1:1", "1:18", ""), ("7:21", "8:1", ""), ("10:37", "11:6", ""), ("12:15", "12:42", ""), ("13:47", "13:58", ""), ("14:19", "14:36", ""), ("16:11", "16:23", ""), ("18:21", "19:12", ""), ("19:27", "20:19", ""), ("23:37", "24:14", ""), ("24:29", "25:15", ""), ("25:31", "26:5", "")]
ID = list("ABCDEFGHIJKL")
from places import NOTE, P, SPAN  # noqa: E402
pm = json.loads((M / "pmarks_Matt.json").read_text(encoding="utf-8")); cv = lambda x: tuple(int(y) for y in re.findall(r"\d+", str(x))[-2:])
def marks(p):
    a, b = map(k, SPAN[p]); g = lambda key: ", ".join("%d:%d" % x for x in sorted({cv(x) for x in pm[key]}) if a <= x <= b) or "none"
    return "Paragraph marks from %s to %s: RP starts paragraphs at %s (inside a verse: %s); WEB at %s (inside a verse: %s)." % (*SPAN[p], g("rp_paragraph_starts"), g("rp_paragraph_midverse"), g("web_paragraph_starts"), g("web_paragraph_midverse"))
LEAK = re.compile(r"\bI\b|\bmy\b|myself|\bme\b(?!')|blind|\bpacket|sitting|reader|first pass|Fable|Sonnet|Opus|fixer|reviewer|merge\b|\b(?:the|this) rows?\b|\bpresent (?:seam|cut|division)|as written|\bboth (?:of us|readers)|unsure|M8-Matt|rows? \d{3}", re.I); key = []; h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
def ex(x, place, div):
    i, part = x if isinstance(x, tuple) else (x, None); full = " ".join(SRC[j] for j in i.split("+")); t = part or full
    if t not in full: raise SystemExit("REFUSED: not an exact excerpt: %s %s" % (i, t[:60]))
    if LEAK.search(t): raise SystemExit("REFUSED: shows the writer: %s %s | %s" % (i, LEAK.search(t).group(), t[:90]))
    key.append({"place": place, "division": div, "source": i, "whole": t == full, "sha256": h(t)[:16]}); t = clean(t).strip(); return "- %s%s%s" % ("" if t[0].isupper() or t[0].isdigit() or t[0] in "'\"" or "Ͱ" <= t[0] else "... ", t, "" if t[-1] in ".?" else " ...")
strat = (M / "book_strategy_Matt.md").read_text(encoding="utf-8").split("\n"); line = lambda p: next(l for l in strat if l.startswith(p))
D1, C1, C7, GR = line("- D1 DISCOURSE_ENDING"), next(l for l in strat if "C1 device onsets" in l), next(l for l in strat if "C7 discourse closures" in l), line("Granularity:").split(" No row crosses")[0]
t1 = ["# J1. Passages to divide", "", "RP = Robinson-Pierpont (Byzantine), SBL = SBLGNT, WEB = World English Bible. Every verse is whole. Nothing here says how any of them has been divided before.", ""]
for i, (a, b, note) in zip(ID, WIN): t1 += ["# Passage %s: Matthew %s-%s%s" % (i, a, b, " (%s)" % note if note else ""), ""] + [verse[v].rstrip() + "\n" for v in sp(a, b)]
FORM = ["B", "C", "E", "H", "L"]; order = sorted([p for p in P if p not in FORM], key=lambda p: h("place" + p)); t2 = ["# J2. The arguments", "", "Open this only after your own division is saved. The divisions of a place are numbered in a shuffled order; the order means nothing. Each reason is an exact excerpt of what someone wrote about that division, cut where it spoke of something else; tags that show how a statement was sourced are taken out. A long list is not a stronger case. A division without a reason was not argued by anyone and is there because the text allows it. The arguments were written by different hands and can be wrong: the facts under each place are checked, the reasoning is yours to test. Nothing here says which division is in use or how many argued for one, and you need not guess. You may also choose a division nobody proposed.", ""]
def place(p):
    q, divs, plan = P[p]; o = ["## Place %s: %s" % (p, q), ""]; ds = sorted(divs, key=lambda d: h(p + d + "matt"))
    for n, d in enumerate(ds): o += ["**Division %s-%d: %s**" % (p, n + 1, d)] + sorted([ex(x, p, d) for x in divs[d]], key=lambda s: h(s + "o")) + ([] if divs[d] else ["- (no reason was written for this one)"]) + [""]; key.append({"place": p, "label": "%s-%d" % (p, n + 1), "division": d})
    o += ["*Checked by script (facts, for no side):*", "- " + marks(p)] + ["- " + x for x in NOTE.get(p, [])] + [""]
    if plan: o += ["*From this book's own plan (ours; it does not decide the text):*"] + [ex(x, p, "plan") for x in plan] + [""]
    return o
t2 += (Path(__file__).resolve().parent / "J2_FORM.md").read_text(encoding="utf-8").rstrip().split("\n") + [""]
t2 += ["# Part 1. The five closing formulas, to be ruled on together (7:28, 11:1, 13:53, 19:1, 26:1)", "", "At the end of each of the five long speeches Matthew writes that Jesus had finished. The question is one: does that sentence stay with the speech's last sayings, stand as a unit of its own, or open what follows? Rule on all five by one rule, or give the textual reason why one of them differs.", "", "*What this book's own plan says (ours; it does not decide the text, and it is quoted so that you can weigh it as one argument):*", *("- " + x.strip().removeprefix("- ") for x in (D1, C1, C7, GR)), "- Note: the first of these forbids a row that opens on the formula, while the last allows a row that is the formula alone.", ""]
t2 += ["For reference, how the narrator opens the first of the five speeches:", ""] + [verse[v].rstrip() + "\n" for v in ("5:1", "5:2")]
for p in FORM: t2 += place(p)
t2 += ["# Part 2. The other places", ""]
for p in order: t2 += place(p)
ROWS = "001 002 003 040 063 073 074 075 076 088 089 094 095 106 107 121 122 128 129 155 156 162 163 165 166 172 173".split()
WRONG = [x for x in json.loads((M / "decision_trail/claims_check.v1.json").read_text(encoding="utf-8"))["false_or_too_wide"] if x["decision_id"][-3:] in ROWS]
t3 = ["# J3. The rows as they stand, whole", "", "Open this only after your first ruling is saved. This is how the book is divided now. That gives no division a better claim: judge the reasons. Sentences in these rows that speak of traditions or of divided readings name no source and are due to be cut or rewritten; they carry no weight. A script tested what these rows say about where words stand, how the two Greek editions differ and how words are parsed. Known to be wrong or too wide:"] + ["- %s: \"%s\". In fact %s." % (x["decision_id"], x["says"], x["true"]) for x in WRONG] + ["", "If you find another false statement, report it.", ""] + [rowsec[r] for r in ROWS]
out.mkdir(parents=True, exist_ok=True); man = {}
for f, t in (("J1_text.md", t1), ("J2_arguments.md", t2), ("J3_rows.md", t3)): b = ("\n".join(t).rstrip() + "\n").encode("utf-8"); assert b"\r" not in b; (out / f).write_bytes(b); man[f] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
rr = [json.loads(l) for l in (M / "review/r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]; e = lambda r, i: "%d:%d" % cv(r["span"].split("-")[i])
(out / "files.json").write_bytes((json.dumps({"schema": "m8_matt_judge_files.v1", **man, "stretch": {p: P[p][0].split(";")[0].split(",")[0] for p in P}, "formulas": {"B": ["7:28", "7:29"], "C": ["11:1", "11:1"], "E": ["13:53", "13:53"], "H": ["19:1", "19:2"], "L": ["26:1", "26:2"]}, "verse_order": allv, "rows": [[r["decision_id"], e(r, 0), e(r, 1)] for r in rr]}, ensure_ascii=False) + "\n").encode("utf-8"))
(out / "judge_key.json").write_bytes((json.dumps({"schema": "m8_matt_judge_key.v1", "rows": ROWS, "files": man, "excerpts": [x for x in key if "source" in x], "labels": [x for x in key if "label" in x]}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print({k_: v["bytes"] for k_, v in man.items()}, "excerpts", sum("source" in x for x in key), "rows", len(ROWS))
