"""Make the packets of record checker K3 from the corrected record. It selects and copies; it judges nothing.
usage: mk_K3_packets.py HEB_TREE IN_FOLDER MAP.json
P01.md ...: for each decision, in the order of the letter: A the Bible text, B the row's reasons, C what every reader wrote, D the filed entry, E the story. W1.md: the words two editions parse differently. N1.md: NOTES.md whole. D1.md: DISPUTES_Heb.md without the parts made from one entry. L1.md: the label list, the requests and the end-review breaks.
Checked here by script, and said in the packet: every position in an entry is word for word what stands in that reader's own record."""
import hashlib, json, re, sys
from pathlib import Path
H, O, MP = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); J = lambda p: json.loads((H / p).read_bytes()); rd = lambda p: (H / p).read_text(encoding="utf-8"); sha = lambda b: hashlib.sha256(b).hexdigest()
rb = (H / "review/Heb_rows.v3.jsonl").read_bytes(); R = [json.loads(l) for l in rb.decode().split("\n") if l]; db = (H / "disputes.json").read_bytes(); D = json.loads(db); E = {e["decision_id"]: e for e in D["entries"]}; assert D["rows_sha256"] == sha(rb)
RD = {k: J("decision_trail/readers/%s/%s_%s.json" % (k, "review" if k[0] == "R" else "confirm", k)) for k in ("RF", "RS", "C1", "C2", "C3")}; Q = J("decision_trail/request_origin.v3.json"); M = J("decision_trail/readers/B1/marks_B1.v1.json"); LC = J("fable_end_review/label_corrections.v2.json")["items"]
rest = sorted((sha((D["rows_sha256"] + r["decision_id"]).encode()), r["decision_id"]) for r in R if r["decision_id"] not in E); SAMPLE = sorted(k for _, k in rest[:2]); ids = [r["decision_id"] for r in R if r["decision_id"] in E or r["decision_id"] in SAMPLE]
def verses(f): return [(l.split("\t")[0][4:].replace(".", ":"), l.split("\t", 1)[1]) for l in rd(f).split("\n") if "\t" in l and l.startswith("Heb.")]
def web():
    c = re.split(r"===== HEBREWS (\d+) =====", rd("Heb_web_clean.txt")); o = []
    for i in range(1, len(c), 2):
        v = re.split(r"\[v\]\s+(\d+)\s", c[i + 1]); o += [("%s:%s" % (c[i], v[j]), re.sub(r"\s+", " ", v[j + 1]).strip()) for j in range(1, len(v), 2)]
    return o
TX = [("RP", verses("Heb_rp.txt")), ("SBLGNT", verses("Heb_sbl.txt")), ("WEB", web())]; assert all(len(v) == 303 for _, v in TX), [len(v) for _, v in TX]
def line(k, v): return "- %s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
def flat(x, skip=("decision_id", "span")): return [line(k, v) for k, v in x.items() if k not in skip and v not in (None, [], "")]
def strings(o):
    if isinstance(o, dict): return [y for v in o.values() for y in strings(v)]
    if isinstance(o, list): return [y for v in o for y in strings(v)]
    return [o] if isinstance(o, str) else []
RAW = [y for d in list(RD.values()) + [M] for y in strings(d)]; SHORT = [0, 0]
def once(t):
    """a long piece of a position that stands word for word in the reader's own record is printed once, in part C"""
    o = []
    for q in re.split(r"( Strongest rival: | Asked for: | \| |; its close, )", t):
        if len(q) > 110:
            hit = q if any(q in y for y in RAW) else next((q[i:] for i in range(1, 90) if len(q[i:]) > 90 and any(q[i:] in y for y in RAW)), None)
            if hit: SHORT[0] += 1; q = q[:len(q) - len(hit)] + "\"" + hit[:45] + " ... [the rest is word for word the reader's own, in part C]\""
            else: SHORT[1] += 1
        o.append(q)
    return "".join(o)
