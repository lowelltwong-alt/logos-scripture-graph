"""mk_reader_packets.py ROWS DISPUTES PACKETS OUTDIR: the papers of the fresh readers of Revelation's decision record.
For each part two files: QNN_reasons.md (the text and the passage's own reasons, nothing about reviewers, judges or why a passage was picked) and QNN_records.md (every reviewer's and judge's own words, then the filed entry, then the story).
A long quotation inside the entry that stands word for word in the records above it is printed by its first words only; one that does not is printed whole. Passages: every one with an entry, and of the rest every tenth in the order of the book, from the first."""
import collections, hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; rows, dp, pk, out = (Path(x) for x in sys.argv[1:5]); out.mkdir(parents=True, exist_ok=True); sha = lambda b: hashlib.sha256(b).hexdigest()
if any(out.iterdir()): sys.exit("REFUSED: %s is not empty" % out)
RB, DB = rows.read_bytes(), dp.read_bytes(); ROW = [json.loads(l) for l in RB.decode("utf-8").splitlines() if l.strip()]; D = json.loads(DB); E = D["entries"]; P = json.loads(pk.read_text(encoding="utf-8")); LAT = json.loads((dp.parent / "later_rulings.v2.json").read_text(encoding="utf-8"))["rulings"] if (dp.parent / "later_rulings.v2.json").is_file() else json.loads((Path(__file__).resolve().parents[1] / "later_rulings.v2.json").read_text(encoding="utf-8"))["rulings"]
tx = lambda n: collections.OrderedDict((l.split("\t", 1)[0][4:].replace(".", ":"), l.split("\t", 1)[1]) for l in (R / n).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")); RP, SB = tx("Rev_rp.txt"), tx("Rev_sbl.txt"); V = list(RP); at = {v: i for i, v in enumerate(V)}
MARK = {x[4:].replace(".", ":") for x in json.loads((R / "pmarks_Rev.json").read_text(encoding="utf-8"))["rp_paragraph_starts"]}; WEB, c = {}, 0
for l in re.split(r"(===== REVELATION \d+ =====|\[v\]\s*\d+)", (R / "Rev_web_clean.txt").read_text(encoding="utf-8")):
    m, n = re.match(r"===== REVELATION (\d+)", l), re.match(r"\[v\]\s*(\d+)", l)
    if m: c, cur = int(m[1]), None
    elif n: cur = "%d:%s" % (c, n[1])
    elif c and cur and cur not in WEB: WEB[cur] = " ".join(l.split())
assert set(V) <= set(WEB), sorted(set(V) - set(WEB))[:4]
sp = lambda s: [z[4:].replace(".", ":") for z in s.split("-")]; nice = lambda s: sp(s)[0] if len(set(sp(s))) == 1 else "-".join(sp(s)); BY = {r["span"]: r for r in ROW}; T = lambda x: x if isinstance(x, str) else "; ".join(T(y) for y in x) if isinstance(x, list) else "; ".join("%s: %s" % (k.replace("_", " "), T(v)) for k, v in x.items()) if isinstance(x, dict) else str(x)
LANE = {"L1": "the first reviewer (literary form, Opus)", "L1F": "the second reviewer (literary form, Fable)", "L2": "the Greek reviewer (Fable)", "L2O": "the second Greek reviewer (Opus)", "L3": "the reviewer for allusions, who read the accepted passages (Opus)"}
def wrap(t, n=1100):
    o = []
    for l in t.split("\n"):
        while len(l) > n:
            c = max((m.end() for m in re.finditer(r"[.;:,]\s|\s", l[:n]) if m[0][0] in ".;"), default=0) or l.rfind(" ", 0, n) + 1; assert c > 0; o.append(l[:c].rstrip()); l = "  " + l[c:].lstrip()
        o.append(l)
    return "\n".join(o)
SHOWN = json.loads((Path(__file__).resolve().parents[1] / "file_trail/breaks_shown_first.v1.json").read_text(encoding="utf-8"))["the final book"]; PLAN = {x["start"] for x in json.loads((R / "strategy_plan_Rev.json").read_text(encoding="utf-8"))["parents"]}
def edges(s):
    a, b = (sp(s) * 2)[:2]; o = []
    for x, y in ((V[at[a] - 1], a) if at[a] else (None, a), (b, V[at[b] + 1]) if at[b] + 1 < len(V) else (b, None)):
        if x is None or y is None: o.append("the %s of the book" % ("start" if x is None else "end")); continue
        k = "%s/%s" % (x, y); o.append("%s: %s" % (k, "a main division of the plan" if y in PLAN else "not named at all" if k in SHOWN["none_at"] else "there only as a verse number" if k in SHOWN["only_a_verse_at"] else "there as a break or as the edge of a range of verses"))
    return "In the papers the writer had open before dividing: " + "; ".join(o) + "."
def reasons(s):
    r = BY[s]; a, b = (at[x] for x in (sp(s) * 2)[:2]); rng = range(max(0, a - 1), min(len(V), b + 2)); edge = sorted({max(0, a - 1), a, b, min(len(V) - 1, b + 1)}); L = ["## %s (%s)" % (nice(s), r["decision_id"]), "", "Confidence: %s. Kind of passage: %s." % (r["confidence"].replace("_", " "), r["unit_type"].replace("_", " ")), "", "**Byzantine text (RP), with the verse before and the verse after**"]
    L += ["- %s %s%s" % (V[i], "[RP begins a paragraph here] " if V[i] in MARK else "", RP[V[i]]) for i in rng] + ["", "**SBLGNT, the verses at the two edges**"] + ["- %s %s" % (V[i], SB.get(V[i], "(not printed as a verse of its own)")) for i in edge] + (["- 12:18 %s" % SB["12:18"]] if "12:18" in SB and b in (at["12:17"], at["13:1"]) or a == at["13:1"] and "12:18" in SB else []) + ["", "**World English Bible**"] + ["- %s %s" % (V[i], WEB[V[i]]) for i in rng]
    L += ["", "**Why the passage begins and ends here:** " + r["boundary_rationale"], "", "**Other divisions weighed:** " + r["strongest_rejected_alternative"], "", "**Notes on forms and devices:** " + T(r["device_notes"]), "", "**List of evidence:**"] + ["- " + T(x) for x in r["boundary_evidence_refs"]]
    return "\n".join(L) + "\n\n"
def records(e):
    ids = e["decision_id"].split(); seen = set(); L = ["## " + " and ".join(nice(s) for s in e["spans"]) + " (" + ", ".join(ids) + ")", ""]
    for d in ids:
        p = P[d]; new = lambda xs, k: [x for x in xs if (x[k], T(x)[:200]) not in seen]; p = dict(p, **{f: new(p[f], k) for f, k in (("findings", "id"), ("rulings", "finding"), ("other_findings", "id"), ("other_rulings", "finding"))}); L += ["### What the reviewers wrote on %s%s" % (nice(p["span"]), " (points already printed above are not repeated)" if seen else ""), "", edges(p["span"]), ""] + (["- **%s**, %s, on %s, by %s: %s" % (x["id"], x["kind"], x["field"], LANE.get(x["lane"], x["lane"]), T(x["evidence"])) for x in p["findings"]] or ["- Nothing printed here for this passage."])
        L += ["", "**What the judge of the part answered**", ""] + (["- %s: %s. %s" % (x["finding"], x["disposition"], T(x["reason"])) for x in p["rulings"]] or ["- Nothing to answer."])
        if p["other_findings"]: L += ["", "**Their other points, on wording, in short:**"] + ["- %s, %s, on %s: %s" % (x["id"], x["kind"], x["field"], T(x["evidence"])) for x in p["other_findings"]]
        if p["other_rulings"]: L += ["", "**The judge's other answers, in short:**"] + ["- %s: %s. %s" % (x["finding"], x["disposition"], T(x["reason"])) for x in p["other_rulings"]]
        L += ["", "Orders the judge of the part gave to correct this passage: %d." % p["nfix"]] + ["The judge of the whole book on %s: %s" % (x["finding"], x["answer"]) for x in p["l3_answers"]]
        for x in p["seams"]: L += ["", "**The judge's decision on a boundary:** " + T(x)]
        S = [x for x in p["sent_on"] if not any(T(x)[:120] in y["what"] or y["what"][:120] in T(x) for y in (e["sent_to_end_review"] if isinstance(e["sent_to_end_review"], list) else []))]      # the others stand in the list below
        if S: L += ["", "**Sent on by that judge:**"] + ["- " + T(x) for x in S]
        for x in LAT.get(d, []): L += ["", "**Later, %s** (%s): %s" % (x["by"], x.get("record") or x.get("from") or "", T({k: v for k, v in x.items() if k not in ("by", "record", "from") and v}))]
        for f, k in (("findings", "id"), ("rulings", "finding"), ("other_findings", "id"), ("other_rulings", "finding")): seen |= {(x[k], T(x)[:200]) for x in p[f]}
        L.append("")
    if isinstance(e["sent_to_end_review"], list): L += ["### Every question on the end-review list that touches these verses", ""] + ["- **%s** (%s, from %s): %s" % (x["id"], x["verses"], x["from"], x["what"]) for x in e["sent_to_end_review"]] + [""]
    src = re.sub(r"\s+", " ", "\n".join(L) + " ".join(T(BY[s]) for s in e["spans"]) + OLD.get(ids[0], ""))
    def short(t):
        t = T(t); u = re.sub(r"\s+", " ", t); i = u.find(": "); q = u[i + 2:]; j = q.find(": ")
        for k in (i + 2, i + 2 + j + 2 if j >= 0 else -1):
            if k > 1 and len(u) - k > 170 and u[k:].rstrip(" .;") in src: return u[:k] + u[k:k + 90] + " [... word for word as above]"
        return u
    L += ["### THE ENTRY AS FILED", "", "**Listed because:** " + T(e["listed_because"]), "", "**The other division:** " + T(e["rival"]), "", "**Positions:**"] + ["- %s. %s (evidence: %s)" % (x["who"], short(x["view"]), T(x["evidence"])[:120]) for x in e["positions"]]
    whole = lambda t: t[:90] + " [... word for word as above]" if len(t) > 170 and re.sub(r"\s+", " ", t).rstrip(" .;") in src else t
    L += [""] + ["**Ruling, %s:** %s" % (k, short(e["ruling"][k])) for k in ("by", "decision", "reason") if e["ruling"].get(k)] + [""] + ["**%s:** %s" % (n, T(e[k])) for n, k in (("Sent up", "escalation"), ("Before and after", "before_after"), ("Outcome", "outcome"), ("Still open", "still_open"), ("What would change it", "would_change_it")) if k != "would_change_it"] + ["**What would change it:** " + " | ".join(whole(x) for x in (e["would_change_it"] if isinstance(e["would_change_it"], list) else [e["would_change_it"]]))]
    return "\n".join(L + ["", "### THE STORY", "", e["story"], "", ""])
OLD = {}
for k in range(1, 11):
    for l in (R / ("writer_landed/W%d/W%d_rows.jsonl" % (k, k))).read_text(encoding="utf-8").splitlines():
        x = json.loads(l)
        for r in ROW:
            if r["span"] == x["span"]: OLD[r["decision_id"]] = " " + T({q: x[q] for q in ("boundary_rationale", "strongest_rejected_alternative", "device_notes")})
hard = {s for e in E for s in e["spans"]}; rest = [r["span"] for r in ROW if r["span"] not in hard]; sample = rest[::10]; U = [(min(at[sp(s)[0]] for s in e["spans"]), e["spans"], e) for e in E] + [(at[sp(s)[0]], [s], None) for s in sample]; U.sort(key=lambda x: x[0])
LIM, N = 37500, int(sys.argv[5]) if len(sys.argv) > 5 else 5
Z = [(ss, e, wrap("".join(reasons(s) for s in ss)), wrap(records(e)) if e else "") for _, ss, e in U]; tot = sum(len(a) + len(b) for *_, a, b in Z); RD, run = [[] for _ in range(N)], 0
import os
if os.environ.get("KEEP_SHARES"):   # after a reader has landed, every share stays as it was: the readers' passages must not move between them when a record grows
    _K = {tuple(ps): int(rr["reader"][1:]) - 1 for rr in json.loads(Path(os.environ["KEEP_SHARES"]).read_text(encoding="utf-8"))["readers"] for f in rr["reasons"] for ps in f["passages"]}
    _X = {u: int(k) - 1 for u, k in (x.split(":") for x in os.environ.get("EXTRA_SHARES", "").split(",") if x)}   # orchestrator 2026-12-21: four of reader 1's corrected entries also go to a later reader
    for z in Z:
        RD[_K[tuple(z[0])]].append(z)
        for u in (z[1]["decision_id"].split() if z[1] else []):
            if u in _X: assert _X[u] != _K[tuple(z[0])]; RD[_X[u]].append(z)
else:
    for z in Z: RD[min(N - 1, int((run + (len(z[2]) + len(z[3])) / 2) * N / tot))].append(z); run += len(z[2]) + len(z[3])
def pack(items):
    f = [[]]
    for x in items:
        if f[-1] and sum(len(y[1]) for y in f[-1]) + len(x[1]) > LIM: f.append([])
        f[-1].append(x)
    return f
man = {"schema": "m8.record_reader_papers.v2", "book": "Rev", "rows_sha256": sha(RB), "disputes_sha256": sha(DB), "sample": sample, "sample_rule": "of the %d passages that are not hard, in the order of the book, every tenth from the first" % len(rest), "hard": len(hard), "readers": []}
HEAD = {"A": "# Reader %s, reasons file %s: the text and the reasons\n\n", "B": "# Reader %s, records file %s: the records, the entries and the stories. Open it only after every grade is saved.\n\n"}
for n, zs in enumerate(RD, 1):
    who = "R%d" % n; rec = {"reader": who, "reasons": [], "records": []}
    for side, key, items in (("A", "reasons", [(z[0], z[2]) for z in zs]), ("B", "records", [(z[0], z[3]) for z in zs if z[1]])):
        for i, g in enumerate(pack(items), 1):
            nm = "%s_%s%02d" % (who, side, i); body = (HEAD[side] % (who, nm) + "".join(x[1] for x in g)).rstrip() + "\n"; f = out / (nm + ".md"); f.write_text(body, encoding="utf-8", newline="\n")
            rec[key].append({"file": f.name, "sha256": sha(body.encode()), "chars": len(body), "longest_line": max(map(len, body.split("\n"))), "passages": [x[0] for x in g]})
    man["readers"].append(rec)
(out / "papers.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for r in man["readers"]: print(r["reader"], "passages", sum(len(s) for f in r["reasons"] for s in f["passages"]), "| reasons", [f["chars"] for f in r["reasons"]], "| records", [f["chars"] for f in r["records"]], "| total", sum(f["chars"] for k in ("reasons", "records") for f in r[k]))
print("longest line", max(f["longest_line"] for r in man["readers"] for k in ("reasons", "records") for f in r[k]), "| sample", sample)