def packet(r):
    k = r["decision_id"]; s, e = (x[4:].replace(".", ":") for x in r["span"].split("-")); o = ["# %s, %s-%s" % (k, s, e), "", "## A. The text (one verse more on each side, in brackets)", ""]
    for n, v in TX:
        at = [x for x, _ in v]; i, j = at.index(s), at.index(e); o.append("**%s**" % n)
        for m in range(max(0, i - 1), min(303, j + 2)): o.append(("%s %s" if i <= m <= j else "[%s %s]") % v[m])
    o += ["", "## B. The row's own reasons", "", line("confidence", r["confidence"])] + [line(f, r[f]) for f in ("boundary_rationale", "strongest_rejected_alternative", "confidence_reason", "boundary_evidence_refs", "device_notes", "lxx_vs_mt", "literature_type_guess", "parent_collection")]
    if k not in E: return "\n".join(o) + "\n\nThis unit was not a hard decision. It has no entry and no story: give it part A of the brief only.\n"
    en = E[k]; o += ["", "## C. What every reader wrote on this passage, from their own records"]
    for n in ("RF", "RS"):
        d = RD[n]; o += ["", "**%s (%s)**" % (n, d["reviewer_model"])] + flat(next(x for x in d["rows"] if x["decision_id"] == k))
        for f in ("open_end_rulings", "end_review", "book_level"):
            for i, x in enumerate(d[f]):
                t = json.dumps(x, ensure_ascii=False)
                if any(re.search(r"(?<![\d.:])" + re.escape(q) + r"(?!\d)", t) for q in (k, s, e, s.replace(":", "."), e.replace(":", "."))): o.append("- %s[%d], a remark on the letter that names this passage or one of its end verses: %s" % (f, i, t))
    for n in ("C1", "C2", "C3"):
        L = [("change it was asked to judge", x) for x in RD[n]["changes"] if x["decision_id"] == k] + [("this row", x) for x in RD[n]["rows"] if x["decision_id"] == k] + [("label fault left in the row", x) for x in RD[n].get("left_behind", []) if x["decision_id"] == k]
        if L: o += ["", "**%s (%s)**" % (n, RD[n]["reviewer_model"])] + ["- %s: %s" % (w, json.dumps({a: b for a, b in x.items() if a not in ("decision_id", "span")}, ensure_ascii=False)) for w, x in L]
    o += ["", "**B1, the bare-text reader (%s)**" % M["reader_model"]] + ["- %s: %s" % (b["break"], json.dumps({a: c for a, c in b.items() if a != "break"}, ensure_ascii=False)) for b in M["breaks"] if b["break"].split("/")[1] == s or b["break"].split("/")[0] == e] + ["- a break it drew inside this passage: " + json.dumps(x, ensure_ascii=False) for x in M["extra_breaks"] if k.endswith("060")]
    c = [x for x in Q["changes"] if x["decision_id"] == k]; o += ["", "**Changes of wording**"] + (["- " + json.dumps({a: b for a, b in x.items() if a not in ("decision_id", "span")}, ensure_ascii=False) for x in c] or ["- none"]); lc = [x for x in LC if x["decision_id"] == k]
    if lc: o += ["", "**Label corrections proposed for the end review**"] + ["- item %s, %s: \"%s\" -> \"%s\". %s Found by %s." % (x["item"], x["field"], x["before"], x["proposed_after"], x["why"], x["found_by"]) for x in lc]
    o += ["", "## D. The filed entry", ""] + ["- %s, position %d, %s | %s | %s" % ("positions", i, p["who"], once(p["view"]), once(p["evidence"])) if not p["who"].startswith("writer") else "- positions, position %d, %s: the row's boundary_rationale, strongest_rejected_alternative and confidence_reason, word for word as in part B (checked by script)" % (i, p["who"]) for i, p in enumerate(en["positions"], 1)]
    w = en["positions"][0]; assert w["who"].startswith("writer") and w["view"] == r["boundary_rationale"] and w["evidence"] == "rejected: " + r["strongest_rejected_alternative"] + " Confidence: " + r["confidence_reason"]
    return "\n".join(o + [line(f, v) for f, v in en.items() if f not in ("positions", "story", "spans", "decision_id")] + ["", "## E. The story", "", en["story"]]) + "\n"
O.mkdir(parents=True, exist_ok=True); [p.unlink() for p in O.glob("*.md") if re.match(r"[PWNDL]\d", p.name)]; P = {r["decision_id"]: packet(r) for r in R if r["decision_id"] in ids}; F, cur = [], []
for k in ids:
    if cur and sum(len(P[x].encode()) for x in cur) + len(P[k].encode()) > 46000: F.append(cur); cur = []
    cur.append(k)
F.append(cur); files = {}
def put(n, t): b = t.encode("utf-8"); assert b"\r" not in b; (O / n).write_bytes(b); files[n] = {"sha256": sha(b), "bytes": len(b), "lines": t.count("\n")}
for i, ks in enumerate(F, 1): put("P%02d.md" % i, "\n\n".join(P[k] for k in ks)); files["P%02d.md" % i]["decisions"] = ks
W = J("decision_trail/greek_disagreements.v6.json")["pairs"]; put("W1.md", "# The words the two editions parse differently\n\n" + "\n".join("%d. %s, row %s (%s)%s. RP %s %s %s | SBLGNT %s %s %s\n   - boundary_rests_on_it: %s\n   - rests_said_by: %s" % (i, p["verse"], p["row"], p["row_span"], ", first verse" if p["in_first_verse"] else ", last verse" if p["in_last_verse"] else "", p["rp"]["word"], p["rp"]["code"], p["rp"]["reads"], p["sbl"]["word"], p["sbl"]["code"], p["sbl"]["reads"], p["boundary_rests_on_it"], " | ".join(p["rests_said_by"])) for i, p in enumerate(W, 1)) + "\n")
put("N1.md", rd("NOTES.md")); t = re.split(r"(?m)^(?=## )", rd("DISPUTES_Heb.md")); put("D1.md", "".join(x for x in t if not re.match(r"## [2-5]\.", x)))
put("L1.md", "# All changes of wording, and the breaks for the end review\n\n" + "\n".join("- " + json.dumps(x, ensure_ascii=False) for x in Q["changes"]) + "\n\n" + "\n".join("- " + json.dumps(x, ensure_ascii=False) for x in J("fable_end_review/breaks_from_the_bare_text.v1.json")["breaks_not_drawn"]) + "\n")
MP.write_bytes((json.dumps({"schema": "m8_record_check_packets.v1", "lane": "K3", "rows_sha256": sha(rb), "disputes_sha256": sha(db), "decisions": ids, "hard": [k for k in ids if k in E], "sample": SAMPLE, "sample_rule": "of the %d units without an entry, the first two by sha256(rows_sha256 + decision_id)" % len(rest), "words": len(W), "files": files}, indent=1) + "\n").encode()); print(len(F), "packets, largest", max(f["bytes"] for f in files.values()), sum(f["bytes"] for f in files.values()), "sample", SAMPLE, "decisions", len(ids), "pieces printed once", SHORT[0], "long pieces printed twice or not the reader's own", SHORT[1])
